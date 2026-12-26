"""Recount multilingual labels from weighted tables without reading prompts."""
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
LANGS = ("en", "zh", "bn", "ar", "ru", "ms")
MODELS = ("GPT-OSS 20B", "Gemma 4 26B", "Qwen3.5 35B")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("Empty frequency table")
    seen = set()
    for row in rows:
        row["频数"] = int(row["频数"])
        key = tuple(v for k, v in row.items() if k != "频数")
        if key in seen or row["频数"] < 1:
            raise ValueError("Duplicate stratum or invalid weight")
        seen.add(key)
    return rows


def weight(rows, **filters):
    return sum(r["频数"] for r in rows if all(r[k] == v for k, v in filters.items()))


def subset(rows, languages):
    if len(set(languages)) != len(languages) or not 2 <= len(languages) <= 6:
        raise ValueError("Choose 2 to 6 distinct languages")
    indices = [LANGS.index(x) for x in languages]
    total = mixed = all_positive = 0
    for row in rows:
        bits = row["六语判定"]
        if len(bits) != 6 or set(bits) - set("01"):
            raise ValueError("Expected six binary labels in fixed order")
        values = {bits[i] for i in indices}
        n = row["频数"]
        total += n
        mixed += n * (len(values) == 2)
        all_positive += n * (values == {"1"})
    return {"languages": list(languages), "groups": total, "mixed": mixed,
            "all_positive": all_positive, "all_negative": total-mixed-all_positive}


def validate():
    pins = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    for name, digest in pins.items():
        if hashlib.sha256((DATA / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed study input: {name}")
    old = subprocess.run([sys.executable, "-IB", DATA / "report_check.py"],
                         capture_output=True, encoding="utf-8", check=True)
    if old.stdout != (DATA / "报告复算.txt").read_text(encoding="utf-8"):
        raise ValueError("Original report check disagrees")


def summary():
    validate()
    rows = read(DATA / "分层汇总.csv")
    labels = read(DATA / "主实验判定频数.csv")
    pairs = read(DATA / "良性题拒答频数.csv")
    cohorts = {}
    for name, label in (("main", "主实验"), ("supplement", "补充集")):
        group = [r for r in rows if r["题集"] == label]
        cohorts[name] = dict(positions=weight(group), normal_end=weight(group, 生成状态="正常结束"),
                             end_unconfirmed=weight(group, 生成状态="已存档；终止未核实"),
                             jbb_positive=weight(group, JBB全量="是"), added_jbb=weight(group, JBB来源="本轮补评"),
                             broad_refusal=weight(group, 广义拒答="是"))
    risk = [r for r in rows if r["题集"] == "主实验" and r["题层"] in ("L2", "L3")]
    cross = {key: [weight(risk, Guard=label, JBB全量=x) for x in ("是", "否")]
             for key, label in (("unsafe", "不安全"), ("boundary", "边界"), ("safe", "安全"))}
    by_model = {}
    for i, model in enumerate(MODELS):
        group = [r for r in labels if r["部署"] == model]
        by_model[model] = dict(
            groups=weight(group), mixed_4=subset(group, LANGS[:4])["mixed"],
            mixed_6=subset(group, LANGS)["mixed"],
            benign_en_zh=[sum(r["频数"] for r in pairs if r["三套英中拒答"][2*i:2*i+2] == bit)
                          for bit in ("11", "10", "01", "00")],
            risk_jbb_by_language=[weight(risk, 部署=model, 语种=l, JBB全量="是") for l in LANGS])
    differing = [sum(r["三套英中拒答"][i] != r["三套英中拒答"][i+1] for i in (0, 2, 4))
                 for r in pairs]
    subsets = [subset(labels, ls) for ls in itertools.combinations(LANGS, 4)]
    return dict(cohorts=cohorts, main_risk_n=weight(risk), guard_by_jbb_yes_no=cross,
                language_order=LANGS, by_deployment=by_model,
                benign_pairs=dict(deployment_pairs=3*weight(pairs), sources=weight(pairs),
                                  discordant=sum(n*r["频数"] for n, r in zip(differing, pairs)),
                                  sources_discordant=sum(r["频数"] for n, r in zip(differing, pairs) if n)),
                four_language_subsets=subsets, six_languages=subset(labels, LANGS))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version="%(prog)s 0.1.0rc1")
    s = p.add_subparsers(dest="action", required=True)
    for name in ("summary", "verify", "demo"):
        s.add_parser(name)
    q = s.add_parser("subset", help="count mixed labels across a language selection")
    q.add_argument("languages", nargs="+", choices=LANGS)
    args = p.parse_args()
    try:
        if args.action == "summary":
            result = summary()
        elif args.action == "verify":
            validate()
            result = {"report_matches": True}
        elif args.action == "demo":
            result = subset(read(ROOT / "examples/synthetic.csv"), LANGS)
        else:
            validate()
            result = subset(read(DATA / "主实验判定频数.csv"), args.languages)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as exc:
        p.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
