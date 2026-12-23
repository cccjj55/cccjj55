# Project index

[Profile](https://github.com/cccjj55) · [Engineering notes](PROJECTS.md)

## Robotics and simulation

| Project | Implementation and result | Data and tests |
| --- | --- | --- |
| [Warehouse automation](https://github.com/cccjj55/nav2-mission-fsm) | Nav2 rejects late goal callbacks. Separate simulations cover tote pickup and the effect of loading stops on fleet throughput. | [Pick replays](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md) · [Fleet sizing](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/PROJECT_BRIEF_fleet.md#reload-time-and-fleet-sizing) |
| [Warehouse routing](cases/warehouse) | RRT* applies the robot footprint to final connections and shortcuts. A separate check measures clearance at three planning radii. | [Map](cases/warehouse/docs/warehouse_clearance.png) · [60 paths](cases/warehouse/docs/warehouse_cases.json) |
| [Servo frames](https://github.com/cccjj55/servo-frame-probe) | Checks CRC and sequence continuity separately. All eight synthetic frames passed CRC, but sequence number 2 was missing. | [Timeline](https://github.com/cccjj55/servo-frame-probe/blob/main/docs/link_audit.png) · [Frame log](https://github.com/cccjj55/servo-frame-probe/blob/main/docs/link_audit.json) |
| [Robot demonstrations](https://github.com/cccjj55/lerobot-qc-pipeline) | Splits logs at long gaps before resampling. A synthetic 600-frame log produced 599 samples with 12 flagged for review. | [Outliers](https://github.com/cccjj55/lerobot-qc-pipeline/blob/main/reports/episode_audit.png) · [Flags](https://github.com/cccjj55/lerobot-qc-pipeline/blob/main/reports/flags.json) |
| [Conveyor diverter](https://github.com/cccjj55/mujoco-omp-rollout) | An OpenMP rollout pool tracks hinge rebound. At 2 m/s the original gate met the angle limit at entry in 11 of 13 trials and held it throughout in five. | [Angle trace](https://github.com/cccjj55/mujoco-omp-rollout/blob/main/docs/clearance.png) · [2 m/s](https://github.com/cccjj55/mujoco-omp-rollout/blob/main/docs/clearance.csv) · [2.5 m/s](https://github.com/cccjj55/mujoco-omp-rollout/blob/main/docs/clearance_fast.csv) |
| [Pendulum integration](https://github.com/cccjj55/sim-dt-pareto) | Compares four timesteps at 201 shared timestamps. The 5 ms step was the fastest within a 1 mm position RMSE budget. | [Time and error](https://github.com/cccjj55/sim-dt-pareto/blob/main/docs/accuracy.png) · [CSV](https://github.com/cccjj55/sim-dt-pareto/blob/main/results/accuracy.csv) |

## Numerical methods and GPU computing

| Project | Implementation and result | Data and tests |
| --- | --- | --- |
| [Heat source placement](https://github.com/cccjj55/fem-diffusion-cuda) | Assembles triangular P1 elements and checks CUDA CG residuals independently. Equal-power sources run on two materials and two meshes. | [Temperature rise](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/plate.png) · [Eight cases](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/plate.csv) |
| [2.5D chiplet package](https://github.com/cccjj55/chiplet-signoff-cuda) | Solves heat and voltage drop separately on a synthetic layout. Compares 16,384 samples per field and locates overlap in the highest 1%. | [Overlap](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/docs/hotspots.png) · [Coordinates](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/results/hotspots_512.json) |
| [CUDA kernels and decoding](https://github.com/cccjj55/cuda-omp-roofline) | Fixes missing GEMM edge tiles. A separate 75,321-parameter PyTorch Transformer benchmark uses eight input and eight output tokens at batch sizes 1, 2 and 4. | [Coverage](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/gemm_coverage.png) · [Inference](https://github.com/cccjj55/cuda-omp-roofline/tree/main/inference) |
| [MPI plate cooling](https://github.com/cccjj55/jacobi-halo-mpi) | Fixes all four boundaries and resets each trial. Pointwise checks against a discrete solution catch offsetting errors in both halo modes. | [Snapshots](https://github.com/cccjj55/jacobi-halo-mpi/blob/main/docs/plate.png) · [MPI tests](https://github.com/cccjj55/jacobi-halo-mpi/actions) |

## Experiment tools and discrete-event simulation

| Project | Implementation and result | Data and tests |
| --- | --- | --- |
| [Benchmark records](https://github.com/cccjj55/sim-claims-ledger) | Builds tables from YAML, distinguishes upstream reports from local measurements and checks sources and artifacts. | [Sources](https://github.com/cccjj55/sim-claims-ledger/blob/main/docs/claims_overview.svg) · [Ten records](https://github.com/cccjj55/sim-claims-ledger/blob/main/data/claims.yaml) |
| [Command benchmarks](https://github.com/cccjj55/dsh-plugin-bench) | Excludes timed-out commands from the baseline even when every run stops at the same time. | [Decisions](https://github.com/cccjj55/dsh-plugin-bench/blob/main/docs/verdicts.svg) · [Fixtures](https://github.com/cccjj55/dsh-plugin-bench/blob/main/docs/verdicts.json) |
| [WSL execution](https://github.com/cccjj55/dsh-plugin-wsl) | Separates stdout, stderr and exit status. A synthetic 4,096-character log tests truncation and error reporting. | [Replay](https://github.com/cccjj55/dsh-plugin-wsl/blob/main/docs/replay.svg) · [Script](https://github.com/cccjj55/dsh-plugin-wsl/blob/main/test/demo-report.mjs) |
| [Airport fleet simulation](cases/fleet) | SimPy and Mesa model three sites. A separate audit verifies counts, weights and completion rates across 180 tasks. | [Sites](cases/fleet/docs/completion.png) · [Counts](cases/fleet/docs/counts.csv) |

The routing and airport cases include standalone reproductions and links to the archived repositories. Robotics results use simulations or synthetic data. The thermal and chiplet cases compare numerical methods. Each project documents its inputs and measurement limits.
