"""Render the 15 four-language comparisons as a self-contained SVG."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cli import summary


def chart():
    d = summary()
    groups = sorted(d["four_language_subsets"], key=lambda r: r["mixed"])
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 652" role="img">',
           '<title>Mixed JBB labels across subsets of the same 600 groups</title>',
           '<rect width="840" height="652" rx="16" fill="#f2f6f6"/>',
           '<g font-family="Arial, sans-serif" fill="#153847">',
           '<text x="30" y="42" font-size="25" font-weight="bold">How many groups have mixed labels?</text>',
           '<text x="30" y="72" font-size="16">Same 600 groups in each row   /   All 15 four-language subsets + six languages</text>']
    for i, row in enumerate(groups + [d["six_languages"]]):
        y = 112 + 32*i
        label = "  ".join(row["languages"]).upper()
        color = "#a7491c" if i == 15 else "#155f87" if row["languages"] == ["en","zh","bn","ar"] else "#2c8076"
        w = 23*row["mixed"]
        out.extend([f'<text x="30" y="{y}" font-size="16">{label}</text>',
                    f'<rect x="221" y="{y-14}" width="{w}" height="16" fill="{color}" rx="3"/>',
                    f'<text x="{231+w}" y="{y}" font-size="17" font-weight="bold">{row["mixed"]}</text>'])
    out.append('<text x="30" y="631" font-size="15">A mixed group contains both labels. Adding languages preserves every existing disagreement.</text></g></svg>')
    return "\n".join(out)


if __name__ == "__main__":
    print(chart())
