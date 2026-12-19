"""Run the infusion-center capacity scenarios and save a wait-time chart."""

import argparse

from src.analysis import print_summary, save_wait_chart
from src.model import run_simulation
from src.scenarios import SCENARIOS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument(
        "--hours", type=float, default=8.0, help="Patient arrival window in hours"
    )
    parser.add_argument(
        "--arrival-rate",
        type=float,
        default=2.5,
        help="Mean patient arrivals per hour",
    )
    parser.add_argument(
        "--output",
        default="figures/scenario_waits.png",
        help="Path for the wait-time chart",
    )
    args = parser.parse_args()

    results = [
        run_simulation(
            scenario,
            seed=args.seed,
            operating_hours=args.hours,
            arrival_rate_per_hour=args.arrival_rate,
        )
        for scenario in SCENARIOS
    ]
    print_summary(results)
    chart_path = save_wait_chart(results, args.output)
    print(f"\nChart saved to {chart_path}")


if __name__ == "__main__":
    main()
