import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm.cross_split_audit import (
    CrossSplitAuditError,
    audit_cross_split_fingerprints,
)
from ipad_llm.windows_security import WindowsSecurityError, secure_private_path


def fingerprint(record_id, split, digest, signature, shingles):
    return {
        "record_id": record_id,
        "source_id": "synthetic/source",
        "split": split,
        "dedup_digest": digest,
        "dedup_signature": signature,
        "dedup_shingles": shingles,
    }


class CrossSplitFingerprintAuditTests(unittest.TestCase):
    def test_exact_match_reports_only_hashed_identifiers(self):
        digest = "a" * 64
        training = [fingerprint("private-train-id", "training", digest, "0000000000000000", ["one two three"])]
        held_out = [fingerprint("private-heldout-id", "final_held_out", digest, "0000000000000000", ["one two three"])]
        report = audit_cross_split_fingerprints(training, held_out)
        self.assertEqual(report.exact_matches, 1)
        self.assertFalse(report.held_out_content_emitted)
        self.assertFalse(report.training_data_modified)
        finding = report.findings[0]
        self.assertNotIn("private-heldout-id", repr(finding))
        self.assertNotIn("one two three", repr(report))

    def test_near_match_uses_fingerprints_without_text(self):
        training = [fingerprint("train-1", "training", "a" * 64, "0000000000000000", ["alpha beta gamma", "beta gamma delta"])]
        held_out = [fingerprint("held-1", "final_held_out", "b" * 64, "0000000000000000", ["alpha beta gamma", "beta gamma epsilon"])]
        report = audit_cross_split_fingerprints(training, held_out, minimum_jaccard=0.3)
        self.assertEqual(report.near_matches, 1)
        self.assertEqual(report.findings[0].method, "near")

    def test_wrong_split_is_rejected(self):
        with self.assertRaises(CrossSplitAuditError):
            audit_cross_split_fingerprints(
                [fingerprint("x", "final_held_out", "a" * 64, "0" * 16, [])],
                [],
            )

    def test_finding_limit_fails_instead_of_returning_partial_audit(self):
        digest = "a" * 64
        training = [fingerprint("t", "training", digest, "0" * 16, [])]
        held_out = [fingerprint("h", "final_held_out", digest, "0" * 16, [])]
        with self.assertRaises(CrossSplitAuditError):
            audit_cross_split_fingerprints(training, held_out, max_findings=1)


class WindowsAclTests(unittest.TestCase):
    def test_non_windows_acl_request_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            with patch("ipad_llm.windows_security.os.name", "posix"):
                with self.assertRaises(WindowsSecurityError):
                    secure_private_path(path, directory=True)

    def test_verified_current_user_acl_is_applied(self):
        sid = "S-1-5-21-100-200-300-1001"
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            responses = [
                f'"DOMAIN\\user","{sid}"',
                "processed",
                "processed",
                f"{path} *{sid}:(OI)(CI)(F)",
                "verified",
                "verified",
            ]
            with (
                patch("ipad_llm.windows_security.os.name", "nt"),
                patch("ipad_llm.windows_security._run", side_effect=responses) as run,
            ):
                result = secure_private_path(path, directory=True)
            self.assertEqual(result["user_sid"], sid)
            self.assertEqual(run.call_count, 6)
            self.assertIn("/inheritance:r", run.call_args_list[2].args[0])

    def test_acl_with_an_additional_sid_is_rejected(self):
        sid = "S-1-5-21-100-200-300-1001"
        other = "S-1-5-32-544"
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            responses = [
                f'"DOMAIN\\user","{sid}"',
                "processed",
                "processed",
                f"{path} *{sid}:(OI)(CI)(F) *{other}:(I)(F)",
            ]
            with (
                patch("ipad_llm.windows_security.os.name", "nt"),
                patch("ipad_llm.windows_security._run", side_effect=responses),
            ):
                with self.assertRaises(WindowsSecurityError):
                    secure_private_path(path, directory=True)

    def test_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "target"
            target.mkdir()
            link = root / "link"
            link.symlink_to(target, target_is_directory=True)
            with patch("ipad_llm.windows_security.os.name", "nt"):
                with self.assertRaises(WindowsSecurityError):
                    secure_private_path(link, directory=True)

    def test_dense_in_memory_bucket_fails_closed(self):
        from ipad_llm.quality import DuplicateIndex, DuplicateIndexCapacityError

        index = DuplicateIndex(max_near_candidates=1)
        with patch.object(DuplicateIndex, "signature", return_value=0):
            index.check_and_add("alpha beta gamma delta epsilon zeta")
            index.check_and_add("one two three four five six")
            with self.assertRaises(DuplicateIndexCapacityError):
                index.check_and_add("red blue green yellow orange purple")

    def test_dense_sqlite_bucket_fails_closed_instead_of_truncating(self):
        from ipad_llm.quality import DuplicateIndex, DuplicateIndexCapacityError, SQLiteDuplicateIndex

        with tempfile.TemporaryDirectory() as temporary:
            with SQLiteDuplicateIndex(Path(temporary) / "dense.sqlite", max_candidate_checks=1) as index:
                with patch.object(DuplicateIndex, "signature", return_value=0):
                    index.check_and_add("alpha beta gamma delta epsilon zeta")
                    index.check_and_add("one two three four five six")
                    with self.assertRaises(DuplicateIndexCapacityError):
                        index.check_and_add("red blue green yellow orange purple")

    def test_small_text_mutation_is_detected_and_unrelated_text_is_not(self):
        from ipad_llm.quality import DuplicateIndex

        index = DuplicateIndex(max_near_candidates=100, near_similarity_threshold=0.85)
        original = " ".join(f"token{number}" for number in range(80))
        mutated = original.replace("token40", "changed40")
        unrelated = " ".join(f"unrelated{number}" for number in range(80))
        with patch.object(DuplicateIndex, "signature", return_value=0):
            index.check_and_add(original)
            positive = index.check_and_add(mutated)
            negative = index.check_and_add(unrelated)
        self.assertEqual(positive, "near_duplicate")
        self.assertIsNone(negative)


if __name__ == "__main__":
    unittest.main()
