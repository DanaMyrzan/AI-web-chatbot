
import unittest

from privacy import mask_pii


class TestPrivacy(unittest.TestCase):

    def test_masks_email(self):
        result = mask_pii("My email is student@gmail.com")
        self.assertEqual(result, "My email is [EMAIL]")

    def test_masks_phone(self):
        result = mask_pii("Call me at +7 777 123 45 67")
        self.assertEqual(result, "Call me at [PHONE]")

    def test_masks_email_and_phone(self):
        result = mask_pii(
            "Email: student@gmail.com, phone: +7 777 123 45 67"
        )
        self.assertEqual(
            result,
            "Email: [EMAIL], phone: [PHONE]"
        )

    def test_text_without_pii(self):
        text = "Hello, how are you?"
        self.assertEqual(mask_pii(text), text)

    def test_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            mask_pii(123)


if __name__ == "__main__":
    unittest.main()
