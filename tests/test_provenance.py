import unittest
from scripts.validate_provenance import verify

class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(sha256="a", origin="AI", model="GPT-6.2", recorded_at="2026-12-15T11:00:00+01:00", review="pending-human-review", prompt_summary="test fixture")
        self.ledger = dict(self_reference_exception="provenance.json", current_files={"a.md": self.row}, execution_evidence=[dict(id="fixture",time="2026-12-15T11:00:00+01:00",time_kind="fixture",evidence="synthetic test",subject_tree="fixture",checks=[dict(argv=["test"],exit_code=0,result="fixture")])])
    def test_valid(self):
        verify(self.ledger, {"a.md":"a"})
    def test_missing_file(self):
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a","b.md":"b"})
    def test_changed_hash(self):
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"b"})
    def test_missing_attribution(self):
        del self.row["model"]
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})
    def test_false_review(self):
        self.row["review"]="AI-approved"
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})

    def test_human_review_requires_evidence(self):
        self.row["review"]="human-reviewed"
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})

    def test_execution_evidence_required(self):
        del self.ledger["execution_evidence"]
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})
    def test_unknown_exit_explicit(self):
        row = self.ledger["execution_evidence"][0]["checks"][0]
        row.update(exit_code=None, result="unknown exit code")
        verify(self.ledger, {"a.md":"a"})
        row["result"]="passed"
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})
    def test_missing_exit_code(self):
        del self.ledger["execution_evidence"][0]["checks"][0]["exit_code"]
        with self.assertRaises(ValueError): verify(self.ledger, {"a.md":"a"})
