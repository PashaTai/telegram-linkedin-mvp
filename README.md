# Telegram → LinkedIn MVP

This MVP listens to a Telegram bot webhook, transcribes voice, generates post content with OpenAI, renders images via Creatomate, and publishes to LinkedIn after approval.

## Setup

1. Create a virtualenv and install dependencies:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```
2. Copy `backend/env.sample` to `backend/.env` and fill in the values.
3. Run the app:
   ```bash
   cd backend
   source .venv/bin/activate
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

## Production Shape

The app is designed to run on a VPS behind Nginx with HTTPS enabled:

- FastAPI serves the backend on port `8000`
- Nginx proxies public HTTPS traffic to FastAPI
- Telegram sends updates to `POST /telegram/webhook`
- systemd keeps `uvicorn` running 24/7
- SQLite stores format choice, pending posts, uploaded images, and conversation state

Main endpoints:

- `GET /health`
- `GET /linkedin/callback`
- `POST /telegram/webhook`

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
- Optional: `FAL_IMAGE_MODEL` (default `fal-ai/gpt-image-1.5`).

## Creatomate Templates
The code expects exact element names in your templates.

Expert carousel templates:

- Slide 1:
  - `Main-Image`
  - `Heading`
  - `Subheading`
- Slide 2:
  - `Side-Image`
  - `Main-Heading`
  - `First-Subheading`
  - `First-thesis`
  - `Second-Subheading`
  - `Second-thesis`
  - `Third-Subheading`
  - `Third-thesis`
- Slide 3:
  - `Heading`
  - `Number`
- Slide 4:
  - `Main-Heading`
  - `First-Subheading`
  - `First-thesis`
  - `Second-Subheading`
  - `Second-thesis`
  - `Third-Subheading`
  - `Third-thesis`
- Slide 5:
  - `Background-Image`
  - `Main-Heading`
  - `Main-Conclution`
  - `Secind-Conclution`
  - `Third-Conclution`

You can set (1:1 templates):
- `CREATOMATE_CAROUSEL_TEMPLATE_ID` to reuse the same template for all 5 slides, or
- `CREATOMATE_CAROUSEL_TEMPLATE_IDS` as a comma-separated list of up to 5 template IDs.

For 3:4 Expert carousel templates:
- `CREATOMATE_CAROUSEL_TEMPLATE_ID_3X4` (single template) or
- `CREATOMATE_CAROUSEL_TEMPLATE_IDS_3X4` (comma-separated list of 5 template IDs).

Personal template (`CREATOMATE_SIMPLE_TEMPLATE_ID` or `CREATOMATE_SIMPLE_TEMPLATE_ID_3X4`):
- `Background`
- `Text-of-paragraph`

Notes:
- `README.md` in older revisions referenced `Headline`, `Key-Points`, and `Takeaway`, but the current rendering code uses `Background` and `Text-of-paragraph`.
- Slide 5 field names `Main-Conclution` and `Secind-Conclution` are intentionally spelled that way because that is what the current code sends to Creatomate.

## Environment

See `backend/env.sample` for the full list.

Required in most deployments:

- Telegram:
  - `TELEGRAM_BOT_TOKEN`
  - `TELEGRAM_WEBHOOK_URL`
- OpenAI:
  - `OPENAI_API_KEY`
- Creatomate:
  - `CREATOMATE_API_KEY`
  - at least one valid Expert template ID
  - at least one valid Personal template ID
- LinkedIn:
  - `LINKEDIN_ACCESS_TOKEN`
  - `LINKEDIN_MEMBER_URN`

Optional:

- `FIRECRAWL_API_KEY` for URL scraping
- `FAL_API_KEY` for AI image generation
- `TELEGRAM_ALLOWED_IDS` / `TELEGRAM_ALLOWED_USERNAMES` to restrict who can use the bot

## LinkedIn
- Set `LINKEDIN_ACCESS_TOKEN`, `LINKEDIN_MEMBER_URN`, and `LINKEDIN_REST_VERSION` in `.env`.
- Publishing uses LinkedIn REST Posts + Documents API (PDF document uploads).
- Both Expert and Personal formats publish as PDFs.
- LinkedIn OAuth helper env vars are also available in `backend/env.sample`: `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`, and `LINKEDIN_REDIRECT_URL`.

## Notes
- Expert carousel: max 5 images (album or single).
- Personal: max 10 images (album or single).
- If you add new templates, also update `storage/CREATOMATE-IDS.md`.
