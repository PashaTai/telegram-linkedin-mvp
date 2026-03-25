# Telegram → LinkedIn MVP

This MVP listens to a Telegram bot webhook, transcribes voice, generates post content with OpenAI, renders images via Creatomate, and publishes to LinkedIn after approval.

## Setup

1. Create a virtualenv and install dependencies:
   ```bash
   cd /Users/pavel/projects/LinkedIn/backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy `backend/env.sample` to `backend/.env` and fill in the values.
3. Run the app:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Telegram
- Set your bot webhook to `POST /telegram/webhook`.
- Use `/format` to choose between `Expert (carousel)` and `Personal (simple)`.
- Expert: 5-slide carousel + post text.
- Expert can optionally generate 3 AI images when no images are uploaded.
- Personal: 1–10 images + post text.
- Both flows support text, voice, or link input.
- Approve in chat to publish, or download PDF / slides from the preview menu.

## User Flow (AS-IS)
```mermaid
flowchart TD
  A[/Start or /format/] --> B{Choose format}
  B -->|Expert| C[Upload up to 5 images (optional)]
  B -->|Personal| D[Upload 1-10 images]
  C --> E[Send text/voice/link]
  D --> E
  E --> F[Generate content + render images]
  F --> G[Preview + approve]
  G --> H[Publish to LinkedIn]
```

## User Flow (TO-BE)
```mermaid
flowchart TD
  A[/Start or /format/] --> B{Choose format}
  B -->|Expert| C[Send text/voice/link]
  C --> D{Images uploaded?}
  D -->|Yes| E[Generate carousel as before]
  D -->|No| F[Offer AI image generation]
  F -->|Generate| G[Create prompts -> fal.ai x3]
  G --> H[Preview AI images]
  H -->|Accept| E
  H -->|Regen #1-3| G
  H -->|Cancel| F
  F -->|Skip| E
  B -->|Personal| I[Existing simple flow]
  E --> J[Preview + approve]
  I --> J
  J --> K[Publish to LinkedIn]
```

## Image Generation (Optional)
- Set `FAL_API_KEY` for AI image generation.
- Optional: `FAL_IMAGE_MODEL` (default `fal-ai/fast-sdxl`).

## Creatomate Templates
The code expects these element names in your templates:

Carousel template (used for each slide):
- Heading (text)
- Subheading (text)
- Main-Image (image) optional; leave a default image in the template or set `CREATOMATE_DEFAULT_IMAGE_URL`.

You can set (1:1 templates):
- `CREATOMATE_CAROUSEL_TEMPLATE_ID` to reuse the same template for all 5 slides, or
- `CREATOMATE_CAROUSEL_TEMPLATE_IDS` as a comma-separated list of up to 5 template IDs.

For 3:4 Expert carousel templates:
- `CREATOMATE_CAROUSEL_TEMPLATE_ID_3X4` (single template) or
- `CREATOMATE_CAROUSEL_TEMPLATE_IDS_3X4` (comma-separated list of 5 template IDs).

Simple template (`CREATOMATE_SIMPLE_TEMPLATE_ID`):
- Headline, Key-Points, Takeaway

Personal 3:4 template:
- `CREATOMATE_SIMPLE_TEMPLATE_ID_3X4`

## LinkedIn
- Set `LINKEDIN_ACCESS_TOKEN` and `LINKEDIN_MEMBER_URN` in `.env`.
- Publishing uses LinkedIn REST Posts + Documents API (PDF document uploads).
- Both Expert and Personal formats publish as PDFs.

## Notes
- Expert carousel: max 5 images (album or single).
- Personal: max 10 images (album or single).
- If you add new templates, also update `storage/CREATOMATE-IDS.md`.
