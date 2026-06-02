#!/usr/bin/env python3
"""
艾尔登法环高速查询工具（依赖预构建索引）
用法:
  python query_elden.py search <keyword> [--zh] [--source MainGame|DLC] [--cat X] [--max N]
  python query_elden.py id <text_id> [--zh]
  python query_elden.py file <filename> [--zh]
  python query_elden.py info <item_name> [--zh]
  python query_elden.py dialogue <npc_keyword> [--zh]
  python query_elden.py grep <regex> [--zh] [--cat X]
  python query_elden.py files --cat <category> [--zh]
  python query_elden.py context <keyword> [--zh] [--radius 3]
  python query_elden.py stats
  python query_elden.py ls [--zh]

文本数据目录: GameTextEN/ (英文) + GameTextCN/ (简中)
索引文件: index/elden_text_index.json (首次使用前运行 python build_elden_index.py)
"""

import json
import re
import sys
from pathlib import Path

# Fix Windows console encoding for CJK output
try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except (AttributeError, OSError):
    pass

INDEX_FILE = Path(r"C:\Users\judge\projects\elden ring\index\elden_text_index.json")


def load_index():
    if not INDEX_FILE.exists():
        print("Index not found. Run: python build_elden_index.py")
        sys.exit(1)
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def search(idx, keyword, lang="en", source=None, cat=None, max_results=80):
    """Full-text search"""
    kw = keyword.lower()
    results = []
    for tid, entries in idx["_by_id"].items():
        for entry in entries:
            if entry.get("lang", "en") != lang:
                continue
            if source and entry["source"] != source:
                continue
            if cat:
                fkey = f"{entry.get('lang', 'en')}:{entry['file']}"
                finfo = idx["_files"].get(fkey, {})
                if finfo.get("category") != cat:
                    continue
            if kw in entry["text"].lower():
                results.append({"id": tid, **entry})
                if len(results) >= max_results * 3:
                    break
        if len(results) >= max_results * 3:
            break
    return results[:max_results]


def search_by_id(idx, text_id, lang="en", source=None, file=None):
    """Lookup by text ID, return all matches"""
    entries = idx["_by_id"].get(text_id, [])
    results = []
    for entry in entries:
        if entry.get("lang", "en") != lang:
            continue
        if source and entry["source"] != source:
            continue
        if file and entry["file"] != file:
            continue
        results.append({"id": text_id, **entry})
    return results


def search_info(idx, item_name, lang="en"):
    """Search item name + auto-find description"""
    name_matches = search(idx, item_name, lang=lang, cat="name", max_results=30)
    if not name_matches:
        return [], []

    file_lookup = {}
    for fname, finfo in idx["_files"].items():
        if finfo.get("lang", "en") != lang:
            continue
        # Strip lang: prefix from key to get real filename
        real_fname = fname.split(':', 1)[1] if ':' in fname else fname
        fn = real_fname.replace('.fmg.xml', '')
        file_lookup[fn] = fname

    related = []
    for nm in name_matches:
        base = re.sub(r'Name', '', nm['file'].replace('.fmg.xml', ''))
        tid = nm['id']
        for suffix in ['Info', 'Info2', 'Caption', 'Effect']:
            pattern = base + suffix
            for lookup_fn, real_fn in file_lookup.items():
                dlc_clean = re.sub(r'_dlc0[12]$', '', lookup_fn)
                if dlc_clean.startswith(pattern):
                    bare_fn = real_fn.split(':', 1)[1] if ':' in real_fn else real_fn
                    all_entries = search_by_id(idx, tid, lang=lang, file=bare_fn)
                    for entry in all_entries:
                        related.append({
                            "id": tid,
                            "name": nm['text'],
                            "type": suffix,
                            "file": bare_fn,
                            "source": entry['source'],
                            "text": entry['text'],
                        })
    return name_matches, related


def search_dialogue(idx, keyword, lang="en"):
    """Search dialogue for NPC mentions"""
    results = []
    kw = keyword.lower()
    for fname, finfo in idx["_files"].items():
        if finfo.get("lang", "en") != lang:
            continue
        if finfo['category'] != 'dialogue':
            continue
        # Strip lang: prefix for _by_source_cat lookup
        real_fname = fname.split(':', 1)[1] if ':' in fname else fname
        group_key = f"{finfo['source']}/{finfo['category']}/{lang}"
        entries = idx["_by_source_cat"].get(group_key, {}).get(real_fname, {})
        for tid, text in entries.items():
            if kw in text.lower():
                results.append({
                    "id": tid,
                    "source": finfo['source'],
                    "file": real_fname,
                    "text": text,
                })
    return results


def context_search(idx, keyword, lang="en", radius=3):
    """Search dialogue with surrounding lines"""
    results = []
    kw = keyword.lower()
    for fname, finfo in idx["_files"].items():
        if finfo.get("lang", "en") != lang:
            continue
        if finfo['category'] != 'dialogue':
            continue
        # Strip lang: prefix for _by_source_cat lookup
        real_fname = fname.split(':', 1)[1] if ':' in fname else fname
        group_key = f"{finfo['source']}/{finfo['category']}/{lang}"
        entries = idx["_by_source_cat"].get(group_key, {}).get(real_fname, {})
        sorted_entries = sorted(entries.items(), key=lambda x: int(x[0]))
        for i, (tid, text) in enumerate(sorted_entries):
            if kw in text.lower():
                ctx = []
                start = max(0, i - radius)
                end = min(len(sorted_entries), i + radius + 1)
                for j in range(start, end):
                    ctx_tid, ctx_text = sorted_entries[j]
                    ctx.append({"id": ctx_tid, "text": ctx_text, "is_match": ctx_tid == tid})
                results.append({
                    "source": finfo['source'],
                    "file": real_fname,
                    "context": ctx,
                })
    return results


def list_file_content(idx, file_pattern, lang="en"):
    """List all entries in a file"""
    for fname in idx["_files"]:
        if file_pattern.lower() in fname.lower():
            finfo = idx["_files"][fname]
            if finfo.get("lang", "en") != lang:
                continue
            # Strip lang: prefix for _by_source_cat lookup
            real_fname = fname.split(':', 1)[1] if ':' in fname else fname
            group_key = f"{finfo['source']}/{finfo['category']}/{lang}"
            entries = idx["_by_source_cat"].get(group_key, {}).get(real_fname, {})
            return {
                "file": real_fname,
                "source": finfo['source'],
                "category": finfo['category'],
                "count": len(entries),
                "entries": dict(sorted(entries.items(), key=lambda x: int(x[0]))),
            }
    return None


def print_results(results, max_display=60):
    if not results:
        print("(no results)")
        return
    count = len(results)
    for r in results[:max_display]:
        print(f"\n[{r.get('source', '?')}] {r.get('file', '?')}  id={r.get('id', '?')}")
        print(f"  {r['text']}")
    if count > max_display:
        print(f"\n... and {count - max_display} more (use --max N to see more)")


# ── CLI ────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]

    source_filter = None
    cat_filter = None
    max_results = 80
    lang = "en"

    i = 0
    while i < len(args):
        if args[i] == "--source" and i + 1 < len(args):
            source_filter = args[i + 1]
            del args[i:i+2]
        elif args[i] == "--cat" and i + 1 < len(args):
            cat_filter = args[i + 1]
            del args[i:i+2]
        elif args[i] == "--max" and i + 1 < len(args):
            max_results = int(args[i + 1])
            del args[i:i+2]
        elif args[i] == "--zh":
            lang = "zh"
            del args[i]
        else:
            i += 1

    if not args:
        print(__doc__)
        return

    cmd = args[0].lower()
    idx = load_index()

    if cmd == "search":
        if len(args) < 2:
            print("Usage: query_elden.py search <keyword> [--zh] [--source X] [--cat X] [--max N]")
            return
        results = search(idx, args[1], lang, source_filter, cat_filter, max_results)
        print(f"\n'{args[1]}' -> {len(results)} results\n")
        print_results(results, max_results)

    elif cmd == "id":
        if len(args) < 2:
            print("Usage: query_elden.py id <text_id> [--zh]")
            return
        results = search_by_id(idx, args[1], lang)
        if results:
            for r in results:
                print(f"\n[{r['source']}] {r['file']}  id={r['id']}")
                print(f"  {r['text']}")
        else:
            print(f"ID '{args[1]}' not found.")

    elif cmd == "info":
        if len(args) < 2:
            print("Usage: query_elden.py info <item_name> [--zh]")
            return
        names, related = search_info(idx, args[1], lang)
        print(f"\n=== Names ({len(names)}) ===")
        for n in names[:20]:
            print(f"  [{n['source']}] {n['file']}  id={n['id']}: {n['text']}")
        print(f"\n=== Descriptions ({len(related)}) ===")
        print_results(related, max_results)

    elif cmd == "dialogue":
        if len(args) < 2:
            print("Usage: query_elden.py dialogue <npc_keyword> [--zh]")
            return
        results = search_dialogue(idx, args[1], lang)
        print(f"\nDialogue containing '{args[1]}': {len(results)} matches\n")
        print_results(results, max_results)

    elif cmd == "grep":
        if len(args) < 2:
            print("Usage: query_elden.py grep <regex> [--zh] [--cat X]")
            return
        try:
            rgx = re.compile(args[1], re.IGNORECASE)
        except re.error as e:
            print(f"Invalid regex: {e}")
            return
        results = []
        for tid, entries in idx["_by_id"].items():
            for entry in entries:
                if entry.get("lang", "en") != lang:
                    continue
                if cat_filter:
                    fkey = f"{entry.get('lang', 'en')}:{entry['file']}"
                    finfo = idx["_files"].get(fkey, {})
                    if finfo.get("category") != cat_filter:
                        continue
                if rgx.search(entry["text"]):
                    results.append({"id": tid, **entry})
                    if len(results) >= max_results:
                        break
            if len(results) >= max_results:
                break
        print(f"\nRegex '{args[1]}' -> {len(results)} matches\n")
        print_results(results, max_results)

    elif cmd == "file":
        if len(args) < 2:
            print("Usage: query_elden.py file <filename_pattern> [--zh]")
            return
        result = list_file_content(idx, args[1], lang)
        if result:
            print(f"\n{result['file']} [{result['source']}/{result['category']}] — {result['count']} entries\n")
            for tid, text in result['entries'].items():
                print(f"[{tid}] {text}")
        else:
            print(f"No file matching '{args[1]}'")

    elif cmd == "files":
        files = [(fname, finfo) for fname, finfo in idx["_files"].items()
                 if finfo.get("lang", "en") == lang
                 and (not cat_filter or finfo['category'] == cat_filter)]
        if source_filter:
            files = [(n, i) for n, i in files if i['source'] == source_filter]
        for fname, finfo in sorted(files):
            display_fn = fname.split(':', 1)[1] if ':' in fname else fname
            print(f"[{finfo['source']}/{finfo['category']}] {display_fn}  ({finfo['entry_count']} entries)")
        if not files:
            print("(no files)")

    elif cmd == "context":
        if len(args) < 2:
            print("Usage: query_elden.py context <keyword> [--zh] [--radius 3]")
            return
        radius = 3
        for j, a in enumerate(args):
            if a == "--radius" and j + 1 < len(args):
                radius = int(args[j + 1])
        results = context_search(idx, args[1], lang, radius)
        print(f"\nContext search '{args[1]}': {len(results)} matches\n")
        for i, r in enumerate(results[:30]):
            print(f"\n-- [{r['source']}] {r['file']} --")
            for ctx in r['context']:
                marker = ">>>" if ctx['is_match'] else "   "
                print(f"  {marker} [{ctx['id']}] {ctx['text']}")

    elif cmd == "stats":
        meta = idx["_meta"]
        print(f"Total entries: {meta['total_entries']}")
        print(f"Total files:   {meta['total_files']}")
        from collections import defaultdict
        by_cat = defaultdict(int)
        by_lang = defaultdict(int)
        for finfo in idx["_files"].values():
            l = finfo.get("lang", "en")
            by_cat[f"{finfo['source']}/{finfo['category']}/{l}"] += finfo['entry_count']
            by_lang[l] += finfo['entry_count']
        for l, count in sorted(by_lang.items()):
            label = "English" if l == "en" else "中文"
            print(f"  [{label}] {count:>8d} entries")
        for k, v in sorted(by_cat.items()):
            print(f"  {k:<45s} {v:>6d} entries")

    elif cmd == "ls":
        for fname in sorted(idx["_files"].keys()):
            finfo = idx["_files"][fname]
            l = finfo.get("lang", "en")
            if lang == "zh" and l != "zh":
                continue
            if lang == "en" and l == "zh":
                continue
            display_fn = fname.split(':', 1)[1] if ':' in fname else fname
            print(f"[{finfo['source']}] {display_fn}  ({finfo['entry_count']} entries, cat={finfo['category']})")

    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)


if __name__ == "__main__":
    main()
