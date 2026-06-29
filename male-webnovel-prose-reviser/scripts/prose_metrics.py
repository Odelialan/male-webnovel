#!/usr/bin/env python3
"""Report Chinese webnovel prose metrics and common stiffness signals."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from statistics import mean, median


ENCODINGS = ("utf-8-sig", "utf-8", "gb18030", "cp936")

WEAK_TERMS = [
    "突然",
    "仿佛",
    "似乎",
    "感觉",
    "意识到",
    "不知为何",
    "无法想象",
    "巨大",
    "古老",
    "诡异",
    "复杂",
    "震惊",
    "绝望",
    "焦急",
    "艰难",
    "疲惫",
    "温暖",
]

AI_PATTERNS = [
    "不是普通的",
    "最恐怖的是",
    "难以想象",
    "眼中闪过",
    "似乎在说",
    "没有别的选择",
    "充满了",
    "让她感到",
]


def read_text(path: Path) -> tuple[str, str]:
    data = path.read_bytes()
    for enc in ENCODINGS:
        try:
            return data.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore"), "utf-8-ignore"


def pct(count: int, total: int) -> float:
    return round(count / total * 100, 1) if total else 0.0


def analyze(path: Path) -> dict:
    text, encoding = read_text(path)
    paragraphs = [p.strip() for p in re.split(r"(?:\r\n|\n|\r)\s*(?:\r\n|\n|\r)|\r\n|\n|\r", text) if p.strip()]
    paragraph_lengths = [len(p) for p in paragraphs]
    sentences = [s.strip() for s in re.split(r"[。！？!?；;…]+", text) if s.strip()]
    sentence_lengths = [len(s) for s in sentences]
    dialogue = [
        p
        for p in paragraphs
        if p.startswith(("“", '"', "「", "『")) or re.search(r'[“"].+[”"]', p)
    ]
    weak_counts = {term: text.count(term) for term in WEAK_TERMS if text.count(term)}
    ai_counts = {term: text.count(term) for term in AI_PATTERNS if text.count(term)}
    long_paragraphs = [
        {"index": i + 1, "chars": len(p), "start": p[:80]}
        for i, p in enumerate(paragraphs)
        if len(p) > 180
    ][:20]

    return {
        "file": str(path),
        "encoding": encoding,
        "chars": len(text),
        "paragraphs": len(paragraphs),
        "paragraph_avg": round(mean(paragraph_lengths), 1) if paragraph_lengths else 0,
        "paragraph_median": median(paragraph_lengths) if paragraph_lengths else 0,
        "short_paragraph_pct": pct(sum(1 for n in paragraph_lengths if n <= 25), len(paragraphs)),
        "long_paragraph_over_180": sum(1 for n in paragraph_lengths if n > 180),
        "dialogue_paragraph_pct": pct(len(dialogue), len(paragraphs)),
        "sentence_avg": round(mean(sentence_lengths), 1) if sentence_lengths else 0,
        "sentence_median": median(sentence_lengths) if sentence_lengths else 0,
        "weak_term_counts": weak_counts,
        "ai_pattern_counts": ai_counts,
        "long_paragraph_samples": long_paragraphs,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", help="Text or markdown files to inspect")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args()

    reports = [analyze(Path(p)) for p in args.paths]
    print(json.dumps(reports, ensure_ascii=False, indent=2 if args.pretty else None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
