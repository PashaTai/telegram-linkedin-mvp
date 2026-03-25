from typing import Any, Optional

import httpx

from app.config import settings


API_BASE = f"https://api.telegram.org/bot{settings.telegram_bot_token}"


def send_message(chat_id: int, text: str, reply_markup: Optional[dict] = None) -> None:
    payload: dict[str, Any] = {"chat_id": chat_id, "text": text}
    if reply_markup:
        payload["reply_markup"] = reply_markup
    with httpx.Client(timeout=30) as client:
        response = client.post(f"{API_BASE}/sendMessage", json=payload)
        response.raise_for_status()


def send_message_return_id(
    chat_id: int, text: str, reply_markup: Optional[dict] = None
) -> int:
    payload: dict[str, Any] = {"chat_id": chat_id, "text": text}
    if reply_markup:
        payload["reply_markup"] = reply_markup
    with httpx.Client(timeout=30) as client:
        response = client.post(f"{API_BASE}/sendMessage", json=payload)
        response.raise_for_status()
        data = response.json()
        return data["result"]["message_id"]


def send_media_group(chat_id: int, media: list[dict[str, Any]]) -> None:
    payload = {"chat_id": chat_id, "media": media}
    with httpx.Client(timeout=60) as client:
        response = client.post(f"{API_BASE}/sendMediaGroup", json=payload)
        response.raise_for_status()


def send_document(
    chat_id: int, filename: str, content: bytes, caption: Optional[str] = None
) -> None:
    data: dict[str, Any] = {"chat_id": chat_id}
    if caption:
        data["caption"] = caption
    files = {"document": (filename, content, "application/pdf")}
    with httpx.Client(timeout=60) as client:
        response = client.post(f"{API_BASE}/sendDocument", data=data, files=files)
        response.raise_for_status()


def send_image_file(chat_id: int, filename: str, content: bytes) -> None:
    send_document(chat_id, filename, content)


def answer_callback(callback_query_id: str, text: Optional[str] = None) -> None:
    payload: dict[str, Any] = {"callback_query_id": callback_query_id}
    if text:
        payload["text"] = text
    with httpx.Client(timeout=30) as client:
        response = client.post(f"{API_BASE}/answerCallbackQuery", json=payload)
        if response.is_error:
            # Ignore expired or already-answered callback errors.
            return


def edit_message_reply_markup(
    chat_id: int, message_id: int, reply_markup: dict
) -> None:
    payload: dict[str, Any] = {
        "chat_id": chat_id,
        "message_id": message_id,
        "reply_markup": reply_markup,
    }
    with httpx.Client(timeout=30) as client:
        response = client.post(f"{API_BASE}/editMessageReplyMarkup", json=payload)
        response.raise_for_status()


def edit_message_text(
    chat_id: int, message_id: int, text: str, reply_markup: Optional[dict] = None
) -> None:
    payload: dict[str, Any] = {
        "chat_id": chat_id,
        "message_id": message_id,
        "text": text,
    }
    if reply_markup:
        payload["reply_markup"] = reply_markup
    with httpx.Client(timeout=30) as client:
        response = client.post(f"{API_BASE}/editMessageText", json=payload)
        response.raise_for_status()


def get_file(file_id: str) -> dict[str, Any]:
    with httpx.Client(timeout=30) as client:
        response = client.get(f"{API_BASE}/getFile", params={"file_id": file_id})
        response.raise_for_status()
        return response.json()["result"]


def download_file(file_path: str) -> bytes:
    url = f"https://api.telegram.org/file/bot{settings.telegram_bot_token}/{file_path}"
    with httpx.Client(timeout=60) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.content


def get_file_url(file_path: str) -> str:
    return f"https://api.telegram.org/file/bot{settings.telegram_bot_token}/{file_path}"
