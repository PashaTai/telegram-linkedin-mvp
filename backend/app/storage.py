import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from app.config import settings


def _connect() -> sqlite3.Connection:
    db_path = Path(settings.sqlite_path)
    if not db_path.is_absolute():
        backend_root = Path(__file__).resolve().parent.parent
        db_path = (backend_root / db_path).resolve()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_state (
                chat_id INTEGER PRIMARY KEY,
                format TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pending_posts (
                id TEXT PRIMARY KEY,
                chat_id INTEGER NOT NULL,
                payload TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_images (
                chat_id INTEGER PRIMARY KEY,
                image_urls TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_media_group (
                chat_id INTEGER PRIMARY KEY,
                media_group_id TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_preferences (
                chat_id INTEGER PRIMARY KEY,
                simple_image_format TEXT NOT NULL
            )
            """
        )
        _ensure_user_preferences_columns(conn)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_status (
                chat_id INTEGER PRIMARY KEY,
                status_message_id INTEGER
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS conversation_state (
                chat_id INTEGER PRIMARY KEY,
                state TEXT NOT NULL,
                payload TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )


def _ensure_user_preferences_columns(conn: sqlite3.Connection) -> None:
    columns = {
        row["name"]
        for row in conn.execute("PRAGMA table_info(user_preferences)").fetchall()
    }
    if "carousel_image_format" not in columns:
        conn.execute(
            """
            ALTER TABLE user_preferences
            ADD COLUMN carousel_image_format TEXT NOT NULL DEFAULT '1x1'
            """
        )


def get_user_format(chat_id: int) -> Optional[str]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT format FROM user_state WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    return row["format"] if row else None


def set_user_format(chat_id: int, format_name: str) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_state (chat_id, format)
            VALUES (?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET format = excluded.format
            """,
            (chat_id, format_name),
        )


def create_pending_post(post_id: str, chat_id: int, payload: dict[str, Any]) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO pending_posts (id, chat_id, payload, status, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                post_id,
                chat_id,
                json.dumps(payload),
                "pending",
                datetime.utcnow().isoformat(),
            ),
        )


def get_pending_post(post_id: str) -> Optional[dict[str, Any]]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT id, chat_id, payload, status FROM pending_posts WHERE id = ?",
            (post_id,),
        ).fetchone()
    if not row:
        return None
    return {
        "id": row["id"],
        "chat_id": row["chat_id"],
        "payload": json.loads(row["payload"]),
        "status": row["status"],
    }


def update_pending_post_status(post_id: str, status: str) -> None:
    with _connect() as conn:
        conn.execute(
            "UPDATE pending_posts SET status = ? WHERE id = ?",
            (status, post_id),
        )


def get_user_images(chat_id: int) -> list[str]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT image_urls FROM user_images WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    if not row:
        return []
    return json.loads(row["image_urls"])


def append_user_image(chat_id: int, image_url: str, max_images: int = 5) -> int:
    images = get_user_images(chat_id)
    images.append(image_url)
    images = images[:max_images]
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_images (chat_id, image_urls, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
              image_urls = excluded.image_urls,
              updated_at = excluded.updated_at
            """,
            (chat_id, json.dumps(images), datetime.utcnow().isoformat()),
        )
    return len(images)


def clear_user_images(chat_id: int) -> None:
    with _connect() as conn:
        conn.execute("DELETE FROM user_images WHERE chat_id = ?", (chat_id,))


def get_last_media_group_id(chat_id: int) -> Optional[str]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT media_group_id FROM user_media_group WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    return row["media_group_id"] if row else None


def set_last_media_group_id(chat_id: int, media_group_id: str) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_media_group (chat_id, media_group_id, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
              media_group_id = excluded.media_group_id,
              updated_at = excluded.updated_at
            """,
            (chat_id, media_group_id, datetime.utcnow().isoformat()),
        )


def get_user_simple_image_format(chat_id: int) -> str:
    with _connect() as conn:
        row = conn.execute(
            "SELECT simple_image_format FROM user_preferences WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    return row["simple_image_format"] if row else "1x1"


def set_user_simple_image_format(chat_id: int, image_format: str) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_preferences (chat_id, simple_image_format)
            VALUES (?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
              simple_image_format = excluded.simple_image_format
            """,
            (chat_id, image_format),
        )


def get_user_carousel_image_format(chat_id: int) -> str:
    with _connect() as conn:
        row = conn.execute(
            "SELECT carousel_image_format FROM user_preferences WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    return row["carousel_image_format"] if row else "1x1"


def set_user_carousel_image_format(chat_id: int, image_format: str) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_preferences (chat_id, carousel_image_format, simple_image_format)
            VALUES (?, ?, '1x1')
            ON CONFLICT(chat_id) DO UPDATE SET
              carousel_image_format = excluded.carousel_image_format
            """,
            (chat_id, image_format),
        )


def get_status_message_id(chat_id: int) -> Optional[int]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT status_message_id FROM user_status WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    return row["status_message_id"] if row else None


def set_status_message_id(chat_id: int, message_id: Optional[int]) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO user_status (chat_id, status_message_id)
            VALUES (?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
              status_message_id = excluded.status_message_id
            """,
            (chat_id, message_id),
        )


def get_conversation_state(chat_id: int) -> Optional[dict[str, Any]]:
    with _connect() as conn:
        row = conn.execute(
            "SELECT state, payload FROM conversation_state WHERE chat_id = ?",
            (chat_id,),
        ).fetchone()
    if not row:
        return None
    return {
        "state": row["state"],
        "payload": json.loads(row["payload"]),
    }


def set_conversation_state(chat_id: int, state: str, payload: dict[str, Any]) -> None:
    with _connect() as conn:
        conn.execute(
            """
            INSERT INTO conversation_state (chat_id, state, payload, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(chat_id) DO UPDATE SET
              state = excluded.state,
              payload = excluded.payload,
              updated_at = excluded.updated_at
            """,
            (chat_id, state, json.dumps(payload), datetime.utcnow().isoformat()),
        )


def clear_conversation_state(chat_id: int) -> None:
    with _connect() as conn:
        conn.execute("DELETE FROM conversation_state WHERE chat_id = ?", (chat_id,))
