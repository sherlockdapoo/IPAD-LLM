"""Model-independent curriculum plans and sampling configuration."""

from __future__ import annotations

import math
import random
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from ipad_llm.datasets import DatasetError


@dataclass(frozen=True, slots=True)
class CurriculumStage:
    name: str
    categories: tuple[str, ...]
    sampling_weight: float = 1.0
    minimum_tokens: int | None = None
    maximum_tokens: int | None = None

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.categories:
            raise DatasetError("Curriculum stages require a name and at least one category")
        if not math.isfinite(self.sampling_weight) or self.sampling_weight <= 0:
            raise DatasetError("Curriculum sampling weight must be finite and positive")
        if self.minimum_tokens is not None and self.minimum_tokens < 0:
            raise DatasetError("minimum_tokens cannot be negative")
        if self.maximum_tokens is not None and self.maximum_tokens < 1:
            raise DatasetError("maximum_tokens must be positive")
        if self.minimum_tokens is not None and self.maximum_tokens is not None:
            if self.minimum_tokens > self.maximum_tokens:
                raise DatasetError("minimum_tokens cannot exceed maximum_tokens")


@dataclass(frozen=True, slots=True)
class CurriculumPlan:
    revision: str
    stages: tuple[CurriculumStage, ...]
    dataset_versions: tuple[str, ...] = ()
    token_budget: int | None = None
    sequence_length: int = 512
    seed: int = 20261226

    def __post_init__(self) -> None:
        if not self.revision.strip() or not self.stages:
            raise DatasetError("Curriculum plan requires a revision and stages")
        names = [stage.name for stage in self.stages]
        if len(names) != len(set(names)):
            raise DatasetError("Curriculum stage names must be unique")
        if self.token_budget is not None and self.token_budget < 1:
            raise DatasetError("token_budget must be positive when supplied")
        if self.sequence_length < 1 or self.seed < 0:
            raise DatasetError("sequence_length must be positive and seed non-negative")
        if any(not version.strip() for version in self.dataset_versions):
            raise DatasetError("Dataset versions must be non-empty identifiers")

    def to_dict(self) -> dict[str, object]:
        return {
            "revision": self.revision,
            "dataset_versions": list(self.dataset_versions),
            "token_budget": self.token_budget,
            "sequence_length": self.sequence_length,
            "seed": self.seed,
            "stages": [
                {
                    "name": stage.name,
                    "categories": list(stage.categories),
                    "sampling_weight": stage.sampling_weight,
                    "minimum_tokens": stage.minimum_tokens,
                    "maximum_tokens": stage.maximum_tokens,
                }
                for stage in self.stages
            ],
        }


def normalise_sampling_weights(weights: Mapping[str, float]) -> dict[str, float]:
    if not weights or any(
        not isinstance(key, str)
        or not key.strip()
        or not isinstance(value, int | float)
        or isinstance(value, bool)
        or not math.isfinite(value)
        or value < 0
        for key, value in weights.items()
    ):
        raise DatasetError("Sampling weights must be non-empty and non-negative")
    total = sum(weights.values())
    if total <= 0:
        raise DatasetError("At least one sampling weight must be positive")
    return {key: value / total for key, value in weights.items()}



def sample_records(
    records: Sequence[dict[str, object]],
    *,
    weights: Mapping[str, float],
    token_budget: int,
    seed: int,
) -> list[dict[str, object]]:
    """Select a deterministic category-weighted sample within a token budget."""
    if token_budget < 1 or seed < 0:
        raise DatasetError("token_budget must be positive and seed non-negative")
    normalised = normalise_sampling_weights(weights)
    by_category: dict[str, list[dict[str, object]]] = {}
    for record in records:
        category = record.get("category")
        token_count = record.get("token_count")
        if category not in normalised or type(token_count) is not int or token_count < 0:
            continue
        by_category.setdefault(str(category), []).append(record)
    rng = random.Random(seed)
    selected: list[dict[str, object]] = []
    used = 0
    targets = {key: int(token_budget * weight) for key, weight in normalised.items()}
    for category in sorted(by_category):
        candidates = list(by_category[category])
        rng.shuffle(candidates)
        category_budget = targets[category]
        category_used = 0
        for record in candidates:
            count = int(record["token_count"])
            if used + count > token_budget or category_used + count > category_budget:
                continue
            selected.append(record)
            used += count
            category_used += count
    return selected
