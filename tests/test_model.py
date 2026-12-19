import unittest

from src.model import run_simulation
from src.scenarios import SCENARIOS, Scenario


class SimulationTests(unittest.TestCase):
    def test_run_is_reproducible_for_a_fixed_seed(self):
        first = run_simulation(SCENARIOS[0], seed=7)
        second = run_simulation(SCENARIOS[0], seed=7)

        self.assertEqual(first, second)

    def test_all_arrivals_complete_and_utilization_is_bounded(self):
        result = run_simulation(
            SCENARIOS[1], seed=12, operating_hours=2, arrival_rate_per_hour=1.5
        )

        self.assertEqual(result.patients_arrived, result.patients_completed)
        self.assertGreater(result.elapsed_minutes, 0)
        self.assertGreaterEqual(result.mean_total_wait_minutes, 0)
        self.assertGreaterEqual(result.nurse_utilization, 0)
        self.assertLessEqual(result.nurse_utilization, 1)
        self.assertGreaterEqual(result.chair_utilization, 0)
        self.assertLessEqual(result.chair_utilization, 1)

    def test_scenario_rejects_nonpositive_capacity(self):
        with self.assertRaises(ValueError):
            Scenario(name="Invalid", chairs=0, nurses=2)

    def test_simulation_rejects_nonpositive_arrival_rate(self):
        with self.assertRaises(ValueError):
            run_simulation(SCENARIOS[0], arrival_rate_per_hour=0)

    def test_scenarios_use_the_same_arrival_stream(self):
        results = [
            run_simulation(scenario, seed=19, operating_hours=4)
            for scenario in SCENARIOS
        ]

        self.assertEqual(
            len({result.patients_arrived for result in results}),
            1,
        )


if __name__ == "__main__":
    unittest.main()
