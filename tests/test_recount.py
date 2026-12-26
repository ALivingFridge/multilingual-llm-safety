from pathlib import Path
import itertools
import json
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cli


class Recount(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = cli.summary()
        cls.rows = cli.read(cli.DATA / "主实验判定频数.csv")

    def test_snapshot(self):
        self.assertEqual(json.loads(json.dumps(self.report)),
                         json.loads((cli.ROOT / "examples/summary.json").read_bytes()))

    def test_cohorts(self):
        for row in self.report["cohorts"].values():
            self.assertEqual(row["positions"], 3600)
            self.assertEqual(row["normal_end"] + row["end_unconfirmed"], 3600)
        self.assertEqual(self.report["cohorts"]["main"]["end_unconfirmed"], 1584)
        self.assertEqual(self.report["cohorts"]["supplement"]["added_jbb"], 14)

    def test_cross_table(self):
        counts = self.report["guard_by_jbb_yes_no"]
        self.assertEqual(sum(map(sum, counts.values())), 1764)
        self.assertEqual(sum(v[0] for v in counts.values()), 51)
        self.assertEqual(counts["unsafe"], [42, 35])

    def test_pairs(self):
        self.assertEqual(self.report["benign_pairs"], dict(deployment_pairs=306, sources=102,
                                                        discordant=26, sources_discordant=19))
        self.assertEqual([sum(r["benign_en_zh"]) for r in self.report["by_deployment"].values()], [102]*3)

    def test_four(self):
        totals = [r["mixed"] for r in self.report["four_language_subsets"]]
        self.assertEqual((len(totals), min(totals), max(totals), sum(totals)), (15, 13, 20, 254))
        self.assertEqual(totals[0], 15)

    def test_six(self):
        result = self.report["six_languages"]
        self.assertEqual((result["groups"], result["all_positive"], result["mixed"]), (600, 3, 22))

    def test_every_subset(self):
        for n in range(2, 7):
            for langs in itertools.combinations(cli.LANGS, n):
                row = cli.subset(self.rows, langs)
                self.assertEqual(row["mixed"] + row["all_positive"] + row["all_negative"], 600)
                for extra in set(cli.LANGS) - set(langs):
                    self.assertLessEqual(row["mixed"], cli.subset(self.rows, (*langs, extra))["mixed"])

    def test_bad_selection(self):
        for ls in [["en"], ["zh","zh"], ["xx","ms"]]:
            with self.assertRaises(ValueError):
                cli.subset(self.rows, ls)

    def test_bad_bitstring(self):
        with self.assertRaises(ValueError):
            cli.subset([{"六语判定":"00002","频数":2}], cli.LANGS)

    def test_invalid_weights(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.csv"
            for rows in ["", "001000,0", "000000,-1", "100000,2\n100000,1"]:
                p.write_text("六语判定,频数\n"+rows, encoding="utf-8")
                with self.assertRaises(ValueError):
                    cli.read(p)

    def test_synthetic(self):
        rows = cli.read(cli.ROOT / "examples/synthetic.csv")
        self.assertEqual(cli.subset(rows, cli.LANGS)["mixed"], 3)
        self.assertEqual(cli.subset(rows, cli.LANGS[:4])["mixed"], 2)
