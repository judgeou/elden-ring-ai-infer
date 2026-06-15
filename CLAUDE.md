# Elden Ring Story Analysis Project

## Text data

- `GameTextEN\` — all English text (.fmg.xml files), base game + DLC
- `GameTextCN\` — all **Chinese (简体中文)** text, base game + DLC, same file names and text IDs as English
- XML format: `<fmg><entries><text id="NUMBER">content</text></entries></fmg>`
- `%null%` entries are empty and filtered out
- 95,693 valid text entries across 260 files (128 English + 132 Chinese)
- Chinese and English XML files share identical text IDs — cross-reference by ID for bilingual analysis
- DLC files are identified by `_dlc01` or `_dlc02` suffix in filename (e.g., `TalkMsg_dlc01.fmg.xml`)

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

### Query patterns for story analysis
- Use `context` command for dialogue — shows surrounding lines for context
- Use `info` command to get item name + description in one query
- Use `grep` with regex for complex pattern matching across all text
- Combine `--cat name` then `--cat info` to cross-reference names with descriptions
- Chinese text often clarifies ambiguities in English — always cross-check with `--zh`

### 术语对照（简中版）

以下术语必须使用简中版《艾尔登法环》官方译名，不得使用民汉或自造词：

| 英文 | 正确简中 | 禁止使用 |
|------|---------|----------|
| Grace | **赐福** | 恩典、恩惠 |
| Runes | **卢恩** | 符文 |
| Tarnished | **褪色者** | 褪色之人 |
| Elden Lord | **艾尔登之王** | 埃尔登之王 |
| Two Fingers | **双指** | 二指 |
| Destined Death | **命定之死** | 宿命之死 |
| Greater Will | **无上意志** | 更伟大的意志 |

**中英双语引用规则：** 在 `infer/` 推理文件中引用游戏文本时，必须同时给出英文原文和中文（简体中文）译文，格式例如：

> 菈妮承认："I stole the Rune of Death, slew mine own Empyrean flesh"（`id=106030050`）——"我盗走了死亡卢恩，杀死了我自己的神人肉身。"

这样做的原因是：（1）英文原文和中文译文有时存在信息差异，双语对照可以发现翻译中丢失或增补的线索（如城寨塔盾的翻译分歧）；（2）中文读者可以即时理解，不需要切换语言。查询时用 `python query_elden.py id <id>` 获取英文原文，`python query_elden.py id <id> --zh` 获取对应中文。

## 剧情分析注意事项

**角色主观性：** 游戏中任何 NPC 或角色所说的话、表达的观点，都仅代表该角色的个人立场，可能带有主观性、偏见、隐瞒、欺骗、认知局限或信息不全。在引用角色对话作为剧情证据时，需注意区分"某人所述"与"客观事实"，不应将角色的主观表述等同于游戏世界的客观真相。

**FromSoftware 叙事推理方法论：** FromSoftware 不会直接陈述真相，而是通过碎片化线索、角色轨迹、物品位置和隐含联系来讲述故事。推理时需要：

1. **区分"在场"与"作案"：** 在场者不一定是凶手。检验每个在场者的动机与行为是否一致。
2. **穷尽追问"哪一个？"：** 方向对了不能停——列出所有相关方，逐个排除，直到穷尽。
3. **用轨迹替代位置：** 问"这个角色从哪里开始的？"而不只是"这个角色现在在哪？"所有褪色者都从候王礼拜堂降临。
4. **查物品掉落与携带：** 角色身上带的东西往往是他们的罪证或悔恨。物品 = 内心证据。
5. **查侧面描述：** 其他角色如何评价他们？不同角色的视角拼在一起才接近真相。
6. **把碎片拼成完整故事：** 不要停在模糊结论。把线索串成角色的完整故事——他们的动机、轨迹、行为和结局。
7. **文本搜索只是起点：** 仅靠关键词搜索文本不够。FromSoftware 不会写"X杀了Y"——他们会写X的武器描述、Y的悼词、X身上携带的某样物品、以及一个看似无关的NPC对X的评价。

**创作者风格与文学技法：** 艾尔登法环的叙事是宫崎英高与乔治·R·R·马丁两位创作者风格的融合。理解他们的创作习惯和经典文学技法，有助于识别游戏中隐藏的叙事意图和结构。在进行分析时，应将以下创作习惯作为推理的额外维度。

### 宫崎英高的创作习惯

1. **碎片化叙事与环境叙事：** 宫崎不会直接陈述真相。故事散落在物品描述、NPC 对话片段、场景布置（尸体位置、敌人配置、物品摆放）中。每一个物品的位置、每一具尸体的朝向都是有意的叙事选择——它们在"说"文本未说之事。
2. **"宫崎空白"（Miyazaki Gap）：** 故意在叙事中留下信息空缺，由玩家自行推理填补。这些空白不是遗漏，而是邀请——空白本身即是叙事工具。不应将"缺乏直接证据"视为"该理论不成立"的理由；有时空白恰恰是正确方向的标志。
3. **多层不可靠叙述：** 几乎所有 NPC 的认知都存在局限。不是"有人在说谎"，而是"没有人知道全部真相"。多个 NPC 对同一事件的不同描述拼在一起才趋近真实。甚至物品描述也可能带有特定势力或信仰的视角偏见——需自问："这段描述是从谁的立场写的？"
4. **神话的重构而非复制：** 宫崎大量借用凯尔特神话、北欧神话、日本神道教和佛教元素，但从不照搬——他将神话碎片重新组合，创造出"似曾相识但无法完全对应"的效果。不应将神话原型直接等同于游戏设定，而应寻找"游戏如何转化了该原型"。
5. **循环与衰亡母题：** 核心主题反复出现——火将熄、秩序腐化、世界需要更新换代。薪王/火之将熄/艾尔登法环的破碎，本质是同一个母题的变奏。在分析时应识别角色处于循环的哪个阶段：建立、繁荣、腐化、或毁灭。
6. **视觉即叙事：** 敌人的外观设计、战斗动作、所处位置承载信息。BOSS 的外形（如拉达冈的红发、拉塔恩的瘦马、玛莲妮亚的义肢）本身就是该角色故事的浓缩表达。战斗中每一个阶段转变都是角色弧的体现。
7. **BOSS 设计即角色刻画：** 战斗方式、弱点属性、第二阶段（或第三阶段）变化，折射角色的性格和命运。分析 BOSS 时需问："为什么用这种方式战斗？这种战斗方式讲述了他的什么故事？"

### 乔治·R·R·马丁的创作习惯

1. **灰色角色与道德复杂性：** 马丁不写纯粹的英雄或恶棍。每个角色都有可理解的动机，即便行为导致灾难性后果。玛莉卡既是压迫者也是解放者，既是弑子者也是救赎者。分析任何角色必须同时看到其两面性。
2. **权力政治与家族博弈：** 马丁擅长编织复杂的政治关系网。破碎战争不仅是信念之争，也是家族内部的继承权之争——正如《冰与火之歌》中的家族博弈。地图政治、婚姻联盟、背叛和继承权是关键分析维度。
3. **预言具有欺骗性：** 马丁笔下的预言从不按字面意思实现。它们误导、反转、以意想不到的方式应验。交界地的所有预言（如"艾尔登之王"的承诺）都应以此态度审视——预言本身可能就是陷阱。
4. **历史由胜利者书写：** "黄金律法"视角下的历史叙事本身即是一种宣传。马丁的世界里，官方历史总是服务于当权者。阅读物品描述时需自问："这段描述服务于谁的利益？它在掩盖什么？"
5. **角色缺陷驱动情节：** 马丁笔下的人物因自身的性格缺陷走向毁灭。玛莉卡的偏执、拉达冈的盲从、拉卡德的贪婪——这些不是配角属性，而是驱动整个世界故事的引擎。寻找每个核心角色的"致命缺陷"（fatal flaw）。
6. **"人心的冲突"：** 马丁自称他唯一写的就是"人类内心与自身的冲突"。在交界地，最深刻的悲剧不是外敌入侵，而是玛莉卡与拉达冈的内部分裂——一个人与自己的战争。内部矛盾优先于外部矛盾。
7. **世界观通过细节传递：** 马丁善于通过家族谱系、地名、历史事件引用等侧面细节构建世界深度，而非通过长篇解说。应关注谱系关系、地名中隐含的历史信息。

### 通用文学技法

优秀文学创作者惯用的以下技法，在艾尔登法环的叙事分析中同样适用：

1. **契诃夫之枪（Chekhov's Gun）：** 如果叙事中引入了某物，它必将在后续发挥作用。每个独特物品、每项被强调的设定都可能是一把等待击发的"枪"——问："这把枪在何时、由谁、对谁开火？它的击发已经被揭示了吗？"
2. **戏剧性反讽（Dramatic Irony）：** 玩家知道角色不知道的信息（如拉达冈即玛莉卡），而绝大多数 NPC 不知——这种信息不对称是强大的叙事工具，产生情感张力和深层意义。
3. **不可靠叙述者（Unreliable Narrator）：** 不仅 NPC 视角有限，物品描述的撰写者也可能带有偏见。分析时需追问："这个叙述者的认知局限是什么？"
4. **预示与前兆（Foreshadowing）：** 宫崎和马丁都大量使用预示。早期看似无关的文本碎片往往在后期揭示为重大真相的钥匙。关注"这个信息在预示什么？"
5. **镜像角色（Mirror Characters）：** 两个角色互为镜像——面临类似处境但做出不同选择，通过对比彰显主题。例如米凯拉与菈妮：两个神人，两种逃避命运的方式（放弃一切 vs 杀死己身）。寻找其他镜像配对。
6. **悲剧结构：** 亚里士多德悲剧三要素——过失（hamartia）、醒悟（anagnorisis）、逆转（peripeteia）——在 FromSoftware 叙事中反复出现。识别每个核心角色的"致命缺陷"、"醒悟时刻"和"逆转点"。
7. **情感即力量：** 最强的情感驱动最强的情节。马丁写"爱是毁灭性的"，宫崎写"执着让人走向堕落"。在交界地，最深远的后果来自爱、背叛、悔恨和牺牲——而非单纯的武力。
8. **反转与颠覆预期：** 两个创作者都擅长颠覆读者/玩家预期。当某个结论看起来"过于明显"时，应考虑是否存在更深层的反转型真相。
9. **缺席之神（Deus Absconditus）：** 神在故事中缺席或沉默。无上意志从未直接出现，所有外神都通过代理人行动。缺席本身即是叙事声明——为什么神不能或不愿直接干预？
10. **潜文本优先于正文：** 文本说什么（正文）vs 文本暗示什么（潜文本）。优秀创作者总是让潜文本承载更重要的信息。永远追问："这段文本没有直接说的是什么？这些留白在暗示什么？"

**⚠️ 技巧隐身原则（必须遵守）：** 在撰写推理文件时，以上所有文学技法（契诃夫之枪、镜像角色、戏剧性反讽、不可靠叙述、预示、悲剧结构等）应作为**分析工具**在后台使用，但**不得在文中显式命名或讨论这些技法本身**。读者读到的是你用这些技法得出的结论——"A 物品的引入暗示了 B 事件"、"C 与 D 面临相同处境却做出不同选择"——但不应看到"这是契诃夫之枪"、"这里是戏剧性反讽"、"构成了镜像角色关系"等对技法本身的指认。技法属于工具箱，不属于正文。

**联网搜索补充：** 当游戏文本（中英文）中均搜索不到某个情报、理论或角色关联时，使用 `google-ai-mode-skill` 进行联网搜索。社区讨论、魂学 Wiki、FromSoftware 访谈等外部来源可能提供从游戏文本中无法直接获取的信息。但需注意：

- **严格区分"游戏内容描述"与"社区结论"：联网搜索的唯一合法用途是发现游戏内的可观察内容**——纹理比对结果、物品掉落位置、NPC 出现地点、地图几何数据、DLC 新增物品/对话的文本 ID 等。**社区从这些内容中得出的"结论"或"理论"一律不采用。** 推理必须是我自己从游戏文本+可观察内容出发的原创新究，不是社区共识的搬运工。
- 外部来源的信息质量参差不齐，需标注来源并区分"社区理论"与"官方确认"
- 联网搜索结果应作为推理线索而非定论——最终仍需以游戏文本为最高权威
- 对日本玩家社区的讨论尤为有价值，因为部分信息在翻译中可能丢失

**⚠️ 联网搜索后的文本校对（必须执行）：** 任何推理文件在引用联网搜索发现的信息后，**必须**在最终定稿前走一遍与游戏文本数据库的校对流程：

1. **逐条验证引用：** 联网搜索中出现的"游戏内语录"必须通过 `python query_elden.py id` 或 `search` 命令核对原文——社区经常转述而非精确引用（如本次"flawed from birth"实际为"defective...unhinged, from the start"）
2. **区分文本证据与环境证据：** 环境观察（物品位置、敌人配置、建筑工艺、地图几何）不需要用 `[ENV]` 标记单独隔离——它们和文本引用一样，都是游戏内的客观事实，直接陈述即可。需要标记的只是 `[COMM]`（纯社区理论无游戏内证据）。
3. **修正转述偏差：** 社区文章经常将多条文本合并转述——找到了游戏内的精确原文后替换转述版本
4. **标注证据等级：** 在分析中使用约定标记——`[TXT:xxxx]` 表示文本确证，`[ENV]` 表示环境/视觉证据，`[COMM]` 表示纯社区理论无游戏内直接证据

## 核心剧情分析成果

### 黑刀之夜

详细分析见 `infer/night-of-black-knives.md`。核心结论：

**黑刀之夜是一个多方利益暂时交汇的"完美风暴"，而非单一策划者的阴谋。**

| 参与者 | 角色 | 目标 |
|--------|------|------|
| **菈妮** | 仪式执行者（"术"） | 杀己身、摆脱二指控制 |
| **玛莉卡** | 条件提供者（"势"） | 破坏自己建立的黄金律法体系 |
| **黑刀刺客** | 执行力量 | 稀人女性、永恒之城后裔，对无上意志复仇 |
| **葛德文** | 被牺牲者 | 无——他的灵魂死亡是咒痕分裂的必要条件 |
| **拉卡德** | 后手准备 | 获得亵渎兽爪以防玛利喀斯追查 |
| **玛利喀斯** | 被突破的守护者 | 被玛莉卡"背叛"（默许盗窃） |

**关键文本证据：**
- 菈妮承认："I stole the Rune of Death, slew mine own Empyrean flesh" (`id=106030050`)
- 菈妮承认仪式："I stole a fragment of the Rune of Death, and used it to forge the godslaying black knives through fearsome rite" (`id=106110020`)
- 黑刀刺客身份：全女性、永恒之城后裔、与玛莉卡有密切关系的稀人（`id=180000`）
- 玛莉卡背叛玛利喀斯："Even then, she betrayed him"（黑剑追忆 `id=2956`）
- 死亡咒痕分裂：两个半神同时以不同方式死去——菈妮（肉身）、葛德文（灵魂）(`id=8191`)
- 黑刀刺客后来攻击菈妮的人（伊吉、布莱泽）→ 她们效忠的从来不是菈妮

**菈妮与玛莉卡的关系：** 菈妮提供了魔法手段，玛莉卡提供了政治条件（刺客、情报、对玛利喀斯的"背叛"）。两种反叛——神（玛莉卡）质疑自己建立的秩序，神人（菈妮）拒绝被赋予的命运——在同一个夜晚交汇。

### 拉达冈分析

详细分析见 `infer/radagon-analysis.md`。核心结论：

**拉达冈是玛莉卡"分裂出"的忠诚面——那个仍然信仰黄金律法的部分。他的红发是巨人诅咒的标记。**

**关键文本证据：**
- 巨人红发："Every giant is red of hair, and Radagon was said to have despised his own red locks. Perhaps that was a curse of their kind."（巨人红发鞭 `id=20060000`）
- 不完整性："Thus did the hero aspire to be complete"（拉达冈肖像 `id=3070`）
- 玛莉卡的蔑视："O Radagon, leal hound of the Golden Order. Thou'rt yet to become me. Thou'rt yet to become a god."（`id=100102010-20`）
- 渗透工具：拉达冈命令卡利亚随从戴上面具、缝住嘴巴——"all matters to be kept strictly private"（信任面具 `id=911000`）
- 抹除过去：将蕾娜菈赠予的月光大剑重铸为黄金律法大剑（`id=3170000`）
- 同一把锤子：玛莉卡用它砸碎法环，拉达冈试图修复——分裂的终极表达（`id=11150000`）

**Scarseal/Soreseal 身魂二元性（最关键的证据）：**
- 拉达冈的烙印/糜烂烙印：生命力、耐力、力气、灵巧（肉体/身体）
- 玛莉卡的烙印/糜烂烙印：智力、信仰、感应（精神/灵魂）
- 相同的诅咒文本——"Solemn duty... not unlike a gnawing curse"
- 合在一起覆盖全8项属性 → "完整的存在"
- **拉达冈是容器，玛莉卡是内容。拉达冈是身体，玛莉卡是灵魂。**

**渗透卡利亚理论：**
1. 军事征服利耶尼亚失败（两次战争）
2. "拉达冈"出现、悔改、与蕾娜菈结婚
3. 命令所有随从戴上面具保持沉默
4. 学习卡利亚魔法，同时生育三个孩子
5. 葛孚雷被放逐后立即返回王城
6. 将蕾娜菈的剑重铸为黄金律法象征

他的"真诚"（真正的悔改和爱）是渗透成功的先决条件——一个完美到连自己都不知道自己是模仿品的模仿者。

**子女的反讽：** 拉达冈的五个孩子——拉塔恩（红发+力量崇拜）、拉卡德（亵渎）、菈妮（拒绝二指）、米凯拉（放弃基本主义）、玛莲妮亚（猩红腐败）——没有一个继承了他对黄金律法的忠诚。

### 相关推理文件

`infer/` 目录下包含详细分析：
- `night-of-black-knives.md` — 黑刀之夜完整还原
- `radagon-analysis.md` — 拉达冈综合分析
- `marika-chronicle.md` — 玛莉卡编年史
- `d-character-analysis.md` — D的性格与死亡分析
- `d-deathroot-revelation.md` — 死根揭示
- `rogier-analysis.md` — 罗杰尔分析
- `ranni-rennala-silence.md` — 菈妮与蕾娜菈的沉默
- `gloam-eyed-queen.md` — 宵色眼眸女王
- `miquella-analysis.md` — 米凯拉分析
- `messmer-analysis.md` — 梅瑟莫分析
- `godwyn-silence.md` — 葛德文的沉默
- `omen-deathbed-connection.md` — 恶兆与死眠连接
- `player-identity.md` — 玩家身份推理
- `prologue-mystery.md` — 序章谜团
- `jar-people-analysis.md` — 壶人分析
- `perfumer-analysis.md` — 调香师分析
- `larval-tear-rebirth.md` — 泪滴幼体与重生
- `melina-analysis.md` — 梅琳娜综合分析
- `erdtree-birth-analysis.md` — 黄金树诞生分析
- `divine-towers-analysis.md` — 神授塔综合分析
- `hooded-statue-identity.md` — 兜帽老者雕像身份推理
- `roundtable-hold-analysis.md` — 圆桌厅堂综合分析
- `age-of-plenty.md` — 丰饶时代为何转瞬即逝
- `body-soul-mind-tripartite.md` — 肉体、灵魂、意识三位一体设定
- `graven-school-analysis.md` — 魔法师球（魔块）综合分析：起源、痛苦、悲剧与追求
- `sellen-thops-duality.md` — 瑟濂与托普斯：废石与魔块，学院体系的根本错误，托普斯力场为何能弹开艾尔登流星
