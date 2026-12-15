# 14 个项目 · Project index

[返回主页](https://github.com/cccjj55) · [故障复现笔记](PROJECTS.md)

## 机器人软件与仿真

| 项目与场景 | 我的实现 | 演示与数据 |
| --- | --- | --- |
| [仓储机器人出库](https://github.com/cccjj55/nav2-mission-fsm) | 隔离 ROS 2 / Nav2 过期回调。独立用 MuJoCo 接触和保持高度判断提箱是否成功。 | [三路回放](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md) · [JSONL](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/pick_cases.jsonl) |
| [货架间的路径规划](cases/warehouse) | 把车体半径用于 RRT* 末段连线和简化。静态地图上，对三档预留量逐条复核几何间隙。 | [路线图](cases/warehouse/docs/warehouse_clearance.png) · [60 条路径](cases/warehouse/docs/warehouse_cases.json) |
| [伺服通信回放](https://github.com/cccjj55/servo-frame-probe) | 分开检查 CRC 和序号连续性。合成回放中 8 帧校验通过，序号 2 仍然缺失。 | [时序图](https://github.com/cccjj55/servo-frame-probe/blob/main/docs/link_audit.png) · [逐帧判定](https://github.com/cccjj55/servo-frame-probe/blob/main/docs/link_audit.json) |
| [机器人示教质检](https://github.com/cccjj55/lerobot-qc-pipeline) | 先按长间隔切段，再在段内重采样。600 帧合成日志中产生 599 个采样点，其中 12 个需要复核。 | [异常位置](https://github.com/cccjj55/lerobot-qc-pipeline/blob/main/reports/episode_audit.png) · [标记清单](https://github.com/cccjj55/lerobot-qc-pipeline/blob/main/reports/flags.json) |
| [分拣拨杆回位](https://github.com/cccjj55/mujoco-omp-rollout) | 封装 C++17 / OpenMP 仿真池。正序和倒序运行 13 个初始角，终态分别核对串行解。 | [回位角](https://github.com/cccjj55/mujoco-omp-rollout/blob/main/docs/return_spring.png) · [CSV](https://github.com/cccjj55/mujoco-omp-rollout/blob/main/docs/return_spring.csv) |
| [倒立摆步长选择](https://github.com/cccjj55/sim-dt-pareto) | 对齐 201 个采样时刻。4 档步长中，5 ms 在 1 mm 位置误差预算下耗时最短。 | [耗时与误差](https://github.com/cccjj55/sim-dt-pareto/blob/main/docs/accuracy.png) · [CSV](https://github.com/cccjj55/sim-dt-pareto/blob/main/results/accuracy.csv) |

## 数值仿真、半导体与 GPU 计算

| 项目与场景 | 我的实现 | 演示与数据 |
| --- | --- | --- |
| [有限元热源布局](https://github.com/cccjj55/fem-diffusion-cuda) | 三角形 P1 单元装配，GPU 共轭梯度迭代和独立残差检查。控制热源总功率，对比两种材料与两档网格。 | [温升图](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/plate.png) · [8 个算例](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/plate.csv) |
| [2.5D 芯粒封装](https://github.com/cccjj55/chiplet-signoff-cuda) | 合成布局中对温度场和供电压降独立求解。两场各复核 16,384 个采样点，计算最高 1% 区域的交集。 | [重合图](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/docs/hotspots.png) · [坐标与阈值](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/results/hotspots_512.json) |
| [CUDA 算子与批量推理](https://github.com/cccjj55/cuda-omp-roofline) | 修复 GEMM 尾块漏写。另用 PyTorch 训练 75,321 参数的因果 Transformer，固定 8 入 8 出，测量离线 batch 1/2/4。 | [漏写示意](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/gemm_coverage.png) · [推理曲线与记录](https://github.com/cccjj55/cuda-omp-roofline/tree/main/inference) |
| [MPI 薄板冷却](https://github.com/cccjj55/jacobi-halo-mpi) | 固定四边温度，重置每轮起点。用离散解析解检验两种边界交换方式，拦截正负误差抵消。 | [演化图](https://github.com/cccjj55/jacobi-halo-mpi/blob/main/docs/plate.png) · [MPI 测试](https://github.com/cccjj55/jacobi-halo-mpi/actions) |

## 实验工具与离散事件仿真

| 项目与场景 | 我的实现 | 演示与数据 |
| --- | --- | --- |
| [仿真性能资料核验](https://github.com/cccjj55/sim-claims-ledger) | 从 YAML 生成证据表，区分原作者报告和本地测量，检查来源与产物。 | [分类图](https://github.com/cccjj55/sim-claims-ledger/blob/main/docs/claims_overview.svg) · [10 条记录](https://github.com/cccjj55/sim-claims-ledger/blob/main/data/claims.yaml) |
| [命令行性能回归](https://github.com/cccjj55/dsh-plugin-bench) | 拦截“每次都准时超时”的假稳定样本，防止进入性能基线。 | [对照图](https://github.com/cccjj55/dsh-plugin-bench/blob/main/docs/verdicts.svg) · [固定样本](https://github.com/cccjj55/dsh-plugin-bench/blob/main/docs/verdicts.json) |
| [Windows 调用 WSL](https://github.com/cccjj55/dsh-plugin-wsl) | 分离输出、错误和退出状态。用 4,096 字符的模拟日志验证截断和失败标记。 | [失败回放](https://github.com/cccjj55/dsh-plugin-wsl/blob/main/docs/replay.svg) · [运行脚本](https://github.com/cccjj55/dsh-plugin-wsl/blob/main/test/demo-report.mjs) |
| [多机场离散事件仿真](cases/fleet) | 用 SimPy 和 Mesa 模拟三个站点，独立校验 180 个任务的计数、权重和完成率。 | [站点图](cases/fleet/docs/completion.png) · [计数](cases/fleet/docs/counts.csv) |

路径规划和多机场项目在此保留独立复现实例，原仓库链接见各案例。机器人结果来自仿真或合成数据，热场和封装案例用于数值方法比较。演示范围与具体运行条件见各仓库。
