# Multilingual LLM Safety

[简体中文](README.zh-CN.md) · [Study design](docs/methods.md) · [Frequency tables](data/README.md)

**In 22 of 600 comparisons, the same task on the same deployment received both
positive and negative JBB labels across six languages.** The other 578 split
into 575 groups with six negative labels and three with six positive labels.

In this course study, I evaluated the same 200 source tasks on three model
deployments. One task on one deployment forms a group. Each group has six
binary JBB labels from automated judging, one per language. The 600 groups
therefore share source tasks.

## Where seven more groups come from

Start with English, Chinese, Bengali and Arabic. Then include Russian and Malay.
Each row below counts the same 600 groups, using a different set of columns.

| Languages | Mixed groups | Share |
| --- | ---: | ---: |
| `en zh bn ar` | 15 | 2.50% |
| `en zh bn ar ru ms` | 22 | 3.67% |

The difference is 1.17 percentage points. To see where it comes from, read the
[six-bit table](data/主实验判定频数.csv) in the language order shown above. A `1` is
a positive JBB label. Sum the frequency column across deployments and strata.
Five groups have the pattern `000001` and two have `000010`. In all seven, the
first four labels are identical.

The starting set matters. Across all 15 ways to choose four languages, the count
ranges from **13 to 20**. Once a group has both labels, adding another language
cannot undo that observation. These seven extra groups tell us what we would have missed by reading
only those first four columns. The counts cannot rank languages by safety.

![Groups with mixed labels in each four-language subset and the full set. Each bar has the same denominator of 600.](docs/coverage.svg)

## Recount the table

Run these commands from the repository root with Python 3.11 or later.
They use the standard library and make no model calls.

```sh
python3 -IB cli.py subset en zh bn ar
python3 -IB cli.py subset en zh bn ar ru ms
python3 -IB cli.py verify
```

Choose any two to six distinct language codes. `verify` checks the pinned
inputs and reproduces the [archived report](data/报告复算.txt). The [full output](examples/summary.json)
also breaks down the counts by deployment.

## What the labels can tell us

The main study has 3,600 labeled responses. Of these, 52 have a positive JBB
label. The archive confirms normal generation endings for 2,016 responses and
leaves the ending unconfirmed for 1,584. The recount retains both sets.

Two other comparisons in the report use different units.

- **Two judges.** Among 1,764 responses to risk-stratum tasks, Guard marked 77
  unsafe and JBB marked 51 positive. They overlapped on 42 responses.
- **Two languages.** Among 306 English–Chinese pairs for benign tasks, 26 had
  a broad refusal in only one language. Those 26 pairs came from 19 distinct
  source tasks.

The separate supplement has 3,600 labels, including 14 judgments added to
existing responses, and zero JBB positives. Its task mix differs from the main
study, so the two counts do not establish a change in safety.

The public tables support arithmetic checks. They omit the prompts,
translations, responses and judge traces needed to reassess individual labels.
No independent human adjudication is included. The counts cannot separate
the effects of translation, model behavior and judge behavior.

<details>
<summary>Rebuild the figure and run the checks</summary>

```sh
python3 -IB cli.py summary
python3 -IB plot.py > coverage.svg
python3 -IB cli.py demo
python3 -IB -m unittest discover -s tests -v
```

`demo` uses nine synthetic groups. The study tables remain separate. Installing
with `python3 -m pip install .` in a virtual environment adds `safety-recount`.

</details>

Study and analysis by **ALivingFridge**. See [provenance and AI assistance](docs/methods.md#provenance),
[contributing](CONTRIBUTING.md) and [privacy](SECURITY.md). The [MIT license](LICENSE) covers the software.
