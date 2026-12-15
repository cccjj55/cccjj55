# Warehouse path planning with RRT*

A 50 cm diameter robot cannot pass through the 40 cm gap on the direct 12 m route from picking to packing. A point planner accepted that shortcut in every trial. Accounting for the robot footprint routed the vehicle around the outer aisle and **all 20 paths passed the clearance check**.

![The red route overlaps the shelves. The green route follows the outer aisle. Shading shows the swept footprint.](docs/warehouse_clearance.png)

[Scenario script](scripts/warehouse_case.py) · [60 paths and parameters](docs/warehouse_cases.json) · [RRT* planner](src/planners/rrt_star_planner.py) · [Regression tests](tests/test_rrt_star.py)

## Clearance and route length

Each configuration runs on the same synthetic 14 × 8 m warehouse map with seeds 0–19 and up to 2,000 samples. The planner simplifies the first feasible path using straight segments. A separate pass checks each segment against shelves and map edges using the physical radius of 25 cm. The figure compares the first two configurations at seed 0.

| Planning radius | Paths found | Footprint checks passed | Median length | Minimum clearance across 20 paths |
| --- | ---: | ---: | ---: | ---: |
| 0 cm (point) | 20/20 | 0/20 | 12.00 m | −50.0 mm |
| 25 cm (footprint) | 20/20 | 20/20 | 16.76 m | 2.5 mm |
| 35 cm (footprint plus 10 cm) | 20/20 | 20/20 | 16.95 m | 101.2 mm |

Negative clearance indicates overlap. Adding a 10 cm margin raised minimum clearance from 2.5 to 101.2 mm and increased median length by 0.19 m.

This experiment covers static RRT* global planning only. It excludes differential-drive tracking, dynamic avoidance, localization error, braking distance, hardware trials and PPO evaluation.

## Planner changes

This standalone case builds on the [archived planner](https://github.com/cccjj55/rrt-dwa-ppo-planner/tree/04112f7e3919bb3848ad3b71109ac817c962d1d0). The following changes live in this directory.

- The [planner](src/planners/rrt_star_planner.py) uses the same radius for start and goal validation, tree expansion, rewiring, final connection and path simplification. The previous final connection could cross a thin wall when the goal was nearby.
- Rewiring maintains child sets and updates cumulative costs iteratively throughout the affected subtree. A [regression test](tests/test_rrt_star.py) checks every node after reparenting a detour with two descendant levels.
- The [scenario script](scripts/warehouse_case.py) records each path, random seed and measured clearance.

## Reproduction

```bash
git clone https://github.com/cccjj55/cccjj55.git
cd cccjj55/cases/warehouse
python -m pip install numpy shapely matplotlib pytest
python -m pytest -q
python -m scripts.warehouse_case
```

The script writes to `results/warehouse/` for comparison with the [archived JSON](docs/warehouse_cases.json). Training and plotting dependencies load on demand. The static example runs without PyTorch, Gymnasium or model weights.
