"""Run from the repository root with python3 -B -m unittest discover -s tests."""

import copy
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "skills/paper-figure/scripts")
)
import diagram as fig
import find_references as search
import review_pdf

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/paper-figure"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Collection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load(search.ASSETS / "visual-index.json")

    def test_inventory(self):
        cat = {x["id"]: x for x in load(ROOT / "catalog.json")["figures"]}
        vectors = load(search.ASSETS / "lsa.json")
        self.assertEqual(len(cat), len(self.rows))
        self.assertEqual(set(cat), set(vectors["figures"]))
        self.assertEqual(len({x["visual_note"] for x in self.rows}), len(cat))
        self.assertEqual({x["layout"] for x in self.rows}, set(search.LAYOUTS))
        guide = (ROOT / "VISUAL.md").read_text(encoding="utf-8")
        for r in self.rows:
            with self.subTest(id=r["id"]):
                for k, v in cat[r["id"]].items():
                    if k in r:
                        self.assertEqual(r[k], v)
                self.assertTrue(1 <= len(r["palette"]) <= 4)
                self.assertTrue(
                    all(re.fullmatch("#[A-F0-9]{6}", s) for s in r["palette"])
                )
                self.assertTrue(0 < r["ink_fraction"] < 1)
                self.assertEqual(
                    hashlib.sha256((ROOT / r["file"]).read_bytes()).hexdigest(),
                    r["sha256"],
                )
                self.assertIn(r["visual_note"], guide)
                self.assertEqual(len(search.unit(vectors["figures"][r["id"]])), 96)

    def test_bilingual(self):
        cases = [
            ("Agent", "共享记忆", "shared memory", "170-04"),
            ("Agent", "工具调用 反馈 循环", "tool use feedback loop", "170-01"),
            ("Agent", "多轮互评", "multi-agent video", "170-02"),
            ("Agent", "双记忆", "dual memory", "170-05"),
            ("GNN", "图聚类", "graph clustering", "166-01"),
            ("VLA", "动作生成", "action prediction", "21-01"),
            ("CV", "热红外", "thermal infrared", "169-05"),
            ("AI", "视觉思维链", "chain of visual thought", "169-10"),
            ("NLP", "检索增强生成", "retrieval augmented generation", "89-01"),
            ("ML", "知识蒸馏 教师", "teacher student knowledge distillation", "12-01"),
        ]
        for field, zh, en, target in cases:
            for q in (zh, en):
                with self.subTest(query=q):
                    results = search.search(self.rows, q.split(), field.casefold())
                    self.assertIn(target, [x["id"] for x in results[:3]])

    def test_multiword_search(self):
        for query in ("检索 重排 生成", "retrieval reranking generation"):
            with self.subTest(query=query):
                ranked = search.search(self.rows, query.split())
                phrase = search.search(self.rows, [query])
                self.assertEqual(ranked[0]["id"], "89-01")
                self.assertEqual(ranked[:3], phrase[:3])

    def test_filter_and_similarity(self):
        hits = search.search(
            self.rows, [], layout="loop", kind="figure", similar="170-05"
        )
        self.assertTrue(hits and hits[0]["similarity"] > 0)
        self.assertTrue(
            all(h["layout"] == "loop" and h["id"] != "170-05" for h in hits)
        )
        self.assertEqual(search.search(self.rows, ["notarealwordzzz"]), [])
        self.assertEqual(search.search(self.rows, ["Cache-Inspired"])[0]["id"], "29-01")
        self.assertEqual(search.search(self.rows, ["V01-123"])[0]["id"], "V01-123")
        self.assertEqual(
            [x["id"] for x in search.search(self.rows, ["26-01", "136-02"])],
            ["136-02", "26-01"],
        )

    def test_standalone(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d) / "paper-figure"
            shutil.copytree(SKILL, folder)
            result = subprocess.check_output(
                [
                    sys.executable,
                    "-B",
                    "scripts/find_references.py",
                    "--domain",
                    "Agent",
                    "shared memory",
                    "--json",
                    "--limit",
                    "1",
                ],
                cwd=folder,
                text=True,
            )
            record = json.loads(result)[0]
            self.assertEqual(record["id"], "170-04")
            self.assertNotIn("local_path", record)
            self.assertTrue(record["url"].endswith("/170-04.png"))


class Layout(unittest.TestCase):
    def setUp(self):
        # Minimal geometry for testing placement, routing and invalid edits.
        self.g = {
            "width": 680,
            "height": 213,
            "nodes": [
                {"id": name, "label": name, "box": [13 + 235 * i, 30, 182, 153]}
                for i, name in enumerate("ABC")
            ],
            "edges": [{"from": "A", "to": "B"}, {"from": "B", "to": "C"}],
        }
        self.method = {"edges": [["A", "B", "data"], ["B", "C", "data"]]}

    def test_custom_graph(self):
        self.assertFalse(fig.audit(self.g, expected=self.method))
        tree = ET.fromstring(fig.svg(self.g, 85))
        self.assertEqual(len(tree.findall(".//{*}polyline")), 2)
        self.assertEqual([n.text for n in tree.findall(".//{*}text")], list("ABC"))

    def test_domain_names_are_search_filters_only(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "unexpected.svg"
            for field in load(ROOT / "catalog.json")["domains"]:
                with self.subTest(field=field):
                    result = subprocess.run(
                        [
                            sys.executable,
                            "-B",
                            str(SKILL / "scripts/diagram.py"),
                            field,
                            "--out",
                            str(out),
                        ],
                        cwd=folder,
                        check=False,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("existing method graph JSON file", result.stderr)
                    self.assertFalse(out.exists())

    def test_direction(self):
        self.g["edges"][0].update({"from": "B:L", "to": "A:R"})
        codes = {i["code"] for i in fig.audit(self.g, expected=self.method)}
        self.assertEqual(codes, {"extra-edge", "missing-edge"})
        out, issues = fig.repair(self.g, 85, 7, self.method)
        self.assertEqual(out["edges"], self.g["edges"])
        self.assertEqual(len(issues), 2)

    def test_failures(self):
        for code, delta in [
            ("clip", {"box": [-6, 30, 182, 153]}),
            ("small-type", {"font": 12}),
            ("overlap", {"box": [248, 30, 182, 153]}),
            ("overflow", {"label": "Very long label outside the box"}),
        ]:
            g = copy.deepcopy(self.g)
            g["nodes"][0].update(delta)
            self.assertIn(code, {i["code"] for i in fig.audit(g)})
        for code, delta in [
            ("dangling", {"to": "missing"}),
            ("occlusion", {"to": "C"}),
            ("edge-clip", {"via": [[211, -12]]}),
        ]:
            g = copy.deepcopy(self.g)
            g["edges"][0].update(delta)
            self.assertIn(code, {i["code"] for i in fig.audit(g)})
        self.assertTrue(fig.cross((0, 0), (2, 2), (0, 2), (2, 0)))
        self.assertFalse(fig.cross((0, 0), (2, 2), (2, 2), (3, 1)))

    def test_repair(self):
        g = self.g
        g["nodes"][0].update(font=12, box=[-6, 30, 182, 153])
        safe, issues = fig.repair(g, 85, 7, self.method)
        self.assertFalse(issues)
        self.assertEqual(safe["edges"], g["edges"])
        self.assertEqual(g["nodes"][0]["font"], 12)
        self.assertFalse(fig.audit(safe))

    def test_custom_pdf_export(self):
        try:
            import pymupdf
        except ImportError:
            self.skipTest("PDF export requires PyMuPDF")
        with tempfile.TemporaryDirectory() as folder:
            graph = Path(folder) / "drawing.json"
            graph.write_text(json.dumps(self.g), encoding="utf-8")
            pdf = graph.with_suffix(".pdf")
            subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(SKILL / "scripts/diagram.py"),
                    str(graph),
                    "--pdf",
                    str(pdf),
                ],
                check=True,
                capture_output=True,
            )
            with pymupdf.open(pdf) as doc:
                self.assertEqual(len(doc), 1)
                self.assertAlmostEqual(doc[0].rect.width * 25.4 / 72, 85, places=1)
                self.assertEqual(
                    review_pdf.inspect(doc[0], 85, 7, expected=list("ABC"))["issues"],
                    [],
                )

    def test_pdf(self):
        try:
            import pymupdf
        except ImportError:
            self.skipTest("PDF checks require PyMuPDF")
        with pymupdf.open() as doc:
            p = doc.new_page(width=241, height=105)
            p.insert_text((12, 42), "alpha", fontsize=5)
            p.insert_text((14, 42), "beta", fontsize=5)
            findings = review_pdf.inspect(p, 85, 7, expected=["gamma"])["issues"]
            self.assertTrue(
                {"small-type", "possible-text-overlap", "missing-label"}.issubset(
                    {x["code"] for x in findings}
                )
            )


if __name__ == "__main__":
    unittest.main()
