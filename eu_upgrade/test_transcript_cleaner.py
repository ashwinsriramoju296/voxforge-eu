import unittest

from eu_upgrade.transcript_cleaner import clean_segment, merge_segments, redact_pii


class TestTranscriptCleaner(unittest.TestCase):
    def test_redact_email(self):
        self.assertEqual(redact_pii("mail ana@example.eu now"), "mail [EMAIL] now")

    def test_redact_iban(self):
        self.assertEqual(
            redact_pii("pay DE89 3704 0044 0532 0130 00 today"),
            "pay [IBAN] today",
        )

    def test_redact_phone(self):
        self.assertEqual(redact_pii("call +49 30 1234567 soon"), "call [PHONE] soon")

    def test_plain_text_unchanged(self):
        self.assertEqual(redact_pii("clear sky over Bremen"), "clear sky over Bremen")

    def test_clean_segment_removes_fillers(self):
        self.assertEqual(clean_segment("uh so, um we start, erm now"), "so, we start, now")

    def test_merge_segments(self):
        merged = merge_segments(["  first  part ", "", "second   part"])
        self.assertEqual(merged, "first part second part")


if __name__ == "__main__":
    unittest.main()
