"""Reporting and visualization helpers for simulation results."""

from pathlib import Path
from typing import Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.model import SimulationResult


def print_summary(results: Sequence[SimulationResult]) -> None:
    """Print a compact comparison table to standard output."""
    print(
        f"{'Scenario':<16} {'Arrived':>7} {'Done':>6} "
        f"{'Mean wait (min)':>16} {'Nurse util.':>12} {'Chair util.':>12}"
    )
    for result in results:
        print(
            f"{result.scenario.name:<16} {result.patients_arrived:>7} "
            f"{result.patients_completed:>6} "
            f"{result.mean_total_wait_minutes:>16.1f} "
            f"{result.nurse_utilization:>11.1%} "
            f"{result.chair_utilization:>11.1%}"
        )


def save_wait_chart(
    results: Sequence[SimulationResult], output_path: str | Path
) -> Path:
    """Save mean total patient wait by scenario as a PNG chart."""
    if not results:
        raise ValueError("At least one simulation result is required")

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [result.scenario.name for result in results]
    waits = [result.mean_total_wait_minutes for result in results]

    figure, axis = plt.subplots(figsize=(8, 4.5))
    bars = axis.bar(names, waits, color="#4472C4")
    axis.bar_label(bars, fmt="%.1f")
    axis.set_ylabel("Mean patient wait (minutes)")
    axis.set_title("Infusion-center capacity scenarios")
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(path, dpi=150)
    plt.close(figure)
    return path
