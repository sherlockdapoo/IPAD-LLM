import unittest

from ipad_llm.contamination import (
    BenchmarkExample,
    ContaminationError,
    CorpusCandidate,
    SemanticContaminationDetector,
)


class SemanticContaminationTests(unittest.TestCase):
    def setUp(self):
        self.detector = SemanticContaminationDetector(
            [
                BenchmarkExample(
                    "dev-math-001",
                    "Explain why multiplying two negative integers produces a positive result",
                    "The product is positive because the signs cancel under the integer rules.",
                    ("A negative times a negative is positive in integer arithmetic.",),
                )
            ],
            ngram_size=3,
            minimum_jaccard=0.25,
        )

    def test_exact_benchmark_question_is_flagged(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r1",
                    "source/a",
                    "Explain why multiplying two negative integers produces a positive result",
                    "training",
                )
            ]
        )
        self.assertEqual(len(result), 1)
        self.assertIn("exact_text", result[0].methods)

    def test_match_limit_does_not_hide_later_matches(self):
        detector = SemanticContaminationDetector(
            [BenchmarkExample("dev", "A distinctive phrase for matching")],
            max_matches=1,
        )
        candidates = [
            CorpusCandidate("one", "source", "A distinctive phrase for matching", "training"),
            CorpusCandidate("two", "source", "A distinctive phrase for matching", "training"),
        ]
        with self.assertRaises(ContaminationError):
            detector.scan(candidates)

    def test_match_limit_at_end_of_input_returns_complete_result(self):
        detector = SemanticContaminationDetector(
            [BenchmarkExample("dev", "A distinctive phrase for matching")],
            max_matches=1,
        )
        result = detector.scan(
            [CorpusCandidate("one", "source", "A distinctive phrase for matching", "training")]
        )
        self.assertEqual(len(result), 1)

    def test_match_limit_scans_remaining_nonmatching_candidates(self):
        detector = SemanticContaminationDetector(
            [BenchmarkExample("dev", "A distinctive phrase for matching")],
            max_matches=1,
        )
        result = detector.scan(
            [
                CorpusCandidate("one", "source", "A distinctive phrase for matching", "training"),
                CorpusCandidate("two", "source", "No overlap here at all", "training"),
            ]
        )
        self.assertEqual(len(result), 1)

    def test_no_matches_with_limit_returns_empty_complete_result(self):
        detector = SemanticContaminationDetector(
            [BenchmarkExample("dev", "A distinctive phrase for matching")],
            max_matches=1,
        )
        self.assertEqual(
            detector.scan([CorpusCandidate("none", "source", "unrelated words", "training")]),
            [],
        )

    def test_known_benchmark_identifier_is_flagged(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r2",
                    "source/a",
                    "Unrelated corpus material with no matching phrases.",
                    "training",
                    ("dev-math-001",),
                )
            ]
        )
        self.assertIn("known_benchmark_id", result[0].methods)

    def test_reworded_question_uses_reviewable_ngram_evidence(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r3",
                    "source/a",
                    "Explain why multiplying two negative values produces a positive result",
                    "training",
                )
            ]
        )
        self.assertTrue(any("question_ngram_overlap" in item.methods for item in result))

    def test_reworded_answer_uses_reviewable_ngram_evidence(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r7",
                    "source/a",
                    "The product is positive because negative signs cancel under integer rules.",
                    "training",
                )
            ]
        )
        self.assertTrue(any("answer_ngram_overlap" in item.methods for item in result))

    def test_final_held_out_benchmark_reference_cannot_be_indexed(self):
        with self.assertRaises(ContaminationError):
            SemanticContaminationDetector(
                [BenchmarkExample("held-out-1", "Protected question", split="final_held_out")]
            )

    def test_shared_benchmark_passage_is_flagged(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r4",
                    "source/a",
                    "A negative times a negative is positive in integer arithmetic.",
                    "training",
                )
            ]
        )
        self.assertTrue(
            any("exact_text" in item.methods or "shared_passage" in item.methods for item in result)
        )

    def test_held_out_candidates_are_rejected_before_scanning(self):
        with self.assertRaises(ContaminationError):
            self.detector.scan(
                [
                    CorpusCandidate(
                        "r5",
                        "protected",
                        "Never inspect final evaluation data.",
                        "final_held_out",
                    )
                ]
            )

    def test_duplicate_benchmark_ids_are_rejected(self):
        with self.assertRaises(ContaminationError):
            SemanticContaminationDetector(
                [
                    BenchmarkExample("same", "first question"),
                    BenchmarkExample("same", "second question"),
                ]
            )

    def test_false_positive_evidence_is_reviewable_without_benchmark_answer_dump(self):
        result = self.detector.scan(
            [
                CorpusCandidate(
                    "r6",
                    "source/a",
                    "Explain why multiplying two negative values produces a positive result "
                    "in this unrelated chapter. Contact user@example.com.",
                    "training",
                )
            ]
        )
        self.assertTrue(result)
        for match in result:
            self.assertTrue(match.candidate_hash)
            self.assertTrue(match.benchmark_field_hash)
            self.assertLessEqual(len(match.review_preview), 160)
            self.assertNotIn("user@example.com", match.review_preview)
            self.assertIn("[redacted-email]", match.review_preview)


if __name__ == "__main__":
    unittest.main()
