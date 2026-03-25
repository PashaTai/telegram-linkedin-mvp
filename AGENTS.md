This file is a concise operating manual for CODEX agents working on this repo.
Keep changes minimal, keep the service stable, and follow the deployment notes.

# Project Summary
- Telegram bot → generates LinkedIn content → renders images via Creatomate → publishes to LinkedIn after approval.
- Backend is FastAPI running on VPS via systemd with Nginx HTTPS.
- Bot receives updates on `/telegram/webhook`.

# Key Files and Folders
- `backend/app/main.py`: FastAPI app and health endpoints.
- `backend/app/telegram/webhook.py`: Telegram webhook handling and publish flow.
- `backend/app/services/linkedin.py`: LinkedIn API integration.
- `backend/app/services/pdf.py`: Build PDF from images.
- `backend/app/storage.py`: SQLite state (format, pending posts, images).
- `backend/env.sample`: env template (do not copy secrets here).
- `storage/DEPLOYMENT-READ_ME.md`: deployment checklist and pitfalls.
- `README-STATUS.md`: current state and how to check service.
- `README.md`: setup and template expectations.

# Environment and Secrets
- Real secrets live in `backend/.env` on the VPS (never commit).
- `.gitignore` already excludes `.env`, `.venv/`, `__pycache__/`, and `backend/app/data.db`.
- If Git still tracks these files, untrack them once with `git rm --cached ...`.

Important variables:
- Telegram: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_URL`, `TELEGRAM_WEBHOOK_SECRET`.
- Allowlist: `TELEGRAM_ALLOWED_IDS`, `TELEGRAM_ALLOWED_USERNAMES` (comma-separated).
- LinkedIn: `LINKEDIN_ACCESS_TOKEN`, `LINKEDIN_MEMBER_URN`, `LINKEDIN_REST_VERSION`.
- Creatomate: `CREATOMATE_CAROUSEL_TEMPLATE_ID(S)_3X4` for Expert 3:4 templates, `CREATOMATE_SIMPLE_TEMPLATE_ID_3X4` for Personal 3:4.

# Deployment (Mac → VPS)
Follow `storage/DEPLOYMENT-READ_ME.md`. The standard flow:
1) On Mac: commit + `git push vps main`.
2) On VPS: `cd /root/LinkedIn && git pull origin main`.
3) Restart: `systemctl restart telegram-linkedin`.
4) Verify: `systemctl status telegram-linkedin` and `journalctl -u telegram-linkedin -n 50 --no-pager`.

Do not re-create `.env` if it already exists on VPS.
`vps` remote should use the SSH alias: `root@do-linkedin:/root/repos/linkedIn.git`.

# Git Strategy: Stable vs Backup
- Use tags for stable/backup snapshots.
- Keep stable tags intact; add new backup tags/branches for new snapshots.
- If tag and branch names collide, push with explicit refs:
  - `git push vps refs/heads/<branch>`
  - `git push vps refs/tags/<tag>`

# Current Snapshot Tags
- `stable-2026-01-24`: previous stable tag (do not overwrite).
- `stable-carousel-2026-01-24`: carousel/PDF working snapshot.
- `stable-2026-01-25`: PDF publish for both carousel and simple formats.
- `stable-2026-01-25-pdf-names`: content-based PDF titles and filenames.
- `stable-2026-01-25-ui-flow`: improved bot UI flow and submenu navigation.
- `stable-2026-01-25-new-photo-size`: personal 3:4 format and non-spam status updates.
- `stable-2026-01-26-expert-3x4`: expert carousel 3:4 format selection and storage fixes.
- `stable-2026-01-27-ai-image-flow`: AI image generation step with preview/regen, prompt template alignment, and loop guards.
- Note: Expert 3:4 carousel support added on Jan 26, 2026 (requires new Creatomate env vars).

# LinkedIn Publishing Flow (Current)
- Personal posting only (scope `w_member_social`).
- Carousel publishing is a PDF document:
  1) Build PDF from images.
  2) REST Documents API: `POST /rest/documents?action=initializeUpload`.
  3) Upload PDF to returned `uploadUrl`.
  4) REST Posts API: `POST /rest/posts` with document URN.

LinkedIn REST headers (required):
- `LinkedIn-Version: <YYYYMM>` (current working example: `202601`).
- `X-Restli-Protocol-Version: 2.0.0`
- `Content-Type: application/json`

# Known Pitfalls (from deployment guide and logs)
- `.env` or `.venv` tracked by git blocks `git pull` on VPS.
- Missing `CREATOMATE_*_TEMPLATE_ID` in `.env` breaks rendering.
- `externally-managed-environment` means pip used outside venv.
- LinkedIn OAuth scope errors (`invalid_scope_error`) when scopes not enabled.
- LinkedIn REST version errors (`NONEXISTENT_VERSION`, `VERSION_MISSING`).
- Documents API payload rejected if `fileSizeBytes` is included.
- `ugcPosts` rejects `shareMediaCategory: DOCUMENT` → must use `/rest/posts`.

# Service Health Checks
- `systemctl status telegram-linkedin`
- `journalctl -u telegram-linkedin -n 50 --no-pager`
- `curl -s https://bot.paveltaianko.com/health`

# Retrospective: Error Timeline
- OAuth: invalid scopes until Share on LinkedIn product was enabled.
- `/linkedin/callback` endpoint added to show OAuth errors.
- LinkedIn Documents API moved from `/v2/assets` → `/rest/documents`.
- REST versioning caused `426 NONEXISTENT_VERSION`; resolved by using active `LinkedIn-Version`.
- `fileSizeBytes` rejected by initializeUpload; removed.
- `ugcPosts` rejected `DOCUMENT`; switched to `/rest/posts`.

# Recent Commits (most recent first)
- `20ad130` Use REST posts API for document shares
- `0bc46e2` Log LinkedIn ugcPosts error body
- `62307de` Fix LinkedIn documents initializeUpload payload
- `d09495a` Set LinkedIn REST version default to 202601
- `eaa79ba` Allow REST calls without LinkedIn-Version
- `ab8055f` Make LinkedIn REST version configurable
- `3d3cf40` Use LinkedIn REST documents initializeUpload
- `cedc92a` Use LinkedIn Documents API for PDF upload
- `7c6701d` Publish carousel as PDF document
- `334f820` Add LinkedIn OAuth callback endpoint
- `382e46e` Stop tracking venv
- `49be30d` Stop tracking env files
- `9baef73` Add Telegram access allowlist

# Working Guidelines for Agents
- Keep changes small and focused; avoid touching unrelated files.
- Never commit `.env` or `.venv`.
- Prefer reading `storage/DEPLOYMENT-READ_ME.md` before deployment changes.
- If LinkedIn errors occur, log response bodies and adjust payloads carefully.
- Both “carousel” and “simple” formats publish as PDF documents.
- When more than 10 images are sent, warn the user to keep it at 10.
- PDF document titles and download filenames should be short and content-based.
- Expert posts now support 1:1 vs 3:4 selection; ensure `CREATOMATE_CAROUSEL_TEMPLATE_IDS_3X4` is set on VPS.
