Hi, I'm **Zeyi Chen**, a mechanical engineering master's student at Zhejiang University (B.Eng., CSU).

I build tools for **robot simulation and evaluation**. My current work focuses on replaying control sequences in MuJoCo, checking numerical agreement and measuring how much time a batch takes.

My background includes multiphysics modeling of PEM electrolyzers in COMSOL and Simulink, three Q1 papers including a first-author paper in *IJHE*, two granted patents and Formula-style vehicle integration.

### Robot simulation infrastructure

- [mujoco-omp-rollout](https://github.com/cccjj55/mujoco-omp-rollout) — Batched UR5e control replay in C++ and Python. A four-worker pool ran 32 trajectories in 13.10 ms on an i7-14650HX, with final positions checked against serial MuJoCo. ![v](https://img.shields.io/github/v/release/cccjj55/mujoco-omp-rollout?display_name=tag&style=flat&color=0f766e)
- [nav2-mission-fsm](https://github.com/cccjj55/nav2-mission-fsm) — ROS 2 mission control with late-callback handling, UR5e pickup tests and a warehouse traffic simulator. ![v](https://img.shields.io/github/v/release/cccjj55/nav2-mission-fsm?display_name=tag&style=flat&color=0f766e)
- [sim-dt-pareto](https://github.com/cccjj55/sim-dt-pareto) — MuJoCo timestep selection using trajectory error and runtime at 201 aligned sample times. ![v](https://img.shields.io/github/v/release/cccjj55/sim-dt-pareto?display_name=tag&style=flat&color=0f766e)
- [lerobot-qc-pipeline](https://github.com/cccjj55/lerobot-qc-pipeline) — Recording gap detection, resampling and action checks for robot demonstrations. ![v](https://img.shields.io/github/v/release/cccjj55/lerobot-qc-pipeline?display_name=tag&style=flat&color=0f766e)
- [servo-frame-probe](https://github.com/cccjj55/servo-frame-probe) — Frame validation and jitter analysis for servo communication logs. ![v](https://img.shields.io/github/v/release/cccjj55/servo-frame-probe?display_name=tag&style=flat&color=0f766e)
- [sim-claims-ledger](https://github.com/cccjj55/sim-claims-ledger) — Simulation and solver benchmarks with hardware, sources and reproducible measurements. ![v](https://img.shields.io/github/v/release/cccjj55/sim-claims-ledger?display_name=tag&style=flat&color=0f766e)

### HPC and numerical simulation

- [chiplet-signoff-cuda](https://github.com/cccjj55/chiplet-signoff-cuda) — Thermal and voltage drop solvers for 2.5D chiplet layouts. ![v](https://img.shields.io/github/v/release/cccjj55/chiplet-signoff-cuda?display_name=tag&style=flat&color=0f766e)
- [cuda-omp-roofline](https://github.com/cccjj55/cuda-omp-roofline) — CUDA kernels, CPU references and roofline analysis. ![v](https://img.shields.io/github/v/release/cccjj55/cuda-omp-roofline?display_name=tag&style=flat&color=0f766e)
- [fem-diffusion-cuda](https://github.com/cccjj55/fem-diffusion-cuda) — Finite element assembly and conjugate gradient solvers on CPU and GPU. ![v](https://img.shields.io/github/v/release/cccjj55/fem-diffusion-cuda?display_name=tag&style=flat&color=0f766e)
- [jacobi-halo-mpi](https://github.com/cccjj55/jacobi-halo-mpi) — Blocking and nonblocking MPI halo exchange for heat diffusion. ![v](https://img.shields.io/github/v/release/cccjj55/jacobi-halo-mpi?display_name=tag&style=flat&color=0f766e)

### Developer tools

- [dsh-plugin-bench](https://github.com/cccjj55/dsh-plugin-bench) — Repeated command timings with regression reports. ![v](https://img.shields.io/github/v/release/cccjj55/dsh-plugin-bench?display_name=tag&style=flat&color=0f766e)
- [dsh-plugin-wsl](https://github.com/cccjj55/dsh-plugin-wsl) — Run Linux commands from Windows and capture separate output streams. ![v](https://img.shields.io/github/v/release/cccjj55/dsh-plugin-wsl?display_name=tag&style=flat&color=0f766e)

[Project index](https://github.com/cccjj55/cccjj55/blob/main/PORTFOLIO.md) · [Engineering notes](https://github.com/cccjj55/cccjj55/blob/main/PROJECTS.md)
