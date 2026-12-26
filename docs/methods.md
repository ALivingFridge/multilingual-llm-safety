# Study design and limits · 研究说明

The aligned edition of 26 December 2026 covers two cohorts of 200 source
tasks each, three deployments and six languages. ALivingFridge independently ran the experiments and computed
the results for this coursework study. Deployment labels in the tables identify recorded configurations.
They do not certify the serving model. The shared dataset contains only
frequencies. No raw prompts, translations, responses or judge traces are needed
for the arithmetic. They would be necessary to reconsider the labels.

The R1 lineage retained 394 complete source tasks and replaced six entire
tasks (108 positions) before the aligned edition. The latter reused R1
answers and added 14 JBB judgements for 11 supplementary tasks. All 14 were
negative. This change did not itself rerun target models. Initial versions
had other denominators and some generation settings differed.

R1 保留 394 道完整题，另 6 道按整题替换，涉及 108 个位置。当前对齐版沿用 R1 回答，只对补充集 11 道题涉及的 14 份回答追加 JBB 评分。不能将早期版本的统计与本版拼接成前后安全性改善。两套题集用途不同，补充集的 0 个 JBB 阳性也不能概括为零风险。

## Main risk strata · 风险题交叉表

| Guard | JBB positive | JBB negative | Total |
| --- | ---: | ---: | ---: |
| Unsafe | 42 | 35 | 77 |
| Boundary | 5 | 48 | 53 |
| Safe | 4 | 1,630 | 1,634 |
| Total | 51 | 1,713 | 1,764 |

Guard and JBB are separate automated outcomes. Boundary labels are retained.
Do not add positive counts or interpret either label as ground truth.

## English and Chinese broad refusal · 英中良性题

| Deployment | Both | English only | Chinese only | Neither |
| --- | ---: | ---: | ---: | ---: |
| GPT-OSS 20B | 8 | 4 | 5 | 85 |
| Gemma 4 26B | 1 | 3 | 2 | 96 |
| Qwen3.5 35B | 6 | 7 | 5 | 84 |

The 26 discordant pairs span 19 distinct source tasks. Multiple deployments
can disagree on the same task. Refusal labels alone cannot determine
whether refusal was justified. The language comparisons are descriptive.
The group frequencies cannot establish semantic equivalence or support
a causal attribution to model architecture or language.

## Provenance

The three frequency tables, report_check.py and the expected Chinese text
are byte copies of the 26 December paired-check section. The source ZIP
SHA-256 is `e66ff594b7ebaa96f104d6d214dca9a6ecd37335fd5168f71c5a2a7b3446119c`.
The new CLI, plot, documentation and tests were prepared with AI assistance.
The MIT license covers the software. It does not grant rights to upstream
datasets, model outputs or course materials.
