# 故障复现笔记 · Engineering notes

[项目索引](PORTFOLIO.md) · [返回主页](https://github.com/cccjj55)

## 1　旧目标返回成功，下一张出库单会提前结束吗？

仓库 A 的导航动作超时，系统已经把车派往 B。此时 A 的成功回调才返回。回调里只检查当前状态，会把两次相同的“去拣选台”混在一起。

我给每次派发绑定独立标识，包括同一任务的重试。发出请求到收到确认之间也算在途。超时让旧标识失效，已经拿到句柄就请求取消，迟到的确认也只取消旧目标。新任务正常等待自己的结果。

[测试](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/test/test_goal_lifecycle.py)用可控 Future 重排时序，直接调用[任务服务器回调](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_mission/warehouse_amr_mission/mission_server.py)。这个测试验证事件归属，不测真实底盘制动距离或网络延迟。

## 2　到位、接触、提起是三个独立条件

旧版吸盘位置误差取了同一坐标之差，后续还直接改写箱体位姿。这样得到的跟随轨迹不能验证抓取。

我在 MuJoCo 中分别记录首次接触、货架碰撞、约束激活和箱体高度。拿正常工况对照，给工具增加 12 mm 高度偏置时，即便机械臂末端到目标的误差只有 0.1 mm，也没有触发吸附。另一个工况在第 457 步遇到悬挑板并停止。正常提起后连续观察 120 步，箱体抬升保持在 117.68–119.57 mm。

[动图与判分](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/GRASP_REPORT.md) · [实现](https://github.com/cccjj55/nav2-mission-fsm/blob/master/warehouse_amr_platform/warehouse_amr_platform/pick_task.py) · [原始记录](https://github.com/cccjj55/nav2-mission-fsm/blob/master/docs/pick_cases.jsonl)

## 3　残差达标了，为什么拒绝保存求解结果？

对 638,401 个自由度的线性系统，CUDA CG 的递推相对残差为 `9.70e-11`。用原始矩阵和最终解重新计算 `‖b − Ax‖₂ / ‖b‖₂`，得到 `2.26e-10`。以 `1e-10` 为阈值，两者的判定相反。

我让求解器输出递推值与重算值，并把传输、迭代、校验分别计时。历史上 2.91× 的数字只比较求解段，未证实同精度端到端加速。实际布局比较采用独立验算后的 8 个固定热源工况。

[失败 CSV](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/docs/strict_800.csv) · [边界测试](https://github.com/cccjj55/fem-diffusion-cuda/blob/main/scripts/test_cg.py) · [热源布局](https://github.com/cccjj55/fem-diffusion-cuda)

## 4　输出缓冲区里有正确答案，能说明当前核算对了吗？

96 阶矩阵采用 64 阶分块，旧网格向下取整，只覆盖左上角的 4,096 个位置。此前运行的核恰好填满了输出，逐项比较仍然通过。把独立校验轮的输出预填为 NaN 后，剩下 5,120 个位置立刻暴露出来。

修正网格大小，对越界加载补零、写回加边界保护。修复后 9,216 个位置都有新输出，归一化误差为 `6.05e-7`。同时保留旧核和旧缓冲区复用方式，作为能重现假通过的对照。

[GPU 记录](https://github.com/cccjj55/cuda-omp-roofline/blob/main/docs/probe96.csv) · [七档尺寸回归](https://github.com/cccjj55/cuda-omp-roofline/blob/main/tests/gemm_gpu.py)

## 5　吞吐量提高时，单条请求要等多久？

用三种合成仓储事件模板训练一个小型 Transformer，固定 8 个输入和 8 个输出 token。RTX 5070 Ti Laptop 上，离线 batch 从 1 增至 4，输出吞吐从 1,304 提高到 4,236 token/s，首 token 耗时中位数从 0.795 增至 0.955 ms。每档预热 10 次再计时 51 次，逐次核对输出。

这个实验用 PyTorch 内置算子，每步重新计算前缀。没有模拟服务排队、动态组批或网络开销。想评估在线延迟，需要重新定义请求到达过程和端到端计时边界。

[模型与测量方法](https://github.com/cccjj55/cuda-omp-roofline/tree/main/inference) · [153 次计时](https://github.com/cccjj55/cuda-omp-roofline/blob/main/inference/measurements.json)

---

[历史版本的并行与性能笔记](https://github.com/cccjj55/cccjj55/blob/15cdac8f5568d2ab93111a4a6bdf46ab7d5f0ff6/PROJECTS.md)保留了旧版实现的对照数字。复现当前结果时，请使用各仓库中与代码配套的实验说明。
