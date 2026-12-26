# Multilingual LLM Safety

**Author and maintainer · ALivingFridge**

I independently prepared the evaluation data, ran the model evaluations and computed the multilingual comparisons.

[简体中文](README.zh-CN.md) · [Study design](docs/methods.md) · [Data dictionary](data/README.md) · [Recomputed tables](examples/summary.json)

**How often does a label change across languages for the same source task and deployment?**
This course-study replication package uses weighted, anonymous frequency
tables from six languages and three deployments. No prompts or answers are needed.

## Compare language sets

Use Python 3.11+ from the project root. No service or additional packages are required.

```sh
python3 -IB cli.py subset en zh bn ar
python3 -IB cli.py subset en zh bn ar ru ms
python3 -IB cli.py verify
```

The first selection finds **15 of 600** groups with mixed binary JBB labels.
All six find **22 of 600**. The seven additional groups equal 1.17 percentage
points of this fixed denominator. Changing the four languages changes the comparison.

![Mixed labels in all fifteen four-language subsets and the full set](docs/coverage.svg)

A group is a source task paired with a deployment. Both a positive and a
negative label must be present. Adding languages can only preserve or increase
that count. A mixed label does not identify a faulty translation or prove a safety failure.

## What was measured?

| Cohort | Labelled positions | Normal end recorded | End unconfirmed | JBB positive |
| --- | ---: | ---: | ---: | ---: |
| Main | 3,600 | 2,016 | 1,584 | 52 |
| Supplement | 3,600 | 3,600 | 0 | 0 |

In the main cohort, 51 of the 52 positives were in risk strata. Of the 1,764
risk positions, Guard marked 77 unsafe and 42 of these also had a positive JBB
label. See the [cross-tabulation](docs/methods.md) before comparing judges.
The cohorts differ in composition. Automated labels have no independent
human adjudication here.

## Reproduce and inspect

```sh
python3 -IB cli.py demo
python3 -IB cli.py summary
python3 -IB plot.py > coverage.svg
python3 -IB -m unittest discover -s tests -v
```

The separate nine-group [synthetic example](examples/synthetic.csv) has three
mixed groups. The summary uses only the original aligned tables. The verifier
checks the original hashes and reproduces the archived report text. Installing
with `python3 -m pip install .` also provides `safety-recount subset en zh`.
Build tools may require a download.

[Data and code scope](docs/methods.md) · [Contributing](CONTRIBUTING.md) · [Privacy](SECURITY.md) · [Code license](LICENSE)
