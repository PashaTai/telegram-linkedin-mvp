import time
from typing import Optional

import httpx

from app.config import settings


API_BASE = "https://fal.run"


def _headers() -> dict[str, str]:
    return {
        "Authorization": f"Key {settings.fal_api_key}",
        "Content-Type": "application/json",
    }


def generate_image(
    prompt: str,
    image_size: Optional[str] = None,
    max_retries: int = 3,
    timeout_seconds: int = 60,
) -> str:
    model = settings.fal_image_model
    if not model:
        raise ValueError("FAL image model is not configured.")
    if not settings.fal_api_key:
        raise ValueError("FAL API key is not configured.")

    payload: dict[str, object] = {
        "prompt": prompt,
        "image_size": image_size or settings.fal_image_size,
        "background": settings.fal_background,
        "quality": settings.fal_quality,
        "num_images": 1,
        "output_format": settings.fal_output_format,
    }

    last_error: Optional[Exception] = None
    for attempt in range(1, max_retries + 1):
        try:
            with httpx.Client(timeout=timeout_seconds) as client:
                response = client.post(
                    f"{API_BASE}/{model}",
                    headers=_headers(),
                    json=payload,
                )
                response.raise_for_status()
                data = response.json()
            images = data.get("images") if isinstance(data, dict) else None
            if isinstance(images, list) and images:
                url = images[0].get("url")
                if url:
                    return url
            raise RuntimeError(f"Unexpected FAL response: {data}")
        except Exception as exc:
            last_error = exc
            if attempt >= max_retries:
                break
            time.sleep(1.5 * attempt)
    raise RuntimeError("FAL image generation failed") from last_error
