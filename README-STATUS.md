# Current MVP Status (Telegram → Creatomate → LinkedIn)

## What Works Now
- Telegram bot webhook is connected to the VPS (HTTPS).
- Text and voice messages generate an English LinkedIn post draft.
- Creatomate renders a 5‑slide carousel.
- Preview is sent to Telegram with Publish/Cancel buttons.
- Service runs 24/7 on the VPS via systemd.
- URLs can be expanded with Firecrawl before generation (optional).
- Preview includes a "Download PDF" button (LinkedIn carousel upload).
- LinkedIn publishing works through the REST Documents API plus REST Posts API when `LINKEDIN_ACCESS_TOKEN` and `LINKEDIN_MEMBER_URN` are configured.
- Expert flow can optionally generate 3 AI images via FAL when no images are uploaded.
- Personal and Expert flows both publish as PDF documents.

## What Is Still Not Done (Next Stage)
- Optional: add Creatomate webhook to avoid polling.
- Optional: split production vs. staging configs.
- Optional: tune Firecrawl parsing rules (if needed).
- Optional: add token refresh or a more explicit LinkedIn token renewal flow.

## How The System Runs (VPS)
The service runs on the VPS 24/7:
- systemd keeps `uvicorn` running
- Nginx serves HTTPS on `https://bot.paveltaianko.com`

No ngrok is needed anymore.

## How To Check The Service (VPS)
1) Check service status:
   ```bash
   ssh root@64.225.99.249
   systemctl status telegram-linkedin
   ```
2) Check webhook points to the VPS:
   ```bash
   curl "https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getWebhookInfo"
   ```
   It should show:
   `https://bot.paveltaianko.com/telegram/webhook`
3) Test the app:
   - Send `/format` in Telegram (choose Carousel)
   - Send a short text or voice
   - You should receive rendered slides + post text + publish/download actions

## How The Bot Remembers Format
- The bot remembers your last chosen format in SQLite.
- If the database file stays, it will remember it next time.
- If you delete `app/data.db`, you will need to choose format again.

## Answering Your Questions
### “Do I need to run uvicorn every time?”
No. systemd runs it 24/7 on the VPS.

### “Do I need to re‑choose format every time?”
Usually no. The bot stores your last choice in SQLite and remembers it.

### “Will voice work again?”
Yes. Voice is transcribed and output is always in English.

## Next Template Stage (When You’re Ready)
When you make new templates, send me:
- Template IDs (one per slide)
- Element names in each template

Then I’ll update the mapping so:
- Slide 1 uses your title template
- Slide 2 uses a bullets template
- Slide 3 uses big number template
- Slide 4 uses insight template
- Slide 5 uses conclusion template

