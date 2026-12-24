"""Shared bilingual tokens for the index builder and dependency-free query path."""

import json
import re
import unicodedata
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
VOC = json.loads((ASSETS / "concepts.json").read_text(encoding="utf-8"))
LAYOUTS = VOC["layouts"]
STOP = set(
    "a an at and as for to of or my in its by with i am is are using use show figure diagram how can me draw the this that do find need two from where and on it we like with want paper a model system".split()
)
ZH_STOP = {
    "我们",
    "一个",
    "两个",
    "如何",
    "画出",
    "框架",
    "结构",
    "论文",
    "参考",
    "可以",
    "想要",
    "想画",
    "需要",
    "方法",
    "具有",
    "帮我",
    "有没有",
    "怎么",
    "什么",
    "模型",
    "进行",
    "这个",
    "一下",
    "图的",
    "我想",
    "帮忙",
    "类似",
    "使用",
    "中的",
    "之间",
}


def norm(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(re.findall(r"[a-z0-9]+|[\u4e00-\u9fff]+", text))


def contains(string, phrase):
    return (
        phrase in string
        if re.search("[\u4e00-\u9fff]", phrase)
        else " " + phrase + " " in " " + string + " "
    )


def tokens(text):
    words = set()
    for word in norm(text).split():
        if word.isascii():
            if len(word) > 1 and word not in STOP:
                words.add(word)
        else:
            words.update({word[i : i + 2] for i in range(len(word) - 1)} - ZH_STOP)
    return words


GROUPS = [(key, [norm(w) for w in aliases]) for key, aliases in LAYOUTS.items()]
GROUPS += [
    (str(i), [norm(w) for w in aliases]) for i, aliases in enumerate(VOC["concepts"])
]


def concepts(text):
    normal = norm(text)
    return {
        "@" + key
        for key, aliases in GROUPS
        if any(contains(normal, word) for word in aliases)
    }


def fields(row):
    return (
        " ".join(row.get(k) or "" for k in ("title", "concepts")),
        " ".join(row.get(k) or "" for k in ("visual_note", "topic", "paper_title")),
        row.get("subtopic", ""),
    )


def features(row):
    title, detail, group = fields(row)
    terms = {}
    for text, weight in [(group, 0.38), (detail, 0.8), (title, 1.0)]:
        terms.update(dict.fromkeys(tokens(text), weight))
        terms.update(dict.fromkeys(concepts(text), weight * 1.45))
    if row.get("layout"):
        terms["@" + row["layout"]] = 1.65
    return terms
