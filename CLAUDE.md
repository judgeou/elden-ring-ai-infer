# Elden Ring Story Analysis Project

## Text data

- `MainGame\` — base game English text (.fmg.xml files)
- `DLC_Shadow of the Erdtree\` — DLC English text
- `GameTextCN\GR\data\INTERROOT_win64\msg\zhoCN\` — base game + DLC **Chinese (简体中文)** text, same file structure and text IDs as English
- XML format: `<fmg><entries><text id="NUMBER">content</text></entries></fmg>`
- `%null%` entries are empty and filtered out
- 95,693 valid text entries across 260 files (128 English + 132 Chinese)
- Chinese and English XML files share identical text IDs — cross-reference by ID for bilingual analysis

## Query tools

### Fast queries (recommended): `python query_elden.py <command>`
Uses cached index at `index/elden_text_index.json` (build once with `python build_elden_index.py`)

| Command | Description |
|---|---|
| `python query_elden.py search <keyword> [--zh] [--source MainGame\|DLC] [--cat X] [--max N]` | Full-text search |
| `python query_elden.py id <text_id> [--zh]` | Lookup by text ID |
| `python query_elden.py info <item_name> [--zh]` | Search item name + auto-find description |
| `python query_elden.py dialogue <npc_keyword> [--zh]` | Search dialogue for NPC mentions |
| `python query_elden.py grep <regex> [--zh] [--cat X]` | Regex search, optional category filter |
| `python query_elden.py context <keyword> [--zh] [--radius 3]` | Search dialogue with surrounding lines |
| `python query_elden.py file <filename> [--zh]` | List all entries in a file |
| `python query_elden.py files --cat <category> [--zh]` | List files by category |
| `python query_elden.py stats` | Overview statistics |
| `python query_elden.py ls [--zh]` | List all files |

Add `--zh` to any command to query the Chinese (简体中文) text instead of English. Chinese and English entries share the same text IDs, enabling bilingual cross-reference.

### Direct XML parsing (no index needed): `python elden_text_toolkit.py <command>`
Same commands as above, plus `list` and `categories`. Also supports `--zh` for Chinese text.

### File categories
- **name** — item/NPC/place/weapon names
- **info / info2 / caption** — item descriptions (核心剧情文本)
- **dialogue** — TalkMsg, EventTextForTalk, GoodsDialog, GR_Dialogues
- **effect** — weapon/armor effects
- **event_map** — map event text
- **tutorial / loading / ui / movie** — tutorials, loading screens, UI, subtitles

### Key files for story analysis
- `TalkMsg.fmg.xml` (8287 entries) — NPC dialogue, the most important file
- `EventTextForTalk.fmg.xml` (701 entries) — event-based dialogue
- `GoodsCaption.fmg.xml` (1661 entries) — item descriptions
- `WeaponCaption.fmg.xml` (3139 entries) — weapon descriptions
- `NpcName.fmg.xml` (365 entries) — NPC names

## 剧情分析注意事项

**角色主观性：** 游戏中任何 NPC 或角色所说的话、表达的观点，都仅代表该角色的个人立场，可能带有主观性、偏见、隐瞒、欺骗、认知局限或信息不全。在引用角色对话作为剧情证据时，需注意区分"某人所述"与"客观事实"，不应将角色的主观表述等同于游戏世界的客观真相。
