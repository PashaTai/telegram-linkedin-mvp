from typing import Iterable

import httpx
import img2pdf


def build_pdf_from_images(image_urls: Iterable[str]) -> bytes:
    images: list[bytes] = []
    with httpx.Client(timeout=60) as client:
        for url in image_urls:
            response = client.get(url)
            response.raise_for_status()
            images.append(response.content)
    if not images:
        raise ValueError("No images to include in PDF.")
    return img2pdf.convert(images)


