# 序章之谜：候王礼拜堂发生了什么？

玩家苏醒于候王礼拜堂（Chapel of Anticipation），出门即遇到"接肢"贵族后裔（Grafted Scion），被击败后却在求学洞窟（Cave of Knowledge）醒来，而梅琳娜和托雷特恰在此时出现在身旁——这一切是巧合还是被安排好的？以下纯粹从游戏文本出发进行推理。

## 问题一：玩家为何出现在候王礼拜堂？

### 地名本身的含义

> **PlaceName.fmg.xml id=10010 (中文版)**
> 候王礼拜堂

"候王"二字是关键——"等候王者"。这不是一个普通礼拜堂，而是一个**专门为"等候艾尔登之王"而设的地点**。

英文名 "Chapel of Anticipation" 同样指向"预期/等待"——某件事或某个人被预期在此发生或出现。

> **BloodMsg.fmg.xml id=2010 (中文版)**
> 候王断崖。

礼拜堂所在的悬崖也被命名为"候王断崖"——"等候王者的断崖"。

### 推论

候王礼拜堂是**褪色者被恩典引导返回交界地的指定降落地**。双指在此安排了指头女巫迎接归来的褪色者。文本证据：

> **ProtectorCaption.fmg.xml id=902000-902100**（指头女巫的服饰）
> The maidens live to serve a chosen Tarnished, sharing their guidance and the wisdom of the Two Fingers.
> The guidance of grace would ensure that the pair be brought together. Or at least, such was the promise long ago.
> （指头女巫活着就是为了服侍被选中的褪色者……恩典的指引会确保两人相遇。至少，很久以前是这样承诺的。）

恩典的指引本应将褪色者和他的指头女巫"带到一起"。候王礼拜堂就是这个"集合点"。但计划出了差错——**女巫死了**。礼拜堂地上那具女尸，就是本该迎接玩家的指头女巫。她是被人杀害的，玩家从她身旁获得了"褪色者老指"（Tarnished's Wizened Finger）。

## 问题二：为什么一出门就遇到"接肢"贵族后裔？

### 葛瑞克的"接肢"狩猎

> **TalkMsg.fmg.xml id=321004020**
> That depraved lot are obsessed with sacrificing Tarnished like you for the sake of "grafting".
> （那帮堕落的家伙痴迷于为了"接肢"而献祭像你这样的褪色者。）

> **TalkMsg.fmg.xml id=325001050**
> This place is bristling with Tarnished hunters, you know. They sacrifice our kind, for grafting.
> （这地方到处都是褪色者猎人。他们献祭我们的同类，为了接肢。）

> **TalkMsg.fmg.xml id=309110060**
> I heard the brutes there hunt Tarnished like animals.
> （我听说那里的人像猎杀动物一样猎杀褪色者。）

> **GoodsCaption.fmg.xml id=2950**（葛瑞克的追忆）
> A feeble man sought power through the grotesque act of grafting.
> （一个软弱的男人通过恐怖的接肢行为寻求力量。）

> **TalkMsg.fmg.xml id=301022020**（梵雷的警告）
> Worse yet, I hear old Godrick's acquired a ferocious new toy to graft...
> （更糟的是，我听说老葛瑞克弄到了一个凶残的新玩具来接肢……）

### 贵族后裔的身份

**NpcName.fmg.xml id=904690000**（中文版）：**"接肢"贵族后裔**。

这个怪物的名字本身揭示了它的身份："接肢" = 被葛瑞克进行了接肢手术；"贵族后裔" = 它曾经是一个贵族后代。它是葛瑞克接肢实验的产物，被安插在候王礼拜堂门口。

### 推论

葛瑞克作为史东薇尔城的领主，将他的接肢造物部署在候王礼拜堂周围，**专门猎杀归来的褪色者**。他的动机在追忆文本中写得很清楚——他"软弱"，因此通过接肢"寻求力量"。每一个被猎杀的褪色者都是他接肢的素材。候王礼拜堂位于史东薇尔城正下方的悬崖上——这是葛瑞克的领地，接肢怪物是他的守门犬。

**玩家到达候王礼拜堂 → 应该在此等候的指头女巫已被杀害 → 接肢贵族后裔在门口埋伏 → 玩家被其"杀死"。**

这不是随机的遭遇战——这是一个**狩猎陷阱**。

### 关键追问：是接肢后裔杀了女巫吗？——真凶推理

有一个显而易见的矛盾：如果接肢后裔的目的是**活捉褪色者作为接肢素材**，它若杀了女巫，理应带走尸体（至少取走肢体用于接肢）。但女巫的尸体留在礼拜堂——完整地留在原地。这与接肢狩猎的目的不符。

**尸体没有被取走 → 凶手的目标不是接肢 → 不是接肢后裔杀的。**

那谁杀的？推理分为三步。

#### 第一步：谁需要"沾满女巫鲜血的立誓布"？

鲜血王朝的入会仪式：

> **id=8154**（鲜血君王的立誓布）: "Soak the cloth with a maiden's blood... The blood of anyone's maiden will do. You are maidenless, after all."

需要立誓布的**不是梵雷**（他是发立誓布的人），**不是蒙格**（他是接收骑士的人）。需要立誓布的是——**想要加入鲜血王朝的褪色者**。每一个通过入会试炼的褪色者，都意味着一个死去的指头女巫。

#### 第二步：有哪些褪色者成功入会了？谁是嫌疑人？

成功入会的褪色者获得了蒙格赐予的**血誓技能**（Blood Oath skills）—— Bloody Slash、Blood Tax、血焰祷告等。逐一排查使用这些技能的 NPC：

| 嫌疑人 | 位置 | 与礼拜堂的关联 | 结论 |
|--------|------|---------------|------|
| Eleonora（纯紫血指） | 亚坛高原 | 尤拉在宁姆格福追踪她（起始点应为礼拜堂），掉落**净血结晶露滴**（想洗掉血罪=悔恨） | 可能，但不是最佳 |
| Nerijus（鲜血指） | 宁姆格福 | 离起始区域最近，掉落 Reduvia 血匕首 | 可能，但无法确认 |
| Okina（鲜血指） | 巨人山顶 | 极后期，芦苇之地背景 | **排除** |
| Ravenmount Assassin | 多处 | 死亡鸟崇拜，非鲜血王朝 | **排除** |
| Nameless White Masks ×3 | 蒙格温王朝 | 无名的入会者，身份已抹消 | 可能，但不可确认 |

还有个不起眼的敌人——**海特要塞的骑士**。他掉落 **Ash of War: Bloody Slash（鲜血斩击）**。这个技能的描述是：

> **ArtsCaption id=204 / GemCaption id=20400**: "**Blood Oath skill granted by the Lord of Blood.** From a low stance, coat the blade in your own blood to unleash a rending blood slash in a wide arc."

**"由鲜血君王赐予的血誓技能"**——这就是入会试炼的报酬。这个人必定通过了梵雷的试炼。**他必定杀了一个指头女巫。**

#### 第三步：锁定真凶

这个骑士：
- 在**宁姆格福**——候王礼拜堂的正下方区域。所有褪色者降临于礼拜堂，而他没有离开这片区域
- 掉落的是**技能**——不是武器、不是遗物，而是入会试炼的**报酬本身**
- 他**无名**——不是有名 NPC，就只是"海特要塞的骑士"。就像蒙格温王朝的无名白面具一样，入会后失去了身份
- 他在**葛瑞克的地盘**（海特要塞）使用**蒙格的技能**——梵雷引褪色者去史东薇尔，罗杰莉卡的证词（id=320002020）已揭示梵雷与葛瑞克势力之间的实际合作关系

**所有线索指向同一个结论：**

> **候王礼拜堂的指头女巫，是被她的褪色者所杀——此人在关卡前方遇到梵雷，被给予立誓布，需要女巫的血来完成试炼。他回到礼拜堂，杀了自己的女巫，用慈悲短剑式的精准一击（战场医师的法门——梵雷本人就是战场医师，id=680100），浸透立誓布。他留下的：尸体和褪色者老指（"意图帮助后进的前人"）。他带走的：蒙格赐予的血誓战技——鲜血斩击。他后来占据了海特要塞，直到被另一个褪色者（玩家）所杀，血誓战技被夺走。**
>
> **凶手不是接肢后裔，不是梵雷，不是某个有名有姓的鲜血指。凶手就是那个在宁姆格福海特要塞掉落 Ash of War: Bloody Slash 的无名骑士。**

## 问题三：为什么在求学洞窟醒来？

### "死亡"对褪色者意味着什么

> **TalkMsg.fmg.xml id=15000100**
> Ye dead, who yet live.
> （你们这些已死的，却仍然活着的人。）

褪色者本就是"死人"。他们被恩典复活并召回交界地。

> **GoodsCaption.fmg.xml id=8183**（菲雅的卢恩）
> The Golden Order was created by confining Destined Death.
> （黄金律法是通过封印命定之死而创立的。）

> **GoodsCaption.fmg.xml id=2080**（亵渎兽爪）
> On the night of the dire plot, Ranni rewarded Praetor Rykard with these traces. Should the coming trespass one day transpire, they would serve as a last-resort foil, allowing Rykard to challenge Maliketh the Black Blade, the black beast of Destined Death.

**命定之死（Destined Death）被封印了。** 在马利喀斯（Maliketh）看守下的命定之死被封印后，交界地没有人能真正地、彻底地死亡。褪色者尤其如此——他们只是失去意识，然后在赐福点复活。

> **GoodsCaption.fmg.xml id=115**（记忆之赐福）
> Lose all runes and return to last site of grace visited.
> It is merely a cycle.
> （失去所有卢恩，回到最后造访的赐福点。这不过是一个循环。）

### 推论

玩家被接肢贵族后裔击败后，并没有变成"蛹"——接肢后裔没能活捉它，它失手杀死了玩家。褪色者的恩典循环启动，灵魂在求学洞窟（Cave of Knowledge）的赐福点重生。这正是"这不过是一个循环"的第一次演示——死亡 → 失去一切 → 在赐福处重新站起。

## 问题四：为什么梅琳娜和托雷特恰好在此时出现？

### 不是梅琳娜选择了玩家——是托雷特

> **TalkMsg.fmg.xml id=20010000**
> You think this is the one, Torrent?
> （你觉得就是这个人吗，托雷特？）

> **TalkMsg.fmg.xml id=20010010-20010011**
> Is that him, Torrent? / Is that her, Torrent?
> （是他吗，托雷特？/ 是她吗，托雷特？）

梅琳娜在**询问**托雷特。选择权在托雷特，不在她。

> **TalkMsg.fmg.xml id=100011060**
> Torrent has chosen you.
> （托雷特选择了你。）

> **TalkMsg.fmg.xml id=100105040**
> Torrent had your measure from the very start.
> （托雷特从一开始就看清了你。）

> **TalkMsg.fmg.xml id=100105050**
> Whereas I merely pretended.
> （而我不过是在假装。）

这段对话揭示了关键动态：**托雷特——这匹灵马——拥有辨识"真命褪色者"的能力。** 他从一开始就认定了玩家，而梅琳娜是那个"只是假装"相信的人，她需要验证。

### 是谁派托雷特来的？

> **TalkMsg.fmg.xml id=106012030**
> I shall leave this for thee, at the behest of Torrent's former master.
> （我奉托雷特的前主人之命，将此物留给你。）

> **TalkMsg.fmg.xml id=106002020**
> By Torrent's former master.
> （由托雷特的前主人所赐。）

文本明确指出存在一个"托雷特的前主人"。结合游戏中的其他文本（蕾娜菈/菈妮的关联），这位"前主人"是**菈妮（Ranni）**——她曾拥有托雷特，并将他连同召唤哨子交给了某个人（很可能是梅琳娜），要求她在合适的时机将哨子转交给"被选中的人"。

### 推论

梅琳娜和托雷特并非"恰好"出现在玩家身旁。他们是**被派来的**。流程如下：

1. 托雷特的前主人（菈妮）将托雷特和召唤哨子托付给梅琳娜
2. 托雷特能感知到"真正的"褪色者——"从一开始就看清了你"
3. 当玩家在候王礼拜堂被恩典复活时，托雷特感应到了
4. 梅琳娜跟随托雷特的指引找到了倒地不醒的玩家
5. 她留下了哨子和将卢恩转化为力量的能力（"I shall leave Torrent, and the power to turn runes into strength, here with you"）
6. 她没有叫醒玩家——她需要观察

## 问题五：为什么梅琳娜不叫醒玩家，而是等到"关卡前方"？

### 梅琳娜的"测试"

> **TalkMsg.fmg.xml id=100105000-100105010**
> Forgive me. I've been...testing you.
> To see whether or not grace truly does guide you.
> （原谅我。我一直在……测试你。看看恩典是否真的指引着你。）

> **TalkMsg.fmg.xml id=20015000**
> Don't worry Torrent, fortune is on his side.
> （别担心，托雷特，命运站在他这边。）

梅琳娜在候王礼拜堂看到了昏倒的玩家——**她没有叫醒他，因为她需要确认这是不是"真的"。** 托雷特相信了，但梅琳娜还需要实证。她让恩典（和命运）来决断：

1. 玩家能否自己醒来？
2. 玩家能否看见赐福的指引（金色的光芒）？
3. 玩家能否靠自己的力量走出洞窟？
4. 玩家能否抵达"the First Step"（关卡前方）？

**"关卡前方"这个名字本身就说明了一切。** 只有抵达了这里，才算真正踏上了交界地的大地。梅琳娜在这里等待——不是随机的地点，而是一个**试炼的终点线**。如果你能活着走到这里，你就通过了她默默设定的第一道关卡。

> **TalkMsg.fmg.xml id=100011050-100011060**
> It will summon a spectral steed named Torrent.
> Torrent has chosen you.
> Treat him with care.
> （用它召唤名为托雷特的灵马。托雷特选择了你。好好待他。）

这是在"关卡前方"赐福点——玩家证明了自己之后——梅琳娜才正式现身，给出哨子，建立契约。

### 推论

梅琳娜不叫醒玩家的原因有三层：

1. **测试**（来自文本）：她需要确认恩典真的在指引你，而不只是托雷特的一时冲动。
2. **契约的条件**（来自文本）：她的帮助是有条件的——"Summon me by grace to turn runes into strength." 只有你能自己走到赐福点，才值得她提供力量。
3. **信任的落差**（来自文本）：托雷特"从一开始就看清了你"，而梅琳娜"不过是在假装"。托雷特的直觉不需要验证，但梅琳娜是一个经历过"目的早已遗失"（id=100031060）的复杂存在——她需要眼见为实。

## 序章全貌

将以上所有文本证据拼接起来，序章的完整画面是：

1. **恩典响起**：艾尔登法环破碎，恩典回归。死去的褪色者被复活并召回交界地。玩家是其中之一。
2. **候王礼拜堂**：恩典将玩家引导至候王礼拜堂——一个专门为等候归来的艾尔登之王而设的地点。双指在此安排了指头女巫与褪色者汇合。但女巫已被杀害（礼拜堂地上的尸体）。**凶手不是接肢后裔，而是她的褪色者本人**——他在关卡前方被梵雷招募，为了用女巫之血完成鲜血骑士入会试炼，回到礼拜堂杀了她。死去的女巫留下了"褪色者老指"——"意图帮助后进的前人所留下的物品"。凶手后来占据了海特要塞，直到被玩家杀死，其入会报酬——Ash of War: Bloody Slash——从尸体上被夺走。
3. **陷阱已被设下**：史东薇尔城主、半神葛瑞克——一个通过"接肢"窃取他人力量的软弱者——在候王礼拜堂安插了接肢怪物（"接肢"贵族后裔），捕获归来褪色者用作接肢素材。接肢后裔是"褪色者猎人"，专门猎杀褪色者——它与女巫之死无关，它是后来被部署在此的陷阱。
4. **接肢后裔失手**：它需要活捉褪色者（接肢是活体肢解），但它是一个笨重的杀戮机器，做不到精密的"制服而不杀"。它杀了玩家。
5. **干净的死亡，自由的灵魂**：褪色者死于战斗——未被蛹化，灵魂自由。恩典循环启动，在求学洞窟的赐福点重生。
6. **托雷特选中了玩家**：灵马托雷特在玩家复活的那一瞬间就感应到了他——"从一开始就看清了你。"梅琳娜跟随托雷特而来，看到了昏倒的玩家。
7. **沉默的观察**：梅琳娜没有叫醒玩家。她在测试——"看看恩典是否真的指引着你。"她留下哨子和力量，然后等待。
8. **关卡前方**：玩家靠自己的力量走出洞窟，抵达"关卡前方"赐福点。这是梅琳娜为玩家设下的无声试炼的终点。她在此现身，给出托雷特的哨子，建立契约。

---

## 追问：褪色者死了会复活，接肢怪物真的能收集到素材吗？

这是一个看似矛盾的问题：如果褪色者死后会在赐福点复活，那么葛瑞克的接肢怪物猎杀褪色者来获取肢体——这到底能不能成功？如果褪色者的身体随着复活而消失，那接肢就无从谈起。

### 接肢的关键：不是"杀死"，而是"变成蛹"

> **TalkMsg.fmg.xml id=320001030-320001040**
> Only to have their arms taken. Their legs taken. Even their heads...taken. Taken and stuck to the spider.
> Did you know? If you're grafted by the spider, you become a chrysalid.
> （手臂被取走，腿被取走，甚至头也被取走……取走后被接到蜘蛛身上。你知道吗？被接到蜘蛛身上之后，人就会长得像是虫蛹。）

> **GoodsCaption.fmg.xml id=8171**（蛹群的遗物，中文版）
> 成为接肢祭品的蛹群持有的遗物……能微微看见灵魂漂浮上头，感觉他们在倾诉些什么，只是无法听见声音。

这段文本解开了谜团。接肢的过程是：

1. **将活人的肢体切下**——"手臂被取走，腿被取走"
2. **接到"蜘蛛"（葛瑞克）身上**——进行接肢手术
3. **被取走肢体的受害者不会死，而是变成"蛹"**——一种半死不活的状态，灵魂被困在其中，无法完全死去，也无法回到恩典

**灵魂还在。** 遗物文本明确说"能微微看见灵魂漂浮上头"。这些蛹化的人没有真正死亡——他们的灵魂被**困住**了。既不能归于黄金树，也回不到赐福点。他们被卡在生与死之间的灰色地带。

### 反转：接肢后裔想活捉——但它做不到

接肢后裔在礼拜堂门口的目的确实是**活捉**褪色者——将活着的猎物带给葛瑞克做接肢手术。但它是一个接肢造物，笨重、凶猛、被设计来杀戮而非制服。

**它失手了。** 它没法"收着力"打。一刀下去，褪色者直接死了。

### 为什么"死"反而救了你

这正是反直觉的地方：**褪色者死于战斗 = 干净的死亡 → 灵魂自由 → 恩典复活。** 接肢后裔的目的是活捉 → 肢解 → 蛹化 → 灵魂被困。但它失手杀死了玩家，反而触发了一个它无法阻止的机制：

> **GoodsCaption.fmg.xml id=115**（记忆之赐福）
> Lose all runes and return to last site of grace visited.
> It is merely a cycle.

干净利落地死，灵魂是自由的。恩典的循环启动，褪色者在最近的赐福点重生。

### 结论

**不矛盾——反而恰好解释了为什么玩家能复活。** 接肢怪物需要**活捉**猎物来做接肢（因为蛹化需要活体肢解，id=320001030-040）。但接肢后裔是个笨重的杀戮机器，它做不到"制服而不杀"这种精细操作。它杀了玩家。

玩家的褪色者复活机制被触发——不是因为什么悬崖、什么洋流——就是因为接肢后裔**没能活捉**。它"不小心"给了玩家一个干净的死亡，而干净的死亡对褪色者来说只是"一个循环"。

如果接肢后裔的攻击更精准、更克制——在玩家失去战斗力但未断气时停手——那玩家的命运将截然不同：被拖回史东薇尔城，四肢被切下接给葛瑞克，灵魂被囚禁在蛹化的残躯中，永远回不到赐福点。

简而言之：**葛瑞克在候王礼拜堂设下的褪色者陷阱，被他自己造的怪物搞砸了，反而给了玩家一条干净的死路。**

---

## 引用文本汇总

| 文本 ID | 内容 | 意义 |
|---------|------|------|
| 10010 (中文) | 候王礼拜堂 | 礼拜堂是"等候王者"之地 |
| 321004020 | sacrificing Tarnished for "grafting" | 葛瑞克猎杀褪色者用于接肢 |
| 325001050 | bristling with Tarnished hunters...sacrifice our kind, for grafting | 史东薇尔是褪色者猎场 |
| 309110060 | hunt Tarnished like animals | 褪色者被猎杀 |
| 301022020 | Godrick's acquired a ferocious new toy to graft | 接肢造物是葛瑞克的新玩具 |
| 2950 | A feeble man sought power through grafting | 葛瑞克接肢的动机 |
| 20010000 | You think this is the one, Torrent? | 选择权在托雷特 |
| 100011060 | Torrent has chosen you. | 托雷特是选择者 |
| 100105040 | Torrent had your measure from the very start. | 托雷特一开始就认定玩家 |
| 100105050 | Whereas I merely pretended. | 梅琳娜一开始并不相信 |
| 100105000-010 | I've been testing you...see whether grace truly does guide you. | 梅琳娜在测试玩家 |
| 20015000 | Don't worry Torrent, fortune is on his side. | 梅琳娜相信命运会保护玩家 |
| 106012030 | at the behest of Torrent's former master | 托雷特的前主人（菈妮）安排了这一切 |
| 106002020 | By Torrent's former master. | 召唤哨来自前主人 |
| 15000100 | Ye dead, who yet live. | 褪色者不会真正死亡 |
| 115 | It is merely a cycle. | 死亡与复活的循环 |
| 320001030-040 | arms taken...stuck to the spider...you become a chrysalid | 接肢是活体肢解，受害者变成蛹 |
| 8171 | 成为接肢祭品的蛹群持有的遗物 / spirits try to convey something | 蛹化的受害者灵魂被困 |
| 301011050 | You are fated to die in obscurity. | 褪色者是可能永久死亡的 |
| 8154 | Soak the cloth with a maiden's blood...you are maidenless, after all. | 鲜血骑士入会需要女巫的血 |
| 8155 | Fully reddened oath-cloth, dyed in a maiden's blood. | 入会仪式完成 |
| 7030 (BloodMsg) | Find yourself maidenless? Seek the Rose Church. | 梵雷给无女巫褪色者的引导讯息 |
| 301001040 | You are maidenless. A bit player... | 梵雷一见玩家就知道没有女巫 |
| 261000 | A Maiden without a Tarnished. A Tarnished without a Maiden. | 女巫系统已崩溃 |
| 133600 | Vyke's Finger Maiden | 维克的女巫——另一个死去的女巫 |
| 204/20400 | Bloody Slash: Blood Oath skill granted by the Lord of Blood | 入会试炼的报酬——凶手的罪证 |
| 320002020 | Enticed by the one in the white mask...you've come to be one with the spider? | 罗杰莉卡证词：梵雷将褪色者引向史东薇尔 |
| 680100 | Varré — war surgeon, mercy killer, only one to tame accursed blood | 梵雷的身份：战场医师→鲜血招募者 |
| 680000 | White Mask — worn by war surgeons who were effectively mercy killers | 白面具=慈悲杀手 |
| 2090 | Dagger Talisman — surgeons deal a final deadly thrust | 战场医师的杀人方式：精准一击 |
| 11027 | Purifying Crystal Tear — purifies the Lord of Blood's curse | 艾琉诺拉携带净血露滴=她想洗掉杀死女巫的罪 |
