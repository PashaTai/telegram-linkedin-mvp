import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

try:
    import pydantic_settings  # noqa: F401
except ModuleNotFoundError as exc:
    raise unittest.SkipTest("Dependencies not installed for tests") from exc

from app import storage
from app.config import settings
from app.telegram.state_machine import (
    ConversationState,
    get_payload,
    get_state,
    reset_state,
    transition_state,
)


class StateMachineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_db = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db.close()
        settings.sqlite_path = self.temp_db.name
        storage.init_db()

    def tearDown(self) -> None:
        try:
            os.unlink(self.temp_db.name)
        except FileNotFoundError:
            pass

    def test_valid_transitions(self) -> None:
        chat_id = 101
        self.assertEqual(get_state(chat_id), ConversationState.IDLE)

        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, {"step": 1})
        self.assertEqual(get_state(chat_id), ConversationState.AWAITING_IMAGE_DECISION)
        self.assertEqual(get_payload(chat_id)["step"], 1)

        transition_state(chat_id, ConversationState.IMAGE_GEN_PENDING, {"step": 2})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, {"images": ["a"]})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PENDING, {"regen": 2})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, {"images": ["a", "b", "c"]})
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, {"step": 3})
        transition_state(chat_id, ConversationState.CAROUSEL_PREVIEW, {"post_id": "p1"})

        self.assertEqual(get_state(chat_id), ConversationState.CAROUSEL_PREVIEW)
        reset_state(chat_id)
        self.assertEqual(get_state(chat_id), ConversationState.IDLE)

    def test_cancel_returns_to_offer(self) -> None:
        chat_id = 303
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, {"step": "offer"})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PENDING, {"step": "gen"})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, {"images": ["a", "b", "c"]})
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, {"step": "offer"})
        self.assertEqual(get_state(chat_id), ConversationState.AWAITING_IMAGE_DECISION)

    def test_persistence(self) -> None:
        chat_id = 404
        transition_state(chat_id, ConversationState.AWAITING_IMAGE_DECISION, {"step": "offer"})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PENDING, {"step": "gen"})
        transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, {"images": ["x"]})
        self.assertEqual(get_state(chat_id), ConversationState.IMAGE_GEN_PREVIEW)
        payload = get_payload(chat_id)
        self.assertEqual(payload.get("images"), ["x"])

    def test_invalid_transition(self) -> None:
        chat_id = 202
        with self.assertRaises(ValueError):
            transition_state(chat_id, ConversationState.IMAGE_GEN_PREVIEW, {})


if __name__ == "__main__":
    unittest.main()
