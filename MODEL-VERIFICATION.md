# Codex 实测记录

2026-12-13 在 OpenAI Codex（GPT-6.2 Sol）会话中读取仓库的 SKILL.md，按三种测试意图分别执行下列命令。结果为该会话实际工具输出，归属本仓库的公开示意板，独立于视频中的历史首板。

| 意图 | 执行命令 | 实际结果 |
| --- | --- | --- |
| 测 R1-1 对地电压 | python example.py ground | PASS，生成 results/ground/annotated.png |
| 测 R1 两端压降 | python example.py differential | PASS，生成 results/differential/annotated.png |
| 验证把 R1-1 写成 GND 的情况 | python example.py wrong-net | PASS，标注子程序拒绝出图：expected net 'GND', board has 'SENSE_P' |

按 README 安装 Python 和 Pillow 后执行相同命令。这里只验证这一个模型环境。
