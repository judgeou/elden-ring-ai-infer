#!/usr/bin/env python3
"""
Elden Ring Text Toolkit - 灵活读取游戏文本的查询工具
用法:
  python elden_text_toolkit.py list [--zh]                       # 列出所有文件和条目数
  python elden_text_toolkit.py search <keyword> [--zh]           # 全文搜索
  python elden_text_toolkit.py file <file_pattern> [--zh]        # 列出某文件所有有效条目
  python elden_text_toolkit.py id <text_id> [--zh]               # 按ID查找文本
  python elden_text_toolkit.py info <item_name> [--zh]           # 搜索物品名，同时显示其描述
  python elden_text_toolkit.py dialogue <npc_name> [--zh]        # 搜索某NPC的对话
  python elden_text_toolkit.py grep <pattern> [--zh] [category]  # 正则搜索
"""

import os
import re
import sys
import json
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

# 文件分类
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

SOURCE_NAMES = {str(MAIN): "MainGame", str(DLC): "DLC"}


def parse_fmg(filepath):
    """解析 .fmg.xml 文件，返回 {id: text} 字典（过滤 %null%）"""
    tree = ET.parse(filepath)
    entries = {}
    for text_elem in tree.findall(".//text"):
        tid = text_elem.get("id")
        content = text_elem.text
        if content and content != "%null%":
            entries[tid] = content
    return entries


def get_all_files(lang=None):
    """返回所有 .fmg.xml 文件路径列表，可按语言过滤"""
    files = []
    if lang is None or lang == "en":
        for root_dir in [MAIN, DLC]:
            if root_dir.exists():
                for f in sorted(root_dir.glob("*.fmg.xml")):
                    files.append((f, "en"))
    if lang is None or lang == "zh":
        if CN.exists():
            for f in sorted(CN.glob("*.fmg.xml")):
                files.append((f, "zh"))
    return files


def get_source(filepath, lang):
    """Determine source (MainGame/DLC) for a file"""
    fname = filepath.name if isinstance(filepath, Path) else Path(filepath).name
    if '_dlc01' in fname or '_dlc02' in fname:
        return "DLC"
    if lang == "zh":
        return "MainGame"
    return "DLC" if "DLC" in str(filepath) else "MainGame"


def get_file_summary(filepath, lang="en"):
    """获取单个文件的摘要"""
    entries = parse_fmg(filepath)
    source = get_source(filepath, lang)
    category = classify_file(filepath.name if isinstance(filepath, Path) else Path(filepath).name)
    return {
        "path": str(filepath),
        "name": filepath.name if isinstance(filepath, Path) else Path(filepath).name,
        "source": source,
        "category": category,
        "lang": lang,
        "total": len(entries),
        "entries": entries,
    }


def classify_file(filename):
    """根据文件名判断类别"""
    name = Path(filename).stem.replace(".fmg", "")
    # 去掉 dlc 后缀
    base = re.sub(r'_dlc0[12]$', '', name)
    for cat, keywords in CATEGORIES.items():
        for kw in keywords:
            if kw in base:
                return cat
    return "other"


def get_file_summary(filepath):
    """获取单个文件的摘要"""
    entries = parse_fmg(filepath)
    source = SOURCE_NAMES.get(str(Path(filepath).parent), "Unknown")
    category = classify_file(filepath.name)
    return {
        "path": str(filepath),
        "name": filepath.name,
        "source": source,
        "category": category,
        "total": len(entries),
        "entries": entries,
    }


def list_all(lang=None):
    """列出所有文件及条目统计"""
    summaries = []
    for f, flang in get_all_files(lang):
        s = get_file_summary(f, flang)
        summaries.append(s)

    # 按来源和类别分组
    by_source_cat = defaultdict(list)
    for s in summaries:
        key = f"{s['source']} / {s['category']} / {s['lang']}"
        by_source_cat[key].append(s)

    for key, items in sorted(by_source_cat.items()):
        total = sum(i['total'] for i in items)
        print(f"\n{'='*60}")
        print(f"  {key}  ({total} entries across {len(items)} files)")
        print(f"{'='*60}")
        for item in items:
            print(f"  {item['name']:<50s} {item['total']:>6d} entries")

    return summaries


def search_all(keyword, lang="en", case_sensitive=False):
    """在所有文件中搜索关键词"""
    kw = keyword if case_sensitive else keyword.lower()
    results = []
    for f, flang in get_all_files(lang):
        entries = parse_fmg(f)
        source = get_source(f, flang)
        for tid, text in entries.items():
            t = text if case_sensitive else text.lower()
            if kw in t:
                results.append({
                    "source": source,
                    "file": f.name,
                    "id": tid,
                    "text": text,
                })
    return results


def search_by_id(text_id, lang="en"):
    """按ID查找"""
    for f, flang in get_all_files(lang):
        entries = parse_fmg(f)
        if text_id in entries:
            source = get_source(f, flang)
            return {
                "source": source,
                "file": f.name,
                "id": text_id,
                "text": entries[text_id],
            }
    return None


def search_file(file_pattern, lang="en", source_filter=None):
    """列出匹配文件的所有有效条目"""
    results = []
    for f, flang in get_all_files(lang):
        if file_pattern.lower() in f.name.lower():
            if source_filter and source_filter.lower() not in str(f.parent).lower():
                continue
            entries = parse_fmg(f)
            source = get_source(f, flang)
            for tid, text in sorted(entries.items(), key=lambda x: int(x[0])):
                results.append({
                    "source": source,
                    "file": f.name,
                    "id": tid,
                    "text": text,
                })
    return results


def find_item_info(item_name, lang="en"):
    """搜索物品名，同时查找对应的 Info/Caption/Effect"""
    name_results = []
    for f, flang in get_all_files(lang):
        if "Name" not in f.name:
            continue
        entries = parse_fmg(f)
        source = get_source(f, flang)
        for tid, text in entries.items():
            if item_name.lower() in text.lower():
                name_results.append({
                    "source": source,
                    "name_file": f.name,
                    "id": tid,
                    "name": text,
                })

    if not name_results:
        return [], []

    # 根据名称文件的类型，找对应的 Info/Caption 文件
    related = []
    for nr in name_results:
        base = re.sub(r'Name', '', nr['name_file'].replace('.fmg.xml', ''))
        for suffix in ['Info', 'Info2', 'Caption', 'Effect']:
            pattern = base + suffix
            for f, flang in get_all_files(lang):
                if f.name.startswith(pattern) or f.name.replace('_dlc01', '').replace('_dlc02', '').startswith(pattern):
                    entries = parse_fmg(f)
                    if nr['id'] in entries:
                        related.append({
                            "source": nr['source'],
                            "id": nr['id'],
                            "name": nr['name'],
                            "type": suffix,
                            "file": f.name,
                            "text": entries[nr['id']],
                        })

    return name_results, related


def find_dialogue(npc_name, lang="en"):
    """搜索NPC对话（在 TalkMsg 和 EventTextForTalk 中）"""
    results = []
    for f, flang in get_all_files(lang):
        fname = f.name.lower()
        if not any(kw.lower() in fname for kw in ['talkmsg', 'eventtextfortalk', 'goodsdialog', 'gr_dialogues']):
            continue
        entries = parse_fmg(f)
        source = get_source(f, flang)
        for tid, text in entries.items():
            if npc_name.lower() in text.lower():
                results.append({
                    "source": source,
                    "file": f.name,
                    "id": tid,
                    "text": text,
                })
    return results


# ─── JSON 导出（供其他脚本/分析使用）──────────────────────────────

def export_file(filepath, output_path=None):
    """将单个文件导出为 JSON"""
    entries = parse_fmg(filepath)
    if output_path is None:
        output_path = str(filepath).replace('.fmg.xml', '.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
    print(f"Exported {len(entries)} entries -> {output_path}")


def export_all(output_dir=None, lang="en"):
    """导出所有文件为 JSON"""
    if output_dir is None:
        output_dir = BASE / "json_exports"
    os.makedirs(output_dir, exist_ok=True)
    for f, _ in get_all_files(lang):
        entries = parse_fmg(f)
        out_name = f.name.replace('.fmg.xml', '.json')
        out_path = output_dir / out_name
        with open(out_path, 'w', encoding='utf-8') as fh:
            json.dump(entries, fh, ensure_ascii=False, indent=2)
    print(f"Exported all files -> {output_dir}")


# ─── CLI ─────────────────────────────────────────────────────────

def print_results(results, max_display=50):
    """格式化输出搜索结果"""
    if not results:
        print("No results found.")
        return
    count = len(results)
    for i, r in enumerate(results[:max_display]):
        print(f"\n[{r['source']}] {r['file']}  id={r['id']}")
        print(f"  {r['text']}")
    if count > max_display:
        print(f"\n... and {count - max_display} more results (use --max N to increase)")


def main():
    args = sys.argv[1:]

    # Parse --zh flag
    lang = "en"
    filtered_args = []
    for a in args:
        if a == "--zh":
            lang = "zh"
        else:
            filtered_args.append(a)
    args = filtered_args

    if len(args) < 1:
        print(__doc__)
        return

    cmd = args[0].lower()

    if cmd == "list":
        list_all(lang)

    elif cmd == "search":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py search <keyword> [--zh]")
            return
        results = search_all(args[1], lang)
        print(f"\nSearching for '{args[1]}'... found {len(results)} matches\n")
        print_results(results)

    elif cmd == "file":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py file <file_pattern> [--zh]")
            return
        pattern = args[1]
        source = args[2] if len(args) > 2 else None
        results = search_file(pattern, lang, source)
        print(f"\nFile: {pattern} -> {len(results)} valid entries\n")
        print_results(results, max_display=200)

    elif cmd == "id":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py id <text_id> [--zh]")
            return
        result = search_by_id(args[1], lang)
        if result:
            print(f"\n[{result['source']}] {result['file']}  id={result['id']}")
            print(f"  {result['text']}")
        else:
            print(f"ID '{args[1]}' not found.")

    elif cmd == "info":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py info <item_name> [--zh]")
            return
        name_results, related = find_item_info(args[1], lang)
        print(f"\n=== Names found: {len(name_results)} ===")
        for nr in name_results:
            print(f"  [{nr['source']}] {nr['name_file']}  id={nr['id']}: {nr['name']}")
        print(f"\n=== Related descriptions: {len(related)} ===")
        print_results(related)

    elif cmd == "dialogue":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py dialogue <npc_name> [--zh]")
            return
        results = find_dialogue(args[1], lang)
        print(f"\nDialogue mentioning '{args[1]}': {len(results)} matches\n")
        print_results(results, max_display=100)

    elif cmd == "grep":
        if len(args) < 2:
            print("Usage: python elden_text_toolkit.py grep <regex> [--zh] [category]")
            print("  category: name, info, caption, dialogue, ui, loading, tutorial, movie")
            return
        pattern = args[1]
        category = args[2] if len(args) > 2 else None
        try:
            regex = re.compile(pattern, re.IGNORECASE)
        except re.error as e:
            print(f"Invalid regex: {e}")
            return
        results = []
        for f, _ in get_all_files(lang):
            if category and classify_file(f.name) != category:
                continue
            entries = parse_fmg(f)
            source = get_source(f, lang)
            for tid, text in entries.items():
                if regex.search(text):
                    results.append({
                        "source": source,
                        "file": f.name,
                        "id": tid,
                        "text": text,
                    })
        print(f"\nRegex '{pattern}' (category={category or 'all'}): {len(results)} matches\n")
        print_results(results)

    elif cmd == "export":
        sub = args[1].lower() if len(args) > 1 else "all"
        if sub == "all":
            export_all(lang=lang)
        else:
            for f, _ in get_all_files(lang):
                if sub.lower() in f.name.lower():
                    export_file(f)

    elif cmd == "categories":
        for cat, keywords in CATEGORIES.items():
            files = [f.name for f, _ in get_all_files(lang) if classify_file(f.name) == cat]
            print(f"\n{cat} ({len(files)} files):")
            for fn in files:
                print(f"  {fn}")

    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
