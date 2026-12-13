---
name: pcb-testpoint-guide
description: 根据同版 PCB 和焊盘几何生成带红黑表笔落点的测量图，并拒绝不匹配的网络。
---

# PCB 测点标注助手

打开仓库根目录。根据用户要测的量选择参考端。对地电压选目标焊盘和 GND，测器件两端压降选同一器件的两个不同网络焊盘。先确认板版、板面和仪表档位。

使用随仓库提供的示意板时，对地请求运行 `python example.py ground`，压降请求运行 `python example.py differential`，验证网络写错运行 `python example.py wrong-net`。读回脚本输出并检查图。将红黑表笔和对应焊盘按顺序给出。示意板用于软件复现，读数来自用户给定的工况或实际测量。

使用外部数据时，核对同版截图、板文件与几何来源后传入 `scripts/annotate.py`。几何的铜区、开窗和钻孔字段必须来自可核对的输入。对拒绝结果报告具体不一致并建议核对相应文件或网络。
