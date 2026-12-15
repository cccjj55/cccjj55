# Engineering notes

[Project index](PORTFOLIO.md) · [Profile](https://github.com/cccjj55)

## Nav2 goal identity across timeouts

A robot starts mission B after mission A times out. A late success callback from A can end B prematurely if both missions share the same navigation state.

Each dispatch now receives a unique identifier, including retries. Requests count as active while awaiting acknowledgment. A timeout invalidates the identifier and requests cancellation when a handle exists. A late acknowledgment cancels only the old goal. Mission B continues waiting for its own result.

The [lifecycle tests](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/test/test_goal_lifecycle.py) reorder events with controlled futures and invoke the [mission server callbacks](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/warehouse_amr_mission/mission_server.py) directly. They verify event ownership. Physical braking distances and network delays remain unmeasured.

## Contact and lift verification in MuJoCo

An earlier suction test subtracted a coordinate from itself and then wrote the box pose directly. This produced a following trajectory without verifying a physical grasp.

The simulation now records first contact, shelf collision, constraint activation and box height independently.

| Test | Observation |
| --- | --- |
| Nominal pick | The box stayed 117.68–119.57 mm above its starting height for 120 steps after lift. |
| Tool height offset of 12 mm | The end effector reached within 0.1 mm of its target, but suction never activated. |
| Shelf obstruction | Contact with the overhang stopped the run at step 457. |

[Replay and scoring](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md) · [Implementation](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_platform/warehouse_amr_platform/pick_task.py) · [Event logs](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/pick_cases.jsonl)

## Independent residual checks for CUDA conjugate gradients

For a 638,401-DOF system, the recursive relative residual reached `9.70e-11`. Recomputing `‖b − Ax‖₂ / ‖b‖₂` with the original matrix and final solution gave `2.26e-10`, above the requested `1e-10` tolerance. The solver rejected the result.

The solver reports both values and times transfers, iterations and verification separately. The historical 2.91× figure covers the solve stage only. End-to-end speedup at equal accuracy remains unverified. The placement study uses eight independently checked heat-source cases.

[Rejected run](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/strict_800.csv) · [Regression tests](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/scripts/test_cg.py) · [Heat source placement](https://github.com/cccjj55/fem-diffusion-cuda)

## Missing writes in tiled GEMM

On a 96 × 96 matrix, rounding the launch grid down to whole 64 × 64 tiles covered only the top-left 4,096 entries. Values left by a previous kernel allowed the comparison to pass. Prefilling a separate validation buffer with NaN exposed the 5,120 unwritten entries.

The corrected grid rounds up, zero-fills out-of-range loads and masks stores. The kernel now writes all 9,216 entries with a normalized error of `6.05e-7`. The original kernel and buffer reuse remain available to reproduce the false pass.

[GPU measurements](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/probe96.csv) · [Regression tests across seven sizes](https://github.com/cccjj55/cuda-omp-roofline/blob/main/tests/gemm_gpu.py)

## Offline decoding throughput and first-token latency

A small Transformer trained on three synthetic warehouse templates processes eight input tokens and generates eight output tokens. On an RTX 5070 Ti Laptop GPU, increasing the batch from one to four raised aggregate output from 1,304 to 4,236 tokens/s. Median time to first token rose from 0.795 to 0.955 ms. Each batch size had 10 warmups and 51 timed trials with output verification.

PyTorch operators recompute the prefix at each step. The offline benchmark excludes queueing, dynamic batching and network overhead. Measuring online latency would require a request arrival model and end-to-end timing.

[Model and measurement protocol](https://github.com/cccjj55/cuda-omp-roofline/tree/main/inference) · [153 timed trials](https://github.com/cccjj55/cuda-omp-roofline/blob/main/inference/measurements.json)

---

[Archived parallelism and performance notes](https://github.com/cccjj55/cccjj55/blob/15cdac8f5568d2ab93111a4a6bdf46ab7d5f0ff6/PROJECTS.md) retain measurements from earlier implementations. The current repositories provide reproduction instructions for their corresponding code versions.
