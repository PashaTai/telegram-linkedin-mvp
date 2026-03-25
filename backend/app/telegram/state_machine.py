from enum import Enum
from typing import Any, Optional

from app.storage import (
    clear_conversation_state,
    get_conversation_state,
    set_conversation_state,
)


class ConversationState(str, Enum):
    IDLE = "idle"
    AWAITING_IMAGE_DECISION = "awaiting_image_decision"
    IMAGE_GEN_PENDING = "image_gen_pending"
    IMAGE_GEN_PREVIEW = "image_gen_preview"
    CAROUSEL_PREVIEW = "carousel_preview"


_ALLOWED_TRANSITIONS: dict[ConversationState, set[ConversationState]] = {
    ConversationState.IDLE: {
        ConversationState.IDLE,
        ConversationState.AWAITING_IMAGE_DECISION,
        ConversationState.CAROUSEL_PREVIEW,
    },
    ConversationState.AWAITING_IMAGE_DECISION: {
        ConversationState.AWAITING_IMAGE_DECISION,
        ConversationState.IMAGE_GEN_PENDING,
        ConversationState.CAROUSEL_PREVIEW,
        ConversationState.IDLE,
    },
    ConversationState.IMAGE_GEN_PENDING: {
        ConversationState.IMAGE_GEN_PENDING,
        ConversationState.IMAGE_GEN_PREVIEW,
        ConversationState.AWAITING_IMAGE_DECISION,
        ConversationState.IDLE,
    },
    ConversationState.IMAGE_GEN_PREVIEW: {
        ConversationState.IMAGE_GEN_PREVIEW,
        ConversationState.IMAGE_GEN_PENDING,
        ConversationState.AWAITING_IMAGE_DECISION,
        ConversationState.CAROUSEL_PREVIEW,
        ConversationState.IDLE,
    },
    ConversationState.CAROUSEL_PREVIEW: {
        ConversationState.CAROUSEL_PREVIEW,
        ConversationState.IDLE,
    },
}


def get_state(chat_id: int) -> ConversationState:
    current = get_conversation_state(chat_id)
    if not current:
        return ConversationState.IDLE
    try:
        return ConversationState(current["state"])
    except ValueError:
        return ConversationState.IDLE


def get_payload(chat_id: int) -> dict[str, Any]:
    current = get_conversation_state(chat_id)
    if not current:
        return {}
    payload = current.get("payload") or {}
    return payload if isinstance(payload, dict) else {}


def transition_state(
    chat_id: int,
    next_state: ConversationState,
    payload: Optional[dict[str, Any]] = None,
) -> ConversationState:
    current_state = get_state(chat_id)
    if next_state not in _ALLOWED_TRANSITIONS.get(current_state, set()):
        raise ValueError(
            f"Invalid transition from {current_state} to {next_state}"
        )
    set_conversation_state(chat_id, next_state.value, payload or {})
    return next_state


def reset_state(chat_id: int) -> None:
    clear_conversation_state(chat_id)
