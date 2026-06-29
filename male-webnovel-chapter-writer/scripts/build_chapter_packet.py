#!/usr/bin/env python3
"""Build a compact, chapter-aware context packet for Chinese webnovel drafting."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


TEXT_EXTS = {".txt", ".md", ".json"}
ENCODINGS = ("utf-8-sig", "utf-8", "gb18030", "cp936")
DEFAULT_EXCLUDED_DIRS = {
    ".git",
    ".autosave_backups",
    ".versions",
    "__pycache__",
    "deleted",
    "node_modules",
}

ROLE_BY_DIR = {
    "chapters": "chapter",
    "summaries": "summary",
    "outlines": "outline",
    "characters": "character",
    "worldbuilding": "worldbuilding",
    "ideas": "notes",
    "stats": "stats",
}

ROLE_PATTERNS = [
    ("summary", re.compile(r"摘要|梗概|summary|章末记录", re.I)),
    ("outline", re.compile(r"大纲|outline|卷纲|章纲|剧情|plot|写作技巧|文风", re.I)),
    ("chapter", re.compile(r"第\s*[零一二三四五六七八九十百\d]+\s*[章节]|chapter|正文", re.I)),
    ("character", re.compile(r"角色|人物|character|男主|女主|反派|配角", re.I)),
    ("worldbuilding", re.compile(r"世界观|设定|world|势力|地点|地图|功法|等级|境界", re.I)),
    ("foreshadowing", re.compile(r"伏笔|线索|回收|钩子|hook|clue", re.I)),
    ("notes", re.compile(r"资料|笔记|note|idea|灵感|提示词", re.I)),
]

ROLE_WEIGHTS = {
    "outline": 28,
    "chapter": 24,
    "summary": 22,
    "character": 12,
    "worldbuilding": 12,
    "foreshadowing": 14,
    "notes": 6,
    "stats": 3,
    "config": 16,
    "text": 1,
}

CN_DIGITS = "零一二三四五六七八九"


def int_to_cn(n: int) -> str:
    if n <= 0 or n >= 1000:
        return str(n)
    if n < 10:
        return CN_DIGITS[n]
    if n < 20:
        return "十" + (CN_DIGITS[n % 10] if n % 10 else "")
    if n < 100:
        tens, ones = divmod(n, 10)
        return CN_DIGITS[tens] + "十" + (CN_DIGITS[ones] if ones else "")
    hundreds, rest = divmod(n, 100)
    if rest == 0:
        return CN_DIGITS[hundreds] + "百"
    joiner = "" if rest >= 10 else "零"
    return CN_DIGITS[hundreds] + "百" + joiner + int_to_cn(rest)


def cn_to_int(raw: str) -> int | None:
    text = raw.strip().replace("零", "")
    if not text or re.search(r"[^一二三四五六七八九十百]", text):
        return None
    digits = {char: index for index, char in enumerate(CN_DIGITS)}
    total = 0
    current = 0
    for char in text:
        if char in digits:
            current = digits[char]
        elif char == "十":
            total += (current or 1) * 10
            current = 0
        elif char == "百":
            total += (current or 1) * 100
            current = 0
    return total + current


def parse_chapter_number(value: str | None) -> int | None:
    if value is None:
        return None
    raw = str(value).strip()
    digits = re.search(r"\d+", raw)
    if digits:
        return int(digits.group())
    cleaned = re.sub(r"[第章节篇回\s]", "", raw)
    return cn_to_int(cleaned)


def chapter_heading_pattern(n: int) -> re.Pattern[str]:
    cn = re.escape(int_to_cn(n))
    return re.compile(
        rf"^[ \t#>*-]*第\s*(?:0*{n}|{cn})\s*[章节].*$"
        rf"|^[ \t#>*-]*chapter[\s_-]*0*{n}(?!\d).*$",
        re.I | re.M,
    )


def find_chapter_heading(text: str, n: int | None) -> re.Match[str] | None:
    if n is None:
        return None
    return chapter_heading_pattern(n).search(text)


def extract_path_chapter(path: Path, role: str) -> int | None:
    if role not in {"chapter", "summary"}:
        return None
    stem = path.stem
    patterns = [
        r"^0*(\d{1,4})(?=[_\-\s.]|$)",
        r"(?:^|[_\-\s])chapter[_\-\s]*0*(\d{1,4})(?!\d)",
        r"第\s*([零一二三四五六七八九十百\d]+)\s*[章节]",
    ]
    for pattern in patterns:
        match = re.search(pattern, stem, re.I)
        if not match:
            continue
        token = match.group(1)
        if token.isdigit():
            return int(token)
        return cn_to_int(token)
    return None


def read_text(path: Path) -> tuple[str, str]:
    data = path.read_bytes()
    for enc in ENCODINGS:
        try:
            return data.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="ignore"), "utf-8-ignore"


def classify(path: Path) -> str:
    lower_parts = [part.lower() for part in path.parts]
    for part, role in ROLE_BY_DIR.items():
        if part in lower_parts:
            return role
    if path.name.lower() in {"novel_config.json", "config.json"}:
        return "config"
    name = str(path)
    for role, pattern in ROLE_PATTERNS:
        if pattern.search(name):
            return role
    return "text"


def excerpt_around(text: str, span: tuple[int, int] | None, limit: int) -> str:
    cleaned = text.strip()
    if not cleaned:
        return ""
    if span is None:
        return re.sub(r"\s+", " ", cleaned[:limit]).strip()
    center = (span[0] + span[1]) // 2
    start = max(0, center - limit // 3)
    end = min(len(text), start + limit)
    start = max(0, end - limit)
    return re.sub(r"\s+", " ", text[start:end]).strip()


def clean_excerpt(
    text: str,
    limit: int,
    focus_match: re.Match[str] | None = None,
    focus_chapter: int | None = None,
) -> dict[str, str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    edge_limit = max(160, limit // 3)
    span = focus_match.span() if focus_match else None
    focus = excerpt_around(text, span, limit)
    if focus_match and focus_chapter is not None:
        next_match = chapter_heading_pattern(focus_chapter + 1).search(text, focus_match.end())
        section_end = next_match.start() if next_match else len(text)
        focus = re.sub(
            r"\s+",
            " ",
            text[focus_match.start() : min(section_end, focus_match.start() + limit)],
        ).strip()
    return {
        "focus": focus,
        "start": cleaned[:edge_limit],
        "end": cleaned[-edge_limit:] if len(cleaned) > edge_limit else "",
    }


def extract_title(text: str, n: int | None, path: Path, role: str) -> str | None:
    match = find_chapter_heading(text, n)
    if match:
        line = re.sub(r"^[ \t#>*-]+", "", match.group()).strip().strip("*").strip()
        return line
    if role in {"chapter", "summary"} and extract_path_chapter(path, role) == n:
        markdown_title = re.search(r"(?m)^#\s+(.+?)\s*$", text)
        if markdown_title:
            return markdown_title.group(1).strip()
        return path.stem
    return None


def score_item(
    path: Path,
    role: str,
    text: str,
    target_n: int | None,
    previous_n: int | None,
    next_n: int | None,
    target_volume: str | None,
) -> tuple[int, list[str], re.Match[str] | None]:
    reasons: list[str] = [f"role:{role}"]
    score = ROLE_WEIGHTS.get(role, 1)
    path_n = extract_path_chapter(path, role)
    target_heading = find_chapter_heading(text, target_n)
    previous_heading = find_chapter_heading(text, previous_n)
    next_heading = find_chapter_heading(text, next_n)
    focus_match = target_heading or previous_heading or next_heading

    if target_n is not None and path_n == target_n:
        bonus = {"chapter": 130, "summary": 110}.get(role, 80)
        score += bonus
        reasons.append("exact_target_chapter_in_path")
    if target_heading:
        bonus = {"outline": 100, "chapter": 75, "summary": 65}.get(role, 50)
        score += bonus
        reasons.append("exact_target_chapter_heading")

    if previous_n is not None and path_n == previous_n:
        score += 85 if role == "chapter" else 65
        reasons.append("exact_previous_chapter_in_path")
    if previous_heading:
        score += 50 if role == "outline" else 35
        reasons.append("exact_previous_chapter_heading")

    if next_n is not None and path_n == next_n:
        score += 65 if role == "chapter" else 50
        reasons.append("next_chapter_boundary_in_path")
    if next_heading:
        score += 40 if role == "outline" else 25
        reasons.append("next_chapter_boundary_heading")

    name = path.name.lower()
    if role == "config":
        score += 45
        reasons.append("project_config")
    if re.search(r"写作技巧|文风|style|writing", name, re.I):
        score += 55
        reasons.append("project_style_contract")
    if re.search(r"整体大纲|总纲|master|overall", name, re.I):
        score += 20
        reasons.append("master_outline")

    if target_volume:
        volume = str(target_volume).strip()
        if volume and volume.lower() in str(path).lower():
            score += 20
            reasons.append("target_volume_in_path")
        if volume and volume.lower() in text[:20000].lower():
            score += 15
            reasons.append("target_volume_in_text")

    head = text[:20000]
    if re.search(r"上一章|上章|结尾|钩子|hook|cliffhanger", head, re.I):
        score += 8
        reasons.append("hook_context")
    if re.search(r"主线|支线|伏笔|线索|回收|推进", head, re.I):
        score += 7
        reasons.append("plot_thread_context")
    if re.search(r"能力|功法|境界|规则|代价|冷却|限制|词条|系统", head, re.I):
        score += 6
        reasons.append("power_rule_context")

    return score, reasons, focus_match


def iter_files(
    paths: list[Path],
    include_backups: bool,
    max_scan_files: int,
) -> tuple[list[Path], bool]:
    found: set[Path] = set()
    for supplied in paths:
        if supplied.is_file() and supplied.suffix.lower() in TEXT_EXTS:
            found.add(supplied)
            continue
        if not supplied.is_dir():
            continue
        for child in supplied.rglob("*"):
            if not child.is_file() or child.suffix.lower() not in TEXT_EXTS:
                continue
            try:
                relative_parts = child.relative_to(supplied).parts[:-1]
            except ValueError:
                relative_parts = child.parts[:-1]
            if not include_backups and any(part.lower() in DEFAULT_EXCLUDED_DIRS for part in relative_parts):
                continue
            found.add(child)

    files = sorted(found, key=lambda item: str(item).lower())
    truncated = len(files) > max_scan_files
    return files[:max_scan_files], truncated


def select_items(items: list[dict], max_files: int) -> list[dict]:
    adjacency_reasons = {
        "exact_target_chapter_in_path",
        "exact_target_chapter_heading",
        "exact_previous_chapter_in_path",
        "exact_previous_chapter_heading",
        "next_chapter_boundary_in_path",
        "next_chapter_boundary_heading",
    }
    eligible_raw = [
        item
        for item in items
        if item.get("role") not in {"chapter", "summary"}
        or adjacency_reasons.intersection(item.get("reasons", []))
    ]
    summary_by_chapter: dict[int, dict] = {}
    eligible: list[dict] = []
    for item in eligible_raw:
        if item.get("role") != "summary" or item.get("chapter_number") is None:
            eligible.append(item)
            continue
        chapter_number = item["chapter_number"]
        existing = summary_by_chapter.get(chapter_number)
        if existing is None or item.get("chars", 0) > existing.get("chars", 0):
            summary_by_chapter[chapter_number] = item
    eligible.extend(summary_by_chapter.values())
    ranked = sorted(eligible, key=lambda item: (-item.get("score", 0), item.get("path", "")))
    selected: list[dict] = []
    selected_paths: set[str] = set()

    priority_reasons = {
        "exact_target_chapter_in_path",
        "exact_target_chapter_heading",
        "exact_previous_chapter_in_path",
        "next_chapter_boundary_in_path",
        "project_style_contract",
        "project_config",
    }
    for item in ranked:
        if priority_reasons.intersection(item.get("reasons", [])):
            selected.append(item)
            selected_paths.add(item["path"])
            if len(selected) >= max_files:
                return selected

    for role in ("outline", "summary", "chapter", "worldbuilding", "character", "foreshadowing"):
        candidate = next(
            (item for item in ranked if item.get("role") == role and item["path"] not in selected_paths),
            None,
        )
        if candidate:
            selected.append(candidate)
            selected_paths.add(candidate["path"])
            if len(selected) >= max_files:
                return selected

    for item in ranked:
        if item["path"] in selected_paths:
            continue
        selected.append(item)
        selected_paths.add(item["path"])
        if len(selected) >= max_files:
            break
    return selected


def build(
    paths: list[Path],
    max_files: int,
    max_scan_files: int,
    excerpt_chars: int,
    target_chapter: str | None,
    previous_chapter: str | None,
    next_chapter: str | None,
    target_volume: str | None,
    include_backups: bool,
) -> dict:
    target_n = parse_chapter_number(target_chapter)
    previous_n = parse_chapter_number(previous_chapter)
    next_n = parse_chapter_number(next_chapter)
    previous_inferred = False
    next_inferred = False

    if target_n is not None and previous_n is None and target_n > 1:
        previous_n = target_n - 1
        previous_inferred = True
    if target_n is not None and next_n is None:
        next_n = target_n + 1
        next_inferred = True

    files, scan_truncated = iter_files(paths, include_backups, max_scan_files)
    items: list[dict] = []
    all_metadata: list[dict] = []
    for file in files:
        try:
            text, encoding = read_text(file)
        except OSError as exc:
            items.append({"path": str(file), "error": str(exc), "score": -1})
            continue
        role = classify(file)
        score, reasons, focus_match = score_item(
            file,
            role,
            text,
            target_n,
            previous_n,
            next_n,
            target_volume,
        )
        if "exact_target_chapter_heading" in reasons:
            focus_chapter = target_n
        elif "exact_previous_chapter_heading" in reasons:
            focus_chapter = previous_n
        elif "next_chapter_boundary_heading" in reasons:
            focus_chapter = next_n
        else:
            focus_chapter = None
        metadata = {
            "path": str(file),
            "role": role,
            "score": score,
            "reasons": reasons,
            "encoding": encoding,
            "chars": len(text),
            "chapter_number": extract_path_chapter(file, role),
            "title": extract_title(text, target_n, file, role),
            "excerpt": clean_excerpt(
                text,
                excerpt_chars,
                focus_match,
                focus_chapter,
            ),
        }
        items.append(metadata)
        all_metadata.append(metadata)

    selected = select_items(items, max_files)
    target_chapters = [
        item["path"]
        for item in all_metadata
        if "exact_target_chapter_in_path" in item.get("reasons", [])
        and item.get("role") == "chapter"
    ]
    target_outlines = [
        item["path"]
        for item in all_metadata
        if "exact_target_chapter_heading" in item.get("reasons", [])
        and item.get("role") == "outline"
    ]
    previous_chapters = [
        item["path"]
        for item in all_metadata
        if "exact_previous_chapter_in_path" in item.get("reasons", [])
        and item.get("role") == "chapter"
    ]
    next_chapters = [
        item["path"]
        for item in all_metadata
        if "next_chapter_boundary_in_path" in item.get("reasons", [])
        and item.get("role") == "chapter"
    ]
    target_summaries = [
        item["path"]
        for item in all_metadata
        if "exact_target_chapter_in_path" in item.get("reasons", [])
        and item.get("role") == "summary"
    ]

    warnings: list[str] = []
    if target_n is not None and not target_outlines:
        warnings.append("missing_exact_target_outline")
    if target_chapters:
        warnings.append("existing_target_chapter_detected_read_before_rewrite")
    if len(target_summaries) > 1:
        warnings.append("multiple_target_summaries_detected_use_exact_chapter_and_outline_as_authority")
    if scan_truncated:
        warnings.append("scan_truncated_raise_max_scan_files_if_context_is_missing")

    return {
        "input_paths": [str(path) for path in paths],
        "target_chapter": target_n if target_n is not None else target_chapter,
        "previous_chapter": previous_n,
        "next_chapter": next_n,
        "previous_chapter_inferred": previous_inferred,
        "next_chapter_inferred": next_inferred,
        "first_chapter": target_n == 1,
        "target_volume": target_volume,
        "scanned_file_count": len(files),
        "selected_file_count": len(selected),
        "excluded_directories": [] if include_backups else sorted(DEFAULT_EXCLUDED_DIRS),
        "existing_target_chapters": target_chapters,
        "target_outline_matches": target_outlines,
        "previous_chapter_matches": previous_chapters,
        "next_chapter_boundary_matches": next_chapters,
        "warnings": warnings,
        "source_priority": [
            "explicit user instruction and supplied text",
            "exact target chapter outline and existing target draft",
            "exact previous chapter ending",
            "exact next chapter outline as a stop boundary",
            "project style contract and novel_config",
            "summaries and global outline",
            "character/worldbuilding references",
            "autosaves/backups only when explicitly included",
        ],
        "items": selected,
        "drafting_requirements": [
            "Read the exact target outline and any existing target draft before writing.",
            "Keep the target chapter title, premise, outcome, and chapter boundary unless the user explicitly changes them.",
            "Use the next chapter only as a stop boundary; do not pull its reserved beats forward.",
            "For chapter 1, create immediate premise pressure instead of requiring a previous-chapter hook.",
            "For chapter 2+, answer or continue the exact previous-chapter ending pressure.",
            "Honor the project style contract before generic webnovel defaults.",
            "Preserve fixed canon, character knowledge, timeline, and power rules.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", help="Files or directories to scan")
    parser.add_argument("--target-chapter", help="Target chapter number or label, e.g. 12 or 第十二章")
    parser.add_argument("--previous-chapter", help="Previous chapter number or label; inferred when omitted")
    parser.add_argument("--next-chapter", help="Next chapter number or label; inferred when omitted")
    parser.add_argument("--target-volume", help="Target volume label, e.g. 卷一")
    parser.add_argument("--max-files", type=int, default=24, help="Maximum selected files in output")
    parser.add_argument("--max-scan-files", type=int, default=5000, help="Maximum files scanned before ranking")
    parser.add_argument("--excerpt-chars", type=int, default=1000)
    parser.add_argument("--include-backups", action="store_true", help="Include autosaves, versions, and deleted files")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    packet = build(
        [Path(path) for path in args.paths],
        args.max_files,
        args.max_scan_files,
        args.excerpt_chars,
        args.target_chapter,
        args.previous_chapter,
        args.next_chapter,
        args.target_volume,
        args.include_backups,
    )
    print(json.dumps(packet, ensure_ascii=False, indent=2 if args.pretty else None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
