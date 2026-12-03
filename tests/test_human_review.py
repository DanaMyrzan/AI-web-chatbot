
import unittest

from human_review import requires_human_review, get_review_status


class TestHumanReview(unittest.TestCase):

    def test_loan_request_requires_review(self):
        self.assertTrue(
            requires_human_review("Should this customer receive a loan?")
        )

    def test_credit_approval_requires_review(self):
        self.assertTrue(
            requires_human_review("Check credit approval for this customer")
        )

    def test_normal_question_does_not_require_review(self):
        self.assertFalse(
            requires_human_review("What is artificial intelligence?")
        )

    def test_pending_review_status(self):
        self.assertEqual(
            get_review_status("Should we approve this customer?"),
            "PENDING_REVIEW"
        )

    def test_review_not_required_status(self):
        self.assertEqual(
            get_review_status("Hello, how are you?"),
            "NOT_REQUIRED"
        )


if __name__ == "__main__":
    unittest.main()
