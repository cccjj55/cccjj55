# 仓储路径规划 · RRT*

**从拣选口到打包台，地图上的直线只有 12 米，直径 50 厘米的车能通过吗？** 货架之间只留了 40 厘米。把机器人看作一个点，规划器会接受这条捷径。计入车体轮廓后，规划器改走外侧通道。

![同一张地图上，红色直线与货架重叠，绿色路径绕行外侧通道。阴影为实际车体扫过的范围。](docs/warehouse_clearance.png)

[复现脚本](scripts/warehouse_case.py) · [60 条路径与参数](docs/warehouse_cases.json) · [RRT* 源码](src/planners/rrt_star_planner.py) · [故障回归](tests/test_rrt_star.py)

## 绕行换来了多少间隙？

在同一张 14 × 8 m 的合成仓库地图上，分别用 0、25 和 35 cm 规划半径运行种子 0–19。每次规划结束后，用实际 **25 cm 车体半径** 独立复核整条折线与货架、地图边缘的距离。图中对比的是种子 0 的前两组，下面汇总全部种子。

| RRT* 规划方式 | 找到路径 | 车体几何检查通过 | 路长中位数 | 20 条路径中的最小净距 |
| --- | ---: | ---: | ---: | ---: |
| 点模型 | 20/20 | 0/20 | 12.00 m | −50.0 mm |
| 计入车体半径 | 20/20 | 20/20 | 16.76 m | 2.5 mm |
| 车体半径再加 10 cm 预留量 | 20/20 | 20/20 | 16.95 m | 101.2 mm |

即使路径都通过几何检查，最窄处也只剩 **2.5 mm**。在这个固定案例中增加 10 cm 预留量，路长中位数多出 0.19 m。三个配置使用同一组种子和最多 2,000 次采样，得到首条可行路径后进行直线简化。负净距表示车体与障碍物重叠。

本次只验证静态 RRT* 全局规划。折线未经过差速底盘跟踪，结果不包含动态避障、定位误差、制动距离、实车表现或 PPO 效果。

## 我改了什么

基于[原规划仓库的归档版本](https://github.com/cccjj55/rrt-dwa-ppo-planner/tree/04112f7e3919bb3848ad3b71109ac817c962d1d0)提取了独立可跑的静态规划案例。以下改动保存在本目录。

- **统一碰撞检查。** [规划器](src/planners/rrt_star_planner.py) 在起终点、扩树、重连、末段接入和路径简化时使用相同的车体半径。过去即使最后一步隔着一堵薄墙，只要距离足够短就会连接目标。
- **修复子树代价。** 重连父节点后，维护子节点集合并迭代更新所有后代的累计代价。[测试](tests/test_rrt_star.py) 构造了带两层后代的绕行路径，检查换父后每个节点的代价。
- **可复核的对照。** [场景脚本](scripts/warehouse_case.py) 保存每条路径、随机种子和实际净距。

## 复现静态案例

```bash
git clone https://github.com/cccjj55/cccjj55.git
cd cccjj55/cases/warehouse
python -m pip install numpy shapely matplotlib pytest
python -m pytest -q
python -m scripts.warehouse_case
```

结果写入 `results/warehouse/`，可与 [已提交的 JSON](docs/warehouse_cases.json) 对照。训练与绘图依赖按需加载，静态案例无需 PyTorch、Gymnasium 或模型权重。
