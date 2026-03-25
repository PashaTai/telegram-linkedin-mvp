import logging
import json
import uuid
import re
import hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Optional

import httpx
from fastapi import APIRouter, Request

from app.storage import (
    append_user_image,
    clear_user_images,
    create_pending_post,
    get_pending_post,
    get_last_media_group_id,
    get_user_carousel_image_format,
    get_user_format,
    get_user_images,
    get_user_simple_image_format,
    get_status_message_id,
    set_last_media_group_id,
    set_user_carousel_image_format,
    set_user_format,
    set_status_message_id,
    set_user_simple_image_format,
    update_pending_post_status,
)
from app.services.creatomate import render_carousel, render_simple
from app.services.fal_ai import generate_image
from app.services.firecrawl import scrape_url
from app.services.pdf import build_pdf_from_images
from app.services.linkedin import (
    create_post_rest_document,
    create_ugc_post,
    register_document_upload,
    register_image_upload,
    upload_document,
    upload_image,
)
from app.services.openai_service import transcribe_audio
from app.telegram.client import (
    answer_callback,
    download_file,
    edit_message_reply_markup,
    edit_message_text,
    get_file,
    get_file_url,
    send_document,
    send_image_file,
    send_message,
    send_message_return_id,
)
from app.telegram.preview import (
    build_download_keyboard,
    build_more_keyboard,
    build_post_finish_keyboard,
    build_preview_keyboard,
    build_regen_keyboard,
    send_preview,
    build_image_gen_decision_keyboard,
    send_image_gen_preview,
)
from app.config import settings
from app.telegram.state_machine import (
    ConversationState,
    get_payload,
    get_state,
    reset_state,
    transition_state,
)
from app.workflows.generate_post import generate_post_from_text
from app.workflows.generate_image_prompts import generate_image_prompts


router = APIRouter()


def _parse_csv(value: str) -> set[str]:
    return {item.strip().lstrip("@").lower() for item in value.split(",") if item.strip()}


def _authorized_user_ids() -> set[int]:
    ids: set[int] = set()
    for item in _parse_csv(settings.telegram_allowed_ids):
        if item.isdigit():
            ids.add(int(item))
    return ids


def _authorized_usernames() -> set[str]:
    return _parse_csv(settings.telegram_allowed_usernames)


def _is_authorized(user: dict[str, Any], chat_id: int) -> bool:
    allowed_ids = _authorized_user_ids()
    allowed_usernames = _authorized_usernames()
    if not allowed_ids and not allowed_usernames:
        return True

    user_id = user.get("id") or chat_id
    username = user.get("username")
    if username:
        username = username.lstrip("@").lower()

    if allowed_ids and user_id in allowed_ids:
        return True
    if username and allowed_usernames and username in allowed_usernames:
        return True
    return False


def _format_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [
                {
                    "text": "Expert (Company)",
                    "callback_data": "format:carousel",
                },
                {"text": "Personal (Lifestyle)", "callback_data": "format:simple"},
            ]
        ]
    }


def _simple_image_format_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [
                {"text": "Square (1:1)", "callback_data": "simplefmt:1x1"},
                {"text": "Portrait (3:4)", "callback_data": "simplefmt:3x4"},
            ],
            [{"text": "Back", "callback_data": "simplefmt:back"}],
        ]
    }


def _carousel_image_format_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [
                {"text": "Square (1:1)", "callback_data": "carouselfmt:1x1"},
                {"text": "Portrait (3:4)", "callback_data": "carouselfmt:3x4"},
            ],
            [{"text": "Back", "callback_data": "carouselfmt:back"}],
        ]
    }


def _format_for_chat(chat_id: int) -> str:
    return get_user_format(chat_id) or "carousel"


def _format_instructions(format_name: str) -> str:
    if format_name == "carousel":
        return (
            "Expert carousel selected.\n"
            "- Send up to 5 images (album or single)\n"
            "- Then send text, voice, or a link\n"
            "- I will generate a 5-slide expert carousel + post text\n"
            "- If you don't upload images, I can generate 3 AI images"
        )
    return (
        "Personal post selected.\n"
        "- Send 1–10 images (album or single)\n"
        "- Then send text, voice, or a link\n"
        "- I will generate one image per photo + post text"
    )


def _max_images_for_format(format_name: str) -> int:
    return 5 if format_name == "carousel" else 10


def _extract_message_text(message: dict[str, Any]) -> Optional[str]:
    if "text" in message:
        return message["text"]
    return None


def _download_voice_text(message: dict[str, Any]) -> Optional[str]:
    voice = message.get("voice")
    if not voice:
        return None
    file_id = voice.get("file_id")
    if not file_id:
        return None
    file_info = get_file(file_id)
    audio_bytes = download_file(file_info["file_path"])
    return transcribe_audio(audio_bytes)


def _extract_url(text: str) -> Optional[str]:
    match = re.search(r"(https?://\S+)", text)
    if not match:
        return None
    return match.group(1).strip().rstrip(").,")


def _log_event(
    chat_id: int,
    event: str,
    correlation_id: Optional[str] = None,
    **fields: Any,
) -> None:
    payload = {"event": event, "chat_id": chat_id}
    if correlation_id:
        payload["correlation_id"] = correlation_id
    payload.update(fields)
    logging.info("event=%s payload=%s", event, json.dumps(payload, ensure_ascii=True))


def _hash_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]


def _preview_signature(image_urls: list[str]) -> str:
    joined = "|".join(image_urls)
    return _hash_text(joined)


def _image_size_for_carousel(_: str) -> str:
    return settings.fal_image_size


def _build_image_gen_payload(
    chat_id: int,
    input_text: str,
    correlation_id: str,
    source_url: Optional[str] = None,
) -> dict[str, Any]:
    payload = {
        "input_text": input_text,
        "correlation_id": correlation_id,
        "format": _format_for_chat(chat_id),
        "carousel_format": get_user_carousel_image_format(chat_id),
    }
    if source_url:
        payload["source_url"] = source_url
    return payload


def _offer_image_generation(
    chat_id: int,
    input_text: str,
    correlation_id: str,
    source_url: Optional[str] = None,
) -> bool:
    if _format_for_chat(chat_id) != "carousel":
        return False
    if not settings.fal_api_key:
        return False
    if get_user_images(chat_id):
        return False
    payload = _build_image_gen_payload(chat_id, input_text, correlation_id, source_url)
    try:
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, payload)
    except Exception:
        logging.exception("Failed to set image decision state for chat_id=%s", chat_id)
        return False
    _update_status_message(chat_id, "Content ready. Choose how to handle images.")
    send_message(
        chat_id,
        "Would you like me to generate 3 AI images for the carousel?",
        reply_markup=build_image_gen_decision_keyboard(),
    )
    _log_event(chat_id, "image_gen_offer", correlation_id)
    return True


def _generate_ai_images(chat_id: int, payload: dict[str, Any]) -> None:
    correlation_id = str(payload.get("correlation_id") or "")
    input_text = str(payload.get("input_text") or "").strip()
    if not input_text:
        send_message(chat_id, "I need the post text to generate images.")
        return
    existing_urls = payload.get("image_urls") or []
    if len(existing_urls) >= 3 and all(existing_urls):
        signature = _preview_signature(existing_urls)
        payload["preview_signature"] = signature
        payload["preview_sent"] = payload.get("preview_sent", False)
        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
        if not payload["preview_sent"]:
            send_image_gen_preview(chat_id, existing_urls)
            payload["preview_sent"] = True
            transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
        _update_status_message(chat_id, "Images are ready for review.")
        _log_event(chat_id, "image_gen_preview_resume", correlation_id)
        return
    transition_state(chat_id, ConversationState.IMAGE_GEN_PENDING, payload)
    set_status_message_id(chat_id, None)
    _update_status_message(chat_id, "Generating 3 images. This can take a minute...")
    _log_event(chat_id, "image_gen_start", correlation_id)
    source_url = str(payload.get("source_url") or "").strip()
    prompt_input = (
        f"Source URL: {source_url}\n\n{input_text}" if source_url else input_text
    )
    try:
        prompts = generate_image_prompts(prompt_input)
    except Exception:
        logging.exception("Failed to generate image prompts for chat_id=%s", chat_id)
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, payload)
        send_message(
            chat_id,
            "Failed to generate image prompts. Try again or skip.",
            reply_markup=build_image_gen_decision_keyboard(),
        )
        _log_event(chat_id, "image_gen_prompt_failed", correlation_id)
        return
    payload["image_prompts"] = prompts
    payload["input_hash"] = _hash_text(input_text)
    payload["prompt_input_hash"] = _hash_text(prompt_input)
    payload["prompt_hashes"] = [_hash_text(prompt) for prompt in prompts]
    _log_event(
        chat_id,
        "image_gen_prompts_ready",
        correlation_id,
        input_hash=payload["input_hash"],
        prompt_input_hash=payload["prompt_input_hash"],
        prompt_hashes=payload["prompt_hashes"],
    )
    image_format = payload.get("carousel_format") or get_user_carousel_image_format(chat_id)
    image_size = _image_size_for_carousel(str(image_format))
    image_urls = [""] * len(prompts)
    missing: list[int] = []
    with ThreadPoolExecutor(max_workers=min(3, len(prompts))) as executor:
        futures = {}
        for index, prompt in enumerate(prompts, start=1):
            _log_event(
                chat_id,
                "image_gen_image_start",
                correlation_id,
                image_index=index,
            )
            futures[executor.submit(generate_image, prompt, image_size=image_size)] = index
        for future in as_completed(futures):
            index = futures[future]
            try:
                url = future.result()
                image_urls[index - 1] = url
                _log_event(
                    chat_id,
                    "image_gen_image_ready",
                    correlation_id,
                    image_index=index,
                )
            except Exception:
                logging.exception(
                    "Failed to generate image index=%s for chat_id=%s", index, chat_id
                )
                missing.append(index)
                _log_event(
                    chat_id,
                    "image_gen_image_failed",
                    correlation_id,
                    image_index=index,
                )
    payload["image_urls"] = image_urls
    payload["preview_signature"] = _preview_signature(image_urls)
    payload["preview_sent"] = False
    transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
    send_image_gen_preview(chat_id, image_urls, missing=missing)
    payload["preview_sent"] = True
    transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
    _update_status_message(chat_id, "Images are ready for review.")
    _log_event(chat_id, "image_gen_preview_ready", correlation_id)


def _generate_and_preview(
    chat_id: int,
    input_text: str,
    override_images: Optional[list[str]] = None,
    correlation_id: Optional[str] = None,
) -> str:
    format_name = _format_for_chat(chat_id)
    uploaded_images = override_images if override_images is not None else get_user_images(chat_id)
    image_count = len(uploaded_images) if uploaded_images else None
    content = generate_post_from_text(input_text, format_name, image_count=image_count)

    if format_name == "carousel":
        carousel_format = get_user_carousel_image_format(chat_id)
        image_urls = render_carousel(
            content,
            uploaded_images,
            image_format=carousel_format,
        )
        post_text = content.get("post_text", "")
    else:
        simple_format = get_user_simple_image_format(chat_id)
        template_id = (
            settings.creatomate_simple_template_id_3x4
            if simple_format == "3x4"
            else settings.creatomate_simple_template_id
        )
        image_urls = render_simple(content, uploaded_images, template_id=template_id)
        post_text = content.get("post_text", "")

    post_id = str(uuid.uuid4())
    payload = {
        "format": format_name,
        "carousel_format": get_user_carousel_image_format(chat_id),
        "simple_format": get_user_simple_image_format(chat_id),
        "input_text": input_text,
        "content": content,
        "image_urls": image_urls,
        "post_text": post_text,
        "uploaded_images": uploaded_images,
        "correlation_id": correlation_id,
    }
    create_pending_post(post_id, chat_id, payload)
    send_preview(chat_id, post_id, image_urls, post_text)
    if override_images is None and uploaded_images:
        clear_user_images(chat_id)
    set_status_message_id(chat_id, None)
    _log_event(chat_id, "post_preview_ready", correlation_id, post_id=post_id)
    return post_id


def _safe_generate_and_preview(
    chat_id: int,
    input_text: str,
    override_images: Optional[list[str]] = None,
    correlation_id: Optional[str] = None,
) -> Optional[str]:
    try:
        post_id = _generate_and_preview(
            chat_id,
            input_text,
            override_images=override_images,
            correlation_id=correlation_id,
        )
        try:
            transition_state(
                chat_id,
                ConversationState.CAROUSEL_PREVIEW,
                {"post_id": post_id, "correlation_id": correlation_id or ""},
            )
        except Exception:
            logging.exception("Failed to update state for chat_id=%s", chat_id)
        return post_id
    except Exception:
        logging.exception("Failed to generate preview for chat_id=%s", chat_id)
        send_message(
            chat_id,
            "Something went wrong while generating. Please try again in a minute.",
        )
        set_status_message_id(chat_id, None)
        return None


def _handle_input_text(
    chat_id: int,
    input_text: str,
    status_text: str,
    source: str,
    source_url: Optional[str] = None,
) -> None:
    correlation_id = str(uuid.uuid4())
    _log_event(chat_id, "input_received", correlation_id, source=source)
    if _offer_image_generation(chat_id, input_text, correlation_id, source_url):
        return
    _update_status_message(chat_id, status_text)
    _safe_generate_and_preview(chat_id, input_text, correlation_id=correlation_id)


def _regenerate_post(post_id: str, mode: str, slide_index: Optional[int] = None) -> None:
    pending = get_pending_post(post_id)
    if not pending:
        return
    if pending["status"] not in {"pending", "publishing", "published"}:
        return

    payload = pending["payload"]
    correlation_id = payload.get("correlation_id")
    _log_event(
        pending["chat_id"],
        "post_regenerate_start",
        correlation_id,
        mode=mode,
        slide_index=slide_index,
        post_id=post_id,
    )
    input_text = payload.get("input_text", "")
    if not input_text:
        return
    format_name = payload.get("format", "carousel")
    uploaded_images = payload.get("uploaded_images") or []

    fresh = generate_post_from_text(input_text, format_name, image_count=len(uploaded_images))
    content = payload.get("content") or {}

    if mode == "all":
        content = fresh
    elif mode == "slide" and slide_index is not None:
        slides = content.get("slides") or []
        fresh_slides = fresh.get("slides") or []
        idx = slide_index - 1
        if len(slides) <= idx:
            slides += [{} for _ in range(idx - len(slides) + 1)]
        if len(fresh_slides) > idx:
            slides[idx] = fresh_slides[idx]
        content["slides"] = slides
    elif mode == "text":
        content = content or fresh
        content["post_text"] = fresh.get("post_text", "")

    if format_name == "carousel":
        carousel_format = payload.get("carousel_format", "1x1")
        image_urls = render_carousel(
            content,
            uploaded_images,
            image_format=carousel_format,
        )
    else:
        simple_format = payload.get("simple_format", "1x1")
        template_id = (
            settings.creatomate_simple_template_id_3x4
            if simple_format == "3x4"
            else settings.creatomate_simple_template_id
        )
        image_urls = render_simple(content, uploaded_images, template_id=template_id)
    post_text = content.get("post_text", "")

    update_pending_post_status(post_id, "superseded")
    new_post_id = str(uuid.uuid4())
    new_payload = {
        "format": format_name,
        "carousel_format": payload.get("carousel_format", "1x1"),
        "simple_format": payload.get("simple_format", "1x1"),
        "input_text": input_text,
        "content": content,
        "image_urls": image_urls,
        "post_text": post_text,
        "uploaded_images": uploaded_images,
    }
    create_pending_post(new_post_id, pending["chat_id"], new_payload)
    send_preview(pending["chat_id"], new_post_id, image_urls, post_text)
    _log_event(
        pending["chat_id"],
        "post_regenerate_ready",
        correlation_id,
        new_post_id=new_post_id,
    )


def _post_slide_count(payload: dict) -> int:
    image_urls = payload.get("image_urls") or []
    return len(image_urls)


def _update_status_message(chat_id: int, text: str) -> None:
    message_id = get_status_message_id(chat_id)
    if message_id:
        try:
            edit_message_text(chat_id, message_id, text)
            return
        except Exception:
            set_status_message_id(chat_id, None)
    message_id = send_message_return_id(chat_id, text)
    set_status_message_id(chat_id, message_id)


def _pdf_title_from_payload(payload: dict) -> str:
    content = payload.get("content") or {}
    title = ""
    if payload.get("format") == "carousel":
        title = str(content.get("title", "")).strip()
    else:
        title = str(content.get("headline", "")).strip()
    if not title:
        post_text = str(payload.get("post_text", "")).strip()
        title = post_text.split(".", 1)[0].strip()
    title = " ".join(title.replace("\n", " ").split())
    if not title:
        return "LinkedIn PDF"
    max_len = 60
    if len(title) > max_len:
        title = title[:max_len].rstrip()
    return title


def _pdf_filename_from_payload(payload: dict) -> str:
    title = _pdf_title_from_payload(payload)
    safe = "".join(
        ch.lower()
        if ch.isascii() and ch.isalnum()
        else ("-" if ch == " " else "")
        for ch in title
    )
    safe = safe.strip("-") or "linkedin-pdf"
    return f"{safe}.pdf"


def _publish_post(post_id: str) -> None:
    pending = get_pending_post(post_id)
    if not pending:
        return
    if pending["status"] != "pending":
        return

    update_pending_post_status(post_id, "publishing")
    payload = pending["payload"]
    correlation_id = payload.get("correlation_id")
    _log_event(pending["chat_id"], "post_publish_start", correlation_id, post_id=post_id)
    image_urls = payload.get("image_urls", [])
    format_name = payload.get("format", "carousel")

    if image_urls:
        pdf_bytes = build_pdf_from_images(image_urls)
        upload_url, asset_urn = register_document_upload(pdf_bytes)
        upload_document(upload_url, pdf_bytes)
        create_post_rest_document(
            author_urn=settings.linkedin_member_urn,
            text=payload.get("post_text", ""),
            document_urn=asset_urn,
            title=_pdf_title_from_payload(payload),
        )
    else:
        create_ugc_post(payload.get("post_text", ""), [])
    update_pending_post_status(post_id, "published")
    _log_event(pending["chat_id"], "post_publish_done", correlation_id, post_id=post_id)


def _send_pdf(chat_id: int, post_id: str) -> None:
    pending = get_pending_post(post_id)
    if not pending:
        send_message(chat_id, "Post not found.")
        return
    image_urls = pending["payload"].get("image_urls", [])
    if not image_urls:
        send_message(chat_id, "No images available to build a PDF.")
        return
    try:
        pdf_bytes = build_pdf_from_images(image_urls)
    except Exception:
        send_message(chat_id, "Failed to build PDF. Please try again.")
        return
    filename = _pdf_filename_from_payload(pending["payload"])
    send_document(chat_id, filename, pdf_bytes)


def _send_image_files(chat_id: int, post_id: str) -> None:
    pending = get_pending_post(post_id)
    if not pending:
        send_message(chat_id, "Post not found.")
        return
    image_urls = pending["payload"].get("image_urls", [])
    if not image_urls:
        send_message(chat_id, "No images available.")
        return
    try:
        with httpx.Client(timeout=60) as client:
            for index, url in enumerate(image_urls, start=1):
                response = client.get(url)
                response.raise_for_status()
                send_image_file(chat_id, f"slide-{index}.jpg", response.content)
    except Exception:
        send_message(chat_id, "Failed to send images. Please try again.")


@router.post("/telegram/webhook")
async def telegram_webhook(request: Request) -> dict:
    update = await request.json()

    if "callback_query" in update:
        callback = update["callback_query"]
        data = callback.get("data", "")
        chat_id = callback["message"]["chat"]["id"]
        user = callback.get("from", {})
        if not _is_authorized(user, chat_id):
            send_message(chat_id, "Authorization is not available because of the law.")
            answer_callback(callback["id"], "Not authorized")
            return {"ok": True}
        if data.startswith("format:"):
            format_name = data.split("format:", 1)[1]
            set_user_format(chat_id, format_name)
            if format_name == "simple":
                message = callback.get("message") or {}
                message_id = message.get("message_id")
                text = (
                    f"{_format_instructions(format_name)}\n"
                    "Choose image format for Personal posts:"
                )
                if message_id:
                    edit_message_text(
                        chat_id,
                        message_id,
                        text,
                        reply_markup=_simple_image_format_keyboard(),
                    )
                else:
                    send_message(
                        chat_id,
                        text,
                        reply_markup=_simple_image_format_keyboard(),
                    )
            elif format_name == "carousel":
                message = callback.get("message") or {}
                message_id = message.get("message_id")
                text = (
                    f"{_format_instructions(format_name)}\n"
                    "Choose image format for Expert posts:"
                )
                if message_id:
                    edit_message_text(
                        chat_id,
                        message_id,
                        text,
                        reply_markup=_carousel_image_format_keyboard(),
                    )
                else:
                    send_message(
                        chat_id,
                        text,
                        reply_markup=_carousel_image_format_keyboard(),
                    )
            else:
                send_message(chat_id, _format_instructions(format_name))
            answer_callback(callback["id"], "Format saved")
        elif data.startswith("simplefmt:"):
            selection = data.split("simplefmt:", 1)[1]
            message = callback.get("message") or {}
            message_id = message.get("message_id")
            if selection == "back":
                if message_id:
                    edit_message_text(
                        chat_id,
                        message_id,
                        "Choose a format:",
                        reply_markup=_format_keyboard(),
                    )
                else:
                    send_message(
                        chat_id,
                        "Choose a format:",
                        reply_markup=_format_keyboard(),
                    )
            else:
                if selection in {"1x1", "3x4"}:
                    if selection == "3x4" and not settings.creatomate_simple_template_id_3x4:
                        send_message(
                            chat_id,
                            "3:4 template is not configured yet.",
                        )
                        answer_callback(callback["id"], "Missing template")
                        return {"ok": True}
                    set_user_simple_image_format(chat_id, selection)
                    text = (
                        f"Personal image format set to {selection}.\n"
                        f"{_format_instructions('simple')}"
                    )
                    if message_id:
                        edit_message_text(
                            chat_id,
                            message_id,
                            text,
                            reply_markup=_simple_image_format_keyboard(),
                        )
                    else:
                        send_message(chat_id, text)
            answer_callback(callback["id"], f"Format {selection}")
        elif data.startswith("carouselfmt:"):
            selection = data.split("carouselfmt:", 1)[1]
            message = callback.get("message") or {}
            message_id = message.get("message_id")
            if selection == "back":
                if message_id:
                    edit_message_text(
                        chat_id,
                        message_id,
                        "Choose a format:",
                        reply_markup=_format_keyboard(),
                    )
                else:
                    send_message(
                        chat_id,
                        "Choose a format:",
                        reply_markup=_format_keyboard(),
                    )
            else:
                if selection in {"1x1", "3x4"}:
                    has_3x4 = bool(
                        settings.creatomate_carousel_template_ids_3x4
                        or settings.creatomate_carousel_template_id_3x4
                    )
                    if selection == "3x4" and not has_3x4:
                        send_message(
                            chat_id,
                            "3:4 template is not configured yet.",
                        )
                        answer_callback(callback["id"], "Missing template")
                        return {"ok": True}
                    set_user_carousel_image_format(chat_id, selection)
                    text = (
                        f"Expert image format set to {selection}.\n"
                        f"{_format_instructions('carousel')}"
                    )
                    if message_id:
                        edit_message_text(
                            chat_id,
                            message_id,
                            text,
                            reply_markup=_carousel_image_format_keyboard(),
                        )
                    else:
                        send_message(chat_id, text)
            answer_callback(callback["id"], f"Format {selection}")
        elif data.startswith("imggen:"):
            parts = data.split(":")
            action = parts[1] if len(parts) > 1 else ""
            payload = get_payload(chat_id)
            correlation_id = payload.get("correlation_id") if payload else None
            if action == "start":
                current_state = get_state(chat_id)
                image_urls = payload.get("image_urls") or []
                if current_state == ConversationState.IMAGE_GEN_PENDING:
                    if len(image_urls) >= 3 and all(image_urls):
                        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
                        if not payload.get("preview_sent"):
                            send_image_gen_preview(chat_id, image_urls)
                            payload["preview_sent"] = True
                            payload["preview_signature"] = _preview_signature(image_urls)
                            transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
                        _update_status_message(chat_id, "Images are ready for review.")
                        _log_event(chat_id, "image_gen_preview_resume", correlation_id)
                    else:
                        _update_status_message(chat_id, "Still generating images...")
                        _log_event(chat_id, "image_gen_duplicate_start", correlation_id)
                    answer_callback(callback["id"], "Generating")
                    return {"ok": True}
                if current_state == ConversationState.IMAGE_GEN_PREVIEW and image_urls:
                    signature = _preview_signature(image_urls)
                    if payload.get("preview_signature") != signature or not payload.get("preview_sent"):
                        send_image_gen_preview(chat_id, image_urls)
                        payload["preview_sent"] = True
                        payload["preview_signature"] = signature
                        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload)
                        _log_event(chat_id, "image_gen_preview_resent", correlation_id)
                    _update_status_message(chat_id, "Images are ready for review.")
                    answer_callback(callback["id"], "Preview")
                    return {"ok": True}
                try:
                    _generate_ai_images(chat_id, payload)
                except Exception:
                    logging.exception("Image generation failed for chat_id=%s", chat_id)
                    try:
                        transition_state(
                            chat_id,
                            ConversationState.AWAITING_IMAGE_DECISION,
                            payload,
                        )
                    except Exception:
                        logging.exception("Failed to reset image decision state")
                    send_message(
                        chat_id,
                        "Image generation failed. Try again or skip.",
                        reply_markup=build_image_gen_decision_keyboard(),
                    )
                    _log_event(chat_id, "image_gen_failed", correlation_id)
                answer_callback(callback["id"], "Generating")
            elif action == "skip":
                input_text = str(payload.get("input_text") or "").strip()
                if not input_text:
                    send_message(chat_id, "No pending content found.")
                    answer_callback(callback["id"], "Missing content")
                    return {"ok": True}
                _update_status_message(chat_id, "Generating your carousel...")
                _safe_generate_and_preview(
                    chat_id,
                    input_text,
                    correlation_id=correlation_id,
                )
                _log_event(chat_id, "image_gen_skip", correlation_id)
                answer_callback(callback["id"], "Skipping")
            elif action == "accept":
                input_text = str(payload.get("input_text") or "").strip()
                image_urls = payload.get("image_urls") or []
                if not input_text or not image_urls or any(not url for url in image_urls):
                    send_message(
                        chat_id,
                        "Some images are missing. Please regenerate the missing ones.",
                    )
                    answer_callback(callback["id"], "Missing images")
                    return {"ok": True}
                if get_user_images(chat_id):
                    clear_user_images(chat_id)
                _update_status_message(chat_id, "Preparing your carousel...")
                _safe_generate_and_preview(
                    chat_id,
                    input_text,
                    override_images=image_urls,
                    correlation_id=correlation_id,
                )
                _log_event(chat_id, "image_gen_accept", correlation_id)
                answer_callback(callback["id"], "Accepted")
            elif action == "cancel":
                input_text = str(payload.get("input_text") or "").strip()
                if not input_text:
                    reset_state(chat_id)
                else:
                    source_url = str(payload.get("source_url") or "").strip() or None
                    fresh_payload = _build_image_gen_payload(
                        chat_id,
                        input_text,
                        str(correlation_id or uuid.uuid4()),
                        source_url,
                    )
                    transition_state(
                        chat_id,
                        ConversationState.AWAITING_IMAGE_DECISION,
                        fresh_payload,
                    )
                send_message(
                    chat_id,
                    "Image generation canceled. Want to try again or skip?",
                    reply_markup=build_image_gen_decision_keyboard(),
                )
                _log_event(chat_id, "image_gen_cancel", correlation_id)
                answer_callback(callback["id"], "Canceled")
            elif action == "regen" and len(parts) == 3:
                try:
                    index = int(parts[2])
                except ValueError:
                    send_message(chat_id, "Invalid image selection.")
                    answer_callback(callback["id"], "Invalid selection")
                    return {"ok": True}
                prompts = payload.get("image_prompts") or []
                image_urls = payload.get("image_urls") or []
                if not prompts or index < 1 or index > len(prompts):
                    send_message(chat_id, "Missing prompt for this image.")
                    answer_callback(callback["id"], "Missing prompt")
                    return {"ok": True}
                prompt = str(prompts[index - 1])
                send_message(chat_id, f"Regenerating image #{index}...")
                try:
                    transition_state(
                        chat_id, ConversationState.IMAGE_GEN_PENDING, payload
                    )
                    image_format = payload.get("carousel_format") or get_user_carousel_image_format(chat_id)
                    image_size = _image_size_for_carousel(str(image_format))
                    _log_event(
                        chat_id,
                        "image_gen_regen_start",
                        correlation_id,
                        image_index=index,
                    )
                    image_url = generate_image(prompt, image_size=image_size)
                    if len(image_urls) < index:
                        image_urls += [""] * (index - len(image_urls))
                    image_urls[index - 1] = image_url
                    payload["image_urls"] = image_urls
                    transition_state(
                        chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload
                    )
                    missing = [
                        idx
                        for idx, url in enumerate(image_urls, start=1)
                        if not url
                    ]
                    send_image_gen_preview(chat_id, image_urls, missing=missing)
                    _log_event(
                        chat_id,
                        "image_gen_regen_done",
                        correlation_id,
                        image_index=index,
                    )
                except Exception:
                    logging.exception("Failed to regenerate image for chat_id=%s", chat_id)
                    send_message(chat_id, "Failed to regenerate image. Try again.")
                    transition_state(
                        chat_id, ConversationState.IMAGE_GEN_PREVIEW, payload
                    )
                answer_callback(callback["id"], "Regenerating")
        elif data.startswith("menu:"):
            parts = data.split(":")
            if len(parts) >= 3:
                menu = parts[1]
                post_id = parts[2]
                pending = get_pending_post(post_id)
                if not pending:
                    send_message(chat_id, "Post not found.")
                    answer_callback(callback["id"], "Not found")
                    return {"ok": True}
                slide_count = _post_slide_count(pending["payload"])
                message = callback.get("message") or {}
                message_id = message.get("message_id")
                if not message_id:
                    answer_callback(callback["id"], "Missing message")
                    return {"ok": True}
                if menu == "more":
                    edit_message_reply_markup(
                        chat_id,
                        message_id,
                        build_more_keyboard(post_id),
                    )
                    answer_callback(callback["id"])
                elif menu == "regen":
                    edit_message_reply_markup(
                        chat_id,
                        message_id,
                        build_regen_keyboard(post_id, slide_count),
                    )
                    answer_callback(callback["id"])
                elif menu == "download":
                    edit_message_reply_markup(
                        chat_id,
                        message_id,
                        build_download_keyboard(post_id),
                    )
                    answer_callback(callback["id"])
                elif menu == "main":
                    edit_message_reply_markup(
                        chat_id,
                        message_id,
                        build_preview_keyboard(post_id),
                    )
                    answer_callback(callback["id"])
        elif data.startswith("publish:"):
            post_id = data.split("publish:", 1)[1]
            _publish_post(post_id)
            send_message(chat_id, "Published to LinkedIn.")
            send_message(
                chat_id,
                "What would you like to do next?",
                reply_markup=build_post_finish_keyboard(),
            )
            reset_state(chat_id)
            answer_callback(callback["id"], "Publishing")
        elif data.startswith("cancel:"):
            post_id = data.split("cancel:", 1)[1]
            update_pending_post_status(post_id, "canceled")
            send_message(chat_id, "Canceled.")
            send_message(
                chat_id,
                "What would you like to do next?",
                reply_markup=build_post_finish_keyboard(),
            )
            reset_state(chat_id)
            answer_callback(callback["id"], "Canceled")
        elif data.startswith("start:"):
            action = data.split("start:", 1)[1]
            if action == "new":
                format_name = _format_for_chat(chat_id)
                reset_state(chat_id)
                send_message(
                    chat_id,
                    f"Ready for a new post.\n{_format_instructions(format_name)}",
                )
                answer_callback(callback["id"], "New post")
            elif action == "format":
                reset_state(chat_id)
                send_message(chat_id, "Choose a format:", reply_markup=_format_keyboard())
                answer_callback(callback["id"], "Format")
        elif data.startswith("pdf:"):
            post_id = data.split("pdf:", 1)[1]
            send_message(chat_id, "Preparing PDF...")
            _send_pdf(chat_id, post_id)
            answer_callback(callback["id"], "PDF")
        elif data.startswith("files:"):
            post_id = data.split("files:", 1)[1]
            send_message(chat_id, "Sending images as files...")
            _send_image_files(chat_id, post_id)
            answer_callback(callback["id"], "Files")
        elif data.startswith("regen:"):
            parts = data.split(":")
            if len(parts) >= 3:
                mode = parts[1]
                if mode == "all":
                    post_id = parts[2]
                    send_message(chat_id, "Regenerating everything...")
                    _regenerate_post(post_id, "all")
                elif mode == "text":
                    post_id = parts[2]
                    send_message(chat_id, "Regenerating post text...")
                    _regenerate_post(post_id, "text")
                elif mode == "slide" and len(parts) == 4:
                    slide_index = int(parts[2])
                    post_id = parts[3]
                    send_message(chat_id, f"Regenerating slide {slide_index}...")
                    _regenerate_post(post_id, "slide", slide_index)
            answer_callback(callback["id"], "Regenerating")
        return {"ok": True}

    message = update.get("message")
    if not message:
        return {"ok": True}

    chat_id = message["chat"]["id"]
    user = message.get("from", {})
    if not _is_authorized(user, chat_id):
        send_message(chat_id, "Authorization is not available because of the law.")
        return {"ok": True}
    text = _extract_message_text(message)

    if text and text.startswith("/start"):
        send_message(
            chat_id,
            "Hi! I can generate LinkedIn posts from your text, voice, or links.\n"
            "Choose a format to begin:",
            reply_markup=_format_keyboard(),
        )
        return {"ok": True}
    if text and text.startswith("/format"):
        send_message(chat_id, "Choose a format:", reply_markup=_format_keyboard())
        return {"ok": True}

    if text:
        url = _extract_url(text)
        if url:
            _update_status_message(chat_id, "Link received. Fetching content...")
            try:
                article_text = scrape_url(url)
            except Exception:
                _update_status_message(
                    chat_id,
                    "Failed to fetch the link. Please try again or paste the text.",
                )
                return {"ok": True}
            _handle_input_text(
                chat_id,
                article_text,
                "Content fetched. Generating your post...",
                source="link",
                source_url=url,
            )
            return {"ok": True}

        _handle_input_text(
            chat_id,
            text,
            "Text received. Generating your post...",
            source="text",
        )
        return {"ok": True}

    if "photo" in message:
        format_name = _format_for_chat(chat_id)
        max_images = _max_images_for_format(format_name)
        media_group_id = message.get("media_group_id")
        last_group = get_last_media_group_id(chat_id)
        existing_images = get_user_images(chat_id)
        if media_group_id and media_group_id != last_group:
            clear_user_images(chat_id)
            existing_images = []
            set_last_media_group_id(chat_id, media_group_id)
        photos = message.get("photo") or []
        if photos:
            if len(existing_images) >= max_images:
                send_message(
                    chat_id,
                    f"Limit is {max_images} images. Please send only {max_images}.",
                )
                return {"ok": True}
            file_id = photos[-1].get("file_id")
            if file_id:
                file_info = get_file(file_id)
                file_url = get_file_url(file_info["file_path"])
                count = append_user_image(chat_id, file_url, max_images=max_images)
                if media_group_id:
                    if len(existing_images) == 0:
                        _update_status_message(
                            chat_id,
                            f"Album received (up to {max_images}). "
                            "When ready, send text, voice, or a link.",
                        )
                    if count >= max_images and len(existing_images) < max_images:
                        _update_status_message(
                            chat_id,
                            f"Album saved ({max_images}/{max_images}). "
                            "Now send text, voice, or a link.",
                        )
                else:
                    if count >= max_images:
                        _update_status_message(
                            chat_id,
                            f"Image saved ({max_images}/{max_images}). "
                            "Now send text, voice, or a link.",
                        )
                    else:
                        _update_status_message(
                            chat_id,
                            f"Image saved ({count}/{max_images}). "
                            "Send text, voice, or a link when ready.",
                        )
        return {"ok": True}

    if "voice" in message:
        _update_status_message(chat_id, "Voice received. Transcribing...")
        voice_text = _download_voice_text(message)
        if voice_text:
            _handle_input_text(
                chat_id,
                voice_text,
                "Transcription complete. Generating your post...",
                source="voice",
            )
        else:
            _update_status_message(chat_id, "Voice received, but transcription failed. Try again.")

    return {"ok": True}
