# 多机场离散事件仿真 · Fleet simulation

**同样一份三站点报表，为什么能算出 76.11% 和 66.67% 两个完成率？** A、B、C 三站各承担 90、60、30 个任务。逐站完成率取平均会让 30 个任务的小站和 90 个任务的大站权重相同。按任务汇总，完成了 120/180，得到 **66.67%**。

![三站点的模拟任务量和完成数，灰色部分为未完成任务](docs/completion.png)

[汇总计数](docs/counts.csv) · [独立校验脚本](audit_summary.py) · [多站点引擎](https://github.com/cccjj55/fleet-sim-multiairport/blob/5893b383a23e5d3dcdfda17ba26fd571f6c16e48/fleet_sim_multiairport.py) · [仿真入口](https://github.com/cccjj55/fleet-sim-multiairport/blob/5893b383a23e5d3dcdfda17ba26fd571f6c16e48/fleet_sim_multiairport_main.py)

我用 SimPy 推进事件，用 Mesa 表达决策主体，按站点记录结果，最后用独立脚本重算完成率。脚本检查站点是否重复、完成数与失败数能否对上任务量、总计与各站原始记录能否对上，以及比例的舍入误差。缺少结果的任务不会被默认为成功。

## 用已保存的计数复算

在此目录运行以下命令，可以核对 66.67% 与 76.11% 的差别并重建图表。CSV 只保存完成数和总数，完整的一致性检查需要下方的原始报表。

```bash
python -m pip install matplotlib openpyxl
python audit_summary.py docs/counts.csv --out results
```

## 从头运行仿真

[原仿真仓库](https://github.com/cccjj55/fleet-sim-multiairport)保留归档状态。本目录提供独立核验脚本和本次采样结果。示例已在 Python 3.12 上验证，默认工作簿、种子参数 42、跨站模式 `none`。

```bash
git clone https://github.com/cccjj55/cccjj55.git
git clone https://github.com/cccjj55/fleet-sim-multiairport.git
cd fleet-sim-multiairport
git checkout 5893b383a23e5d3dcdfda17ba26fd571f6c16e48
python -m pip install mesa==2.1.5 simpy==4.1.2 numpy pandas matplotlib openpyxl
python fleet_sim_multiairport_main.py
python ../cccjj55/cases/fleet/audit_summary.py sim_outputs/multi_run_YYYYMMDD_HHMMSS/global_summary.xlsx
```

最后一条命令使用本次输出的实际目录名。运行会写入 `docs/counts.csv` 和 `docs/completion.png`，可用 `--out` 指向其他目录。

这是单次合成负载的统计校验。76.11% 回答“典型站点的平均完成率”，66.67% 回答“从全部任务中均匀抽一条，已完成的比例”。本例没有评估跨站策略或强化学习收益。
