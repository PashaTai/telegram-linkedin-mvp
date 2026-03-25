import json
from typing import Any

from typing import Optional

from app.services.openai_service import generate_json


def generate_post_from_text(
    input_text: str, format_name: str, image_count: Optional[int] = None
) -> dict[str, Any]:
    if format_name == "carousel":
        prompt = f"""
Create a LinkedIn carousel post from this input. Always write the output in English, even if the input is not English. Return JSON with:
- format: "carousel"
- title: short title
- hook: 1 sentence hook
- slides: 5 items:
  1) title + short hook text
  2) title + points (3 items), each point has: title + thesis (1-2 sentences)
  3) big_number + caption (no short title needed)
     - big_number must be a compact number with unit (e.g. "326", "42%", "$1.2M")
     - caption must be a clear, longer explanation (1-2 sentences) of what the number represents
  4) title + points (3 items), each point has: title + thesis (1-2 sentences)
  5) title + conclusion_points (3 concise but detailed lines, 1-2 sentences each)
- post_text: optimized LinkedIn text (5-8 sentences) with a CTA

Input:
{input_text}
"""
    else:
        captions_count = max(1, min(image_count or 1, 10))
        prompt = f"""
Create a personal LinkedIn post from this input. Always write the output in English, even if the input is not English. Return JSON with:
- format: "simple"
- headline: short headline
- key_points: 3-5 bullets (optional, can be empty if not needed)
- takeaway: 1-2 sentence conclusion
- post_text: 5-8 sentences in a personal, reflective blogger tone
  - write as a first-person viewpoint
  - avoid sales or promotional tone
  - avoid "What do you think?" or direct questions
- image_captions: exactly {captions_count} items, one per image, in order
  - first write the post_text, then derive captions by splitting that post_text
  - each caption is a consecutive part of the post_text narrative (caption 1 -> caption {captions_count})
  - do not describe images, visuals, or scenes; no assumptions about the photos
  - do not mention photos, images, or "this picture"
  - each caption should be a self-contained mini-paragraph (2-4 sentences)
  - each caption should be 60-120 words
  - keep the narrative sequential from caption 1 to caption {captions_count}
  - no questions, no sales tone

Input:
{input_text}
"""

    raw = generate_json(prompt)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = {}
    return data

