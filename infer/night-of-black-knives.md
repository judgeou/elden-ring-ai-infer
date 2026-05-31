# 黑刀之夜：真相还原

## 一、事件概述

黑刀阴谋之夜（The Night of the Black Knives）是艾尔登法环世界观中最核心的元事件。它发生在黄金树全盛时期（the Golden Age of the Erdtree），远在艾尔登法环被砸碎之前。其直接结果是：半神"黄金"葛德文的灵魂被杀死——交界地历史上第一位半神的死亡。这一事件触发了后续所有重大变故：艾尔登法环破碎、破碎战争（the Shattering）、以及褪色者的回归。

以下从文本证据出发，逐层还原事件的完整面貌。

---

## 二、基本事实：不可争议的核心叙事

以下事实在所有相关文本中一致，可视为游戏世界的客观事实：

### 2.1 时间线

```
黄金树全盛时期
    ↓
死亡卢恩被从玛利喀斯处窃取（a fragment stolen）
    ↓
黑刀被施加仪式，注入死亡卢恩的力量
    ↓
黑刀之夜：葛德文（灵魂）被杀 + 菈妮（肉身）被杀（同时发生）
    ↓
第一位半神的死亡 → 死亡咒痕分裂为两个半环
    ↓
命定之死通过黄金树的根系扩散 → 死根（Deathroot）在交界地各处萌芽
    ↓
"不久之后"（Soon），艾尔登法环被砸碎 → 破碎战争
```

**文本证据**：

> **罗杰尔（`TalkMsg.fmg.xml id=325023000`）**：
> *It happened during the Golden Age of the Erdtree, long before the shattering of the Elden Ring. Someone stole a fragment of the Rune of Death from Maliketh, the Black Blade. And on a bitter night, murdered Godwyn the Golden. That was the first recorded Death of a demigod in all history. And it became the catalyst. Soon, the Elden Ring was smashed, and thus sprang forth the war known as the Shattering.*

> **开场CG第二段（`TalkMsg.fmg.xml id=16000300-16000500`）**：
> *The Rune of Death was stolen, / And the demigods began to fall, starting with Godwyn the Golden. / Queen Marika was driven to the brink.*

> **死根（`GoodsCaption.fmg.xml id=2090`）**：
> *On the night of the dire plot the stolen Rune of Death enabled the first Death of a demigod. Later, the Rune of Death spread across the Lands Between through the underground roots of the Greattree, sprouting in the form of Deathroot.*

### 2.2 谁偷了死亡卢恩？

**菈妮自己承认了。**

> **菈妮（`TalkMsg.fmg.xml id=106030050`）**：
> *I stole the Rune of Death, slew mine own Empyrean flesh, casting it away.*

> **菈妮（`TalkMsg.fmg.xml id=106110020`）**：
> *I stole a fragment of the Rune of Death, and used it to forge the godslaying black knives through fearsome rite.*

> **菈妮（`TalkMsg.fmg.xml id=106110030`）**：
> *I did it all.*

菈妮的供述是明确的、不加修饰的：她窃取了死亡卢恩碎片，主持了将死亡卢恩之力注入黑刀的仪式，并杀害了自己的神人肉身。这是她在面对玩家的直接质问时给出的回答——在玩家说出"You must be Ranni the Witch, behind the Night of the Black Knives"（`EventTextForTalk.fmg.xml id=21061004`）之后。

### 2.3 黑刀刺客是谁？

> **黑刀风帽（`ProtectorCaption.fmg.xml id=180000`）**：
> *The assassins that carried out the deeds of the Night of the Black Knives were all women, and rumored to be Numen who had close ties with Marika herself.*

中文版：
> *在阴谋之夜动手暗杀的刺客们皆是女性。也有一种说法，据说那些女性和玛莉卡是类似存在──都是稀人。*

> **罗杰尔（`TalkMsg.fmg.xml id=325023040`）**：
> *They say the assassins who carried out the deed were scions of the Eternal City. A group entirely of women, arrayed in armour of silver under cloaks which fooled the eye.*

> **黑刀狄希（`GoodsCaption.fmg.xml id=200000`）**：
> *Tiche was one of the assassins who, on the night of the plot, imbued her black knife with the Rune of Death and slew Godwyn the Golden. She was the daughter of the Black Knife Ringleader, Alecto, and was killed protecting her mother during their flight from the royal capital.*

> **黑刀（`WeaponCaption.fmg.xml id=1010000`）**：
> *Dagger once belonging to one of the assassins who murdered Godwyn the Golden on the Night of the Black Knives. A ritual performed on the oddly misshapen blade imbued it with the power of the stolen Rune of Death.*

黑刀刺客的身份有三层定义：
1. **全女性集团**
2. **永恒之城的后裔**（scions of the Eternal City）
3. **稀人（Numen），与玛莉卡本人有密切关系**

第三条是整个黑刀之夜最大的谜团也是最关键的线索。

### 2.4 死亡咒痕的双重死亡

> **死亡咒痕（`GoodsCaption.fmg.xml id=8191`）**：
> *This cursemark was carved at the moment of Death of the first demigod, and should have taken the shape of a circle. However, two demigods perished at the same time, breaking the cursemark into two half-wheels. Ranni was the first of the demigods whose flesh perished, while the Prince of Death perished in soul alone.*

咒痕分裂为两个半环，因为**同一时刻有两个半神分别从不同层面死去**：
- **菈妮**：肉身死亡（灵魂存活 → 附身人偶）
- **葛德文**：灵魂死亡（肉身存活 → 成为"死王子"，催生死诞者）

这是设计好的——不是意外。菈妮需要自己的肉身死去以摆脱神人身份和二指的控制，但她需要另一个人的灵魂死去来承载完整的"第一位半神之死"的咒痕。葛德文提供了那一半。

---

## 三、核心谜团：谁才是真正的幕后主使？

### 3.1 菈妮是"策划者"——但策划了什么？

菈妮承认了盗窃、仪式和杀己身。文本中，罗杰尔通过黑刀烙印的魔法签名将她定位为"the person who orchestrated the Night of the Black Knives"。

但这里有一个关键区分：

- **菈妮策划了仪式**：她偷走了死亡卢恩碎片，主持了将其注入黑刀的"邪恶仪式"，并将自己的肉身作为仪式的一个目标。
- **菈妮是否策划了"刺杀葛德文"这个具体行动？** 文本中从未有直接陈述。

菈妮需要另一个半神同时死亡来完成咒痕分裂。她选择了葛德文——但"选择"和"派遣刺客执行"是两回事。黑刀刺客是永恒之城的后裔、与玛莉卡有密切关系的稀人女性——她们不完全听命于菈妮。

### 3.2 最关键的文本线索：黑刀刺客与玛莉卡的关系

黑刀盔甲全四件的描述中都重复了同一句话：

> *rumored to be Numen who had close ties with Marika herself*
> *据说那些女性和玛莉卡是类似存在──都是稀人*

这句话的爆炸性在于：
1. **Numen（稀人）是玛莉卡的种族**——"The Numen are said to have come from outside the Lands Between, and are in fact of the same stock as Queen Marika herself"（`GoodsCaption.fmg.xml id=2913`）。
2. **"close ties with Marika herself"**——刺客们与玛莉卡本人有密切关系。这不是间接关联，而是直接指向了女王本人。

如果刺客们是"与玛莉卡有密切关系的稀人女性"，那么她们效忠的对象是谁？是菈妮——玛莉卡与拉达冈的女儿？还是玛莉卡本人？

### 3.3 玛莉卡背叛了玛利喀斯

> **黑剑的追忆（`GoodsCaption.fmg.xml id=2956`）**：
> *Maliketh was a shadowbound beast given to his Empyrean. Marika's sole need of her shadow was a vessel to lock away Destined Death. Even then, she betrayed him.*

中文版更加明确：
> *玛莉卡希望她的影子成为命定之死的封印。然而最后，她却背叛了影子。*

"Even then, she betrayed him." —— **玛莉卡背叛了玛利喀斯**。这是追忆文本中最重要的一句话。"背叛"（betrayed）这个词的具体含义需要被追问：玛莉卡如何背叛了玛利喀斯？

可能的解释：
- **玛莉卡默许甚至安排了死亡卢恩的失窃**：她需要死亡卢恩的一部分被释放，以实现某种目的
- **玛莉卡明知菈妮的计划而不阻止**：作为神，她可能预知或察觉了阴谋
- **玛莉卡事后没有惩罚窃取者，反而砸碎了法环**：她的后续行动——砸碎艾尔登法环——本质上是摧毁了玛利喀斯用一生守护的秩序

### 3.4 玛莉卡砸碎法环的动机

> **开场CG（`TalkMsg.fmg.xml id=16000500`）**：
> *Queen Marika was driven to the brink.*

"Driven to the brink"（被逼到了绝境）。什么东西逼她到了绝境？

> **玛莉卡在"艾尔登王"教堂的回声（`TalkMsg.fmg.xml id=100103010`）**：
> *I declare mine intent, to search the depths of the Golden Order. Through understanding of the proper way, our faith, our grace, is increased.*

玛莉卡在某一时刻宣布要"探索黄金律法的深处"。这意味着她**对黄金律法本身产生了质疑**——她不再满足于现状，而是开始探寻律法的根本。

> **玛莉卡对拉达冈（`TalkMsg.fmg.xml id=100102010`）**：
> *O Radagon, leal hound of the Golden Order.*

"Leal hound"（忠犬）——这不是爱称，而是带有讽刺甚至蔑视的称呼。玛莉卡将拉达冈——她自己的另一半——视为黄金律法的盲目执行者。这意味着在某个时间点，**玛莉卡与黄金律法之间产生了根本性的对立**。

### 3.5 核心假说：玛莉卡是黑刀之夜的"沉默合伙人"

将所有文本证据汇总，最合理的推论是：

**黑刀之夜是一个多层次的阴谋，菈妮是仪式的执行者（"术"），而玛莉卡是条件提供者（"势"）。**

具体而言：

1. **玛莉卡提供了刺客**：黑刀刺客是与玛莉卡有密切关系的稀人女性。她们表面上是永恒之城的后裔——而永恒之城因反抗无上意志而被毁灭（猎杀指头刀是其"大逆不道"的证据）。玛莉卡作为同样在质疑黄金律法体系的人，与这些反抗者有隐秘的联系。

2. **玛莉卡提供了机会**：作为玛利喀斯的"主人"（Empyrean），玛莉卡最了解死亡卢恩的封印状态。她"背叛了影子"——可能通过减弱封印、提供情报或有意创造了可乘之机，使菈妮能够窃取死亡卢恩碎片。

3. **菈妮提供了仪式**：作为卡利亚王室公主、辉石魔法大师、神人（Empyrean），菈妮掌握着将死亡卢恩之力注入武器的魔法知识。她主持了"邪恶仪式"，并用它来实现自己的目的——**杀死自己的肉身，摆脱二指的控制**。

4. **葛德文提供了牺牲**：他是"黄金"葛德文——玛莉卡最完美、最受宠爱的儿子。他的灵魂被杀，是玛莉卡计划中最黑暗的部分。要么玛莉卡同意牺牲他，要么她无法在不惊动二指的情况下阻止。无论如何，葛德文的死是黑刀之夜不可缺失的一半——没有另一个半神的同步死亡，菈妮的肉身死亡就会产生一个完整的死亡咒痕，将命定之死"合法地"纳入律法体系而非撕裂它。

---

## 四、各方势力的诉求与立场

### 4.1 菈妮（Lunar Princess Ranni）

**身份**：拉达冈与蕾娜菈的女儿、半神、神人（Empyrean）、卡利亚王室公主

**核心诉求**：**摆脱二指（Two Fingers）的控制，不被黄金律法体系所束缚。**

> **菈妮（`TalkMsg.fmg.xml id=106030060`）**：
> *I would not be controlled by that thing.*

> **菈妮（`TalkMsg.fmg.xml id=106030070`）**：
> *The Two Fingers and I have been cursing each other ever since...*

作为神人，菈妮被二指选中为玛莉卡的继承候选人——将成为新时代的神。但菈妮**拒绝了**。她的整个计划——偷死亡卢恩、杀自己的肉身、将灵魂附身于人偶——都是为了让二指无法控制她。她宁愿成为"魔女"，也不愿成为被二指操控的傀儡神。

**她在黑刀之夜的角色**：
- 窃取死亡卢恩碎片
- 主持"邪恶仪式"将死亡卢恩之力注入黑刀
- 将自己的肉身设为仪式的一个目标——肉体死亡，灵魂解放
- 将亵渎兽爪（Blasphemous Claw）交给弟弟拉卡德，作为对抗玛利喀斯的"后手"

**深层矛盾**：菈妮追求的是"自由"——但她的自由是通过杀戮（至少两个半神、以及大量刺客在逃亡途中被杀）实现的。她对"黑暗之路"（the Dark Path）的拥抱，与她对玩家的关怀和温情，形成了一个复杂的人物肖像。

### 4.2 玛莉卡（Queen Marika the Eternal）

**身份**：永恒女王、艾尔登法环的容器、交界地的神

**核心诉求**：**质疑并颠覆黄金律法体系——这个她自己建立的体系。**

> **玛莉卡（`TalkMsg.fmg.xml id=100103010`）**：
> *I declare mine intent, to search the depths of the Golden Order.*

玛莉卡的立场是黑刀之夜最大的谜团，也是最重要的潜文本。她是黄金律法的建立者——她封印了命定之死，建立了黄金树恩典体系，驱逐了褪色者。但在某一时刻，她开始"探索黄金律法的深处"——这意味着她发现了其中的根本缺陷。

**可能的转变原因**：
1. **命定之死的封印本身是一种错误**：将"死亡"从世界秩序中移除，导致了灵魂无法正常循环、死诞者的出现等一系列扭曲。
2. **二指/无上意志的控制**：玛莉卡发现她——被称为"神"——实际上也只是无上意志的代理人，真正的控制权在二指和其背后的无上意志手中。
3. **葛德文的命运**：她最完美的儿子成为了死亡体系扭曲的第一个也是最核心的牺牲品。

**她在黑刀之夜的角色**（推论）：
- 默许或安排了死亡卢恩的失窃（"背叛了玛利喀斯"）
- 通过与自己有密切关系的稀人刺客执行/协助了暗杀
- 在事件之后砸碎了艾尔登法环——这既是愤怒/悲伤的表达，也是对无上意志的革命性反抗

**玛莉卡的"背叛"本质上是在背叛她自己建立的秩序。** 她既是秩序的创造者，也是它的毁灭者——这就是她的悲剧。

### 4.3 黑刀刺客（Black Knife Assassins）

**身份**：永恒之城的后裔、稀人（Numen）女性、"与玛莉卡本人有密切关系"

**核心诉求**：**复仇与颠覆黄金秩序。**

黑刀刺客的动机需要通过她们的出身来理解：

1. **永恒之城（Nokron/Nokstella）**曾被无上意志毁灭——"A malformed star born in the lightless void far away. Once destroyed an Eternal City and took away their sky."（`GoodsCaption.fmg.xml id=2964`）。
2. 永恒之城曾犯下**"大逆不道"**（high treason）——制造了能够伤害无上意志及其使者的**猎杀指头刀**（Fingerslayer Blade, `GoodsCaption.fmg.xml id=8159`）。
3. 永恒之城擅长灵魂和生命的实验——银泪（Silver Tear）、龙人兵（Dragonkin Soldiers）、人造生命——都是在试图**创造或控制生命形态**。

黑刀刺客的动机因此是清晰的双重性：
- **对无上意志/黄金秩序的复仇**——她们的祖先被无上意志所灭，刺杀黄金半神是对这一秩序的报复
- **效忠于玛莉卡（或至少与玛莉卡结盟）**——玛莉卡作为质疑黄金律法的神，与反抗无上意志的稀人刺客有天然的结盟基础

**注意**：黑刀刺客后来在菈妮的支线中也攻击了菈妮的人（伊吉、布莱泽）。这意味着她们并非菈妮的下属——她们有自己的独立立场。菈妮利用她们执行暗杀，但她们效忠的最终对象（如果存在的话）是另有其人的——最合理的候选人就是玛莉卡。

### 4.4 葛德文（Godwyn the Golden）

**身份**："黄金"葛德文、玛莉卡的儿子、"第一位死去的半神"

**他的角色**：**受害者——可能是被动的牺牲品。**

葛德文是"黄金的嫡子"（scion of the golden bough, `TalkMsg.fmg.xml id=101120070`），曾经是最被祝福的半神：
- 他击败了古龙弗尔桑克斯（Fortissax），随后与之结为朋友——引发王城古龙信仰（`GoodsCaption.fmg.xml id=6900`）
- 他拥有自己的专属骑士团（Death Knights, DLC）
- 他被葬于黄金树根部之下——最高的荣誉（`AccessoryCaption.fmg.xml id=1190`）

**但他是怎么被杀的？**

黑刀狄希的骨灰文本说刺客们"imbued her black knife with the Rune of Death and **slew Godwyn the Golden**"——她们直接用黑刀杀了他。但"杀"的是灵魂，不是肉身。黑刀的力量是命定之死——以黑刀刺入葛德文的身体，死亡卢恩的力量杀死了他的灵魂，却留下了他的肉体。

**为什么是葛德文？**

这是整个黑刀之夜最令人不安的问题。为什么被害者是葛德文？
- 如果目标是"杀一个半神来完成仪式"，可以选择任何半神。
- 如果目标是"伤害黄金律法"，杀死"黄金"葛德文是最具象征意义的打击。
- 如果目标与玛莉卡有关——牺牲她最完美、最"黄金"的儿子——这可能是她对黄金律法最根本的否定行动。

### 4.5 拉卡德（Praetor Rykard）

**身份**：拉达冈与蕾娜菈的儿子、菈妮的弟弟、司法官

**核心诉求**：**为将来的"亵渎"准备对抗玛利喀斯的手段。**

> **亵渎兽爪（`GoodsCaption.fmg.xml id=2080`）**：
> *On the night of the dire plot, Ranni rewarded Praetor Rykard with these traces. Should the coming trespass one day transpire, they would serve as a last-resort foil, allowing Rykard to challenge Maliketh the Black Blade, the black beast of Destined Death.*

拉卡德在阴谋之夜的角色是被动的——菈妮给了他亵渎兽爪（嵌有死亡卢恩碎片的石片）作为"谢礼"。这是一件**防御性武器**：能够拨开（deflect）黑剑的力量。菈妮在为她的计划准备一个后手：如果玛利喀斯追查死亡卢恩的失窃并来复仇，拉卡德可以凭此对抗他。

这揭示了菈妮的两面性：她对自己的计划有充分的信心，但也准备了**失败的后路**——让拉卡德在关键时刻能挑战玛利喀斯。

### 4.6 玛利喀斯（Maliketh, the Black Blade）

**身份**：玛莉卡的"影子野兽"（shadowbound beast）、结拜兄弟、命定之死的守护者

**核心立场**：**忠实的守护者，被所守护之人背叛。**

> **黑剑的追忆（`GoodsCaption.fmg.xml id=2956`）**：
> *Marika's sole need of her shadow was a vessel to lock away Destined Death. Even then, she betrayed him.*

玛利喀斯的存在只有一个目的：封印命定之死。玛莉卡将死亡卢恩封入他的剑中，他成了交界地最令人恐惧的存在——"there was not one demigod who did not fear him"（`ProtectorCaption.fmg.xml id=760000`）。

但当死亡卢恩被窃取后，玛利喀斯做了什么呢？

> **玛利喀斯的黑剑（`WeaponCaption.fmg.xml id=4020000`）**：
> *After a fragment of Death was stolen on that fateful night, Maliketh bound the blade within his own flesh, such that none might ever rob Death again.*

他将黑剑封印在自己的血肉之中——一个绝望的补救措施。这暗示了两件事：
1. 失窃是一次**彻底的意外**——玛利喀斯未能预见、未能阻止
2. 失控后的懊悔使他采取了极端措施——将剑嵌入自己的身体

以Gurranq（野兽祭司）的身份，他不停地吞噬死根——试图回收扩散的命定之死。他永远饥饿、永远不满足（"I am not sated... Feed me more...Death..."），这份永恒的饥渴就是他的赎罪。

**玛利喀斯的悲剧**：他是一个完美的守护者，但他守护的对象——玛莉卡——最终背叛了他。他的忠诚被辜负，他的封印被突破，他所做的一切最终都归于徒劳。

### 4.7 二指与无上意志（Two Fingers & Greater Will）

**身份**：交界地的真正统治者、黄金律法的幕后作者

**核心诉求**：**维持黄金律法秩序，确保神人（Empyrean）继承体系。**

二指选中了菈妮、米凯拉和玛莲妮亚作为玛莉卡的继承人。菈妮的"背叛"——拒绝被二指控制——是整个黑刀之夜的根本驱动力。

**黑刀之夜对二指/无上意志是灾难性的**：
1. 命定之死被释放——黄金律法的核心支柱（"没有死亡"）被打破
2. 第一位半神死了——证明半神并非不朽
3. 玛莉卡砸碎了法环——她公开反叛了无上意志

从无上意志的视角看，黑刀之夜是一次**成功的政变**——由玛莉卡、菈妮和永恒之城后裔组成的松散联盟，共同破坏黄金律法的根本秩序。

---

## 五、完整还原：黑刀之夜的事件链

### 第一阶段：筹备

1. **玛莉卡质疑黄金律法**——她在某教堂宣告"去探索黄金律法的深处"（`id=100103010`），开始了对自身体系的反省和质疑。
2. **菈妮被二指选为神人**——但她拒绝被控制（"I would not be controlled by that thing", `id=106030060`）。
3. **两种反叛交汇**：玛莉卡（神，质疑自己建立的秩序）与菈妮（神人，拒绝接受赋予她的"命运"）——两人以某种方式协调了行动。
4. **刺客准备**：与玛莉卡有密切关系的稀人女性——永恒之城的后裔——被组织、武装。她们在仪式前就存在，等待死亡卢恩的力量。

### 第二阶段：窃取

5. **菈妮窃取死亡卢恩碎片**——"I stole a fragment of the Rune of Death"（`id=106030050`）。她可能利用了玛莉卡提供的情报或玛利喀斯封印的薄弱时刻。
6. **玛莉卡的"背叛"**——她没有阻止窃取。她知道会发生什么。

### 第三阶段：仪式

7. **"邪恶仪式"（sinister rite）**——菈妮主持了一场魔法仪式，将偷来的死亡卢恩碎片的力量注入刺客们的黑刀。这场仪式在黑刀上留下了"黑刀烙印"（Black Knifeprint）——魔法签名，其中编码了菈妮的名字。
8. **仪式的双重参数**：仪式被设计为同时造成"两个半神的死亡"——菈妮（肉身死亡）和葛德文（灵魂死亡）。这确保了死亡咒痕分裂为两个半环，使菈妮能够摆脱咒痕。

### 第四阶段：执行

9. **黑刀之夜**——在一个"wint'ry fog"（冬雾弥漫，`id=16000200`）的夜晚，黑刀刺客们潜入王城。多把黑刀被用于刺杀葛德文——"imbued her black knife with the Rune of Death and slew Godwyn the Golden"（`id=200000`）表明至少狄希参与了直接刺杀，但疑似有多名刺客同时攻击。
10. **葛德文的灵魂被杀，肉身存活**——黑刀上的命定之死杀死了半神的灵魂，但留下了肉身。这是仪式的刻意设计——只杀灵魂，不杀肉身。
11. **菈妮的肉身同时被杀**——在同一仪式中、同一时刻，菈妮的肉身在另一个地点死亡。她的灵魂预先准备了解脱——附身于一个以雪魔女为原型的人偶。

### 第五阶段：逃亡与镇压

12. **刺客逃亡**——"during their flight from the royal capital"（`id=200000`）。王城守卫追杀刺客。狄希（Tiche）在保护母亲亚勒托（Alecto）的逃亡中丧命。Alecto最终被囚禁在月之祭坛的圆桌厅堂——这是一个意味深长的地点，暗示菈妮在事后"处理"了刺客。
13. **玛利喀斯的补救**——他将黑剑封印在自己的血肉之中（`id=4020000`），然后以Gurranq的身份不停地吞噬死根。

### 第六阶段：后果

14. **命定之死扩散**——通过Greattree的根系，命定之死蔓延到交界地各处，以死根（Deathroot）的形式发芽。
15. **死诞者出现**——葛德文的尸体（灵魂已死但肉身存活）成了"死王子"，从它的腐烂中诞生了"Those Who Live in Death"——灵魂无法正常回归黄金树的死者变成了行尸走肉。
16. **玛莉卡砸碎法环**——"Queen Marika was driven to the brink"（`id=16000500`）。她摧毁了艾尔登法环——这是她对整个秩序的终极否定。
17. **破碎战争**——半神们争夺大卢恩，交界地陷入毁灭性内战。

---

## 六、未解的关键谜团与深层推论

### 6.1 为什么黑刀刺客后来攻击菈妮的人？

在菈妮支线的末期，黑刀刺客出现在三姊妹塔附近，杀死了伊吉（Iji），攻击了布莱泽（Blaidd）。如果刺客们曾与菈妮合作执行黑刀之夜，为什么后来反目？

**推论**：黑刀刺客的效忠对象从来不是菈妮。她们是**玛莉卡的人**——或至少是服务于与玛莉卡同盟的永恒之城反抗势力。在阴谋之夜，她们的目标（刺杀半神、释放死亡卢恩的力量）与菈妮的目标（杀己身、摆脱二指）交汇。但此后，菈妮走上了自己的"暗月之路"——她仍然是一个神人，仍有可能成为新时代的神。在某些势力看来，**菈妮的"新秩序"可能并不比黄金律法更好**。

当菈妮即将完成她的命运——获取猎杀指头刀、杀死二指、走向群星时代——黑刀刺客出手阻止。她们攻击菈妮的人，试图中断她的道路。这意味着**刺客背后的势力不希望看到菈妮成为新时代的神**。

### 6.2 玛莉卡到底想要什么？

这是整个艾尔登法环最大的谜团。玛莉卡的言行存在明显的**前后矛盾**：

- 她建立了黄金律法，封印了命定之死，驱逐了褪色者
- 然后她宣布要"探索黄金律法的深处"——质疑自己建立的秩序
- 她以某种方式导致了死亡卢恩的失窃（"背叛了玛利喀斯"）
- 她的儿子葛德文被杀害——首位半神之死
- 她砸碎了艾尔登法环

一个连贯的解读是：**玛莉卡在漫长的统治中发现了黄金律法的根本缺陷——将"死亡"从世界秩序中排除，导致了一系列灵魂无法正常循环的扭曲。她试图修正这一缺陷，但黄金律法的结构（受二指和无上意志控制）不允许她从内部改变。** 因此她选择了最激进的方式：**毁灭它，然后让褪色者来重建。**

她对葛孚雷和褪色者的放逐——"Then, after thy death, I will give back what I once claimed. Return to the Lands Between, wage war, and brandish the Elden Ring."（`id=100044010-020`）——现在看来是有远见的：**褪色者是她的后备计划。** 当一切崩溃后，褪色者将回归，争夺大卢恩，重新铸造艾尔登法环。

### 6.3 为什么是"黑刀"——刀刃上蜿蜒的奇特刀身？

> **黑刀（`WeaponCaption.fmg.xml id=1010000`）**：
> *A ritual performed on the oddly misshapen blade imbued it with the power of the stolen Rune of Death.*

"oddly misshapen"（蜿蜒的奇特刀身）——黑刀的形态本身就是异常的。这种弯曲/蜿蜒的刀身可能具有仪式功能——特定的形态是死亡卢恩力量注入的介质。这也暗示黑刀是专门为这一次刺杀而锻造的仪式武器，而非通用的暗杀工具。

### 6.4 中文文本提供的额外信息

中文版的翻译在某些地方比英文版更加明确：

- **黑刀刺客与玛莉卡的关系**：中文版说"和玛莉卡是类似存在──都是稀人"——比英文的"close ties"更进一步，强调她们是同一种族。
- **命定之死的中文名**："命定之死"包含了"命运注定"的意味——死亡是命运，不可逃避。封印命定之死本质上是与命运对抗。
- **"百足伤环"**：中文对cursemark的翻译"百足伤环"强调了蜈蚣（centipede）的古老象征——百足是不死/死亡的古老符号。

---

## 七、终极悖论：一场由多方"共谋"但没有一个统一意志的阴谋

黑刀之夜最引人入胜的特点在于：**它不是一个单一策划者的阴谋，而是一个多方利益暂时交汇的"完美风暴"。**

| 参与者 | 目标 | 在黑刀之夜后发生了什么 |
|--------|------|----------------------|
| **菈妮** | 杀死己身、摆脱二指控制 | 成功。开始暗月之路 |
| **玛莉卡** | 破坏黄金律法体系 | 砸碎法环，被封印在黄金树内 |
| **黑刀刺客** | 复仇（对无上意志）+完成使命 | 被镇压，首领被囚，残部仍在活跃 |
| **拉卡德** | 获取对抗玛利喀斯的筹码 | 获得亵渎兽爪，后走上亵渎之路 |
| **葛德文** | 无（被牺牲） | 成为死王子，催生死诞者 |
| **玛利喀斯** | 无（被突破） | 封印破损，余生赎罪 |

**没有人完全控制了事件的走向**：

- 菈妮得到了她想要的自由，但她的盟友（黑刀刺客）后来转而反对她
- 玛莉卡可能希望释放死亡来"修复"律法，但死诞者的出现（葛德文的畸变）是她未能预见的后果
- 黑刀刺客完成了刺杀，但付出了巨大代价（狄希等死亡，Alecto被囚）
- 交界地陷入了无人能控制的全面战争

这场"完美风暴"的后果——破碎战争、命定之死的扩散、褪色者的回归——最终为玩家（无名的褪色者）提供了登上王座的机会。

---

## 八、结论

**黑刀之夜的根本动力是玛莉卡和菈妮对黄金律法/二指/无上意志体系的双重反叛。**

- **菈妮**提供了魔法手段（"术"）：窃取死亡卢恩、主持仪式、注入黑刀。她的目标是个人自由。
- **玛莉卡**提供了政治条件（"势"）：与刺客的联系、对玛利喀斯的"背叛"、对法环秩序的最终摧毁。她的目标是系统革命。
- **黑刀刺客**提供了执行力量：作为永恒之城的后裔和稀人女性，她们将刺杀半神视为对无上意志的复仇。
- **葛德文**是必须的牺牲品：一个半神的灵魂必须死去，才能完成咒痕的分裂——而"黄金"葛德文的死，也是对黄金律法最根本的象征性打击。

这不是一场由单一天才策划的阴谋，而是**一个松散联盟的汇合点**：三种不同的反叛力量——神（玛莉卡）、神人（菈妮）和被压迫的种族（稀人刺客）——在"同一夜空下"汇合，各自朝着不同的目的地出发，共同撕裂了黄金律法的天空。

最后也是最大的反讽：**这场阴谋的真正"胜利者"是一个与事件毫无关系的无名的褪色者——玩家。** 他的出现是三个反叛者都未能预见、也无法控制的后果。在他手中，黑刀之夜开启的混乱将被转化为一个新的律法——无论那律法是什么。

> *On a night of wint'ry fog.*
> *The Rune of Death was stolen,*
> *And the demigods began to fall, starting with Godwyn the Golden.*
> *Queen Marika was driven to the brink.*
>
> ——序章CG

---

*推理日期：2026-05-30*
*关联文件：[[prologue-mystery]]、[[rogier-analysis]]、[[d-character-analysis]]、[[d-deathroot-revelation]]、[[player-identity]]*
*文本来源：Elden Ring v1.10+ 英文与简体中文文本，通过 query_elden.py 交叉验证*
