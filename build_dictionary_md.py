"""
Build the complete elden_ring_dictionary.md from:
1. Hand-written NPC + Places sections (already in the file)
2. Auto-generated weapons/armor/talismans/ashes/tears/items sections
3. New manual section for Factions & Concepts
"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
DICT_PATH = os.path.join(BASE, 'elden_ring_dictionary.md')

def clean_desc(desc):
    if not desc:
        return ''
    desc = desc.replace('\n', '').replace('\r', '')
    desc = re.sub(r'\s+', ' ', desc)
    desc = re.sub(r'<\?[^>]*\?>', '', desc)
    if len(desc) > 300:
        desc = desc[:300] + '...'
    return desc.strip()

def categorize_weapon(name):
    """Categorize weapon by type keywords."""
    categories = [
        ('Daggers', ['Dagger', 'Knife', 'Blade of Calling', 'Blade of Gold']),
        ('Straight Swords', ['Short Sword', 'Broadsword', 'Longsword', 'Straight Sword', 'Lordsworn', 'Sword of Night', 'Sword of Light', 'Sword of St']),
        ('Greatswords', ['Greatsword', 'Great Sword', 'Knight\'s Greatsword', 'Claymore', 'Iron Greatsword', 'Bastard Sword', 'Flamberge']),
        ('Colossal Swords', ['Colossal Sword', 'Colossal Greatsword']),
        ('Thrusting Swords', ['Rapier', 'Estoc', 'Noble\'s Estoc', 'Frozen Needle', 'Antspur', 'Rogier\'s Rapier', 'Cleanrot Knight\'s Sword']),
        ('Heavy Thrusting Swords', ['Heavy Thrusting Sword', 'Great Épée', 'Helice', 'Godskin Stitcher', 'Dragon King']),
        ('Curved Swords', ['Curved Sword', 'Scimitar', 'Falchion', 'Shotel', 'Shamshir', 'Flowing', 'Bandit\'s', 'Magma Blade', 'Nox Flowing', 'Eclipse Shotel', 'Serpent-God', 'Beastman']),
        ('Curved Greatswords', ['Curved Greatsword', 'Dismounter', 'Omen Cleaver', 'Monk\'s Flameblade', 'Beastman\'s Cleaver', 'Zamor', 'Morgott\'s Cursed']),
        ('Katanas', ['Katana', 'Uchigatana', 'Nagakiba', 'Rivers of Blood', 'Moonveil', 'Meteoric Ore', 'Dragonscale', 'Serpentbone', 'Hand of Malenia', 'Star-Lined']),
        ('Great Katanas', ['Great Katana']),
        ('Twinblades', ['Twinblade', 'Twin Blade', 'Godskin Peeler', 'Eleonora\'s Poleblade', 'Gargoyle\'s Twinblade', 'Gargoyle\'s Black Blades', 'Black Steel Twinblade']),
        ('Axes', ['Axe', 'Hatchet', 'Cleaver', 'Forked', 'Hand Axe', 'Battle Axe', 'Warpick', 'Warped Axe', 'Jawbone', 'Iron Cleaver', 'Highland', 'Ripple Blade', 'Celebrant\'s Cleaver', 'Stormhawk', 'Sacrificial', 'Rosus']),
        ('Greataxes', ['Greataxe', 'Great Axe', 'Crescent Moon', 'Longhaft', 'Executioner\'s', 'Great Omenkiller', 'Gargoyle\'s', 'Winged Greathorn', 'Axe of God']),
        ('Hammers', ['Hammer', 'Mace', 'Morning Star', 'Club', 'Curved Club', 'Spiked Club', 'Stone Club', 'Warpick', 'Varre\'s Bouquet', 'Marrred', 'Ringed Finger', 'Scepter of']),
        ('Great Hammers', ['Great Hammer', 'Greathammer', 'Great Mace', 'Great Club', 'Brick Hammer', 'Beastclaw', 'Curved Great Club', 'Celebrant\'s Skull', 'Cranial Vessel', 'Devourer\'s Scepter', 'Rotten Battle', 'Pickaxe', 'Envoy\'s', 'Staff of the Avatar']),
        ('Flails', ['Flail', 'Chainlink', 'Bastard\'s Stars', 'Family Heads', 'Nightrider Flail']),
        ('Spears', ['Spear', 'Pike', 'Lance', 'Partisan', 'Cross-Naginata', 'Clayman\'s Harpoon', 'Celebrant\'s Rib-Rake', 'Torchpole', 'Spiked Spear', 'Short Spear', 'Iron Spear', 'Cleanrot Spear', 'Rotten Crystal', 'Crystal Spear', 'Death Ritual', 'Inquisitor\'s']),
        ('Great Spears', ['Great Spear', 'Mohgwyn', 'Treespear', 'Serpent-Hunter', 'Siluria\'s', 'Vyke\'s', 'Bloodfiend\'s']),
        ('Halberds', ['Halberd', 'Glaive', 'Lucerne', 'Vulgar Militia', 'Banished Knight\'s', 'Commander\'s', 'Nightrider', 'Pest\'s', 'Guardian\'s', 'Golden', 'Loretta\'s', 'Dragon']),
        ('Reapers/Scythes', ['Scythe', 'Reaper', 'Sickle', 'Grave Scythe', 'Halo Scythe', 'Winged Scythe']),
        ('Whips', ['Whip', 'Thorned', 'Urumi', 'Magma Whip', 'Hoslow\'s Petal', 'Giant\'s Red Braid', 'Fire Giant\'s']),
        ('Fists', ['Fist', 'Caestus', 'Iron Ball', 'Star Fist', 'Katar', 'Clinging', 'Golem Fist', 'Grafted Dragon', 'Pata', 'Spiked Caestus', 'Veteran\'s', 'Madding', 'Poisoned Hand', 'Hand-to-Hand']),
        ('Claws', ['Claw', 'Raptor', 'Hookclaw', 'Venomous', 'Bloodhound Claws']),
        ('Light Bows', ['Shortbow', 'Composite', 'Misbegotten', 'Red Branch', 'Harp']),
        ('Bows', ['Bow', 'Longbow', 'Serpent', 'Black Bow', 'Albinauric', 'Horn', 'Erdtree', 'Pulley']),
        ('Greatbows', ['Greatbow', 'Lion']),
        ('Crossbows', ['Crossbow', 'Arbalest', 'Crepus', 'Pulley', 'Full Moon']),
        ('Ballistas', ['Ballista', 'Jar Cannon']),
        ('Glintstone Staffs', ['Staff', 'Glintstone', 'Prince of Death', 'Gelmir', 'Demi-Human Queen', 'Maternal']),
        ('Sacred Seals', ['Seal', 'Finger', 'Erdtree', 'Clawmark', 'Godslayer', 'Golden Order', 'Gravel Stone', 'Giant\'s', 'Frenzied Flame', 'Dragon Communion', 'Fire Knight']),
        ('Small Shields', ['Small Shield', 'Buckler', 'Perfumer\'s Shield', 'Shield of Night', 'Scripture', 'Pillory', 'Ice Crest', 'Rickety', 'Rift', 'Iron Round', 'Gilded Iron', 'Man-Serpent', 'Coil', 'Smoldering']),
        ('Medium Shields', ['Heater Shield', 'Round Shield', 'Wooden Shield', 'Blue-Gold', 'Inverted Hawk', 'Messmer', 'Wolf Crest', 'Beast Crest', 'Red Crest', 'Blue Crest', 'Mirror', 'Twinbird', 'Scorpion', 'Sun Realm', 'Banished Knight\'s Shield', 'Albinauric Shield', 'Beastman\'s Jar-Shield', 'Carian Knight\'s Shield', 'Silver', 'Twin', 'Kite Shield', 'Brass Shield', 'Eclipse', 'Great Turtle', 'Marais', 'Black Leather', 'Golden Great']),
        ('Greatshields', ['Greatshield', 'Towershield', 'Jellyfish', 'Fingerprint', 'One-Eyed', 'Visage', 'Erdtree Greatshield', 'Haligtree Crest', 'Crucible Hornshield', 'Dragonclaw', 'Briar', 'Ant Skull', 'Distinguished', 'Gilded Greatshield', 'Cuckoo', 'Redmane', 'Eclipse Crest', 'Lordsworn\'s Shield', 'Icon', 'Spiralhorn']),
        ('Torches', ['Torch', 'Lantern', 'Candletree', 'Beast-Repellent', 'Sentry', 'Ghostflame', 'Lamenting']),
        ('Ammunition', ['Arrow', 'Bolt', 'Greatarrow', 'Greatbolt', 'Ballista Bolt']),
    ]

    for cat, keywords in categories:
        for kw in keywords:
            if kw in name:
                return cat
    return 'Other Weapons'

def main():
    # Load generated entries
    with open('dictionary_entries.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # === Read existing hand-written content (NPCs + Places) ===
    with open(DICT_PATH, 'r', encoding='utf-8') as f:
        existing = f.read()

    # Extract just the header, TOC, NPC section, and Places section
    # (everything before "## 四、武器")
    match = re.search(r'^(.*?)(?=## 四、武器)', existing, re.DOTALL)
    if match:
        preserved = match.group(1).rstrip()
    else:
        preserved = existing  # fallback

    # Build the complete file
    lines = [preserved + '\n']

    # === Weapons ===
    lines.append('\n## 四、武器\n')
    weapons = data['weapons']
    weapon_cats = {}
    for w in weapons:
        cat = categorize_weapon(w['en_name'])
        weapon_cats.setdefault(cat, []).append(w)

    for w in weapons:
        if w['en_name'] == 'Weathered Straight Sword':
            # Verify our categorization is working
            pass

    # Sort by category
    all_cats = [c[0] for c in [
        ('Daggers', []), ('Straight Swords', []), ('Greatswords', []),
        ('Colossal Swords', []), ('Thrusting Swords', []),
        ('Heavy Thrusting Swords', []), ('Curved Swords', []),
        ('Curved Greatswords', []), ('Katanas', []), ('Great Katanas', []),
        ('Twinblades', []), ('Axes', []), ('Greataxes', []),
        ('Hammers', []), ('Great Hammers', []), ('Flails', []),
        ('Spears', []), ('Great Spears', []), ('Halberds', []),
        ('Reapers/Scythes', []), ('Whips', []), ('Fists', []),
        ('Claws', []), ('Light Bows', []), ('Bows', []),
        ('Greatbows', []), ('Crossbows', []), ('Ballistas', []),
        ('Glintstone Staffs', []), ('Sacred Seals', []),
        ('Small Shields', []), ('Medium Shields', []), ('Greatshields', []),
        ('Torches', []), ('Ammunition', []),
    ]] + ['Other Weapons']

    for cat in all_cats:
        if cat in weapon_cats and weapon_cats[cat]:
            items = sorted(weapon_cats[cat], key=lambda x: x['name'])
            lines.append(f'### {cat}\n')
            for w in items:
                desc = clean_desc(w['desc'])
                if desc:
                    lines.append(f'- **{w["name"]}** ({w["en_name"]}) — {desc}\n')
                else:
                    lines.append(f'- **{w["name"]}** ({w["en_name"]})\n')
            lines.append('\n')

    # === Armor ===
    lines.append('## 五、防具\n')
    armors = sorted(data['armor'], key=lambda x: x['name'])
    for a in armors:
        desc = clean_desc(a['desc'])
        if desc:
            lines.append(f'- **{a["name"]}** ({a["en_name"]}) — {desc}\n')
        else:
            lines.append(f'- **{a["name"]}** ({a["en_name"]})\n')
    lines.append('\n')

    # === Talismans ===
    lines.append('## 六、护符\n')
    for t in sorted(data['talismans'], key=lambda x: x['name']):
        desc = clean_desc(t['desc'])
        if desc:
            lines.append(f'- **{t["name"]}** ({t["en_name"]}) — {desc}\n')
        else:
            lines.append(f'- **{t["name"]}** ({t["en_name"]})\n')
    lines.append('\n')

    # === Ashes of War ===
    lines.append('## 七、战灰\n')
    for a in sorted(data['ashes_of_war'], key=lambda x: x['name']):
        desc = clean_desc(a['desc'])
        if desc:
            lines.append(f'- **{a["name"]}** ({a["en_name"]}) — {desc}\n')
        else:
            lines.append(f'- **{a["name"]}** ({a["en_name"]})\n')
    lines.append('\n')

    # === Crystal Tears ===
    lines.append('## 八、露滴\n')
    for t in sorted(data['crystal_tears'], key=lambda x: x['name']):
        desc = clean_desc(t['desc'])
        if desc:
            lines.append(f'- **{t["name"]}** ({t["en_name"]}) — {desc}\n')
        else:
            lines.append(f'- **{t["name"]}** ({t["en_name"]})\n')
    lines.append('\n')

    # === Items ===
    lines.append('## 九、物品与魔法\n')

    # Categorize items
    key_items = []
    spells = []
    consumables = []

    key_kw = ['钥匙', '符节', '追忆', '大卢恩', '死根', '修复卢恩', '针', '铃珠', '笔记', '制作', '遗书', '信', '文件', '地图', '说明', '绘画', '琥珀', '星尘', '泪滴']
    spell_kw = ['魔法', '祷告']

    for item in data['items']:
        cn = item['name']
        is_spell = any(kw in cn for kw in spell_kw)
        if is_spell:
            spells.append(item)
        elif any(kw in cn for kw in key_kw):
            key_items.append(item)
        else:
            consumables.append(item)

    for group_name, group_items in [('关键道具', key_items), ('魔法与祷告', spells), ('消耗品与材料', consumables)]:
        lines.append(f'### {group_name}\n')
        for i in sorted(group_items, key=lambda x: x['name']):
            desc = clean_desc(i['desc'])
            if desc:
                lines.append(f'- **{i["name"]}** ({i["en_name"]}) — {desc}\n')
            else:
                lines.append(f'- **{i["name"]}** ({i["en_name"]})\n')
        lines.append('\n')

    # === Factions & Concepts ===
    lines.append('## 十、阵营与概念\n')

    concepts = [
        ('The Lands Between（交界地）', '艾尔登法环故事发生的世界。由黄金树与艾尔登法环统治的大地，遍布诸神留下的遗迹。'),
        ('Greater Will（无上意志）', '宇宙中至高存在之一，降下艾尔登之兽与黄金流星，创造了艾尔登法环与黄金树体系。通过双指传达旨意。'),
        ('Erdtree（黄金树）', '交界地中心的神树，艾尔登法环的具象化容器。所有黄金律法的恩赐由此流出。'),
        ('Elden Ring（艾尔登法环）', '交界地的核心法则系统，由大卢恩组合而成的秩序。任何持有法环者即为"艾尔登之王"。'),
        ('Elden Lord（艾尔登之王）', '持有艾尔登法环的统治者。历代包括龙王普拉顿桑克斯、葛孚雷、拉达冈等。'),
        ('Great Rune（大卢恩）', '艾尔登法环的核心碎片。破碎后被半神们各自持有：葛瑞克、拉塔恩、蒙葛特、蒙格、玛莲妮亚、拉卡德等。'),
        ('The Shattering（破碎战争）', '艾尔登法环破碎后、半神们为争夺大卢恩而爆发的全面内战。最终无人获胜。'),
        ('Tarnished（褪色者）', '被玛莉卡剥夺黄金赐福后放逐出交界地的人类后裔。破碎战争后重新获得赐福而返回。'),
        ('Grace（赐福）', '黄金树降下的恩惠，指引褪色者的道路。暗喻玛莉卡对褪色者的期望。'),
        ('Golden Order（黄金律法）', '以黄金树和艾尔登法环为核心的信仰体系。拉达冈创立的基本主义为其精髓。要求排除命定之死，追求永恒不变。'),
        ('Golden Order Fundamentalism（黄金律法基本主义）', '拉达冈创立的完善宗教体系，强调因果法则与回归法则。金面具在此基础上实现了"完美律法"。'),
        ('Destined Death（命定之死）', '死亡的力量。被玛莉卡封印在玛利喀斯的黑剑中，后被窃取用于黑刀之夜。'),
        ('Black Flame（黑焰）', '源自命定之死的火焰，宵色眼眸女王的力量。能杀死一切存在，包括神祇。后被夺走力量减弱。'),
        ('Rune of Death（死亡卢恩）', '艾尔登法环中包含死亡概念的卢恩。被封印后，交界地生灵不会自然死亡，转入黄金树复活。'),
        ('Those Who Live in Death（死诞者）', '命定之死封印后产生的"半死半活"存在。不被黄金律法接受，被基本主义者视为憎恶。'),
        ('Deathroot（死根）', '葛德文的尸体通过黄金树根系扩散出的死亡力量。玛利喀斯以古兰克身份吞噬死根赎罪。'),
        ('Black Knives（黑刀）', '稀人女性组成的暗杀者集团。在拉妮策划下窃取命定之死，发动黑刀之夜刺杀葛德文。首领为亚勒托。'),
        ('Night of the Black Knives（黑刀之夜）', '黑刀刺客使用命定之死力量杀害葛德文（黄金葛德文）的事件，直接导致破碎战争。'),
        ('Godwyn the Golden（黄金葛德文）', '玛莉卡与葛孚雷之子，半神中最受爱戴的"黄金"王子。黑刀之夜中被刺，灵魂死亡但肉体不朽。'),
        ('Empyrean（神人）', '被双指选定、具有成为新神资格的个体。包括玛莉卡、拉妮、玛莲妮亚、米凯拉、宵色眼眸女王。'),
        ('Shadowbound Beast（影子野兽）', '双指为神人分配的结拜兄弟/守护者。玛利喀斯为玛莉卡的影子，布莱泽为拉妮的影子。'),
        ('Miquella the Unalloyed（纯净金米凯拉）', '玛莉卡与拉达冈之子，玛莲妮亚的双胞胎哥哥。天生为神人，被诅咒永葆童颜。以自身之血培育圣树，为所有被排斥者提供避难所。DLC中揭晓其试图成为新的神。'),
        ('St. Trina（圣女托莉娜）', '与米凯拉密切相关的存在，掌管睡眠与梦境。在DLC中揭示实为米凯拉的另一面。'),
        ('Scarlet Rot（猩红腐败）', '被封印的腐败外神之力，通过玛莲妮亚传入交界地。盖利德因玛莲妮亚绽放而化为腐败之地。'),
        ('Frenzied Flame（癫火）', '混沌之火的狂神之力，通过三指引诱人接受癫火。终极目标是将一切烧毁回归为一。'),
        ('Three Fingers（三指）', '癫火力量的使者，与双指对立。藏于王城下水道深处。触碰三指将获得癫火之力。'),
        ('Formless Mother（无形之母）', '鲜血外神，蒙格信仰的力量来源。渴求"伤口"。'),
        ('Bloodflame（血焰）', '无形之母赐予蒙格的鲜血火焰，以伤口为媒介。'),
        ('God-Devouring Serpent（噬神大蛇）', '格密尔火山中的远古不死巨蛇。拉卡德与之融合成为不死之身。'),
        ('Primeval Current（起源流派）', '辉石魔法的最古老流派。卢萨特和亚兹拉为起源流派大师，他们的魔法源于群星与原始能量。'),
        ('Carian Royal Family（卡利亚王室）', '利耶尼亚的原生王室。满月女王蕾娜菈为其领袖，后与拉达冈联姻。持独特的卡利亚剑术和满月魔法。'),
        ('Glintstone（辉石）', '源自星辰的魔法矿石，辉石魔法的力量来源。分为绿色、蓝色等不同稀有度。'),
        ('Eternal Cities（永恒之城）', '地下世界诺克隆恩与诺克史黛拉。以"夜之民"自称，远古文明因触怒无上意志被毁灭。'),
        ('Nox（诺克斯/夜之民）', '永恒之城的居民，使用黑夜魔法。试图制造"猎杀指头刀"对抗双指。'),
        ('Fingerslayer Blade（猎杀指头刀）', '诺克斯人制造的武器，可以杀死双指。拉妮利用此刀杀死自己的双指。'),
        ('Mimic Tear（拟态泪滴）', '永恒之城的人造生命体，能模仿任何形态。是夜之民试图创造"王"的失败产物。'),
        ('Alabaster Lords（雪花石之王）', '从宇宙陨石中诞生的生命，使用重力魔法。与黑玛瑙之王同源。'),
        ('Dragonlord Placidusax（龙王普拉顿桑克斯）', '上古时代的艾尔登之王，古龙之王。其神已离去，在时空夹缝中等待神归来。'),
        ('Dragon Cult（古龙信仰）', '王城罗德尔对古龙的崇拜体系。兰斯桑克斯曾化身为女祭司传授龙雷祷告。'),
        ('Dragon Communion（龙飨）', '吞噬龙之心以获得龙之力量的仪式。过度龙飨会使人堕化为熔岩土龙。'),
        ('Beastmen（兽人）', '法姆·亚兹拉的原住民，古龙王的仆从。'),
        ('Giant（巨人族）', '巨人山顶的原住民，拥有火焰之力。被玛莉卡击败，仅剩火焰巨人看守巨人火焰大锅。'),
        ('Flame of Ruin（毁灭之火）', '巨人族的火焰之力。玛莉卡留下最后的火焰巨人看守此火，作为烧毁黄金树的火种。'),
        ('Zamor（萨米尔）', '古代冰霜英雄的民族，使用冰冻之力对抗巨人族。'),
        ('Misbegotten（混种）', '因熔炉百相而产生的人兽混血族裔，被黄金律法视为不洁。'),
        ('Albinaurics（白金之子）', '人造生命体。第一代为无法行走的人形，第二代为蛙形。被许多人视为异端排斥。'),
        ('Omen（恶兆）', '天生带有异形角尾的半神/人类，被视为不祥之兆。蒙葛特与蒙格双胞胎即为恶兆。'),
        ('Crucible（熔炉）', '远古黄金树诞生前的原始生命熔炉。熔炉百相（角、尾等）是远古生命力量的体现。'),
        ('Raya Lucaria Academy（雷亚卢卡利亚学院）', '交界地最高魔法学府，辉石魔法的中心。现由满月女王领导。'),
        ('Volcano Manor（火山官邸）', '叛律者的大本营。以对抗黄金树、吞噬英雄为宗旨。拉卡德的领地。'),
        ('Recusant（叛律者）', '拒绝黄金律法的反叛者群体，火山官邸的所属。'),
        ('Roundtable Hold（圆桌厅堂）', '褪色者的根据地，存在于时空夹缝中。由双指的力量维持。'),
        ('Finger Maiden（指头巫女）', '为褪色者指路的女性导师，能将卢恩转化为力量。但玩家遇到的并非真正的指头巫女。'),
        ('Maidenless（无女伴）', '褪色者社群中的俚语，用来嘲讽没有指头巫女陪伴的褪色者。由梵雷首次使用。'),
        ('Runes（卢恩）', '交界地的货币与力量来源。通过赐福转化卢恩可以增强实力。'),
        ('Spirit Ashes（骨灰/灵魂）', '战死者的遗灰，可在复生碑处召唤灵体协助战斗。由调魂师罗德莉卡调谐。'),
        ('Spirit Tuning（调魂）', '将灵魂遗灰调谐为可用骨灰的技术。罗德莉卡的天赋。'),
        ('Sites of Grace（赐福点）', '黄金树恩惠的凝聚点，褪色者的休息与传送点。'),
        ('Maiden of the Kindling（火种巫女）', '能成为巨人火焰火种的巫女。需要将自身作为火种投入巨人火焰大锅点燃黄金树。'),
        ('Age of Stars（星星时代）', '拉妮的结局路线。将艾尔登法环与黄金树的力量带离交界地，让世界在群星的指引下自由而行。'),
        ('Age of Order（完美律法时代）', '金面具的结局路线。用完美卢恩修复法环，排除一切神祇的任性，建立绝对的秩序。'),
        ('Age of the Duskborn（潜藏者时代）', '菲雅的结局路线。将死亡卢恩归还法环，使死诞者的存在被纳入秩序。'),
        ('Blessing of Despair（绝望时代）', '食粪者的结局路线。以被诅咒的修复卢恩玷污法环，使所有人承受永恒的诅咒。'),
        ('Lord of Frenzied Flame（癫火之王）', '癫火结局路线。以三指之力烧毁一切，使世界归于混沌。'),
        ('Land of Shadow（幽影之地）', 'DLC《黄金树之影》的发生地，被玛莉卡以幽影遮蔽的隐藏领域。'),
        ('Messmer the Impaler（穿刺者梅瑟莫）', '玛莉卡之子，火焰与蛇的化身。被玛莉卡封印在幽影之地，对被母亲抛弃的命运愤怒不已。'),
        ('Hornsent（角人族）', '幽影之地的原住民族。被玛莉卡/梅瑟莫的火焰净化为焦土。对黄金树文明怀有深仇。'),
        ('Bayle the Dread（狂龙贝勒）', 'DLC中的古龙，龙王普拉顿桑克斯的宿敌。'),
        ('Metyr, Mother of Fingers（指头之母梅蒂尔）', '所有双指的母体，在幽影之地的古代遗迹中沉睡。'),
        ('Midra, Lord of Frenzied Flame（癫火之王米德拉）', 'DLC中展现癫火力量的最终boss之一，代表癫火在幽影之地的存在。'),
        ('Scadutree（幽影树）', '幽影之地的"黄金树"对应存在，被扭曲缠绕的暗影之树。'),
        ('Scadutree Fragments（幽影树碎片）', 'DLC中用于增强在幽影之地战斗力的特殊道具。'),
        ('Spiritgrave Stone（灵灰石）', 'DLC中用于强化骨灰的特殊物品。'),
    ]

    for name, explanation in concepts:
        lines.append(f'- **{name}** — {explanation}\n')
    lines.append('\n')

    # Write the file
    content = ''.join(lines)
    with open(DICT_PATH, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Written {len(content.splitlines())} lines ({len(content)} chars)")

if __name__ == '__main__':
    main()
