import unittest
from scripts.local_review import parse_index_entries

class IndexTests(unittest.TestCase):
    def test_regular(self):
        self.assertEqual(list(parse_index_entries(b"100644 abc 0\ta b.py\0")), ["a b.py"])
    def test_unmerged(self):
        with self.assertRaises(ValueError):
            list(parse_index_entries(b"100644 abc 2\ta.py\0"))
    def test_symlink(self):
        with self.assertRaises(ValueError):
            list(parse_index_entries(b"120000 abc 0\ta.py\0"))
    def test_submodule(self):
        with self.assertRaises(ValueError):
            list(parse_index_entries(b"160000 abc 0\ta\0"))
