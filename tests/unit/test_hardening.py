import hashlib
import os
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm.cross_split_audit import (
    CrossSplitAuditError,
    audit_cross_split_fingerprints,
    audit_published_version,
    write_audit_report,
)
from ipad_llm.quality import DuplicateIndex, DuplicateIndexCapacityError, SQLiteDuplicateIndex
from ipad_llm.snapshots import SnapshotIntegrityError, verified_snapshot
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


class VerifiedSnapshotTests(unittest.TestCase):
    def test_manifest_mismatch_rejects_snapshot_and_cleans_temporary_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "source.jsonl"
            payload = b'{"split":"final_held_out"}\n'
            source.write_bytes(payload)
            real_temporary_directory = tempfile.TemporaryDirectory
            directories = []

            def track_directory(*args, **kwargs):
                directory = real_temporary_directory(*args, **kwargs)
                directories.append(Path(directory.name))
                return directory

            with patch(
                "ipad_llm.snapshots.tempfile.TemporaryDirectory",
                side_effect=track_directory,
            ):
                with self.assertRaises(SnapshotIntegrityError):
                    with verified_snapshot(source, "0" * 64, len(payload)):
                        self.fail("a mismatched snapshot must not be yielded")
            self.assertEqual(len(directories), 1)
            self.assertFalse(directories[0].exists())


class CrossSplitFingerprintAuditTests(unittest.TestCase):
    def _write_published_version(self, root):
        version = root / "version-snapshot"
        version.mkdir(mode=0o700)
        rows = {
            "training.jsonl": fingerprint(
                "train-id", "training", "a" * 64, "0" * 16, ["alpha beta gamma"]
            ),
            "training_validation.jsonl": fingerprint(
                "validation-id", "training_validation", "b" * 64, "1" * 16, []
            ),
            "development_benchmarks.jsonl": fingerprint(
                "dev-id", "development_benchmarks", "c" * 64, "2" * 16, []
            ),
            "final_held_out.jsonl": fingerprint(
                "heldout-id", "final_held_out", "a" * 64, "0" * 16, ["alpha beta gamma"]
            ),
        }
        files = {}
        for name, row in rows.items():
            row["chunk_index"] = 0
            payload = (json.dumps(row) + "\n").encode("utf-8")
            artifact = version / name
            artifact.write_bytes(payload)
            files[name] = {
                "sha256": hashlib.sha256(payload).hexdigest(),
                "size_bytes": len(payload),
            }
        if os.name != "nt":
            (version / "final_held_out.jsonl").chmod(0o600)
        (version / "dataset-manifest.json").write_text(
            json.dumps({"status": "complete", "files": files}), encoding="utf-8"
        )
        return version

    def test_published_audit_compares_verified_snapshots_after_source_replacement(self):
        import ipad_llm.cross_split_audit as audit_module

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version = self._write_published_version(root)
            held_out = version / "final_held_out.jsonl"
            original_bytes = held_out.read_bytes()
            replacement_bytes = original_bytes.replace(b"heldout-id", b"heldout-xx")
            self.assertEqual(len(original_bytes), len(replacement_bytes))
            original_read_jsonl = audit_module._read_jsonl
            changed = False

            def replace_source_after_snapshots(snapshot, expected_split):
                nonlocal changed
                if not changed:
                    held_out.write_bytes(replacement_bytes)
                    changed = True
                yield from original_read_jsonl(snapshot, expected_split)

            real_temporary_directory = tempfile.TemporaryDirectory
            directories = []

            def track_directory(*args, **kwargs):
                directory = real_temporary_directory(*args, **kwargs)
                directories.append(Path(directory.name))
                return directory

            with (
                patch.object(
                    audit_module, "_read_jsonl", side_effect=replace_source_after_snapshots
                ),
                patch(
                    "ipad_llm.snapshots.tempfile.TemporaryDirectory",
                    side_effect=track_directory,
                ),
            ):
                report = audit_published_version(
                    version,
                    evaluation_run_id="snapshot-audit-1",
                    acknowledge_isolation=True,
                )
            self.assertEqual(report.exact_matches, 1)
            self.assertTrue(changed)
            self.assertEqual(len(directories), 4)
            self.assertTrue(all(not directory.exists() for directory in directories))

    def test_published_audit_cleans_snapshots_after_comparison_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version = self._write_published_version(root)
            real_temporary_directory = tempfile.TemporaryDirectory
            directories = []

            def track_directory(*args, **kwargs):
                directory = real_temporary_directory(*args, **kwargs)
                directories.append(Path(directory.name))
                return directory

            with (
                patch(
                    "ipad_llm.snapshots.tempfile.TemporaryDirectory",
                    side_effect=track_directory,
                ),
                patch(
                    "ipad_llm.cross_split_audit.audit_cross_split_fingerprints",
                    side_effect=CrossSplitAuditError("synthetic comparison failure"),
                ),
            ):
                with self.assertRaisesRegex(CrossSplitAuditError, "synthetic comparison"):
                    audit_published_version(
                        version,
                        evaluation_run_id="snapshot-audit-error",
                        acknowledge_isolation=True,
                    )
            self.assertEqual(len(directories), 4)
            self.assertTrue(all(not directory.exists() for directory in directories))

    def test_exact_match_reports_only_hashed_identifiers(self):
        digest = "a" * 64
        training = [
            fingerprint(
                "private-train-id",
                "training",
                digest,
                "0000000000000000",
                ["one two three"],
            )
        ]
        held_out = [
            fingerprint(
                "private-heldout-id",
                "final_held_out",
                digest,
                "0000000000000000",
                ["one two three"],
            )
        ]
        report = audit_cross_split_fingerprints(training, held_out)
        self.assertEqual(report.exact_matches, 1)
        self.assertFalse(report.held_out_content_emitted)
        self.assertFalse(report.training_data_modified)
        self.assertNotIn("private-heldout-id", repr(report))
        self.assertNotIn("one two three", repr(report))

    def test_all_non_held_out_splits_are_audited(self):
        training = [
            fingerprint("t", "training", "a" * 64, "0" * 16, []),
            fingerprint("v", "training_validation", "b" * 64, "0" * 16, []),
            fingerprint("d", "development_benchmarks", "c" * 64, "0" * 16, []),
        ]
        held_out = [fingerprint("h", "final_held_out", "b" * 64, "0" * 16, [])]
        report = audit_cross_split_fingerprints(training, held_out)
        self.assertEqual(report.training_fingerprints, 3)
        self.assertEqual(report.exact_matches, 1)

    def test_near_match_uses_fingerprints_without_text(self):
        training = [
            fingerprint(
                "train-1",
                "training",
                "a" * 64,
                "0000000000000000",
                ["alpha beta gamma", "beta gamma delta"],
            )
        ]
        held_out = [
            fingerprint(
                "held-1",
                "final_held_out",
                "b" * 64,
                "0000000000000000",
                ["alpha beta gamma", "beta gamma epsilon"],
            )
        ]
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

    def test_audit_report_must_be_written_outside_protected_version(self):
        report = audit_cross_split_fingerprints([], [])
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version = root / "version"
            version.mkdir()
            with self.assertRaises(CrossSplitAuditError):
                write_audit_report(
                    report,
                    version / "report.json",
                    version_dir=version,
                )
            destination = root / "audit-report.json"
            write_audit_report(report, destination, version_dir=version)
            written = json.loads(destination.read_text(encoding="utf-8"))
            self.assertFalse(written["held_out_content_emitted"])

    def test_published_version_audit_requires_context_and_records_access(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version = root / "version-1"
            version.mkdir(mode=0o700)
            rows = {
                "training.jsonl": fingerprint(
                    "train-id", "training", "a" * 64, "0" * 16, ["alpha beta gamma"]
                ),
                "training_validation.jsonl": fingerprint(
                    "validation-id", "training_validation", "b" * 64, "1" * 16, []
                ),
                "development_benchmarks.jsonl": fingerprint(
                    "dev-id", "development_benchmarks", "c" * 64, "2" * 16, []
                ),
                "final_held_out.jsonl": fingerprint(
                    "heldout-id", "final_held_out", "a" * 64, "0" * 16, ["alpha beta gamma"]
                ),
            }
            inventory = {}
            for filename, row in rows.items():
                row["chunk_index"] = 0
                path = version / filename
                payload = json.dumps(row) + "\n"
                path.write_text(payload, encoding="utf-8")
                file_bytes = path.read_bytes()
                inventory[filename] = {
                    "sha256": hashlib.sha256(file_bytes).hexdigest(),
                    "size_bytes": len(file_bytes),
                }
            (version / "final_held_out.jsonl").chmod(0o600)
            (version / "dataset-manifest.json").write_text(
                json.dumps({"status": "complete", "files": inventory}),
                encoding="utf-8",
            )
            with self.assertRaises(CrossSplitAuditError):
                audit_published_version(
                    version, evaluation_run_id="test-run-1", acknowledge_isolation=False
                )
            report = audit_published_version(
                version, evaluation_run_id="test-run-1", acknowledge_isolation=True
            )
            self.assertEqual(report.exact_matches, 1)
            self.assertEqual(report.training_fingerprints, 3)
            audit_log = (root / ".evaluation-access.jsonl").read_text(encoding="utf-8")
            self.assertIn("test-run-1", audit_log)
            self.assertNotIn("heldout-id", audit_log)
            self.assertNotIn("alpha beta gamma", audit_log)


class WindowsAclTests(unittest.TestCase):
    def test_non_windows_acl_request_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary)
            with patch("ipad_llm.windows_security._is_windows", return_value=False):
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
                "processed",
                f"{path} *{sid}:(OI)(CI)(F)",
                "verified",
                "verified",
            ]
            with (
                patch("ipad_llm.windows_security._is_windows", return_value=True),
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
                "processed",
                f"{path} *{sid}:(OI)(CI)(F) *{other}:(I)(F)",
            ]
            with (
                patch("ipad_llm.windows_security._is_windows", return_value=True),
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
            with patch("ipad_llm.windows_security._is_windows", return_value=True):
                with self.assertRaises(WindowsSecurityError):
                    secure_private_path(link, directory=True)

    def test_process_liveness_check_does_not_signal_the_process(self):
        from ipad_llm.pipeline import _process_is_alive

        self.assertTrue(_process_is_alive(os.getpid()))
        self.assertFalse(_process_is_alive(1_000_000_000))


class NearDuplicateRecallTests(unittest.TestCase):
    def test_one_token_mutation_with_seven_bit_signature_distance_is_detected(self):
        original = " ".join(f"token{number}" for number in range(128))
        mutated = original.replace("token64", "changed64")
        index = DuplicateIndex(max_near_candidates=100)
        with patch.object(DuplicateIndex, "signature", side_effect=[0, 0b1111111]):
            index.check_and_add(original)
            self.assertEqual(index.check_and_add(mutated), "near_duplicate")

    def test_dense_in_memory_bucket_fails_closed(self):
        index = DuplicateIndex(max_near_candidates=1)
        with patch.object(DuplicateIndex, "signature", return_value=0):
            index.check_and_add("alpha beta gamma delta epsilon zeta")
            index.check_and_add("one two three four five six")
            with self.assertRaises(DuplicateIndexCapacityError):
                index.check_and_add("red blue green yellow orange purple")

    def test_dense_sqlite_bucket_fails_closed_instead_of_truncating(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "dense.sqlite"
            with SQLiteDuplicateIndex(database, max_candidate_checks=1) as index:
                with patch.object(DuplicateIndex, "signature", return_value=0):
                    index.check_and_add("alpha beta gamma delta epsilon zeta")
                    index.check_and_add("one two three four five six")
                    with self.assertRaises(DuplicateIndexCapacityError):
                        index.check_and_add("red blue green yellow orange purple")

    def test_sqlite_migration_rebuilds_legacy_eight_bit_bands(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "legacy.sqlite"
            import sqlite3

            connection = sqlite3.connect(database)
            connection.execute(
                "CREATE TABLE records (digest TEXT PRIMARY KEY, signature TEXT NOT NULL, "
                "shingles TEXT NOT NULL, split TEXT)"
            )
            connection.execute(
                "CREATE TABLE groups (group_hash TEXT PRIMARY KEY, split TEXT NOT NULL)"
            )
            connection.execute(
                "CREATE TABLE bands (band_index INTEGER NOT NULL, band_value INTEGER NOT NULL, "
                "digest TEXT NOT NULL REFERENCES records(digest), "
                "PRIMARY KEY (band_index, band_value, digest))"
            )
            signature = 0x1234567890ABCDEF
            digest = "a" * 64
            connection.execute(
                "INSERT INTO records(digest, signature, shingles, split) VALUES (?, ?, ?, ?)",
                (digest, f"{signature:016x}", "[]", "training"),
            )
            connection.executemany(
                "INSERT INTO bands(band_index, band_value, digest) VALUES (?, ?, ?)",
                [(index, (signature >> (index * 8)) & 0xFF, digest) for index in range(8)],
            )
            connection.commit()
            connection.close()
            with SQLiteDuplicateIndex(database) as index:
                rows = index._connection.execute(
                    "SELECT band_index, band_value FROM bands ORDER BY band_index"
                ).fetchall()
                self.assertEqual(
                    rows,
                    [
                        (0, (signature >> 0) & 0xFFFF),
                        (1, (signature >> 16) & 0xFFFF),
                        (2, (signature >> 32) & 0xFFFF),
                        (3, (signature >> 48) & 0xFFFF),
                    ],
                )


if __name__ == "__main__":
    unittest.main()
