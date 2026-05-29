"""
Generate Elden Ring dictionary entries from game text files.
Uses Chinese (zhoCN) names paired with Chinese descriptions.
Name prefix → Caption/Info prefix mapping handles cross-file lookups.
"""
import json
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
CN_DIR = os.path.join(BASE, 'GameTextCN', 'GR', 'data', 'INTERROOT_win64', 'msg', 'zhoCN')
EN_MAIN = os.path.join(BASE, 'MainGame')
EN_DLC = os.path.join(BASE, 'DLC_Shadow of the Erdtree')

# Mapping from Name prefix to related prefixes for captions/infos
NAME_TO_RELATED = {
    'WeaponName': ['WeaponCaption', 'WeaponInfo', 'WeaponEffect'],
    'ProtectorName': ['ProtectorCaption', 'ProtectorInfo'],
    'AccessoryName': ['AccessoryCaption', 'AccessoryInfo'],
    'GoodsName': ['GoodsCaption', 'GoodsInfo', 'GoodsInfo2'],
    'ArtsName': ['ArtsCaption'],
    'GemName': ['GemCaption', 'GemInfo', 'GemEffect'],
}

def parse_xml(filepath):
    """Parse FMG XML, return dict of {text_id: content}."""
    results = {}
    try:
        tree = ET.parse(filepath)
        for t in tree.getroot().iter('text'):
            content = t.text
            if content and content.strip() and content != '%null%':
                results[t.get('id')] = content.strip()
    except Exception as e:
        print(f"  WARN: {filepath}: {e}")
    return results

def load_all_sources():
    """Load ALL Chinese text files into a single lookup by ID."""
    cn_all = {}
    if os.path.isdir(CN_DIR):
        for fname in os.listdir(CN_DIR):
            if fname.endswith('.fmg.xml'):
                filepath = os.path.join(CN_DIR, fname)
                cn_all.update(parse_xml(filepath))
    print(f"  Loaded {len(cn_all)} Chinese text entries")
    return cn_all

def load_name_and_desc(name_prefix, source_dirs):
    """Load Name entries + their related Caption/Info entries by ID."""
    related_prefixes = NAME_TO_RELATED.get(name_prefix, [])
    names = {}     # id -> English name
    descs = {}     # id -> Chinese description (caption or info)

    for src_dir, tag in source_dirs:
        if not os.path.isdir(src_dir):
            continue
        # Load name files
        for fname in os.listdir(src_dir):
            if not fname.endswith('.fmg.xml'):
                continue
            filepath = os.path.join(src_dir, fname)
            fname_lower = fname.lower()

            if fname.startswith(name_prefix) and 'name' in fname_lower:
                names.update(parse_xml(filepath))

        # Load related caption/info files
        for rp in related_prefixes:
            for fname in os.listdir(src_dir):
                if fname.startswith(rp) and fname.endswith('.fmg.xml'):
                    filepath = os.path.join(src_dir, fname)
                    fname_lower = fname.lower()
                    if 'caption' in fname_lower or 'info' in fname_lower:
                        descs.update(parse_xml(filepath))

    return names, descs

def clean_cn_text(text):
    """Remove [ERROR] prefix from Chinese text, or return None if nothing useful remains."""
    if not text:
        return None
    text = text.strip()
    # If it's just [ERROR], no useful Chinese text
    if text == '[ERROR]':
        return None
    # If it starts with [ERROR] but has content after, keep the content
    if text.startswith('[ERROR]'):
        text = text[7:]  # len('[ERROR]') = 7
    # Remove XML tags
    import re
    text = re.sub(r'<\?[^>]*\?>', '', text)
    text = text.strip()
    if not text:
        return None
    return text

def is_skip_entry(en_name):
    """Skip character creator entries and other non-dictionary items."""
    skip_patterns = [
        'Type 1', 'Type 2', 'Type 3', 'Type 4', 'Type 5', 'Type 6', 'Type 7',
        'Type 8', 'Type 9', 'Type 10', 'Type 11', 'Type 12', 'Type 13', 'Type 14',
        'Type 15', 'Type 16', 'Type 17', 'Type 18', 'Type 19', 'Type 20',
        'Loading...', '%null%', 'Unarmed', 'dummy', 'DLC dummy', '',
    ]
    return en_name in skip_patterns

def is_infusion_weapon(tid):
    try:
        return int(tid) % 1000 != 0
    except:
        return False

def generate_entries(name_prefix, source_dirs, cn_lookup, filter_fn=None):
    """Generate dictionary entries with CN name + CN description."""
    en_names, en_descs = load_name_and_desc(name_prefix, source_dirs)
    entries = []

    for tid, en_name in sorted(en_names.items()):
        if filter_fn and filter_fn(tid):
            continue
        if is_skip_entry(en_name):
            continue
        # Skip entries with only numeric or single-char names (artifacts)
        if len(en_name) <= 1:
            continue

        raw_cn = cn_lookup.get(tid, '')
        cn_name = clean_cn_text(raw_cn)
        if cn_name is None:
            continue  # No valid Chinese name available

        raw_desc = en_descs.get(tid, '') or cn_lookup.get(tid, '')
        desc = clean_cn_text(raw_desc) or ''

        entries.append({
            'id': tid,
            'name': cn_name,
            'en_name': en_name,
            'desc': desc,
        })

    return entries

def main():
    source_dirs = [(EN_MAIN, 'MainGame'), (EN_DLC, 'DLC')]

    print("Loading Chinese text...")
    cn_lookup = load_all_sources()

    categories = {
        'weapons': ('WeaponName', lambda tid: is_infusion_weapon(tid) or int(tid) < 100000),
        'armor': ('ProtectorName', None),
        'talismans': ('AccessoryName', None),
        'ashes_of_war': ('ArtsName', None),
        'crystal_tears': ('GemName', None),
        'items': ('GoodsName', None),
    }

    output = {}
    total = 0
    for cat_key, (prefix, filter_fn) in categories.items():
        print(f"Generating {cat_key}...")
        entries = generate_entries(prefix, source_dirs, cn_lookup, filter_fn=filter_fn)
        with_desc = sum(1 for e in entries if e['desc'] and e['desc'] != e['name'])
        print(f"  {len(entries)} entries ({with_desc} with descriptions)")
        output[cat_key] = entries
        total += len(entries)

    outpath = os.path.join(BASE, 'dictionary_entries.json')
    with open(outpath, 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {total} entries to {outpath}")

if __name__ == '__main__':
    main()
