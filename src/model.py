"""SimPy model for patient flow through an infusion center."""

from dataclasses import dataclass
import math
import random

import simpy

from src.scenarios import Scenario


@dataclass(frozen=True)
class SimulationResult:
    """Aggregate performance measures from one simulation run."""

    scenario: Scenario
    seed: int
    patients_arrived: int
    patients_completed: int
    elapsed_minutes: float
    mean_total_wait_minutes: float
    mean_nurse_wait_minutes: float
    mean_chair_wait_minutes: float
    nurse_utilization: float
    chair_utilization: float


def run_simulation(
    scenario: Scenario,
    *,
    seed: int = 42,
    operating_hours: float = 8.0,
    arrival_rate_per_hour: float = 2.5,
) -> SimulationResult:
    """Simulate arrivals during a shift, then run until all patients finish."""
    if not math.isfinite(operating_hours) or operating_hours <= 0:
        raise ValueError("Operating hours must be positive")
    if not math.isfinite(arrival_rate_per_hour) or arrival_rate_per_hour <= 0:
        raise ValueError("Arrival rate must be positive")

    arrival_rng = random.Random(seed)
    env = simpy.Environment()
    nurses = simpy.Resource(env, capacity=scenario.nurses)
    chairs = simpy.Resource(env, capacity=scenario.chairs)
    total_waits: list[float] = []
    nurse_waits: list[float] = []
    chair_waits: list[float] = []
    nurse_busy_minutes = 0.0
    chair_busy_minutes = 0.0
    patients_arrived = 0
    shift_minutes = operating_hours * 60

    def patient_flow(patient_id: int):
        nonlocal nurse_busy_minutes, chair_busy_minutes

        rng = random.Random(seed + patient_id)
        patient_wait = 0.0

        start = env.now
        with nurses.request() as request:
            yield request
            wait = env.now - start
            nurse_waits.append(wait)
            patient_wait += wait
            duration = rng.expovariate(1 / scenario.preparation_mean_minutes)
            nurse_busy_minutes += duration
            yield env.timeout(duration)

        start = env.now
        with chairs.request() as request:
            yield request
            wait = env.now - start
            chair_waits.append(wait)
            patient_wait += wait
            duration = rng.expovariate(1 / scenario.treatment_mean_minutes)
            chair_busy_minutes += duration
            yield env.timeout(duration)

        start = env.now
        with nurses.request() as request:
            yield request
            wait = env.now - start
            nurse_waits.append(wait)
            patient_wait += wait
            duration = rng.expovariate(1 / scenario.discharge_mean_minutes)
            nurse_busy_minutes += duration
            yield env.timeout(duration)

        total_waits.append(patient_wait)

    def arrivals():
        nonlocal patients_arrived

        while True:
            interval = arrival_rng.expovariate(arrival_rate_per_hour / 60)
            if env.now + interval > shift_minutes:
                yield env.timeout(shift_minutes - env.now)
                return
            yield env.timeout(interval)
            patient_id = patients_arrived
            patients_arrived += 1
            env.process(patient_flow(patient_id))

    env.process(arrivals())
    env.run()
    elapsed = env.now
    completed = len(total_waits)

    return SimulationResult(
        scenario=scenario,
        seed=seed,
        patients_arrived=patients_arrived,
        patients_completed=completed,
        elapsed_minutes=elapsed,
        mean_total_wait_minutes=_mean(total_waits),
        mean_nurse_wait_minutes=_mean(nurse_waits),
        mean_chair_wait_minutes=_mean(chair_waits),
        nurse_utilization=nurse_busy_minutes / (scenario.nurses * elapsed),
        chair_utilization=chair_busy_minutes / (scenario.chairs * elapsed),
    )


def _mean(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0
