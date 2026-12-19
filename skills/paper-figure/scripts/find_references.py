#!/usr/bin/env python3
"""Find candidate PaperFigure originals by ID, visual structure or topic."""

import argparse
import json
import re
import ssl
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen


WEB = "https://github.com/ghh1125/PaperFigure/blob/main/"
INDEX = "https://raw.githubusercontent.com/ghh1125/PaperFigure/main/catalog.json"

# The catalog describes subjects. These extra terms describe the layouts
# inspected in references/patterns.md, regardless of research domain.
LAYOUTS = {
    "22-01": "stage multi-stage layout inset 多阶段 分阶段 分区 整体布局 局部放大",
    "121-07": "icon comparison contrast 图标 对比 机制对照",
    "26-01": "backbone inset zoom repeated 主干 共享模块 局部放大 多尺度",
    "16-03": "selection scoring gradient 候选 打分 筛选 选择",
    "20-01": "gating routing control 分支 路由 控制信号",
    "136-02": "feedback loop recurrent 反馈循环 迭代 跨轮 状态更新",
    "07-02": "training inference missing modality 训练推理分离 缺失模态",
    "23-01": "parallel two-stream interaction 双路 并行 双分支 交互",
    "06-02": "branch attention inset 多分支 多路径 旁图 模块分解",
    "125-01": "agent icon planning 角色 图标 动作 规划",
}


def load_catalog(args):
    if args.online:
        # Fetch only the public metadata. Manuscript text and queries stay local.
        context = ssl.create_default_context()
        # Some Python distributions on macOS ship without an OpenSSL CA bundle.
        system_ca = Path("/etc/ssl/cert.pem")
        if not context.get_ca_certs() and system_ca.is_file():
            context.load_verify_locations(cafile=str(system_ca))
        with urlopen(INDEX, timeout=15, context=context) as response:
            return json.load(response)["figures"], None
    path = args.catalog
    if path is None:
        for origin in (Path(__file__).resolve().parent, Path.cwd()):
            for root in (origin, *origin.parents):
                if (root / "catalog.json").is_file() and (root / "GALLERY.md").is_file():
                    path = root / "catalog.json"
                    break
            if path is not None:
                break
    if path is None:
        raise ValueError("未发现 PaperFigure。请用 --catalog 指定 catalog.json，或用 --online 读取公开索引。")
    path = path.expanduser().resolve()
    return json.loads(path.read_text(encoding="utf-8"))["figures"], path.parent


def score(row, terms):
    fields = ((row["title"], 4), (LAYOUTS.get(row["id"], ""), 4),
              (row["subtopic"], 2), (row["topic"], 1))
    hits = []
    for term in terms:
        if re.fullmatch(r"v?\d+-\d+", term):
            hits.append(10 if term == row["id"].casefold() else 0)
        else:
            hits.append(max((w for text, w in fields if term in text.casefold()), default=0))
    return sum(hit > 0 for hit in hits), sum(hits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="图号或关键词。多个词优先匹配更多项")
    parser.add_argument("--domain", help="主领域或相关领域，例如 ML、CV、Agent、NLP")
    parser.add_argument("--limit", type=int, default=6, help="最多显示的原图数，默认 6")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--catalog", type=Path, help="本地 PaperFigure/catalog.json 路径")
    source.add_argument("--online", action="store_true", help="联网读取公开索引，仅在本地检索")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit 必须为正整数")
    if not args.terms and not args.domain:
        parser.error("请输入图号、关键词或 --domain")
    terms = list(dict.fromkeys(t.casefold() for t in args.terms))
    domain = args.domain.casefold() if args.domain else None
    results = []
    try:
        rows, root = load_catalog(args)
        for row in rows:
            primary = row["domain"].casefold()
            if domain and primary != domain and domain not in map(str.casefold, row["related_domains"]):
                continue
            count, points = score(row, terms)
            if terms and not count:
                continue
            rank = (-count, -points, primary != domain, row["pdf_page"])
            results.append((rank, row))
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(f"无法读取 PaperFigure 索引。{exc}")

    if not results:
        print("没有匹配的图。可去掉领域限制，或改用布局、操作等关键词。")
        return
    for _, row in sorted(results, key=lambda item: item[0])[:args.limit]:
        print(f'{row["id"]} · {row["domain"]} · 总册 p.{row["pdf_page"]} · {row["title"]}')
        if root:
            path = (root / row["file"]).resolve()
            if root in path.parents and path.is_file():
                print(f"  {path}")
        print(f'  {WEB}{quote(row["file"])}')


if __name__ == "__main__":
    main()
