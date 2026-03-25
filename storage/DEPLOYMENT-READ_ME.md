# Deployment Summary and Pitfall Guide

## Purpose
This file summarizes the deployment process, common errors we saw, why they happened, and how to avoid them next time.

## Deployment Checklist (Happy Path)
1) Push code from your Mac:
   - `git add .`
   - `git commit -m "..."` (only when changes exist)
   - `git push origin main`
2) On the VPS, update code:
   - `cd /root/LinkedIn`
   - `git pull origin main`
3) Ensure `.env` exists on VPS:
   - `cp backend/env.sample backend/.env`
   - Fill in all keys and template IDs
4) Ensure venv exists:
   - `cd /root/LinkedIn/backend`
   - `python3 -m venv .venv`
   - `source .venv/bin/activate`
   - `pip install -r requirements.txt`
5) Restart service:
   - `systemctl restart telegram-linkedin`
6) Verify:
   - `systemctl status telegram-linkedin`
   - `journalctl -u telegram-linkedin -n 50 --no-pager`

## Common Errors We Hit (and Fixes)

### 1) `ImportError: cannot import name 'send_image_file'`
**Cause:** VPS code was outdated because `git pull` failed or nothing was pushed.
**Fix:**
- On Mac: `git status` → commit + push to the repo that the VPS pulls from.
- On VPS: `git pull origin main`.
- If still missing: re-clone repository.

### 2) `template_id should be a valid template ID`
**Cause:** `.env` on VPS missing `CREATOMATE_*_TEMPLATE_ID`.
**Fix:** add all template IDs in `.env`, then restart service.

### 3) `externally-managed-environment`
**Cause:** `pip install` was run outside venv.
**Fix:** create and activate venv in `/root/LinkedIn/backend` and use its pip.

### 4) `.venv` and `data.db` breaking `git pull`
**Cause:** `.venv` and `data.db` were tracked in git.
**Fix:**
- Add to `.gitignore`:
  - `backend/.venv/`
  - `.venv/`
  - `backend/app/data.db`
- Remove from git tracking on Mac:
  - `git rm -r --cached backend/.venv`
  - `git rm --cached backend/app/data.db`
- Commit and push.

### 5) Bot stops after clone because `.env` is missing
**Cause:** `.env` is not in git.
**Fix:** recreate `.env` on VPS after each fresh clone.

### 6) Uvicorn fails after Mac venv was pushed
**Cause:** venv was built on Mac and copied to VPS.
**Fix:** delete VPS venv and recreate locally on VPS.

### 7) Telegram album spam or no response
**Cause:** Telegram sends multiple updates for media groups.
**Fix:** The bot now tracks media_group_id and only replies once.

## How to Avoid These Problems
- Never push `.venv` or `data.db` to git.
- Always recreate `.env` on VPS after a fresh clone.
- Always run `pip install -r requirements.txt` on VPS after updates.
- Use `git status` on Mac before pushing.
- Keep `LINKEDIN_ACCESS_TOKEN`, `LINKEDIN_MEMBER_URN`, and all required `CREATOMATE_*` variables in `backend/.env`.

## Recovery (Clean Re-deploy on VPS)
If VPS state is broken:
1) Backup DB:
   - `mv /root/LinkedIn/backend/app/data.db /root/data.db.bak`
2) Delete repo and re-clone:
   - `rm -rf /root/LinkedIn`
   - `git clone /root/repos/linkedIn.git /root/LinkedIn`
3) Restore DB:
   - `mv /root/data.db.bak /root/LinkedIn/backend/app/data.db`
4) Recreate `.env` and venv:
   - `cd /root/LinkedIn/backend`
   - `cp env.sample .env` → fill keys
   - `python3 -m venv .venv`
   - `source .venv/bin/activate`
   - `pip install -r requirements.txt`
5) Restart:
   - `systemctl restart telegram-linkedin`

## Service Health Commands
- `systemctl status telegram-linkedin`
- `journalctl -u telegram-linkedin -n 50 --no-pager`

