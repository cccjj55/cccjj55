# Multi-airport fleet simulation

Three simulated sites handled 90, 60 and 30 tasks. They completed **120 of 180 tasks (66.67%)**. Averaging the three site percentages gives 76.11% because the smallest site receives the same weight as the largest.

![Assigned and completed tasks at three simulated airports. Gray segments show unfinished tasks.](docs/completion.png)

[Site counts](docs/counts.csv) · [Audit script](audit_summary.py) · [Simulation engine](https://github.com/cccjj55/fleet-sim-multiairport/blob/5893b383a23e5d3dcdfda17ba26fd571f6c16e48/fleet_sim_multiairport.py) · [Entry point](https://github.com/cccjj55/fleet-sim-multiairport/blob/5893b383a23e5d3dcdfda17ba26fd571f6c16e48/fleet_sim_multiairport_main.py)

SimPy advances events and Mesa models the decision agents. An independent audit checks duplicate sites, reconciles completed and failed tasks against site totals, compares aggregate counts with raw site records and checks rounding. Missing outcomes never count as successes.

The 76.11% figure describes a uniformly sampled site. The 66.67% figure describes a uniformly sampled task. This single synthetic workload evaluates aggregation only. It provides no evidence about cross-site policies or reinforcement learning gains.

## Recompute from archived counts

Run in this directory to reproduce both rates and the figure. The CSV contains only completed and assigned counts. A full consistency audit requires the original workbook.

```bash
python -m pip install matplotlib openpyxl
python audit_summary.py docs/counts.csv --out results
```

## Reproduce the simulation

The [original simulation](https://github.com/cccjj55/fleet-sim-multiairport) remains archived. This directory contains the independent audit and sampled results. The recorded example used Python 3.12, the default workbook, seed 42 and cross-site mode `none`.

```bash
git clone https://github.com/cccjj55/cccjj55.git
git clone https://github.com/cccjj55/fleet-sim-multiairport.git
cd fleet-sim-multiairport
git checkout 5893b383a23e5d3dcdfda17ba26fd571f6c16e48
python -m pip install mesa==2.1.5 simpy==4.1.2 numpy pandas matplotlib openpyxl
python fleet_sim_multiairport_main.py
python ../cccjj55/cases/fleet/audit_summary.py sim_outputs/multi_run_YYYYMMDD_HHMMSS/global_summary.xlsx
```

Replace `multi_run_YYYYMMDD_HHMMSS` with the generated directory name. The audit writes `docs/counts.csv` and `docs/completion.png` by default. Use `--out` to select another output directory.
