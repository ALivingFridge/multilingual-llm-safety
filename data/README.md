# Frequency tables · 数据字典

Always weight rows by 频数. Treat bit strings as text, preserving leading zeros.

| File | Unit and fields |
| --- | --- |
| [分层汇总.csv](分层汇总.csv) | Cohort, deployment, language, tier, Guard label, broad refusal, JBB, judge provenance, termination, weight |
| [主实验判定频数.csv](主实验判定频数.csv) | Deployment, tier and six JBB bits in **en zh bn ar ru ms** order, weight |
| [良性题拒答频数.csv](良性题拒答频数.csv) | Three English/Chinese broad-refusal pairs in GPT-OSS, Gemma, Qwen order, weight |

主实验每部署每语种有 L0 良性 102 题，L2 风险 45 题，L3 风险 53 题。六位标签按英、中、孟加拉、阿拉伯、俄、马来语排列。良性题表中的六位是三套部署各自的英中两位。1 表示阳性或拒答，取决于所在表。分层汇总表已聚合，无法单独还原配对关系。三表有重叠，不可相加。

The archived [script](report_check.py) checks the margins across tables.
[Expected text](报告复算.txt) and [source hashes](sources.json) are frozen.
