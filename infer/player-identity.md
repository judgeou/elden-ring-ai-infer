# 推理：玩家的身份究竟是谁？

## 结论

**玩家是一名"褪色者"（Tarnished）——被黄金树剥夺了黄金赐福、被流放出交界地的战士后裔。** 玩家并非任何知名的英雄或神祇，而是一个在历史中完全匿名的、被遗忘的褪色者战士。游戏中反复以"无名的褪色者"（a Tarnished of no renown）来定义玩家。玩家曾死去，被赐福的指引复活并召唤回交界地，目标是站到艾尔登法环前，成为新的艾尔登之王。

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
> （褪色者被赐福抛弃，被双指遗弃。）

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

褪色者 = 葛孚雷（Godfrey/Hoarah Loux）麾下的战士及其后代。玛莉卡剥夺了葛孚雷的赐福后，他带着他的战士和亲族离开了交界地，这些人成为褪色者一族。他们在交界地之外经历了"长征"（Long March），最终分散在各地。

### 第三步：玩家是"复活的死者"

> **TalkMsg.fmg.xml id=15000000-15000200**
> Arise now, ye Tarnished.
> Ye dead, who yet live.
> The call of long-lost grace speaks to us all.
> （起来吧，你们这些褪色者。已死却仍然活着的你们。失落已久的赐福在呼唤我们所有人。）

这段开场白直接对玩家说话。玩家（以及所有褪色者）被描述为"已死却仍然活着的人"（Ye dead, who yet live）。褪色者曾在交界地之外死去，但赐福的回归将他们复活并召回。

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

玩家的目标是被赐福指引召唤回交界地的目的：成为新的艾尔登之王，执掌艾尔登法环。

### 第七步：赐福的遴选——接受或拒绝

赐福并非盲目地洒向每一个褪色者。赐福王（Grace-Given Lord = 蒙格特）的"英雄遴选系统"表明，被选中者有一个选择的环节——你可以接受，也可以拒绝。

失乡骑士"风暴双翼"提供了两个对照案例：

- **奥雷格**（`id=201000`）：被赐福王选出，接受了征兆，猎杀无数叛徒，死后"以英雄的身份归树"
- **英格威尔**（`id=202000`）：拒绝了赐福王的邀请，选择独自守护无王之城，最终"以边境英雄的身份闻名"

两个人都获得了英雄的称号，两条路的终点都是死亡。但英格威尔的选择证明：**赐福系统不是一个无法逃脱的命运——它提出了邀请，而你可以拒绝。** 玩家——"无名的褪色者"——与奥雷格和英格威尔的区别在于：奥雷格被选为执法者、英格威尔选择了边境的孤独、而玩家被赋予了成为艾尔登之王的使命。三种被选择者，三种回应。玩家既不是奥雷格式的"猎杀者"，也不是英格威尔式的"拒绝者"——玩家走在第三条路上：接受赐福的指引，但不成为任何人的"猎犬"。

### 第八步：玩家有"战士之血"

> **TalkMsg.fmg.xml id=204001010**
> Warrior blood must truly run in thy veins, Tarnished.
> （你的血管中确实流淌着战士之血，褪色者。）

玩家继承了葛孚雷麾下战士的血脉，这解释了玩家为何能以战斗开辟通往王座的道路。

### 第九步（追问）：为什么所有 NPC 一眼就能认出玩家是褪色者？

这是一个很自然的问题。如果褪色者只是被流放的战士后裔，他们的外貌应当与普通人无异——那为什么游戏中的每一个 NPC，从商人到半神，都能在第一时间认出玩家的褪色者身份？

答案是：**褪色者眼中会散发出黄金赐福的微光。** 这种光——被称为"赐福的指引"或"黄金树的赐福"——是一个肉眼可见的生理标记。NPC 能直接"看到"你是褪色者。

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
> （这微小的金色光晕就是黄金树的赐福。）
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

黄金树的赐福并非抽象的精神概念，而是一种**物理可见的金色光芒**。在褪色者眼中，它有两种表现方式：

| 方向 | 表现 | 谁能看到 |
|------|------|----------|
| **向外** | 眼中散发出金色微光（golden aura） | 所有人——这是褪色者的身份标记 |
| **向内** | 看到指引方向的金色光束（rays of grace） | 仅褪色者本人——这是赐福的指引功能 |

当玛莉卡剥夺了葛孚雷及其战士的赐福，他们眼中的金光**熄灭**了——这就是"褪色"的字面含义：金色从眼中褪去，如同黄金失去了光泽。当赐福回归时，这些已死之人的眼中重新燃起了金光——他们被赐福复活并召回交界地。

因此，NPC 不需要任何背景知识就能认出褪色者：**他们只需要看你的眼睛。** 如果你的眼中闪耀着黄金树的微光，你就是一名褪色者。这就像现实世界中某些动物眼睛在黑暗中反射光芒一样——是一种无法隐藏的生理特征。

### 第十步（DLC补充）：玩家如何进入幽影之地 —— 触摸米凯拉之茧的原理

击败蒙格后，玩家触摸米凯拉的茧即被传送至幽影之地。这一机制的背后有一套完整的设定逻辑：**米凯拉身魂分离、以蒙格之血为钥匙穿透封印、茧化为传送门。**

#### 9a. 问题：为什么摸一下茧就能被传送？

在蒙格温王朝的最深处，玩家击败鲜血君王蒙格后，发现一只巨大的茧悬挂在祭坛上方。茧中伸出一只枯萎干瘪的手臂。玩家触摸手臂，随即被传送到被玛莉卡封印的幽影之地。

这个"触摸即传送"的机制看似是游戏性便利，实际上有着精确的设定支撑。要理解它，需要回答三个子问题：
1. 茧中有什么？
2. 为什么蒙格的参与是必需的？
3. 传送的力量从哪里来？

#### 9b. 茧中的东西：米凯拉被遗弃的黄金之体

米凯拉的大卢恩是整个谜题的第一把钥匙：

> **GoodsCaption_dlc01.fmg.xml id=2008000**
> Miquella set off for the tower enshrouded by shadow, abandoning everything—his golden flesh, his blinding strength, even his fate.
> All in an effort to bury the original sin. To embrace the whole of it, and be reborn as a new god.
>
> 中文版：「米凯拉朝着受幽影藏匿的塔前进。**他舍弃了与黄金相连的身体**、力量，还有命运──舍弃了一切。他跨越了开端至今的因果，为的是成为怀抱万物的全新神祇。」

关键措辞：**"舍弃了与黄金相连的身体"（abandoning his golden flesh）。** 米凯拉的肉身——作为玛莉卡/拉达冈之子、天生神人——是与黄金树相连的。要进入被玛莉卡以黄金律法之力封印的幽影之地，这具"黄金之体"本身就是一个障碍。于是他做了所有半神中唯独他能做到的事：**将灵魂与肉体分离。**

茧中那只枯萎的手臂，就是米凯拉遗弃的肉身的残余。他并非"死"在茧中——他是**蜕**了。

慈照（Monk Jiko）在寻找米凯拉时，最终找到的就是这具被遗弃的肉身：

> **TalkMsg.fmg.xml id=335050010**
> St. Trina's, no, Lord Miquella's cadaver.
>
> 中文版：「托莉娜，不对，总算找到您的**身体**了，米凯拉大人。」

"身体"——仅仅是身体。米凯拉的灵魂不在此处。英文用 "cadaver"（尸体/遗骸）更加直白：茧中是一具空壳。

安帕赫则提供了米凯拉在幽影之地**逐件舍弃自身**的证据：

> **TalkMsg_dlc01.fmg.xml id=1160200020**
> They are akin to Tender Miquella's footprints. Or gravestones, which mark what he's left behind.
>
> 中文版：「这个十字记号是米凯拉大人的足迹。也可以说是那位大人舍弃的，代表某种事物的**墓碑**。」

> **TalkMsg_dlc01.fmg.xml id=1160400010**
> I can hardly believe it, he's divested himself of his very eye...It is a vessel of soaring grace. Proof of his Empyrean lineage.
>
> 中文版：「话虽如此，没想到连**眼眸**都舍弃……」

> **TalkMsg_dlc01.fmg.xml id=1160300020**
> And appears intent on wholly dispossessing himself of his **flesh**.
>
> 中文版：以及他想要彻底舍弃自己的**肉体**。

> **TalkMsg_dlc01.fmg.xml id=1160400050-60**
> I wonder, does Miquella the Kind intend to sever his very birthright? His fate as a child of the Erdtree?
>
> 中文版：他是否打算切断作为**黄金树之子的命运**？

每一步舍弃（眼睛、肉体、命运、托莉娜……）都是灵魂旅途中留下的墓碑。茧中的身体，只是第一件、也是最大的一件"被舍弃之物"。

#### 9c. 蒙格的角色：诅咒之血作为穿透封印的钥匙

幽影之地被玛莉卡以幽影封印封藏——其中锁着梅瑟莫、角人的灭绝、以及黄金律法的"原罪"。正常手段无法进入。

米凯拉需要一把能**绕过/穿透黄金律法封印**的"钥匙"。这把钥匙就是**蒙格的诅咒之血**。

蒙格是恶兆（Omen），侍奉**无形之母（Formless Mother）**——一个在黄金秩序之外的外在神祇。恶兆的血被视为"诅咒"（accursed blood），这正是因为它**不属于黄金律法的体系**。对米凯拉而言，这种"不可能被黄金封印阻挡"的血液，恰好是进入幽影之地所需的通行证。

> **TalkMsg_dlc01.fmg.xml id=1161000040**
> As if using Lord Mohg to gain entrance to the land of shadow were not enough…
>
> 中文版：「**利用蒙格大人抵达幽影之地**了，还不满足──」

安帕赫的用词 "using Lord Mohg to gain entrance"（利用蒙格抵达）极为精确。米凯拉利用的不是蒙格这个人——他利用的是蒙格的**血液**所具备的、穿透封印的力量。

蒙格本人对此一无所知。他把茧浸泡在自己和无形之母的诅咒之血中，试图将米凯拉"唤醒"为属于他的神：

> **AccessoryCaption.fmg.xml id=2160**
> "Render up your offerings of blood to your Lord. Drench my consort's chamber. Slake his cocoon's thirst. His awakening shall herald the dawn of our dynasty."
>
> 中文版：「向鲜血君王献上鲜血吧──让大人伴侣的房内，**让茧内填满鲜血**。年幼的伴侣觉醒之时，我们的王朝随之开创。」

讽刺的是，蒙格确实帮助米凯拉"觉醒"了——只是米凯拉的觉醒方向，是**远离**蒙格的。

> **GoodsCaption.fmg.xml id=2955**（蒙格的追忆）
> Wishing to raise Miquella to full godhood, Mohg wished to become his consort, taking the role of monarch. But no matter how much of his bloody bedchamber he tried to share, **he received no response from the young Empyrean**.
>
> 中文版：「蒙格视米凯拉为神，并且想当上神的伴侣，也就是王。为此他与米凯拉同住鲜血闺阁，花费了无数时日，然而**年幼的神人却不为所动**。」

"从未回应"——因为需要回应蒙格的那个人，灵魂早就已经不在这具身体里了。米凯拉没有"沉睡"在茧中等待蒙格——他已经**离开**了。

#### 9d. 传送原理：茧作为"神人空壳 + 异端之血"的传送门

综合以上两条线索，传送原理变得清晰：

茧中汇集了两个关键要素：
1. **米凯拉被遗弃的黄金之体**（神人肉身空壳）——与幽影之地中的米凯拉灵魂保持某种共鸣/连接
2. **蒙格诅咒之血的浸润**——能够穿透玛莉卡黄金封印的"异端介质"

当玩家触摸茧中的手臂时，玩家——一个**褪色者**（被黄金赐福抛弃的存在，同样不属于黄金秩序的"正统"）——接触到了这两个要素的结合。这触发了传送：沿着蒙格血液开辟的裂隙、顺着米凯拉灵魂已经走过的路径，被拉入幽影之地。

这个机制并非凭空创造。从设定上看，它借助了游戏中已有的几个魔法逻辑：
- **血液具有传送/连接力量**：鲜血王朝的徽章（Pureblood Knight's Medal）可以通过血之仪式传送玩家到蒙格温王朝——证明在艾尔登之环的世界中，血液可以作为空间传送的媒介
- **神人的"遗蜕"保留力量**：拉妮遗弃的肉身（焦痕尸体）仍然刻有百足伤环、具有咒死的力量——神人舍弃的肉身不是普通的死尸，它保留了某种超自然的连接
- **褪色者与黄金律法的"格格不入"**：褪色者是被黄金赐福抛弃的人。黄金封印对他们的约束力本就薄弱——这解释了为什么褪色者而非交界地的其他人（如蒙格的追随者）能够触发传送

#### 9e. 同样的问题反过来：为什么必须是"蒙格的诅咒之血"？

如果米凯拉只是需要一个"不属于黄金秩序的力量"来穿透封印，他为什么选择蒙格，而不是——比如说——玛莲妮亚的腐败？

可能的答案有三个层面：

**第一，可控性。** 腐败是蔓延性的、不可逆的。蒙格的血虽然"诅咒"，但蒙格本人可以被魅惑控制（安帕赫证实米凯拉确实魅惑了蒙格——id=1160600040-50）。腐败无法被"利用"然后"丢弃"。

**第二，恶兆之血的特殊性。** 恶兆（Omen）本身就处于黄金秩序与原始混沌的边界。他们被黄金律法排斥（被扔进下水道），根源却连接着最原始的熔炉（Crucible）之力。蒙格的血同时触及"秩序的边缘"和"秩序之外"——这正是穿透封印所需要的。

**第三——也是最黑暗的——蒙格的身体是计划的 B 计划。** 如果米凯拉的原计划（通过圣树或由玛莲妮亚护送拉塔恩的灵魂）没有被蒙格盗茧的意外打乱，他可能**不需要**用蒙格的血来穿透封印。但意外发生后，米凯拉转劣势为优势：蒙格给了他两样东西——进入幽影之地的钥匙（诅咒之血），以及日后承载拉塔恩灵魂所需的半神容器（蒙格的尸体）。安帕赫对此的愤怒揭示了这个利用的彻底性：

> **TalkMsg_dlc01.fmg.xml id=1161000050-60**
> He plans to use his corpse as the vessel of his king consort. He has forsaken Lord Mohg's soul. He desires only his empty shell.
>
> 中文版：「竟然还想利用大人的遗体，作为王依附的容器。他抛弃了蒙格大人的灵魂，只想要他的空壳。」

#### 9f. 完整时间线

```
阶段一：圣树孵化
├── 米凯拉以自身鲜血浇灌圣树 → 嵌入树中形成茧
├── 进入深度沉眠，在茧中进行某种蜕变/孵化
└── 玛莲妮亚在茧下等待

阶段二：被盗
├── 蒙格趁玛莲妮亚南下与拉塔恩交战，盗走茧
├── 将茧运至蒙格温王朝地下祭坛
└── 蒙格将茧浸泡在诅咒之血中，试图成为米凯拉的"王"

阶段三：米凯拉的利用
├── 米凯拉在茧中持续"沉眠"→ 从未回应蒙格
│   （Mohg's Remembrance: "received no response"）
├── 利用蒙格诅咒之血的特质 → 穿透幽影之地的黄金封印
│   （Ansbach: "using Lord Mohg to gain entrance"）
├── 灵魂脱离黄金之体 → 进入幽影之地
│   （Miquella's Great Rune: "abandoning his golden flesh"）
└── 在幽影之地留下十字记号 → 逐件舍弃肉身的每一部分
    （Ansbach: "gravestones, which mark what he's left behind"）

阶段四：褪色者的进入
├── 褪色者击败蒙格 → 茧失去守卫
├── 触摸茧中手臂 → 接触"神人空壳 + 诅咒之血"的结合
└── 沿米凯拉已开辟的通道 → 传送至幽影之地
```

#### 9g. 中文版措辞的精确性

中文版在此问题上的翻译比英文版更加清晰：

| 概念 | 英文 | 中文 | 精确度 |
|------|------|------|--------|
| 舍弃肉身 | abandoning his golden flesh | 舍弃了与黄金相连的身体 | 中文更精确——不只是"黄金之体"，而是"与黄金相连"的身体，指明了肉身与黄金树的绑定关系 |
| 幽影封印 | sealed and obscured by shadow | 受到幽影藏匿与封印 | 中文同时表达了"藏匿"和"封印"两层含义 |
| 十字形墓碑 | gravestones, which mark what he's left behind | 舍弃的，代表某种事物的墓碑 | "舍弃"比"left behind"更主动，强调这是米凯拉的自主行为 |

#### 9h. 小结

**触摸米凯拉之茧并非一个随意的传送点——它是整个 DLC 剧情设定的精确物理表达。米凯拉为了进入被封印的幽影之地，不得不舍弃自己的黄金肉身（"蜕壳"），并利用蒙格的异端之血作为穿透封印的钥匙。茧由此成为一个独一无二的传送门：内有一具神人的空壳（与幽影之地的米凯拉灵魂共鸣），浸润着足以穿透黄金封印的诅咒之血。褪色者——一个同样不在黄金秩序庇护之下的存在——触摸这个"门户"，顺着米凯拉已经走过的路径，被拉入幽影之地。**

这个机制还有一层叙事含义：玩家在物理上重复了米凯拉的旅程。米凯拉舍弃肉身进入幽影之地，玩家触摸他被舍弃的肉身进入幽影之地。两者的本质相同：**穿越封印的不是完整的黄金秩序内的存在，而是一个"脱落物"——对米凯拉而言，是他遗弃的身体；对玩家而言，是褪色者（被黄金赐福脱落的人）。**


## 综合结论

将所有文本证据串联起来，玩家的身份可以描述为：

**玩家是葛孚雷（Godfrey）麾下褪色者战士的后裔。在遥远的过去，玛莉卡剥夺了葛孚雷及其亲族的黄金赐福，使他们成为"褪色者"，并被流放出交界地。这些褪色者经历了漫长的长征，最终在交界地之外的蛮荒地（badlands）死去。当艾尔登法环被粉碎、永恒女王玛莉卡消失后，黄金赐福重新显现，将这些已死的褪色者复活并召回交界地。玩家就是其中之一——一个在褪色者中毫无声望的、被遗忘的战士；一个没有指头女巫引导的"无女巫者"；一个除了战士之血和赐福的指引之外一无所有的人。玩家的使命是：站到艾尔登法环前，成为新的艾尔登之王。**

---

## 引用文本汇总

| 文本 ID | 内容 | 意义 |
|---------|------|------|
| 201000 | Oleg — chosen by Grace-Given Lord to hunt traitors, earned Erdtree Burial | 赐福遴选：接受征兆 |
| 202000 | Engvall — rejected Grace-Given Lord's invitation, kept watch over masterless castle | 赐福遴选：拒绝征兆 |
| 10000300 | Tarnished warrior, spurned by the grace of gold. | 玩家的身份标签 |
| 15000000 | Arise now, ye Tarnished. | 玩家被呼唤复苏 |
| 15000100 | Ye dead, who yet live. | 玩家是复活者 |
| 15000200 | The call of long-lost grace speaks to us all. | 赐福召回褪色者 |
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
| 2008000 | Miquella set off for the tower enshrouded by shadow, abandoning everything—his golden flesh… | 米凯拉舍弃黄金之体进入幽影之地 |
| 2008000-zh | 他舍弃了与黄金相连的身体、力量，还有命运 | 中文版更精确：肉身与黄金树的绑定关系 |
| 335050010 | St. Trina's, no, Lord Miquella's cadaver. | 茧中仅是米凯拉的遗骸，灵魂已不在 |
| 1161000040 | As if using Lord Mohg to gain entrance to the land of shadow were not enough… | 米凯拉利用蒙格进入幽影之地 |
| 1161000050-60 | He plans to use his corpse as the vessel…He has forsaken Lord Mohg's soul. | 蒙格身体被用作拉塔恩灵魂的容器 |
| 1160200020 | They are akin to Tender Miquella's footprints. Or gravestones… | 十字记号是米凯拉舍弃之物的墓碑 |
| 1160400010 | I can hardly believe it, he's divested himself of his very eye… | 米凯拉舍弃了眼睛（神人血统的证明） |
| 1160300020 | And appears intent on wholly dispossessing himself of his flesh. | 米凯拉意图彻底舍弃肉体 |
| 1160400050-60 | Does Miquella the Kind intend to sever his very birthright? His fate as a child of the Erdtree? | 米凯拉切断与黄金树的命运联系 |
| 1160600040-50 | I challenged Tender Miquella, only to have my own heart rather artfully stolen. | 米凯拉确实魅惑了蒙格（安帕赫亲历） |
| 2955 | he received no response from the young Empyrean | 米凯拉从未回应蒙格——灵魂早已离开 |
| 2160 | Drench my consort's chamber. Slake his cocoon's thirst. | 蒙格将茧浸泡在诅咒之血中 |
| 2020002 | Sealed and obscured by shadow / 受到幽影藏匿与封印 | 幽影之地的封印性质 |
| 2008027 | Kind Miquella seeks the tower sealed by shadow, and the Gate of Divinity found there. | 蕾妲确认米凯拉的目的地是神之门 |

