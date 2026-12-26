"""Research catalogue: candidates are not approved for ingestion."""
from __future__ import annotations

from dataclasses import dataclass

from ipad_llm.datasets import ProcessingStatus, SourceSpec


@dataclass(frozen=True, slots=True)
class ResearchCandidate:
    source_id: str
    categories: tuple[str, ...]
    observed_license: str | None
    revision: str | None
    row_count: int | None
    storage_bytes: int | None
    decision: str
    caveats: tuple[str, ...]


# Exact Hub revisions and metadata were inspected on 2026-12-26.
# The entries remain research-only until a human review approves the exact subset.
RESEARCH_CANDIDATES = (
    ResearchCandidate(
        "HuggingFaceFW/fineweb",
        ("general_language", "knowledge"),
        "ODC-BY-1.0",
        "9bb295ddab0e05d785b879661af7260fed5140fc",
        52_453_695_892,
        54_812_538_723_397,
        "defer",
        (
            "Very large; ODC-BY attribution; Common Crawl source-rights and personal-data review; "
            "subset pinning required.",
        ),
    ),
    ResearchCandidate(
        "HuggingFaceFW/fineweb-edu",
        ("education", "science", "knowledge"),
        "ODC-BY-1.0",
        "87f09149ef4734204d70ed1d046ddc9ca3f2b8f9",
        None,
        None,
        "candidate",
        (
            "Educational-quality classifier is a proxy; review subset and "
            "underlying web provenance.",
        ),
    ),
    ResearchCandidate(
        "HuggingFaceTB/cosmopedia",
        ("education", "knowledge", "reasoning"),
        "Apache-2.0",
        "0ae6ec63f91742bd2d1eaef4f02232c55d719385",
        31_064_744,
        92_200_797_209,
        "candidate",
        ("Synthetic text; evaluate factuality, model-generated style and repetition.",),
    ),
    ResearchCandidate(
        "HuggingFaceTB/smollm-corpus",
        ("education", "knowledge", "coding"),
        "ODC-BY-1.0",
        "3ba9d605774198c5868892d7a8deda78031a781f",
        None,
        None,
        "defer",
        (
            "Composite corpus; each subset and upstream source requires separate licence "
            "and provenance review.",
        ),
    ),
    ResearchCandidate(
        "OpenAssistant/oasst1",
        ("conversation", "instruction_following"),
        "Apache-2.0",
        "fdf72ae0827c1cda404aff25b6603abec9e3399b",
        88_838,
        231_507_594,
        "candidate",
        (
            "Human-authored multilingual conversation; privacy, moderation and message-tree "
            "reconstruction required.",
        ),
    ),
    ResearchCandidate(
        "HuggingFaceH4/ultrachat_200k",
        ("conversation", "instruction_following"),
        "MIT",
        "8049631c405ae6576f93f445c6b8166f76f5505a",
        515_311,
        1_624_055_929,
        "candidate",
        ("Synthetic ChatGPT-generated dialogues; assess attribution, quality and repetition.",),
    ),
    ResearchCandidate(
        "allenai/tulu-3-sft-mixture",
        ("instruction_following", "reasoning", "math", "coding"),
        "ODC-BY-1.0",
        "b14afda60f1bbebe55d5d2fa1e4df5042f97f8be",
        939_343,
        1_412_964_994,
        "exclude_mixture_pending_review",
        (
            "Mixture contains non-commercial subsets and heterogeneous upstream licences; "
            "do not ingest wholesale.",
        ),
    ),
    ResearchCandidate(
        "HuggingFaceH4/no_robots",
        ("instruction_following",),
        "CC-BY-NC-4.0",
        "e6f9a4ac5c37faeb744ba9ecf0473184d7f8105b",
        10_000,
        22_099_092,
        "exclude_noncommercial",
        ("Non-commercial licence is incompatible with default commercial-use policy.",),
    ),
    ResearchCandidate(
        "allenai/ai2_arc",
        ("science", "reasoning", "reading_comprehension"),
        "CC-BY-SA-4.0",
        "210d026faf9955653af8916fad021475a3f00453",
        7_787,
        1_222_570,
        "candidate_with_sharealike_review",
        (
            "Share-alike obligations and benchmark contamination require legal and "
            "evaluation review.",
        ),
    ),
    ResearchCandidate(
        "openai/gsm8k",
        ("math", "reasoning"),
        "MIT",
        "740312add88f781978c0658806c59bc2815b9866",
        17_584,
        5_900_352,
        "evaluation_only_candidate",
        ("Benchmark data; keep splits isolated and reserve final test split from tuning.",),
    ),
    ResearchCandidate(
        "nvidia/OpenMathInstruct-2",
        ("math", "reasoning"),
        "CC-BY-4.0",
        "469216e3f46f4dacf476b382e192485ea51a143e",
        21_972_791,
        12_628_474_179,
        "candidate",
        (
            "Generated solutions; source problems include benchmark-derived content; "
            "decontaminate and cite.",
        ),
    ),
    ResearchCandidate(
        "allenai/sciq",
        ("science", "reading_comprehension"),
        "CC-BY-NC-3.0",
        "2c94ad3e1aafab77146f384e23536f97a4849815",
        13_679,
        4_682_600,
        "exclude_noncommercial",
        ("Non-commercial licence; do not ingest under default policy.",),
    ),
    ResearchCandidate(
        "bigcode/the-stack-v2",
        ("coding", "technical_knowledge"),
        "other",
        "b84e2366c1d9e6966a869939bf9c74e848cf28ac",
        5_138_458_090,
        724_047_171_015,
        "exclude_pending_terms",
        (
            "Gated terms; bulk download agreement; per-repository original licences and "
            "removal policy apply.",
        ),
    ),
    ResearchCandidate(
        "codeparrot/codeparrot-clean",
        ("coding", "technical_knowledge"),
        None,
        "35a59fb025bc0a102f7d96eac09d145b896d487b",
        5_170_076,
        12_807_700_898,
        "exclude_unknown_license",
        (
            "No explicit machine-readable licence surfaced in repository metadata; "
            "do not ingest until rights are clarified.",
        ),
    ),
    ResearchCandidate(
        "open-web-math/open-web-math",
        ("math", "technical_knowledge"),
        None,
        "fde8ef8de2300f5e778f56261843dab89f230815",
        None,
        None,
        "exclude_unknown_license",
        (
            "Underlying Common Crawl rights and exact licence were not sufficiently "
            "established from the inspected metadata.",
        ),
    ),
)


def research_catalogue() -> tuple[ResearchCandidate, ...]:
    return RESEARCH_CANDIDATES


def candidate_to_source(candidate: ResearchCandidate) -> SourceSpec:
    """Return a research-only SourceSpec; this never grants ingestion approval."""
    return SourceSpec(
        source_id=candidate.source_id,
        publisher=candidate.source_id.split("/", 1)[0],
        source_url=f"https://huggingface.co/datasets/{candidate.source_id}",
        revision=candidate.revision or "unresolved",
        subset="default",
        license_id=candidate.observed_license or "unknown",
        license_url=f"https://huggingface.co/datasets/{candidate.source_id}",
        provenance=(
            "Hugging Face dataset card and repository metadata; "
            "see docs/dataset-research.md"
        ),
        category=candidate.categories[0],
        approval_status=ProcessingStatus.RESEARCH_ONLY,
        commercial_use=None,
        attribution_required=None,
        restrictions=candidate.caveats,
    )
