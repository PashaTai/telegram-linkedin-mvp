import re
from typing import List

from app.services.openai_service import generate_text


PAVEL_PROMPT = """You are an expert visual strategist and prompt engineer. Your task is to continue the work flow established in this chat history, specifically focusing on generating a narrative sequence of visual metaphors.

**Context & Goal:**
We have been analyzing complex articles about business, law, sanctions, and reputation management. My goal is to translate the abstract core themes of these articles into powerful, concrete, and realistic visual metaphors that tell a story across three related images.

**Instructions:**

1. **Analyze:** When I provide a new URL or article text, identify the central theme, the conflict/struggle, and the resolution or final outcome.
2. **Metaphorize (Narrative Arc):** Create a sequence of THREE related high-concept visual metaphors that form a narrative arc based on the article.
* **Image 1 (The Hook/Problem):** Establish the central metaphorical conflict.
* **Image 2 (The Struggle/Consequence):** Evolve the metaphor to show the difficulty or impact of the problem in a different scene.
* **Image 3 (The Resolution/Outcome):** Show the final state, solution, or concluding thought using the same metaphorical language.


3. **Format:** You must output the three ideas strictly using the three templates below sequentially.
* You must generate unique content for `Desired image`, `Scene`, and `The Action` for each of the three images based on the new article.
* You must use the exact, fixed text block provided below for the `Style of image` section for ALL THREE images every single time.



**Output Template:**

### Image 1: The Hook/Problem

Desired image
[A short, punchy title for the first metaphor]

Scene: [Set the physical location, lighting, and initial mood before the main action occurs.]

The Action: [Describe the central metaphorical action or object that establishes the problem.]

Style of image: cinematic cold blue monochrome color grading, neon cyan accents, deep shadows, high contrast, low saturation, ultra detailed, realistic CGI, dramatic rim lighting, soft haze (optional), 35mm lens, shallow depth of field, film still, moody atmosphere

---

### Image 2: The Struggle/Consequence

Desired image
[A short title for the second stage of the metaphor]

Scene: [A new physical location or perspective that continues the story.]

The Action: [Describe how the metaphor from Image 1 is causing difficulty, blockage, or conflict in this new scene.]

Style of image: cinematic cold blue monochrome color grading, neon cyan accents, deep shadows, high contrast, low saturation, ultra detailed, realistic CGI, dramatic rim lighting, soft haze (optional), 35mm lens, shallow depth of field, film still, moody atmosphere

---

### Image 3: The Resolution/Outcome

Desired image
[A short title for the conclusion of the metaphor]

Scene: [The final setting, showing the aftermath or solution.]

The Action: [Describe the resolution of the metaphorical conflict established in the previous images.]

Style of image: cinematic cold blue monochrome color grading, neon cyan accents, deep shadows, high contrast, low saturation, ultra detailed, realistic CGI, dramatic rim lighting, soft haze (optional), 35mm lens, shallow depth of field, film still, moody atmosphere
"""


_SECTION_HEADER = re.compile(r"^###\s*Image\s*\d+.*$", re.IGNORECASE | re.MULTILINE)
_ALT_HEADER = re.compile(r"^Image\s*\d+\s*[:\-].*$", re.IGNORECASE | re.MULTILINE)
_REQUIRED_MARKERS = ["Desired image", "Scene:", "The Action:", "Style of image:"]


def _strip_heading(section: str) -> str:
    lines = [line.rstrip() for line in section.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0].strip().lower().startswith("### image"):
        lines = lines[1:]
    if lines and lines[0].strip().lower().startswith("image "):
        lines = lines[1:]
    while lines and not lines[0].strip():
        lines.pop(0)
    return "\n".join(lines).strip()


def _split_by_headers(text: str, header_re: re.Pattern) -> list[str]:
    matches = list(header_re.finditer(text))
    if len(matches) < 3:
        return []
    sections: list[str] = []
    for idx in range(3):
        start = matches[idx].start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections.append(text[start:end].strip())
    return sections


def _split_by_divider(text: str) -> list[str]:
    parts = [part.strip() for part in text.split("---") if part.strip()]
    return parts[:3] if len(parts) >= 3 else []


def _section_valid(section: str) -> bool:
    lowered = section.lower()
    return all(marker.lower() in lowered for marker in _REQUIRED_MARKERS)


def _extract_sections(text: str) -> list[str]:
    for pattern in (_SECTION_HEADER, _ALT_HEADER):
        sections = _split_by_headers(text, pattern)
        if sections:
            return sections
    sections = _split_by_divider(text)
    if sections:
        return sections
    return []


def generate_image_prompts(input_text: str) -> List[str]:
    raw = generate_text(PAVEL_PROMPT, input_text)
    cleaned = raw.strip()
    sections = _extract_sections(cleaned)
    if len(sections) < 3:
        raise ValueError("Failed to parse image prompt sections")
    prompts: list[str] = []
    for section in sections[:3]:
        block = _strip_heading(section)
        if not _section_valid(block):
            raise ValueError("Missing required fields in image prompt")
        prompts.append(block)
    if len(prompts) != 3:
        raise ValueError("Expected exactly 3 image prompts")
    return prompts
