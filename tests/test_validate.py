import unittest
from scripts.validate import validate
class CatalogTest(unittest.TestCase):
    def setUp(self):
        self.r = dict(id="x",topic="test",type="primary",url="https://example.org",review="pending",rights="link-only",checked_on="2026-12-15")
    def test_valid(self):
        self.assertEqual(validate([self.r]),1)
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate([self.r,self.r])
    def test_missing(self):
        with self.assertRaises(ValueError): validate([{}])
    def test_unsafe_rights(self):
        with self.assertRaises(ValueError): validate([dict(self.r,rights="upload")])
    def test_invalid_url(self):
        with self.assertRaises(ValueError): validate([dict(self.r,url="file:///private")])
