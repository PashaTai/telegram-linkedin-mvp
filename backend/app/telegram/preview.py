from typing import Optional

from app.telegram.client import send_media_group, send_message


def _chunk_buttons(buttons: list[dict], per_row: int = 2) -> list[list[dict]]:
    return [buttons[i : i + per_row] for i in range(0, len(buttons), per_row)]


def build_preview_keyboard(post_id: str) -> dict:
    return {
        "inline_keyboard": [
            [
                {"text": "Publish to LinkedIn", "callback_data": f"publish:{post_id}"},
                {"text": "Cancel", "callback_data": f"cancel:{post_id}"},
            ],
            [{"text": "More actions", "callback_data": f"menu:more:{post_id}"}],
        ]
    }


def build_more_keyboard(post_id: str) -> dict:
    return {
        "inline_keyboard": [
            [{"text": "Regenerate", "callback_data": f"menu:regen:{post_id}"}],
            [{"text": "Download", "callback_data": f"menu:download:{post_id}"}],
            [{"text": "Back", "callback_data": f"menu:main:{post_id}"}],
        ]
    }


def build_regen_keyboard(post_id: str, slide_count: int) -> dict:
    slide_buttons = [
        {"text": f"Slide {index}", "callback_data": f"regen:slide:{index}:{post_id}"}
        for index in range(1, max(slide_count, 0) + 1)
    ]
    keyboard = [
        [
            {"text": "Regenerate All", "callback_data": f"regen:all:{post_id}"},
            {"text": "Regenerate Text", "callback_data": f"regen:text:{post_id}"},
        ],
        *_chunk_buttons(slide_buttons, per_row=2),
        [{"text": "Back", "callback_data": f"menu:more:{post_id}"}],
    ]
    return {"inline_keyboard": keyboard}


def build_download_keyboard(post_id: str) -> dict:
    return {
        "inline_keyboard": [
            [{"text": "Download PDF", "callback_data": f"pdf:{post_id}"}],
            [{"text": "Send slides", "callback_data": f"files:{post_id}"}],
            [{"text": "Back", "callback_data": f"menu:more:{post_id}"}],
        ]
    }


def build_post_finish_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [{"text": "Start new post", "callback_data": "start:new"}],
            [{"text": "Change format", "callback_data": "start:format"}],
        ]
    }


def build_image_gen_decision_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [
                {"text": "Generate 3 images", "callback_data": "imggen:start"},
                {"text": "Skip", "callback_data": "imggen:skip"},
            ]
        ]
    }


def build_image_gen_preview_keyboard(image_count: int = 3) -> dict:
    regen_buttons = [
        {"text": f"♻️ Regen #{index}", "callback_data": f"imggen:regen:{index}"}
        for index in range(1, max(image_count, 0) + 1)
    ]
    keyboard = [
        [
            {"text": "✅ Accept all", "callback_data": "imggen:accept"},
            {"text": "❌ Cancel", "callback_data": "imggen:cancel"},
        ],
        *_chunk_buttons(regen_buttons, per_row=3),
    ]
    return {"inline_keyboard": keyboard}


def send_preview(
    chat_id: int,
    post_id: str,
    image_urls: list[str],
    post_text: str,
) -> None:
    if image_urls:
        media = [{"type": "photo", "media": url} for url in image_urls]
        send_media_group(chat_id, media)

    send_message(chat_id, post_text, reply_markup=build_preview_keyboard(post_id))


def send_image_gen_preview(
    chat_id: int,
    image_urls: list[str],
    missing: Optional[list[int]] = None,
) -> None:
    valid_urls = [url for url in image_urls if url]
    if valid_urls:
        media = [{"type": "photo", "media": url} for url in valid_urls]
        send_media_group(chat_id, media)
    missing = missing or []
    if missing:
        missing_text = ", ".join(f"#{idx}" for idx in missing)
        message = (
            f"Some images failed ({missing_text}). You can regenerate those or cancel."
        )
    else:
        message = "Here are the generated images. Accept all or regenerate specific ones."
    send_message(
        chat_id,
        message,
        reply_markup=build_image_gen_preview_keyboard(len(image_urls)),
    )
