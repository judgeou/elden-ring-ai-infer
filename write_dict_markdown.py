"""
Convert dictionary_entries.json into markdown sections and append to elden_ring_dictionary.md.
"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
DICT_PATH = os.path.join(BASE, 'elden_ring_dictionary.md')

WEAPON_TYPE_KEYWORDS = [
    (' Daggers', ['Dagger', 'Knife', 'Blade of Calling', 'Blade of Gold', 'Blade of Gold and Shadow']),
    (' Straight Swords', ['Short Sword', 'Broadsword', 'Longsword', 'Straight Sword', 'Lordsworn', 'Sword of Night', 'Sword of Light', 'Sword of St Trina']),
    (' Greatswords', ['Greatsword', 'Great Sword', 'Knight\'s Greatsword']),
    (' Colossal Swords', ['Colossal Sword']),
    (' Thrusting Swords', ['Rapier', 'Estoc', 'Thrusting Sword']),
    (' Heavy Thrusting Swords', ['Heavy Thrusting Sword', 'Great Épée', 'Helice']),
    (' Curved Swords', ['Curved Sword', 'Scimitar', 'Falchion', 'Shotel', 'Shamshir', 'Flowing', 'Bandit\'s Curved']),
    (' Curved Greatswords', ['Curved Greatsword', 'Dismounter']),
    (' Katanas', ['Katana', 'Uchigatana', 'Nagakiba']),
    (' Great Katanas', ['Great Katana']),
    (' Twinblades', ['Twinblade', 'Twin Blade']),
    (' Axes', ['Axe', 'Hatchet', 'Cleaver', 'Forked']),
    (' Greataxes', ['Greataxe', 'Great Axe', 'Crescent Moon']),
    (' Hammers', ['Hammer', 'Mace', 'Morning Star', 'Club', 'Warpick']),
    (' Great Hammers', ['Great Hammer', 'Greathammer', 'Great Mace', 'Great Club', 'Brick Hammer', 'Beastclaw']),
    (' Flails', ['Flail', 'Chainlink']),
    (' Spears', ['Spear', 'Pike', 'Lance', 'Partisan', 'Cross-Naginata']),
    (' Great Spears', ['Great Spear', 'Mohgwyn', 'Treespear', 'Serpent-Hunter']),
    (' Halberds', ['Halberd', 'Glaive', 'Lucerne', 'Vulgar Militia']),
    (' Reapers/Scythes', ['Scythe', 'Reaper', 'Sickle']),
    (' Whips', ['Whip', 'Thorned Whip', 'Urumi']),
    (' Fists', ['Fist', 'Caestus', 'Iron Ball', 'Star Fist', 'Katar', 'Clinging', 'Golem Fist', 'Grafted Dragon', 'Pata']),
    (' Claws', ['Claw', 'Raptor', 'Hookclaw', 'Venomous']),
    (' Light Bows', ['Shortbow', 'Composite Bow', 'Misbegotten', 'Red Branch', 'Harp']),
    (' Bows', ['Bow', 'Longbow', 'Serpent Bow', 'Black Bow', 'Albinauric Bow', 'Horn Bow', 'Erdtree Bow']),
    (' Greatbows', ['Greatbow']),
    (' Crossbows', ['Crossbow', 'Arbalest', 'Crepus', 'Pulley']),
    (' Ballistas', ['Ballista', 'Jar Cannon']),
    (' Glintstone Staffs', ['Staff', 'Glintstone']),
    (' Sacred Seals', ['Seal']),
    (' Small Shields', ['Small Shield', 'Buckler', 'Perfumer\'s Shield', 'Shield of Night']),
    (' Medium Shields', ['Medium Shield', '-kite Shield', 'Heater Shield', 'Round Shield', 'Wooden Shield', 'Blue-Gold', 'Inverted Hawk', 'Messmer', 'Wolf Crest', 'Beast Crest', 'Red Crest', 'Blue Crest', 'Mirror Shield', 'Shield of the Guilty', 'Twinbird', 'Pillory', 'Ice Crest', 'Scorpion', 'Sun Realm']),
    (' Greatshields', ['Greatshield', 'Towershield', 'Jellyfish Shield', 'Fingerprint', 'One-Eyed', 'Visage', 'Erdtree Greatshield', 'Haligtree Crest', 'Crucible Hornshield', 'Dragonclaw', 'Briar', 'Ant Skull']),
    (' Torches', ['Torch', 'Lantern', 'Candletree']),
    (' Ammunition', ['Arrow', 'Bolt', 'Greatarrow', 'Greatbolt', 'Ballista Bolt']),
]

def categorize_weapon(name):
    for cat, keywords in WEAPON_TYPE_KEYWORDS:
        for kw in keywords:
            if kw in name:
                return cat
    return ' Other'

def clean_desc(desc):
    """Clean up description text for markdown."""
    if not desc:
        return ''
    # Remove newlines, collapse spaces
    desc = desc.replace('\n', '').replace('\r', '')
    desc = re.sub(r'\s+', ' ', desc)
    # Truncate very long descriptions
    if len(desc) > 300:
        desc = desc[:300] + '...'
    return desc.strip()

def write_section(f, title, entries, brief=False):
    """Write a section of dictionary entries."""
    f.write(f'### {title}\n\n')
    for entry in entries:
        name = entry['name']
        desc = clean_desc(entry['desc'])
        if desc and desc != name:
            f.write(f'- **{name}** — {desc}\n')
        else:
            f.write(f'- **{name}**\n')
    f.write('\n')

def main():
    with open('dictionary_entries.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    sections = []

    # === Weapons ===
    print("Formatting weapons...")
    weapons = data['weapons']
    weapon_cats = {}
    for w in weapons:
        cat = categorize_weapon(w['en_name'])
        weapon_cats.setdefault(cat, []).append(w)

    section = ['## 四、武器\n']
    # Sort categories in a logical order
    cat_order = [c for c, _ in WEAPON_TYPE_KEYWORDS] + [' Other']
    for cat in cat_order:
        if cat in weapon_cats and weapon_cats[cat]:
            items = sorted(weapon_cats[cat], key=lambda x: x['name'])
            section.append(f'### {cat.strip()}\n')
            for w in items:
                desc = clean_desc(w['desc'])
                section.append(f'- **{w["name"]}** ({w["en_name"]}) — {desc}\n')
            section.append('\n')
    sections.append('\n'.join(section))

    # === Armor ===
    print("Formatting armor...")
    section = ['## 五、防具\n']
    # Group by body part pattern
    head = [a for a in data['armor'] if any(k in a['en_name'] for k in ['Helm', 'Hood', 'Crown', 'Mask', 'Head', 'Hat', 'Cap', 'Cowl', 'Circlet'])]
    chest = [a for a in data['armor'] if any(k in a['en_name'] for k in ['Armor', 'Robe', 'Garb', 'Surcoat', 'Attire', 'Mail', 'Plate', 'Dress', 'Tunic', 'Mantle', 'Jacket'])]
    arms = [a for a in data['armor'] if any(k in a['en_name'] for k in ['Gauntlet', 'Gloves', 'Bracelet', 'Manchettes', 'Bracer', 'Armband'])]
    legs = [a for a in data['armor'] if any(k in a['en_name'] for k in ['Greaves', 'Leggings', 'Trousers', 'Boots', 'Locloth', 'Kilt', 'Breeches', 'Skirt'])]
    rest = [a for a in data['armor'] if a not in head + chest + arms + legs]

    for group_name, group_items in [('头部', head), ('胴体', chest), ('手部', arms), ('腿部', legs), ('其他', rest)]:
        section.append(f'### {group_name}\n')
        for a in sorted(group_items, key=lambda x: x['name']):
            desc = clean_desc(a['desc'])
            section.append(f'- **{a["name"]}** ({a["en_name"]}) — {desc}\n')
        section.append('\n')
    sections.append('\n'.join(section))

    # === Talismans ===
    print("Formatting talismans...")
    section = ['## 六、护符\n']
    for t in sorted(data['talismans'], key=lambda x: x['name']):
        desc = clean_desc(t['desc'])
        section.append(f'- **{t["name"]}** ({t["en_name"]}) — {desc}\n')
    sections.append('\n'.join(section))

    # === Ashes of War ===
    print("Formatting ashes of war...")
    section = ['## 七、战灰\n']
    for a in sorted(data['ashes_of_war'], key=lambda x: x['name']):
        desc = clean_desc(a['desc'])
        section.append(f'- **{a["name"]}** ({a["en_name"]}) — {desc}\n')
    sections.append('\n'.join(section))

    # === Crystal Tears ===
    print("Formatting crystal tears...")
    section = ['## 八、露滴\n']
    for t in sorted(data['crystal_tears'], key=lambda x: x['name']):
        desc = clean_desc(t['desc'])
        section.append(f'- **{t["name"]}** ({t["en_name"]}) — {desc}\n')
    sections.append('\n'.join(section))

    # === Items ===
    print("Formatting items...")
    # Categorize items
    key_items = []
    consumables = []
    crafting = []
    spell_items = []
    other_items = []

    spell_keywords = ['Sorcery', 'Incantation', 'Glintstone', 'Comet', 'Star', 'Moon', 'Flame', 'Lightning', 'Dragon', 'Frenzy', 'Bloodflame', 'Bestial', 'Giant', 'Godslay', 'Rotten', 'Death', 'Black Flame', 'Frozen', 'Magma', 'Poison', 'Discus', 'Briar', 'Night', 'Eternal', 'Darkness', 'Oracle', 'Thorn', 'Flame of', 'Wrath of', 'Litany', 'Law of', 'Protection of', 'Barrier of', 'Blessing of', 'Lord\'s', 'Scouring', 'Immutable', 'Golden', 'Erdtree', 'Elden', 'Ancient', 'O', 'Flame!', 'Catch', 'Roar', 'Claw', 'Maw', 'Aspect', 'Lansseax', 'Fortissax', 'Placidusax', 'Agheel', 'Adula', 'Smarag', 'Borealis', 'Ekzykes', 'Theodorix', 'Greyoll']

    key_item_keywords = ['Key', 'Medallion', 'Bell Bearing', 'Great Rune', 'Remembrance', 'Larval Tear', 'Deathroot', 'Mending Rune', 'Cursemark', 'Needle', 'Amber', 'Starlight', 'Finger Slayer', 'Blade of', 'Secret']

    for item in data['items']:
        en = item['en_name']
        cn = item['name']

        # Check if it's a spell
        is_spell = cn.endswith(('魔法', '祷告'))
        if not is_spell:
            # Check keywords
            for kw in spell_keywords:
                if kw.lower() in en.lower():
                    is_spell = True
                    break

        if is_spell:
            spell_items.append(item)
        elif any(kw.lower() in en.lower() for kw in key_item_keywords):
            key_items.append(item)
        elif any(kw in en for kw in ['Cookbook', 'Book', 'Scroll', 'Prayerbook']):
            key_items.append(item)
        elif any(kw in cn for kw in ['制作', '笔记', '铃珠', '追忆', '大卢恩', '死根', '修复卢恩', '针', '钥匙', '符节']):
            key_items.append(item)
        else:
            consumables.append(item)

    section = ['## 九、物品与关键道具\n']
    for group_name, group_items in [('关键道具', key_items), ('魔法与祷告', spell_items), ('消耗品与材料', consumables)]:
        section.append(f'### {group_name}\n')
        for i in sorted(group_items, key=lambda x: x['name']):
            desc = clean_desc(i['desc'])
            section.append(f'- **{i["name"]}** ({i["en_name"]}) — {desc}\n')
        section.append('\n')
    sections.append('\n'.join(section))

    # Write sections to dictionary file
    print(f"Appending sections to {DICT_PATH}...")

    # Read existing content
    with open(DICT_PATH, 'r', encoding='utf-8') as f:
        existing = f.read()

    # Append all new sections
    with open(DICT_PATH, 'a', encoding='utf-8') as f:
        for section in sections:
            f.write(section)

    print("Done!")

if __name__ == '__main__':
    main()
