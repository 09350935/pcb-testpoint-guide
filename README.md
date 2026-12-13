# PCB 测点标注助手

#嘉立创EDA AI生态热身赛

把测量任务变成能照着操作的 PCB 标注图。对地电压和器件两端压降分别明确参考端，再核对位号、焊盘号、网络与同版底图。旧标注引擎来自 [easyeda-hardware-workflow](https://github.com/09350935/easyeda-hardware-workflow/tree/53d682c)，本参赛整理新增任务入口、公开示意板、三个复现案例与验收记录。

## 复现

安装 Python 3.11 或以上版本，在仓库根目录运行：

    python -m pip install Pillow
    python example.py all

| 案例 | 单独运行命令 | 预期结果 |
| --- | --- | --- |
| 对地电压 | python example.py ground | 输出 results/ground/annotated.png，红 R1-1，黑 TP1-1（GND） |
| 取样电阻两端压降 | python example.py differential | 输出 results/differential/annotated.png，红 R1-1，黑 R1-2 |
| 错误网络 | python example.py wrong-net | 输出网络不匹配，目录中无 annotated.png |

Agent 入口见 [SKILL.md](SKILL.md)。工作目录切到本仓库后，可把“用 PCB 测点标注助手，标出示意板 R1 两端压降的红黑表笔位置，并打开结果图”发给 Codex。执行入口为案例表中的命令。

## 目标验收表

| 项目目标 | 证据 | 状态 |
| --- | --- | --- |
| 对地与差分测量配图 | 两个正常案例实际运行并生成 PNG | 已完成 |
| 焊盘号及网络校验 | 错误网络案例拒绝出图 | 已完成 |
| 演示和实测证据 | R107 为历史首板例，24.0 mV 对应该次测量。公开示意板用于软件复现 | 已完成 |
| 直接读取嘉立创原生工程 | 本参赛包接收已核对的板图和几何，原生工程自动提取尚未完成验证 | 待验证 |

仓库只包含原创示意数据、参赛说明和自有脚本。

[Codex 模型运行记录](MODEL-VERIFICATION.md) · [项目演示](https://09350935.github.io/pcb-testpoint-guide/)
