"""
Extract all proper nouns from Elden Ring name files.
Filters weapon infusions, deduplicates, and organizes by category.
Outputs organized JSON for dictionary generation.
"""
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(BASE_DIR, 'MainGame')
DLC = os.path.join(BASE_DIR, 'DLC_Shadow of the Erdtree')

def parse_xml(filepath):
    """Parse an FMG XML file, return list of (text_id, content) tuples."""
    results = []
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        for text_elem in root.iter('text'):
            tid = text_elem.get('id')
            content = text_elem.text
            if content and content.strip() and content != '%null%':
                results.append((tid, content.strip()))
    except Exception as e:
        print(f"  WARN: {filepath}: {e}")
    return results

def get_name_files():
    """Find all *Name.fmg.xml files (name category only)."""
    files = []
    for base, source in [(MAIN, 'MainGame'), (DLC, 'DLC')]:
        if not os.path.isdir(base):
            continue
        for fname in sorted(os.listdir(base)):
            # Only process Name files (skip Caption, Info, Effect, etc.)
            if fname.endswith('.fmg.xml') and 'Name' in fname and 'Caption' not in fname and 'Info' not in fname:
                filepath = os.path.join(base, fname)
                files.append((fname, filepath, source))
    return files

def categorize_file(fname):
    """Categorize a name file by its prefix."""
    fname_lower = fname.lower()
    if 'accessoryname' in fname_lower:
        return 'talismans'
    if 'artsname' in fname_lower:
        return 'ashes_of_war'
    if 'gemname' in fname_lower:
        return 'crystal_tears'
    if 'goodsname' in fname_lower:
        return 'items'
    if 'magicname' in fname_lower:
        return 'magic'
    if 'npcname' in fname_lower:
        return 'npcs'
    if 'placename' in fname_lower:
        return 'places'
    if 'protectorname' in fname_lower:
        return 'armor'
    if 'weaponname' in fname_lower:
        return 'weapons'
    if 'textembedimagename' in fname_lower:
        return 'tutorial_images'
    return 'other'

def main():
    all_names = defaultdict(list)
    stats = defaultdict(lambda: {'total': 0, 'filtered': 0, 'unique': 0})

    # Load index for captions/info lookup
    index_path = os.path.join(BASE_DIR, 'index', 'elden_text_index.json')
    index = {}
    if os.path.exists(index_path):
        with open(index_path, 'r', encoding='utf-8') as f:
            index = json.load(f)

    files = get_name_files()
    print(f"Processing {len(files)} files...")

    for fname, filepath, source in files:
        cat = categorize_file(fname)
        entries = parse_xml(filepath)

        if cat == 'weapons':
            # Filter infusion variants: base weapons have ID % 1000 == 0
            all_weapon_entries = entries
            base_entries = [(tid, name) for tid, name in entries
                          if int(tid) % 1000 == 0 and name != 'Unarmed']
            stats[cat]['total'] += len(all_weapon_entries)
            stats[cat]['filtered'] += len(base_entries)
            entries = base_entries

        # Skip placeholder/loading entries
        entries = [(tid, name) for tid, name in entries
                   if name not in ('%null%', 'Unarmed', 'Loading...', '')]

        if entries:
            all_names[cat].extend([(tid, name, source, fname) for tid, name in entries])
            stats[cat]['total'] += len(entries)

    # Deduplicate and sort
    result = {}
    for cat, items in sorted(all_names.items()):
        # Build unique set by display name (case-insensitive)
        seen = {}
        for tid, name, source, fname in items:
            key = name.lower()
            if key not in seen:
                seen[key] = {
                    'name': name,
                    'text_ids': [tid],
                    'sources': [f'{source}/{fname}'],
                }
            else:
                seen[key]['text_ids'].append(tid)
                if f'{source}/{fname}' not in seen[key]['sources']:
                    seen[key]['sources'].append(f'{source}/{fname}')

        unique = sorted(seen.values(), key=lambda x: x['name'].lower())
        result[cat] = unique
        stats[cat]['unique'] = len(unique)
        print(f"  {cat}: {stats[cat]['total']} total → {len(unique)} unique")

    # Save result
    output_path = os.path.join(BASE_DIR, 'dictionary_names.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"\nSaved {sum(len(v) for v in result.values())} unique names to {output_path}")
    print("\n=== Summary ===")
    total = 0
    for cat in sorted(result.keys()):
        count = len(result[cat])
        total += count
        print(f"  {cat}: {count}")
    print(f"  TOTAL: {total}")

if __name__ == '__main__':
    main()
