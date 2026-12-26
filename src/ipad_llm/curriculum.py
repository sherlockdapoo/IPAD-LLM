"""Model-independent curriculum plans and sampling configuration."""

from __future__ import annotations

from collections.abc import Mapping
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
        if self.sampling_weight <= 0:
            raise DatasetError("Curriculum sampling weight must be positive")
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

    def __post_init__(self) -> None:
        if not self.revision.strip() or not self.stages:
            raise DatasetError("Curriculum plan requires a revision and stages")
        names = [stage.name for stage in self.stages]
        if len(names) != len(set(names)):
            raise DatasetError("Curriculum stage names must be unique")

    def to_dict(self) -> dict[str, object]:
        return {
            "revision": self.revision,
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
    if not weights or any(value < 0 for value in weights.values()):
        raise DatasetError("Sampling weights must be non-empty and non-negative")
    total = sum(weights.values())
    if total <= 0:
        raise DatasetError("At least one sampling weight must be positive")
    return {key: value / total for key, value in weights.items()}
