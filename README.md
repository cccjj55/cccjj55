# 陈泽一 · Zeyi Chen

浙江大学机械工程方向，杭州。做机器人仿真、有限元和 CUDA 性能优化。我的研究从 PEM 电解水多物理场建模起步，现在也给机器人任务和 GPU 求解器写自动化测试。

**[仓储机器人](https://github.com/cccjj55/nav2-mission-fsm)**　·　**[CAE 与封装仿真](https://github.com/cccjj55/chiplet-signoff-cuda)**　·　**[GPU 推理](https://github.com/cccjj55/cuda-omp-roofline/tree/main/inference)**　·　[全部 14 个项目](https://github.com/cccjj55/cccjj55/blob/main/PORTFOLIO.md)

### [机械臂到位了，箱子真的被提起来了吗？](https://github.com/cccjj55/nav2-mission-fsm)

[![MuJoCo 三路同步回放，左侧稳定抬起 119.6 mm，中间空抓，右侧碰架即停](assets/pick_replay.gif)](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md)

左边的箱子抬升了 **119.6 mm**。中间的吸盘只高了 **12 mm**，机械臂到位却没接触箱子。右边在碰到货架时停下。我用接触、碰撞和箱体位移判分，在 MuJoCo 中接触对齐后才启用理想吸附约束。

[三次运行记录](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/pick_cases.jsonl)　·　[Nav2 超时后，旧目标返回成功怎么办？](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/test/test_goal_lifecycle.py)

### 两个 GPU 实验 · CUDA & scientific computing

| [芯粒最热的位置，压降也最大吗？](https://github.com/cccjj55/chiplet-signoff-cuda) | [漏算一半，为什么测试还会通过？](https://github.com/cccjj55/cuda-omp-roofline) |
| --- | --- |
| [![合成芯粒布局的温度、压降与重叠区域](assets/hotspots.png)](https://github.com/cccjj55/chiplet-signoff-cuda) | [![96 阶矩阵乘的旧输出、缺失检测和修复结果](assets/gemm_coverage.png)](https://github.com/cccjj55/cuda-omp-roofline) |
| 我用 CUDA 分别求解温度和供电压降，再按坐标叠加。合成布局上，两组最极端的 164 个采样点中有 **126 个重合**。 | 上个核的结果遮住了 **5,120 个漏写位置**。我用 NaN 预填暴露问题，再修复边界分块，验证全部 9,216 个输出。 |
| [查看坐标与统计](https://github.com/cccjj55/chiplet-signoff-cuda/blob/main/results/hotspots_512.json) | [查看 GPU 对照](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/probe96.csv) |

### 更多可复现实验

- [有限元求解器](https://github.com/cccjj55/fem-diffusion-cuda)　同功率热源放在材料的哪一侧更凉？怎样发现残差超标？
- [MuJoCo 批量仿真](https://github.com/cccjj55/mujoco-omp-rollout)　用 C++ 和 OpenMP 并行检查分拣拨杆的 13 个释放角。
- [机器人示教数据](https://github.com/cccjj55/lerobot-qc-pipeline)　日志里空了 426.7 ms，如何避免插值编造动作？
- [仓储路径规划](https://github.com/cccjj55/cccjj55/tree/main/cases/warehouse)　直径 50 cm 的机器人，为什么会被规划进 40 cm 的缝？

[项目索引与原始数据](https://github.com/cccjj55/cccjj55/blob/main/PORTFOLIO.md)　·　[故障复现笔记](https://github.com/cccjj55/cccjj55/blob/main/PROJECTS.md)
