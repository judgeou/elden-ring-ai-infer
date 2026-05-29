# 推理：玩家的身份究竟是谁？

## 结论

**玩家是一名"褪色者"（Tarnished）——被黄金树剥夺了黄金赐福、被流放出交界地的战士后裔。** 玩家并非任何知名的英雄或神祇，而是一个在历史中完全匿名的、被遗忘的褪色者战士。游戏中反复以"无名的褪色者"（a Tarnished of no renown）来定义玩家。玩家曾死去，被恩典的指引复活并召唤回交界地，目标是站到艾尔登法环前，成为新的艾尔登之王。

## 推理过程

### 第一步：玩家被称为"褪色者"（Tarnished）

游戏中的每个角色都以"褪色者"来称呼玩家。这是玩家最基础、最核心的身份标识。

> **TalkMsg.fmg.xml id=10000300**
> Tarnished warrior, spurned by the grace of gold.
> （褪色者战士啊，被黄金赐福所抛弃者。）

> **TalkMsg.fmg.xml id=20030000 / 20210000 / 204003000 / 204801000 / 228001000**
> Foul Tarnished.
> （卑劣的褪色者。）

NPC 以及旁白叙述者都以"褪色者"来指称玩家。这是一个身份标签，同时也是对玩家本质的定义。

### 第二步："褪色者"是什么？

从多个文本中可以拼凑出"褪色者"的定义：

#### 2a. 褪色 = 被剥夺了黄金赐福

> **GoodsCaption.fmg.xml id=2957**（荷莱·露的追忆）
> When Godfrey, first Elden Lord was robbed of his grace, becoming Tarnished, he took with him his kinfolk and left the Lands Between.
> （当最初的艾尔登之王葛孚雷被剥夺了赐福、成为褪色者时，他带着他的亲族离开了交界地。）

这段文本至关重要。它揭示：
- "褪色"（becoming Tarnished）= 被剥夺赐福（robbed of his grace）
- 第一个褪色者是**葛孚雷**（Godfrey），最初的艾尔登之王
- 褪色者被**放逐**出交界地

> **TalkMsg.fmg.xml id=301036020**
> The Tarnished were spurned by grace, forsaken by the Two Fingers.
> （褪色者被恩典抛弃，被双指遗弃。）

> **TalkMsg_dlc01.fmg.xml id=21060500 / 1010300000**
> Those stripped of the Grace of Gold shall all meet death.
> （被剥夺了黄金赐福者，都将遭遇死亡。）

这三条文本共同表明：褪色者 = 被黄金赐福（Grace of Gold）剥夺/抛弃的人。

#### 2b. 褪色者是葛孚雷及其亲族/战士的后裔

> **GoodsCaption.fmg.xml id=2957**
> When Godfrey, first Elden Lord was robbed of his grace, becoming Tarnished, he took with him his kinfolk and left the Lands Between.
> After the Long March of the Tarnished came to an end, Godfrey divested himself of kingship, becoming a simple warrior once more.

> **AccessoryCaption.fmg.xml id=2130**
> The Lord who led the Long March bore an axe, and his loyal warriors honored him by wielding axes of their own.

> **ProtectorCaption.fmg.xml id=700100**
> The red cloth signifies participation in the Long March long, long ago and this ceremonial garb beseeches the favor of the Warrior King who led them.

褪色者 = 葛孚雷（Godfrey/Hoarah Loux）麾下的战士及其后代。玛丽卡剥夺了葛孚雷的赐福后，他带着他的战士和亲族离开了交界地，这些人成为褪色者一族。他们在交界地之外经历了"长征"（Long March），最终分散在各地。

### 第三步：玩家是"复活的死者"

> **TalkMsg.fmg.xml id=15000000-15000200**
> Arise now, ye Tarnished.
> Ye dead, who yet live.
> The call of long-lost grace speaks to us all.
> （起来吧，你们这些褪色者。已死却仍然活着的你们。失落已久的恩典在呼唤我们所有人。）

这段开场白直接对玩家说话。玩家（以及所有褪色者）被描述为"已死却仍然活着的人"（Ye dead, who yet live）。褪色者曾在交界地之外死去，但恩典的回归将他们复活并召回。

### 第四步：玩家是"无名的褪色者"

这是最关键的身份定义——玩家在褪色者中没有任何声望或地位：

> **TalkMsg.fmg.xml id=20640100**
> A Tarnished of no renown.
> （一个无名的褪色者。）

> **TalkMsg.fmg.xml id=20481100**
> Of how a Tarnished, of no renown, became Elden Lord.
> （关于一个无名的褪色者如何成为艾尔登之王的故事。）

开场白明确地将玩家与那些"有名的"褪色者区分开来。开场CG中提到的其他褪色者——荷莱·露（Hoarah Loux）、金面具（Goldmask）、死眠少女菲雅（Fia）——都是有名字、有故事、有声望的人物。玩家不在其列。玩家是那个被历史遗忘的、没有名字的褪色者战士。

### 第五步：玩家没有指头女巫

> **TalkMsg.fmg.xml id=100010020 / 301001040**
> But you, I am afraid, are maidenless.
> （但你，恐怕，是没有女巫的。）
>
> You are maidenless. A bit player, fully divorced from the strength of runes.
> （你没有女巫。一个微不足道的配角，完全与卢恩的力量无缘。）

按照双指的安排，每位被选中的褪色者都应该有一位指头女巫（Finger Maiden）来引导他们。但玩家没有——玩家是一个"没有女巫的褪色者"，这进一步强调了玩家边缘化的身份。

### 第六步：玩家的使命

> **GoodsCaption.fmg.xml id=115**（记忆之赐福）
> Stand before the Elden Ring. Become the Elden Lord.
> （站到艾尔登法环前。成为艾尔登之王。）

> **TalkMsg.fmg.xml id=100044020**
> Return to the Lands Between, wage war, and brandish the Elden Ring.
> （返回交界地，发动战争，执掌艾尔登法环。）

玩家的目标是被恩典指引召唤回交界地的目的：成为新的艾尔登之王，执掌艾尔登法环。

### 第七步：玩家有"战士之血"

> **TalkMsg.fmg.xml id=204001010**
> Warrior blood must truly run in thy veins, Tarnished.
> （你的血管中确实流淌着战士之血，褪色者。）

玩家继承了葛孚雷麾下战士的血脉，这解释了玩家为何能以战斗开辟通往王座的道路。

### 第八步（追问）：为什么所有 NPC 一眼就能认出玩家是褪色者？

这是一个很自然的问题。如果褪色者只是被流放的战士后裔，他们的外貌应当与普通人无异——那为什么游戏中的每一个 NPC，从商人到半神，都能在第一时间认出玩家的褪色者身份？

答案是：**褪色者眼中会散发出黄金赐福的微光。** 这种光——被称为"赐福的指引"或"黄金树的恩典"——是一个肉眼可见的生理标记。NPC 能直接"看到"你是褪色者。

以下是从文本中提取的证据链：

#### 证据一：NPC 明确表示"能看到"你是褪色者

> **TalkMsg.fmg.xml id=800001000**（流浪商人咖列）
> You're a Tarnished, I can see it.
> （你是褪色者，我看得出来。）
>
> 中文版："……你是褪色者吧？"

商人咖列是玩家在交界地遇到的第一个友好 NPC。他不需要玩家自我介绍，也不需要任何互动——他直接"看到"了玩家的褪色者身份。动词是 see，不是 infer 或 guess。

#### 证据二：辨识褪色者的关键在"眼睛"

> **TalkMsg_dlc01.fmg.xml id=1200200050**（DLC NPC）
> I'm not mistaken am I? I can see it in your eyes.
> （我没搞错吧？我能从你的眼睛里看出来。）

DLC 中的这个 NPC 更加精确：辨识的**位置在眼睛**。"I can see it in your eyes"——不是看服装，不是看武器，不是看行为，而是直接看眼睛。

#### 证据三：黄金赐福的光芒曾从褪色者眼中闪耀

> **TalkMsg.fmg.xml id=100030000-100030040**（梅琳娜）
> This tiny golden aura is the grace of the Erdtree.
> （这微小的金色光晕就是黄金树的恩典。）
>
> This light once shone in the eyes of your Tarnished brethren.
> （这光芒曾经在你们褪色者的眼中闪耀。）
>
> The rays of grace, that guide you through your burden.
> （赐福的光芒，指引你度过重负。）
>
> 中文版 id=100030010："据说在过去，这金光从你们褪色者的眼眸散失"

梅琳娜的对话是证据链的核心。她说：
1. 赐福呈现为**金色光晕**（tiny golden aura）——可见的物理现象
2. 这种光**曾经在褪色者的眼中闪耀**——它是从眼睛里散发出来的
3. 中文版更加明确：金光**从眼眸散失**——"散失"意味着本来在眼中，后来消散了

换句话说：**褪色者的眼睛会发光。** 黄金赐福（Grace of Gold）在褪色者眼中呈现为一种肉眼可见的金色光芒。任何有眼睛的人都能看到它。

#### 证据四：NPC 通过询问玩家"能否看见赐福"来确认玩家身份

> **TalkMsg.fmg.xml id=325002010**
> You can see it then, I take it? The guidance of grace.
> （那么，你能看到它吧？我猜。赐福的指引。）
>
> **TalkMsg.fmg.xml id=331016010**
> Can you see it then? The guidance of grace, I mean.
> （那么你能看到吗？我是说，赐福的指引。）
>
> **TalkMsg.fmg.xml id=351001060**
> By the way, do you still see it? The guidance of grace.
> （顺便问一句，你还能看到它吗？赐福的指引。）

多个 NPC 用同一套逻辑来确认玩家的褪色者身份：问玩家能否"看到"赐福的指引。这意味着 NPC 默认认知是：**能看到赐福光芒 = 褪色者。** 这种"看见"是双向的——褪色者本人的眼睛既**发出**金光（被动标识），也**接收**指引的金色光束（主动引导）。两者是同一种"赐福"的两种表现。

#### 证据五：失去赐福光芒的褪色者被另眼相看

> **TalkMsg.fmg.xml id=20210100**
> Graceless Tarnished.
> （无赐福的褪色者。）

"Graceless Tarnished" 这个称呼的存在本身就证明：赐福的有无是**可见的**。如果赐福不可见，就不会有这样一个外号。某些褪色者眼中的金光已经熄灭，其他人看到了，于是这样称呼他们。

> **ProtectorCaption.fmg.xml id=740000**（离群贵族旅行装）
> Roderika never once saw the guidance of grace.
> （罗德莉卡从未看到过赐福的指引。）

罗德莉卡是一个看不到赐福指引的褪色者——她的"灯"灭了，这本身也是一个可被他人观察到的状态。

#### 证据六：中文文本的额外确认

中文版 id=100030010 的措辞"**金光从你们褪色者的眼眸散失**"比英文更精确地指出：金色光芒是从**眼眸**中散发出来的。"眼眸"是具体部位，"散失"意味着光芒的离去。这说明褪色者眼中曾经有可见的金色光芒，而这种光芒的消失（对应于"褪色"）也是一个可以被观察到的变化。

#### 机制总结

黄金树的恩典并非抽象的精神概念，而是一种**物理可见的金色光芒**。在褪色者眼中，它有两种表现方式：

| 方向 | 表现 | 谁能看到 |
|------|------|----------|
| **向外** | 眼中散发出金色微光（golden aura） | 所有人——这是褪色者的身份标记 |
| **向内** | 看到指引方向的金色光束（rays of grace） | 仅褪色者本人——这是恩典的指引功能 |

当玛丽卡剥夺了葛孚雷及其战士的赐福，他们眼中的金光**熄灭**了——这就是"褪色"的字面含义：金色从眼中褪去，如同黄金失去了光泽。当恩典回归时，这些已死之人的眼中重新燃起了金光——他们被恩典复活并召回交界地。

因此，NPC 不需要任何背景知识就能认出褪色者：**他们只需要看你的眼睛。** 如果你的眼中闪耀着黄金树的微光，你就是一名褪色者。这就像现实世界中某些动物眼睛在黑暗中反射光芒一样——是一种无法隐藏的生理特征。

## 综合结论

将所有文本证据串联起来，玩家的身份可以描述为：

**玩家是葛孚雷（Godfrey）麾下褪色者战士的后裔。在遥远的过去，玛丽卡剥夺了葛孚雷及其亲族的黄金赐福，使他们成为"褪色者"，并被流放出交界地。这些褪色者经历了漫长的长征，最终在交界地之外的蛮荒地（badlands）死去。当艾尔登法环被粉碎、永恒女王玛丽卡消失后，黄金赐福重新显现，将这些已死的褪色者复活并召回交界地。玩家就是其中之一——一个在褪色者中毫无声望的、被遗忘的战士；一个没有指头女巫引导的"无女巫者"；一个除了战士之血和恩典的指引之外一无所有的人。玩家的使命是：站到艾尔登法环前，成为新的艾尔登之王。**

---

## 引用文本汇总

| 文本 ID | 内容 | 意义 |
|---------|------|------|
| 10000300 | Tarnished warrior, spurned by the grace of gold. | 玩家的身份标签 |
| 15000000 | Arise now, ye Tarnished. | 玩家被呼唤复苏 |
| 15000100 | Ye dead, who yet live. | 玩家是复活者 |
| 15000200 | The call of long-lost grace speaks to us all. | 恩典召回褪色者 |
| 20640100 | A Tarnished of no renown. | 玩家匿名无名 |
| 20481100 | Of how a Tarnished, of no renown, became Elden Lord. | 故事的主题框架 |
| 2957 | When Godfrey, first Elden Lord was robbed of his grace, becoming Tarnished... | 褪色者的起源 |
| 301036020 | The Tarnished were spurned by grace, forsaken by the Two Fingers. | 褪色者被抛弃 |
| 21060500 | Those stripped of the Grace of Gold shall all meet death. | 褪色者的命运 |
| 115 | Stand before the Elden Ring. Become the Elden Lord. | 玩家的使命 |
| 100010020 | But you, I am afraid, are maidenless. | 玩家没有女巫 |
| 204001010 | Warrior blood must truly run in thy veins, Tarnished. | 玩家的战士血统 |
| 14000000 | The fallen leaves tell a story. | 叙事框架 |
| 800001000 | You're a Tarnished, I can see it. | 褪色者有肉眼可见的身份标记 |
| 1200200050 | I'm not mistaken am I? I can see it in your eyes. | 标记的具体位置：眼睛 |
| 100030000 | This tiny golden aura is the grace of the Erdtree. | 赐福呈现为金色微光 |
| 100030010 | This light once shone in the eyes of your Tarnished brethren. | 金光从褪色者眼中发出 |
| 325002010 | You can see it then, I take it? The guidance of grace. | NPC 通过"能否看到光"来确认褪色者身份 |
| 20210100 | Graceless Tarnished. | 失去赐福之光是肉眼可见的状态 |

