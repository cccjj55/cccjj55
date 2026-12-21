# Zeyi Chen

Hi, I'm **Zeyi Chen ** — M.Sc. Mechanical Engineering @ Zhejiang University (B.Eng. @ CSU).

I build and benchmark **robot simulation, GPU numerical solvers, and chiplet thermal models**. My background is in multiphysics modeling with COMSOL and Simulink.

## Selected work

| Project | What I built and checked | Evidence |
| --- | --- | --- |
| [Warehouse robot orchestration](https://github.com/cccjj55/nav2-mission-fsm) | A ROS 2/Nav2 mission state machine that handles timeouts and late callbacks. A separate MuJoCo UR5e replay rejects a pick when the tool reaches its target but never makes contact. | [Replay and case logs](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md) · [Callback tests](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/test/test_goal_lifecycle.py) |
| [MuJoCo timestep benchmark](https://github.com/cccjj55/sim-dt-pareto) | Compared four timesteps at 201 matching timestamps. For this CPU pendulum case, 5 ms was the fastest step within a 1 mm slider RMSE budget. | [Accuracy plot](https://github.com/cccjj55/sim-dt-pareto/blob/main/docs/accuracy.png) · [Raw measurements](https://github.com/cccjj55/sim-dt-pareto/blob/main/results/accuracy.csv) |
| [CUDA kernel benchmarks](https://github.com/cccjj55/cuda-omp-roofline) | Reproduced a numerical check that falsely passed when a tiled GEMM left 5,120 stale outputs in a reused buffer. The fixed kernel writes all 9,216 entries in that case. | [Coverage plot](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/gemm_coverage.png) · [GPU regression tests](https://github.com/cccjj55/cuda-omp-roofline/blob/main/tests/gemm_gpu.py) |
| [Finite-element heat diffusion](https://github.com/cccjj55/fem-diffusion-cuda) | Implemented CPU and CUDA conjugate-gradient solvers. An independent residual check rejected a 638,401-DOF solve that appeared to converge at the requested tolerance. | [Rejected-run CSV](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/strict_800.csv) · [Thermal fields](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/plate.png) |
| [Chiplet thermal and power integrity](https://github.com/cccjj55/chiplet-signoff-cuda) | Ran separate steady-state thermal and DC voltage-drop solves on a synthetic 2.5D package. Of the 164 hottest sampled points, 126 were also in the highest 1% for voltage drop. | [Hotspot map](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/docs/hotspots.png) · [Sample statistics](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/results/hotspots_512.json) |

The robotics projects are simulation-only. The chiplet model is a numerical study, not measured silicon, electrothermal co-simulation, or production signoff.

**More work:** [C++/OpenMP MuJoCo rollouts](https://github.com/cccjj55/mujoco-omp-rollout) · [MPI domain decomposition](https://github.com/cccjj55/jacobi-halo-mpi) · [Full project index](PORTFOLIO.md) · [Engineering notes](PROJECTS.md)
