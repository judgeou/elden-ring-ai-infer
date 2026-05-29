#!/usr/bin/env python3
"""
艾尔登法环文本索引构建器 —— 将所有文本预解析为JSON索引，支持毫秒级查询
首次使用:  python build_elden_index.py           # 构建索引 (~5秒)
后续使用:  python build_elden_index.py --update   # 增量更新

索引文件: index/elden_text_index.json (~15MB)
"""

import json
import os
import re
import sys
import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict

# Fix Windows console encoding for CJK output
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except (AttributeError, OSError):
    pass

BASE = Path(r"C:\Users\judge\projects\elden ring")
MAIN = BASE / "MainGame"
DLC = BASE / r"DLC_Shadow of the Erdtree"
CN = BASE / r"GameTextCN\GR\data\INTERROOT_win64\msg\zhoCN"
INDEX_DIR = BASE / "index"
INDEX_FILE = INDEX_DIR / "elden_text_index.json"


def parse_fmg(filepath):
    entries = {}
    tree = ET.parse(filepath)
    for text_elem in tree.findall(".//text"):
        tid = text_elem.get("id")
        content = text_elem.text
        if content and content != "%null%":
            entries[tid] = content
    return entries


def file_hash(filepath):
    with open(filepath, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def build_index(force=False):
    """构建完整索引（英文 + 中文）"""
    all_files = []  # (path, lang)
    for root in [MAIN, DLC]:
        if root.exists():
            for f in sorted(root.glob("*.fmg.xml")):
                all_files.append((f, "en"))
    if CN.exists():
        for f in sorted(CN.glob("*.fmg.xml")):
            all_files.append((f, "zh"))

    # 检查是否需要更新
    if not force and INDEX_FILE.exists():
        with open(INDEX_FILE, "r", encoding="utf-8") as f:
            old_index = json.load(f)
        old_hashes = old_index.get("_file_hashes", {})
        current = {str(p): file_hash(p) for p, _ in all_files}
        unchanged = all(current.get(k) == v for k, v in old_hashes.items())
        if unchanged and len(current) == len(old_hashes):
            print("Index is up to date. Use --force to rebuild.")
            return

    index = {
        "_meta": {
            "total_entries": 0,
            "total_files": len(all_files),
            "sources": {"MainGame": str(MAIN), "DLC": str(DLC), "GameTextCN": str(CN)},
        },
        "_file_hashes": {},
        "_files": {},       # filename -> {source, category, lang, entry_count}
        "_by_id": {},       # text_id -> [{source, file, lang, text}, ...]
        "_by_source_cat": {},  # "MainGame/name/en" -> {filename: {id: text}}
    }

    print(f"Indexing {len(all_files)} files...")
    for i, (f, lang) in enumerate(all_files):
        source = classify_source(f, lang)
        cat = classify_file(f.name)
        entries = parse_fmg(f)

        index["_file_hashes"][str(f)] = file_hash(f)
        index["_files"][f.name] = {
            "source": source,
            "category": cat,
            "lang": lang,
            "path": str(f),
            "entry_count": len(entries),
        }

        # 按ID索引
        for tid, text in entries.items():
            if tid not in index["_by_id"]:
                index["_by_id"][tid] = []
            index["_by_id"][tid].append({
                "source": source,
                "file": f.name,
                "lang": lang,
                "text": text,
            })

        # 按来源/类别/语言分组
        key = f"{source}/{cat}/{lang}"
        if key not in index["_by_source_cat"]:
            index["_by_source_cat"][key] = {}
        index["_by_source_cat"][key][f.name] = entries

        index["_meta"]["total_entries"] += len(entries)

        if (i + 1) % 30 == 0:
            print(f"  {i+1}/{len(all_files)} files indexed...")

    os.makedirs(INDEX_DIR, exist_ok=True)
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)
    print(f"Index built: {index['_meta']['total_entries']} entries from {len(all_files)} files")
    print(f"Saved to {INDEX_FILE}")


# ── 文件分类（从 toolkit 复用）────────────────────────────────

CATEGORIES = {
    "name": ["Name"],
    "info": ["Info", "Info2"],
    "caption": ["Caption"],
    "effect": ["Effect"],
    "dialogue": ["TalkMsg", "EventTextForTalk", "GoodsDialog", "GR_Dialogues"],
    "event_map": ["EventTextForMap"],
    "ui": ["GR_KeyGuide", "GR_LineHelp", "GR_MenuText", "GR_System_Message_win64",
           "ActionButtonText", "NetworkMessage", "BloodMsg"],
    "loading": ["LoadingText", "LoadingTitle"],
    "tutorial": ["TutorialBody", "TutorialTitle"],
    "movie": ["MovieSubtitle"],
    "other": [],
}


def classify_source(filepath, lang):
    """Determine source (MainGame/DLC) from filepath and language"""
    fname = Path(filepath).name
    dlc = '_dlc01' in fname or '_dlc02' in fname
    if dlc:
        return "DLC"
    # For Chinese files without _dlc suffix, check parent directory context
    if lang == "zh":
        return "MainGame"
    return "DLC" if "DLC" in str(filepath) else "MainGame"


def classify_file(filename):
    name = Path(filename).stem.replace(".fmg", "")
    base = re.sub(r'_dlc0[12]$', '', name)
    for cat, keywords in CATEGORIES.items():
        for kw in keywords:
            if kw in base:
                return cat
    return "other"


# ── CLI ────────────────────────────────────────────────────────

def stats():
    """显示索引统计"""
    if not INDEX_FILE.exists():
        print("Index not found. Run 'python build_elden_index.py' first.")
        return
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        idx = json.load(f)

    meta = idx["_meta"]
    print(f"Total entries: {meta['total_entries']}")
    print(f"Total files:   {meta['total_files']}")
    print()

    by_cat = defaultdict(int)
    by_lang = defaultdict(int)
    for finfo in idx["_files"].values():
        key = f"{finfo['source']}/{finfo['category']}/{finfo['lang']}"
        by_cat[key] += finfo['entry_count']
        by_lang[finfo['lang']] += finfo['entry_count']

    for lang, count in sorted(by_lang.items()):
        print(f"  [{lang}] {count:>8d} entries")

    print()
    for key, count in sorted(by_cat.items()):
        print(f"  {key:<40s} {count:>6d} entries")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--stats":
        stats()
    else:
        force = "--force" in sys.argv
        build_index(force=force)
