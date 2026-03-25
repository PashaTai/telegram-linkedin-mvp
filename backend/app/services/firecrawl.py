from typing import Any

import httpx

from app.config import settings


API_URL = "https://api.firecrawl.dev/v1/scrape"


def scrape_url(url: str) -> str:
    if not settings.firecrawl_api_key:
        raise RuntimeError("Firecrawl API key is not configured.")
    payload: dict[str, Any] = {
        "url": url,
        "formats": ["markdown"],
    }
    headers = {
        "Authorization": f"Bearer {settings.firecrawl_api_key}",
        "Content-Type": "application/json",
    }
    with httpx.Client(timeout=60) as client:
        response = client.post(API_URL, json=payload, headers=headers)
        if response.is_error:
            raise RuntimeError(
                f"Firecrawl request failed ({response.status_code}): {response.text}"
            )
        data = response.json()
    content = data.get("data", {}).get("markdown")
    if not content:
        raise RuntimeError("Firecrawl returned no content.")
    return content


