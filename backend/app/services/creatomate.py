import time
from typing import Any, Optional

import httpx

from app.config import settings


API_BASE = "https://api.creatomate.com/v2"


def _headers() -> dict[str, str]:
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {settings.creatomate_api_key}",
    }


def create_render(template_id: str, modifications: dict[str, Any]) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "template_id": template_id,
        "modifications": modifications,
    }
    if settings.creatomate_webhook_url:
        payload["webhook_url"] = settings.creatomate_webhook_url
    with httpx.Client(timeout=60) as client:
        response = client.post(f"{API_BASE}/renders", headers=_headers(), json=payload)
        if response.is_error:
            detail = response.text
            raise RuntimeError(
                f"Creatomate render failed ({response.status_code}): {detail}"
            )
        return response.json()


def get_render(render_id: str) -> dict[str, Any]:
    with httpx.Client(timeout=30) as client:
        response = client.get(f"{API_BASE}/renders/{render_id}", headers=_headers())
        response.raise_for_status()
        return response.json()


def wait_for_render(render_id: str, max_wait_seconds: int = 120) -> list[str]:
    start = time.time()
    while time.time() - start < max_wait_seconds:
        data = get_render(render_id)
        status = data.get("status")
        if status == "succeeded":
            if "url" in data:
                return [data["url"]]
            outputs = data.get("outputs") or []
            return [item["url"] for item in outputs if "url" in item]
        if status in {"failed", "canceled"}:
            raise RuntimeError(f"Creatomate render failed: {data}")
        time.sleep(2)
    raise TimeoutError("Creatomate render timed out")


def _carousel_template_ids(
    template_ids_value: Optional[str] = None, template_id_value: Optional[str] = None
) -> list[str]:
    template_ids_value = (
        settings.creatomate_carousel_template_ids
        if template_ids_value is None
        else template_ids_value
    )
    template_id_value = (
        settings.creatomate_carousel_template_id
        if template_id_value is None
        else template_id_value
    )
    if template_ids_value and template_ids_value.strip():
        return [value.strip() for value in template_ids_value.split(",") if value.strip()]
    if template_id_value:
        return [template_id_value]
    return []


def _carousel_template_ids_for_format(image_format: str) -> list[str]:
    if image_format == "3x4":
        return _carousel_template_ids(
            settings.creatomate_carousel_template_ids_3x4,
            settings.creatomate_carousel_template_id_3x4,
        )
    return _carousel_template_ids(
        settings.creatomate_carousel_template_ids,
        settings.creatomate_carousel_template_id,
    )


def _merge_non_empty(modifications: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in modifications.items() if value not in ("", None)}


def _slide_heading_subheading(
    slide_index: int, content: dict[str, Any], slide_data: dict[str, Any]
) -> tuple[str, str]:
    if slide_index == 0:
        heading = content.get("title") or slide_data.get("title", "")
        subheading = content.get("hook", "")
    elif slide_index == 1:
        heading = slide_data.get("title", "Key points")
        subheading = "\n".join(slide_data.get("bullets", []))
    elif slide_index == 2:
        heading = slide_data.get("title", "Proof")
        number = slide_data.get("big_number", "")
        caption = slide_data.get("caption", "")
        subheading = "\n".join([value for value in [number, caption] if value])
    elif slide_index == 3:
        heading = slide_data.get("title", "Insight")
        subheading = slide_data.get("insight", "")
    else:
        heading = slide_data.get("title", "Conclusion")
        subheading = slide_data.get("conclusion", "")
    return heading, subheading


def _normalize_points(
    points: list[Any], fallback_prefix: str = "Point"
) -> list[dict[str, str]]:
    normalized: list[dict[str, str]] = []
    for index, item in enumerate(points[:3]):
        if isinstance(item, dict):
            title = str(item.get("title", "")).strip()
            thesis = str(item.get("thesis", "")).strip()
        else:
            title = f"{fallback_prefix} {index + 1}"
            thesis = str(item).strip()
        if title or thesis:
            normalized.append({"title": title, "thesis": thesis})
    return normalized


def _split_conclusion(text: str) -> list[str]:
    if not text:
        return []
    if "\n" in text:
        parts = [part.strip() for part in text.split("\n") if part.strip()]
    else:
        parts = [part.strip() for part in text.split(".") if part.strip()]
    return parts[:3]


def _image_for_slide(slide_index: int, image_urls: list[str]) -> Optional[str]:
    if not image_urls:
        return None
    if slide_index == 0:
        return image_urls[0] if len(image_urls) > 0 else None
    if slide_index == 1:
        return image_urls[1] if len(image_urls) > 1 else None
    if slide_index == 4:
        if len(image_urls) > 4:
            return image_urls[4]
        if len(image_urls) > 2:
            return image_urls[2]
    return None


def render_carousel(
    content: dict[str, Any],
    image_urls: Optional[list[str]] = None,
    image_format: str = "1x1",
) -> list[str]:
    slides = content.get("slides") or []
    template_ids = _carousel_template_ids_for_format(image_format)
    if not template_ids:
        raise ValueError("Creatomate carousel template ID is not configured.")

    uploaded_images = image_urls or []
    image_urls: list[str] = []
    for index in range(5):
        slide_data = slides[index] if len(slides) > index else {}
        heading, subheading = _slide_heading_subheading(index, content, slide_data)
        slide_image = _image_for_slide(index, uploaded_images)
        if index == 0:
            modifications = _merge_non_empty(
                {
                    "Main-Image.source": slide_image
                    or settings.creatomate_slide1_image_url
                    or settings.creatomate_default_image_url,
                    "Heading.text": heading,
                    "Subheading.text": subheading,
                }
            )
        elif index == 1:
            points = _normalize_points(slide_data.get("points", slide_data.get("bullets", [])))
            modifications = _merge_non_empty(
                {
                    "Side-Image.source": slide_image
                    or settings.creatomate_slide2_image_url
                    or settings.creatomate_default_image_url,
                    "Main-Heading.text": heading or "Key points",
                    "First-Subheading.text": points[0]["title"] if len(points) > 0 else "",
                    "First-thesis.text": points[0]["thesis"] if len(points) > 0 else "",
                    "Second-Subheading.text": points[1]["title"] if len(points) > 1 else "",
                    "Second-thesis.text": points[1]["thesis"] if len(points) > 1 else "",
                    "Third-Subheading.text": points[2]["title"] if len(points) > 2 else "",
                    "Third-thesis.text": points[2]["thesis"] if len(points) > 2 else "",
                }
            )
        elif index == 2:
            caption = slide_data.get("caption", "")
            modifications = _merge_non_empty(
                {
                    "Heading.text": caption or heading,
                    "Number.text": slide_data.get("big_number", slide_data.get("number", "")),
                }
            )
        elif index == 3:
            points = _normalize_points(slide_data.get("points", slide_data.get("bullets", [])))
            modifications = _merge_non_empty(
                {
                    "Main-Heading.text": heading or "Insight",
                    "First-Subheading.text": points[0]["title"] if len(points) > 0 else "",
                    "First-thesis.text": points[0]["thesis"] if len(points) > 0 else "",
                    "Second-Subheading.text": points[1]["title"] if len(points) > 1 else "",
                    "Second-thesis.text": points[1]["thesis"] if len(points) > 1 else "",
                    "Third-Subheading.text": points[2]["title"] if len(points) > 2 else "",
                    "Third-thesis.text": points[2]["thesis"] if len(points) > 2 else "",
                }
            )
        else:
            conclusion_text = slide_data.get("conclusion", "")
            conclusion_points = slide_data.get("conclusion_points") or _split_conclusion(
                conclusion_text
            )
            modifications = _merge_non_empty(
                {
                    "Background-Image.source": slide_image
                    or settings.creatomate_slide5_image_url
                    or settings.creatomate_default_image_url,
                    "Main-Heading.text": heading or "Conclusion",
                    "Main-Conclution.text": conclusion_points[0]
                    if len(conclusion_points) > 0
                    else conclusion_text,
                    "Secind-Conclution.text": conclusion_points[1]
                    if len(conclusion_points) > 1
                    else "",
                    "Third-Conclution.text": conclusion_points[2]
                    if len(conclusion_points) > 2
                    else "",
                }
            )
        template_id = template_ids[min(index, len(template_ids) - 1)]
        render = create_render(template_id, modifications)
        image_urls.extend(wait_for_render(render["id"]))
    return image_urls


def render_simple(
    content: dict[str, Any],
    image_urls: Optional[list[str]] = None,
    template_id: Optional[str] = None,
) -> list[str]:
    images = image_urls or []
    if not images:
        images = [settings.creatomate_default_image_url] if settings.creatomate_default_image_url else [""]
    text = content.get("post_text") or ""
    captions = content.get("image_captions") or []

    def split_captions(source: str, target_count: int) -> list[str]:
        if not source:
            return [""] * target_count
        parts = [
            part.strip()
            for part in source.replace("\n", " ").split(".")
            if part.strip()
        ]
        if not parts:
            return [""] * target_count
        buckets: list[list[str]] = [[] for _ in range(target_count)]
        step = max(1, len(parts) // target_count)
        cursor = 0
        for i in range(target_count):
            start = cursor
            end = cursor + step
            if i == target_count - 1:
                end = len(parts)
            buckets[i] = parts[start:end]
            cursor = end
        return [". ".join(chunk).strip() + "." if chunk else "" for chunk in buckets]

    outputs: list[str] = []
    if len(captions) != len(images):
        captions = split_captions(text, len(images))
    for index, image_url in enumerate(images):
        caption = captions[index] if index < len(captions) else text
        modifications = _merge_non_empty(
            {
                "Background.source": image_url,
                "Text-of-paragraph.text": caption,
            }
        )
        render = create_render(template_id or settings.creatomate_simple_template_id, modifications)
        outputs.extend(wait_for_render(render["id"]))
    return outputs
