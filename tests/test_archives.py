import hashlib
import unittest
from scripts.check_source_archives import check_members

class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.payload = b"independent source"
        self.expected = {"README.md": (len(self.payload), hashlib.sha256(self.payload).digest())}
        self.good = ("project/README.md", "file", len(self.payload), lambda: self.payload)

    def test_valid_archive(self):
        self.assertEqual(check_members([self.good], self.expected), 1)

    def test_reject_unapproved_files(self):
        extra = ("project/diabetes.csv", "file", 1, lambda: b"x")
        with self.assertRaises(ValueError):
            check_members([self.good, extra], self.expected)

    def test_reject_wrong_content(self):
        with self.assertRaises(ValueError):
            check_members([("project/README.md", "file", len(self.payload),
                            lambda: b"x" * len(self.payload))], self.expected)

    def test_reject_unsafe_and_duplicate(self):
        for extra in [self.good, ("project/../README.md", "file", 1, lambda: b"x"),
                      ("project/link", "other", 0, lambda: b"")]:
            with self.subTest(extra=extra[0]), self.assertRaises(ValueError):
                check_members([self.good, extra], self.expected)

    def test_reject_missing(self):
        with self.assertRaises(ValueError):
            check_members([], self.expected)
