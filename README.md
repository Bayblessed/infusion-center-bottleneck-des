# Infusion Center Bottleneck DES

A SimPy discrete-event simulation of patient flow through an oncology infusion
center. It compares a baseline with adding infusion chairs or nursing capacity.

## Scenarios and assumptions

Each scenario uses the same patient arrival stream and mean service times:

| Scenario | Chairs | Nurses |
| --- | ---: | ---: |
| Baseline | 3 | 2 |
| More chairs | 5 | 2 |
| More nurses | 3 | 4 |

Patients arrive at an average rate of 2.5 per hour during an 8-hour shift. Each
patient receives nurse preparation, an infusion occupying a chair, and nurse
discharge care. Service and interarrival times are exponentially distributed.
The simulation runs until everyone who arrived during the shift has completed
care. Results are illustrative and are not clinical or staffing advice.

## Run

```bash
python -m pip install -r requirements.txt
python run_simulation.py
```

The command prints arrivals, completions, mean total waiting time, and resource
utilization for each scenario. It saves a comparison chart to
`figures/scenario_waits.png`.

To change the random seed, arrival window, arrival rate, or chart path:

```bash
python run_simulation.py --seed 10 --hours 8 --arrival-rate 2.5 \
  --output figures/custom_waits.png
```

Run the test suite with:

```bash
python -m unittest discover -s tests
```
