
import json
import tempfile
import unittest
from pathlib import Path

from audit_logger import log_event


class TestAuditLogger(unittest.TestCase):

    def test_creates_log_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_path = Path(temp_dir) / "audit.log"

            log_event("CHAT_REQUEST", log_file=str(log_path))

            self.assertTrue(log_path.exists())

    def test_saves_event_type(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_path = Path(temp_dir) / "audit.log"

            log_event("CHAT_REQUEST", log_file=str(log_path))

            event = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertEqual(event["event_type"], "CHAT_REQUEST")

    def test_saves_timestamp(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_path = Path(temp_dir) / "audit.log"

            log_event("CHAT_REQUEST", log_file=str(log_path))

            event = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertIn("timestamp", event)

    def test_saves_event_details(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_path = Path(temp_dir) / "audit.log"

            log_event(
                "HUMAN_REVIEW",
                {"status": "PENDING_REVIEW"},
                log_file=str(log_path)
            )

            event = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertEqual(
                event["details"]["status"],
                "PENDING_REVIEW"
            )

    def test_appends_multiple_events(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_path = Path(temp_dir) / "audit.log"

            log_event("CHAT_REQUEST", log_file=str(log_path))
            log_event("HUMAN_REVIEW", log_file=str(log_path))

            lines = log_path.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 2)


if __name__ == "__main__":
    unittest.main()
