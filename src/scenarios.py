"""Capacity scenarios used by the infusion-center simulation."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Scenario:
    """Resource capacities and service-time assumptions for one scenario."""

    name: str
    chairs: int
    nurses: int
    treatment_mean_minutes: float = 150.0
    preparation_mean_minutes: float = 30.0
    discharge_mean_minutes: float = 15.0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("Scenario name must not be empty")
        if self.chairs < 1 or self.nurses < 1:
            raise ValueError("Chair and nurse capacities must be positive")
        if any(
            not math.isfinite(duration) or duration <= 0
            for duration in (
                self.treatment_mean_minutes,
                self.preparation_mean_minutes,
                self.discharge_mean_minutes,
            )
        ):
            raise ValueError("Mean service times must be positive")


SCENARIOS = (
    Scenario(name="Baseline", chairs=3, nurses=2),
    Scenario(name="More chairs", chairs=5, nurses=2),
    Scenario(name="More nurses", chairs=3, nurses=4),
)
