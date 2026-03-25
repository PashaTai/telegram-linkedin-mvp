import logging
from typing import Iterable

import httpx

from app.config import settings


API_BASE = "https://api.linkedin.com/v2"
REST_API_BASE = "https://api.linkedin.com/rest"


def _headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {settings.linkedin_access_token}",
        "X-Restli-Protocol-Version": "2.0.0",
    }


def _rest_headers() -> dict[str, str]:
    headers = {
        "Authorization": f"Bearer {settings.linkedin_access_token}",
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json",
    }
    rest_version = settings.linkedin_rest_version.strip()
    if rest_version:
        headers["LinkedIn-Version"] = rest_version
    return headers


def register_image_upload() -> tuple[str, str]:
    payload = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": settings.linkedin_member_urn,
            "serviceRelationships": [
                {"relationshipType": "OWNER", "identifier": "urn:li:userGeneratedContent"}
            ],
        }
    }
    with httpx.Client(timeout=60) as client:
        response = client.post(
            f"{API_BASE}/assets?action=registerUpload",
            headers=_headers(),
            json=payload,
        )
        response.raise_for_status()
        value = response.json()["value"]
        upload_url = value["uploadMechanism"][
            "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
        ]["uploadUrl"]
        asset = value["asset"]
        return upload_url, asset


def register_document_upload(pdf_bytes: bytes) -> tuple[str, str]:
    payload = {
        "initializeUploadRequest": {
            "owner": settings.linkedin_member_urn,
        }
    }
    with httpx.Client(timeout=60) as client:
        response = client.post(
            f"{REST_API_BASE}/documents?action=initializeUpload",
            headers=_rest_headers(),
            json=payload,
        )
        if response.is_error:
            logging.error(
                "LinkedIn documents initializeUpload failed: %s %s",
                response.status_code,
                response.text,
            )
        response.raise_for_status()
        value = response.json()["value"]
        upload_url = value["uploadUrl"]
        document = value["document"]
        return upload_url, document


def upload_image(upload_url: str, image_bytes: bytes) -> None:
    with httpx.Client(timeout=60) as client:
        response = client.put(upload_url, content=image_bytes)
        response.raise_for_status()


def upload_document(upload_url: str, pdf_bytes: bytes) -> None:
    headers = {"Content-Type": "application/pdf"}
    with httpx.Client(timeout=60) as client:
        response = client.put(upload_url, content=pdf_bytes, headers=headers)
        response.raise_for_status()


def create_ugc_post(
    text: str,
    asset_urns: Iterable[str],
    media_category: str = "IMAGE",
    title: str = "LinkedIn Carousel",
) -> dict:
    media = [
        {
            "status": "READY",
            "media": asset,
            "title": {"text": title},
        }
        for asset in asset_urns
    ]
    payload = {
        "author": settings.linkedin_member_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": media_category if media else "NONE",
                "media": media if media else None,
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }
    if not media:
        payload["specificContent"]["com.linkedin.ugc.ShareContent"].pop("media")
    with httpx.Client(timeout=60) as client:
        response = client.post(
            f"{API_BASE}/ugcPosts",
            headers=_headers(),
            json=payload,
        )
        if response.is_error:
            logging.error(
                "LinkedIn ugcPosts failed: %s %s",
                response.status_code,
                response.text,
            )
        response.raise_for_status()
        return response.json()


def create_post_rest_document(
    *,
    author_urn: str,
    text: str,
    document_urn: str,
    title: str = "LinkedIn Carousel",
) -> str:
    payload = {
        "author": author_urn,
        "commentary": text,
        "visibility": "PUBLIC",
        "distribution": {
            "feedDistribution": "MAIN_FEED",
            "targetEntities": [],
            "thirdPartyDistributionChannels": [],
        },
        "content": {
            "media": {
                "title": title,
                "id": document_urn,
            }
        },
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
    }
    with httpx.Client(timeout=60) as client:
        response = client.post(
            f"{REST_API_BASE}/posts",
            headers=_rest_headers(),
            json=payload,
        )
        if response.is_error:
            logging.error(
                "LinkedIn rest/posts failed: %s %s",
                response.status_code,
                response.text,
            )
        response.raise_for_status()
        return response.headers.get("x-restli-id", "")

