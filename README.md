# Elden Ring Story Analysis

艾尔登法环剧情文本分析与推理项目。包含完整的游戏内文本数据库（英文 + 简体中文）、高速查询工具和 36 篇深度剧情分析。

## Text Data

- **`GameTextEN/`** — 128 个 `.fmg.xml` 文件，完整英文文本
- **`GameTextCN/`** — 132 个 `.fmg.xml` 文件，完整简体中文文本
- 中英文 XML 共享相同的文本 ID，可进行双语对照查询
- 共 95,693 条有效文本条目（含本体 + DLC）
- DLC 文件以 `_dlc01` 或 `_dlc02` 后缀标识

## Quick Start

```bash
# 1. 构建索引（首次必须，约5秒）
python build_elden_index.py

# 2. 查询
python query_elden.py search "Ranni"           # 全文搜索
python query_elden.py search "菈妮" --zh        # 中文搜索
python query_elden.py id 106030050             # 按ID查询英文
python query_elden.py id 106030050 --zh        # 按ID查询中文
python query_elden.py info "Moonveil"          # 物品名+描述
python query_elden.py dialogue "Blaidd"        # NPC对话搜索
python query_elden.py context "Death" --radius 5 # 对话上下文
python query_elden.py grep "Rune of Death"     # 正则搜索
python query_elden.py stats                    # 总览统计
```

### Query Commands

| 命令 | 说明 |
|------|------|
| `search <keyword>` | 全文搜索（`--zh` 查中文，`--source MainGame\|DLC`，`--cat X`，`--max N`） |
| `id <text_id>` | 按文本 ID 精确查找 |
| `info <item_name>` | 搜索物品名并自动查找描述 |
| `dialogue <npc_keyword>` | 搜索 NPC 相关对话 |
| `grep <regex>` | 正则表达式搜索 |
| `context <keyword>` | 搜索对话并显示上下文行（`--radius 3`） |
| `file <filename>` | 列出文件中所有条目 |
| `files --cat <category>` | 按类别列出文件 |
| `stats` | 概览统计 |
| `ls` | 列出所有文件 |

添加 `--zh` 切换到中文文本查询。所有命令也支持 `elden_text_toolkit.py`（直接 XML 解析，无需索引）。

### File Categories

- **name** — 物品 / NPC / 地点 / 武器名称
- **info / info2 / caption** — 物品描述（核心剧情文本）
- **dialogue** — TalkMsg、EventTextForTalk、GoodsDialog、GR_Dialogues
- **effect** — 武器 / 防具效果
- **event_map** — 地图事件文本
- **tutorial / loading / ui / movie** — 教程、加载界面、UI、字幕

### Key Files

| 文件 | 条目数 | 说明 |
|------|--------|------|
| `TalkMsg.fmg.xml` | 8,287 | NPC 对话，最重要的文件 |
| `EventTextForTalk.fmg.xml` | 701 | 事件对话 |
| `GoodsCaption.fmg.xml` | 1,661 | 物品描述 |
| `WeaponCaption.fmg.xml` | 3,139 | 武器描述 |
| `NpcName.fmg.xml` | 365 | NPC 名称 |

## Story Analysis (`infer/`)

36 篇深度剧情分析，涵盖核心角色、事件和世界观设定：

### 核心角色
- [玛莉卡编年史](infer/marika-chronicle.md)
- [玛莉卡的自我毁灭](infer/marika-self-destruction.md)
- [拉达冈综合分析](infer/radagon-analysis.md)
- [黑刀之夜完整还原](infer/night-of-black-knives.md)
- [米凯拉分析](infer/miquella-analysis.md)
- [梅琳娜分析](infer/melina-analysis.md)
- [梅瑟莫分析](infer/messmer-analysis.md)
- [菈妮与蕾娜菈的沉默](infer/ranni-rennala-silence.md)
- [宵色眼眸女王](infer/gloam-eyed-queen.md)
- [葛德文的沉默](infer/godwyn-silence.md)

### 事件与设定
- [死根生态系统](infer/deathroot-ecosystem.md)
- [黄金树诞生分析](infer/erdtree-birth-analysis.md)
- [黄金树寄生论](infer/erdtree-parasitism.md)
- [神授塔分析](infer/divine-towers-analysis.md)
- [圆桌厅堂分析](infer/roundtable-hold-analysis.md)
- [丰饶时代为何转瞬即逝](infer/age-of-plenty.md)
- [序章谜团](infer/prologue-mystery.md)

### 理论与设定
- [肉体、灵魂、意识三位一体设定](infer/body-soul-mind-tripartite.md)
- [转化守恒论](infer/transformation-conservation.md)
- [泪滴幼体与重生](infer/larval-tear-rebirth.md)

### NPC 深度解析
- [D 的完整分析](infer/d-character-analysis.md)（[死亡](infer/d-death-analysis.md) · [死根揭示](infer/d-deathroot-revelation.md) · [受诅咒者](infer/d-accursed-analysis.md)）
- [罗杰尔分析](infer/rogier-analysis.md)
- [瑟濂与托普斯](infer/sellen-thops-duality.md)
- [壶人分析](infer/jar-people-analysis.md)
- [调香师分析](infer/perfumer-analysis.md)
- [魔法师球（魔块）](infer/graven-school-analysis.md)
- [蒙格分析](infer/mohg-analysis.md)
- [拉卡德分析](infer/rykard-analysis.md)
- [恶兆与死眠](infer/omen-deathbed-connection.md)

### 身份推理
- [玩家身份推理](infer/player-identity.md)
- [圣人身份推理](infer/saint-identity.md)
- [雪魔女身份](infer/snow-witch-identity.md)

## Methodology

本项目遵循 FromSoftware 碎片化叙事的研究方法：

- **文本即证据**：以游戏内文本为最高权威，辅以环境叙事、物品位置等可观察内容
- **中英双语对照**：英文原文与简体中文译文对照，捕捉翻译中丢失或增补的线索
- **多层不可靠叙述**：所有 NPC 观点仅代表其个人立场，需交叉验证
- **角色轨迹优先**：关注角色的移动轨迹、携带物品和他人评价，而非单一陈述

分析中使用的标记：
- `[TXT:xxxx]` — 文本确证
- `[ENV]` — 环境 / 视觉证据
- `[COMM]` — 纯社区理论（无游戏内直接证据）

## Bilingual Citation Format

推理文件中引用游戏文本时，必须同时给出英文原文和中文译文：

> 菈妮承认："I stole the Rune of Death, slew mine own Empyrean flesh"（`id=106030050`）——"我盗走了死亡卢恩，杀死了我自己的神人肉身。"

查询时用 `python query_elden.py id <id>` 获取英文，`python query_elden.py id <id> --zh` 获取中文。

## 术语对照

| 英文 | 简体中文 | 禁用译名 |
|------|----------|----------|
| Grace | 赐福 | 恩典、恩惠 |
| Runes | 卢恩 | 符文 |
| Tarnished | 褪色者 | 褪色之人 |
| Elden Lord | 艾尔登之王 | 埃尔登之王 |
| Two Fingers | 双指 | 二指 |
| Destined Death | 命定之死 | 宿命之死 |
| Greater Will | 无上意志 | 更伟大的意志 |

## Project Structure

```
.
├── GameTextEN/              # 英文文本 (128 .fmg.xml)
├── GameTextCN/              # 简体中文文本 (132 .fmg.xml)
├── infer/                   # 剧情分析 (36 .md)
├── index/                   # 查询索引
│   └── elden_text_index.json
├── query_elden.py           # 高速查询工具（基于索引）
├── build_elden_index.py     # 索引构建器
├── elden_text_toolkit.py    # 直接 XML 解析查询工具
├── CLAUDE.md                # 项目指南（AI 辅助用）
└── README.md
```
