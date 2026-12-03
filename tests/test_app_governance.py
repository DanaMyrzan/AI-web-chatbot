
import os
import tempfile
import unittest
from unittest.mock import patch

with patch.dict(os.environ, {"OPENAI_API_KEY": ""}):
    import app as chatbot_app


class TestAppGovernance(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.log_path = os.path.join(
            self.temp_dir.name, "audit.log"
        )

        self.client = chatbot_app.app.test_client()

        self.log_patcher = patch(
            "app.log_event",
            side_effect=lambda event_type, details=None:
                __import__("audit_logger").log_event(
                    event_type,
                    details,
                    self.log_path
                )
        )
        self.log_patcher.start()

    def tearDown(self):
        self.log_patcher.stop()
        self.temp_dir.cleanup()

    def test_normal_request_is_logged(self):
        response = self.client.post(
            "/api/chat",
            json={"message": "Hello", "model": "gpt-4.1-nano"}
        )

        self.assertEqual(response.status_code, 503)

        with open(self.log_path, encoding="utf-8") as file:
            log_content = file.read()

        self.assertIn("USER_REQUEST_RECEIVED", log_content)
        self.assertIn("GOVERNANCE_CONTROL_TRIGGERED", log_content)

    def test_sensitive_request_requires_review(self):
        response = self.client.post(
            "/api/chat",
            json={"message": "I need a loan", "model": "gpt-4.1-nano"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["review_status"], "PENDING_REVIEW"
        )

        with open(self.log_path, encoding="utf-8") as file:
            log_content = file.read()

        self.assertIn("HUMAN_REVIEW_REQUESTED", log_content)


if __name__ == "__main__":
    unittest.main()
