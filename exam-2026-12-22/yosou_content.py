# -*- coding: utf-8 -*-
"""予想問題集（約90分で読み切る版）の中身。build_yosou.py が HTML / PDF / Word にする。
書き方の印: **太字**  *斜体*  [[中文]]
"""

TITLE_JA = "中国古代史 期末試験 予想問題集"
TITLE_SUB = "英語の問題文の形 ＋ 英語の模範解答 ＋ 和訳 ― 約90分で読み切る版"

INTRO = [
    "問題は英語で出る。先生の過去問は手元に無いので、シラバス（Week 1〜12）・成績配分（期末60%）・友達の話（「簡単」「授業内の小テスト程度」）から、**英語圏の大学の中国史の試験でよく使われる5つの形**で作った。",
    "小テスト程度なら、**A 用語説明・B 選択・C 正誤／穴埋め・D 短い論述**が中心で、**E 長い論述**は1問あるかどうか、と予想している。どの形で出ても、ここの英文をそのまま書き写せば答えになるように書いた。",
    "読み方：英文を1回声に出さずに読む → 和訳で意味を確かめる → 太字の語（人名・年・用語）だけもう一度見る。持ち込み資料（日本語版・英語版）と合わせて使う。",
]

# 問題文によく出る動詞と答え方
VERBS = [
    ("Identify … / Who was … / What was …", "何か・誰かを答える", "名前＋時代＋1行の説明。例 *Shang Yang was a Legalist minister of the state of Qin in the 4th century BCE who …*"),
    ("Define …", "定義する", "「X とは…である」＋例を1つ。*X refers to … For example, …*"),
    ("Describe …", "様子を述べる", "いつ・どこで・誰が・何をしたかを順に。評価はいらない"),
    ("Explain …", "しくみ・理由を説明する", "原因と結果をつなぐ。*because / as a result / therefore*"),
    ("Explain the significance of … / Why was … important?", "意義を説明する", "「その結果何が変わったか」「後の時代にどう残ったか」を必ず書く。*This was significant because …*"),
    ("Compare …", "比べる（似た点と違う点の両方）", "*Both … and …* で似た点 → *whereas …* で違う点"),
    ("Contrast …", "違いだけを述べる", "*In contrast, … / while …*"),
    ("Analyse / Examine …", "要素に分けて論じる", "原因・面を2〜3個に分け、1段落に1つ"),
    ("Evaluate / Assess …", "評価する", "功績 → 限界 → 結論（全体としてどうか）"),
    ("To what extent … / How far …", "どの程度そう言えるか", "「大部分はそうだが、…の点では違う」と**程度**を言う。*To a large extent, … However, …*"),
    ("Discuss …", "論じる（複数の見方）", "見方A → 見方B → 自分の結論"),
    ("Account for …", "理由を説明する", "原因を並べる（長期の原因 → きっかけ）"),
    ("Trace / Outline …", "流れをたどる", "年代順に3〜4段階。各段階に年と用語を1つずつ"),
]

FORMATS = [
    ("A", "用語説明", "Identify and explain the significance of **two** of the following terms.", "1語につき2〜4文（40〜60語）：何か＋いつ＋意義"),
    ("B", "選択", "Choose the best answer.", "1問1つ。迷ったら年代と王朝の順番で消していく"),
    ("C", "正誤・穴埋め", "True or False? Correct the false statements. / Fill in the blanks.", "誤りの文は**どこが違うか**を書き直す"),
    ("D", "短い論述", "Answer in one paragraph (about 100 words).", "主張1文 → 根拠2〜3つ（年・人・用語）→ まとめ1文"),
    ("E", "長い論述", "Write an essay on ONE of the following questions.", "序論（主張）→ 本論2〜3段落 → 結論。250〜350語"),
]

# A 用語説明（Identify and explain the significance of …）: (用語, 英語の答え, 和訳)
TERMS = [
    ("Erlitou culture [[二里头文化]]",
     "A Bronze Age culture (c. 1900–1500 BCE) named after a site at Yanshi in Henan. It had large palace foundations, bronze ritual vessels and workshops, which show an early state. Many Chinese scholars link it to the **Xia dynasty**, but no writing has been found, so the link remains debated.",
     "河南省偃師の遺跡にちなむ青銅器時代の文化（前1900〜前1500年ごろ）。大きな宮殿の基壇・青銅の祭器・工房があり、初期の国家があったことを示す。中国の学者の多くは**夏王朝**と結びつけるが、文字が見つかっていないので議論が続いている。"),
    ("Oracle bones [[甲骨文]]",
     "Turtle shells and ox shoulder blades used by **late Shang** kings (c. 1250–1046 BCE) for divination. Questions about harvests, war, weather and ancestors were carved, the bones were heated, and the cracks were read. Found at **Yinxu (Anyang)** from 1899, they are the earliest large body of Chinese writing and confirmed the Shang king list in Sima Qian's *Shiji*.",
     "**殷後期**の王（前1250〜前1046年ごろ）が占いに使った亀の甲羅と牛の肩甲骨。収穫・戦争・天気・祖先について問いを刻み、熱してできたひびを読んだ。1899年から**殷墟（安陽）**で見つかり、まとまった漢字の最古の資料で、司馬遷『史記』の殷の王の系譜が正しいことを裏づけた。"),
    ("Fengjian [[封建]]",
     "The Western Zhou system of rule. The king granted land to relatives and allies, who became hereditary lords (*zhuhou*) and owed the king military service and tribute. It was held together by kinship rules (*zongfa*) and rites. As family ties weakened over generations, the lords became independent, leading to the division of the Eastern Zhou.",
     "西周の統治のしかた。王が一族や味方に土地を与え、世襲の諸侯とし、諸侯は王に軍役と貢ぎ物を負った。血縁の決まり（宗法）と礼でまとめられていた。代を重ねて血のつながりが薄れると諸侯が自立し、東周の分裂につながった。"),
    ("Mandate of Heaven [[天命]]",
     "The Zhou idea that Heaven gives the right to rule to a virtuous ruler and takes it away from a cruel one. The Zhou used it to justify overthrowing the Shang in 1046 BCE. Later dynasties used it to claim legitimacy, and rebels used it to justify revolt, so it explained the rise and fall of dynasties (the dynastic cycle).",
     "天は徳のある君主に統治の権利を与え、暴君からは取り上げる、という周の考え。周は前1046年に殷を倒したことの正当化に使った。後の王朝は正統性の主張に、反乱側は反乱の正当化に使い、王朝の興亡（王朝の循環）を説明する考えになった。"),
    ("Hegemon (ba) [[霸]]",
     "In the Spring and Autumn period, the strongest lord who led the other states in the name of the weak Zhou king, under the slogan \"revere the king, expel the barbarians\". The first was **Duke Huan of Qi** (with his minister Guan Zhong). The system shows that the Zhou king now had only ritual authority.",
     "春秋時代、弱くなった周王の名のもとに他の国を率いた最強の諸侯。合言葉は「尊王攘夷」。最初は**斉の桓公**（宰相は管仲）。周王には儀式上の権威しか残っていなかったことを示す。"),
    ("Shang Yang's reforms [[商鞅变法]]",
     "Legalist reforms in the state of **Qin** under Duke Xiao (from 356 BCE). They rewarded military merit with ranks, punished crime harshly, grouped families into units responsible for each other, set up counties (*xian*) run by appointed officials, and allowed land to be bought and sold. They made Qin the strongest state and prepared the unification of 221 BCE.",
     "**秦**の孝公のもとで行われた法家の改革（前356年から）。戦功に爵位で報い、罪を厳しく罰し、家を組にして互いに責任を負わせ、王が任命した役人が治める県を置き、土地の売買を認めた。秦を最強国にし、前221年の統一を準備した。"),
    ("Ren [[仁]]",
     "The central Confucian virtue, usually translated as *humaneness* or *benevolence*: caring for others, beginning with one's own family. Confucius taught that a ruler with *ren* who follows the rites (*li*) wins the people's hearts without force. It became the moral basis of the Confucian state from the Han onward.",
     "儒家の中心となる徳。「人間らしい思いやり」と訳す。まず家族から始まる他人への思いやり。孔子は、仁があり礼に従う君主は力を使わずに民の心をつかむと説いた。漢以後、儒教国家の道徳の土台になった。"),
    ("Wuwei [[无为]]",
     "The Daoist idea of \"non-action\" or effortless action, found in the *Daodejing* attributed to Laozi. It means following the natural Way (*Dao*) instead of forcing things. In politics, the best ruler interferes as little as possible. Early Han rulers used this Huang-Lao thought to let society recover after the Qin.",
     "老子の『道徳経』にある道家の考え「無為」。無理に何かをせず、自然の道に従うこと。政治では、最もよい君主はできるだけ口を出さない。漢の初めの皇帝たちはこの黄老思想で、秦の後の社会を回復させた。"),
    ("Mohism [[墨家]]",
     "The school of **Mozi** (5th century BCE). It taught *jian'ai* (impartial or universal love), opposed offensive war, and criticised costly rituals, music and funerals as a waste. Mohists were also experts in defensive warfare and logic. The school disappeared after the Qin unification.",
     "**墨子**（前5世紀）の学派。兼愛（分け隔てのない愛）を説き、攻める戦争に反対し、お金のかかる礼・音楽・葬式を無駄だと批判した。守りの戦術と論理学にも長けていた。秦の統一の後に消えた。"),
    ("Han Feizi [[韩非子]]",
     "Legalist thinker (died 233 BCE) and student of Xunzi. He combined law (*fa*), techniques of controlling officials (*shu*) and the ruler's power (*shi*), and argued that people act out of self-interest, so they must be ruled by clear rewards and punishments. His ideas guided the First Emperor's government.",
     "法家の思想家（前233年没）で荀子の弟子。法・術（役人を操る技）・勢（君主の権力）を合わせ、人は利益で動くから、はっきりした賞と罰で治めるべきだと説いた。始皇帝の政治の指針になった。"),
    ("Qin standardisation",
     "After 221 BCE the First Emperor unified the script (small seal script), weights and measures, coins (round coins with a square hole) and axle widths, and built roads. This let one government rule a huge, diverse territory, and the common written language held China together even in later periods of division.",
     "前221年以後、始皇帝は文字（小篆）・度量衡・貨幣（円形方孔の半両銭）・車軸の幅を統一し、道路を造った。これで一つの政府が広く多様な土地を治められるようになり、共通の書き言葉は後の分裂期にも中国をまとめる力になった。"),
    ("Burning of the books and burying of the scholars [[焚书坑儒]]",
     "In 213 BCE, on the advice of the chancellor **Li Si**, the Qin ordered books of history and philosophy to be burned (except for practical subjects such as medicine and agriculture); in 212 BCE, over 400 scholars were reportedly buried alive. Later Confucian writers made it the symbol of Qin tyranny.",
     "前213年、丞相**李斯**の進言で秦は歴史・思想の書物を焼かせ（医学・農業など実用書は除く）、前212年には400人以上の学者が生き埋めにされたと伝わる。後の儒家は、これを秦の暴政の象徴にした。"),
    ("Chen Sheng and Wu Guang uprising [[陈胜吴广起义]]",
     "The first large peasant revolt in Chinese history (209 BCE). Conscripts were delayed by rain and faced death under Qin law, so they rebelled, asking \"Are kings, nobles, generals and ministers a breed apart?\" The revolt spread quickly and led to the fall of the Qin in 206 BCE.",
     "中国史上最初の大きな農民反乱（前209年）。雨で遅れた徴発兵が秦の法では死罪になるため反乱を起こし、「王侯将相いずくんぞ種あらんや」と言った。反乱はすぐに広がり、前206年の秦の滅亡につながった。"),
    ("Dong Zhongshu [[董仲舒]]",
     "Han Confucian scholar who advised **Emperor Wu** to make Confucianism the state orthodoxy. As a result, erudites of the Five Classics were appointed (136 BCE) and an Imperial Academy (*taixue*) was founded. His theory that Heaven responds to the ruler's conduct linked Confucian ethics to imperial power.",
     "漢の儒学者で、**武帝**に儒教を国家の正統の学問にするよう進言した。その結果、五経博士が置かれ（前136年）、太学が作られた。天は君主の行いに反応するという説（天人感応）で、儒教の道徳と皇帝の権力を結びつけた。"),
    ("Salt and iron monopolies [[盐铁专卖]]",
     "Government control of salt and iron production introduced by **Emperor Wu** (119 BCE) to pay for his wars against the Xiongnu, together with price-control measures (*junshu*, *pingzhun*). In 81 BCE the *Debates on Salt and Iron* set officials against Confucian scholars, who said the state should not compete with the people for profit.",
     "**武帝**が匈奴との戦争の費用をまかなうために始めた塩と鉄の専売（前119年）。物価の調整策（均輸・平準）と組で行った。前81年の「塩鉄論」の論争では、役人と、国が民と利益を争うべきでないとする儒者が対立した。"),
    ("Zhang Qian [[张骞]]",
     "Han envoy sent by Emperor Wu in 139 BCE to find the Yuezhi as allies against the Xiongnu. He was captured for about ten years and failed to win an alliance, but he brought back detailed knowledge of Central Asia. His journey opened the routes later called the **Silk Road**, and the Han set up the Protectorate of the Western Regions (60 BCE).",
     "前139年、武帝が匈奴を挟み撃ちする味方として大月氏を探しに送った使者。約10年捕らわれ、同盟は結べなかったが、中央アジアのくわしい知識を持ち帰った。この旅が後に**シルクロード**と呼ばれる道を開き、漢は西域都護府を置いた（前60年）。"),
    ("Wang Mang [[王莽]]",
     "A relative of the empress's family who took the throne and founded the **Xin dynasty** (9–23 CE). Inspired by Zhou ideals, he nationalised land, banned the sale of slaves and changed the coinage many times. The reforms caused chaos, the Red Eyebrows and other rebels rose up, and the Han was restored by **Liu Xiu (Emperor Guangwu)** in 25 CE.",
     "皇后の一族（外戚）で、帝位を奪って**新**を建てた（9〜23年）。周の理想にならって土地を国有にし、奴婢の売買を禁じ、貨幣を何度も変えた。改革は混乱を生み、赤眉の乱などが起き、25年に**劉秀（光武帝）**が漢を再興した。"),
    ("Yellow Turban Rebellion [[黄巾起义]]",
     "A huge peasant revolt in 184 CE led by **Zhang Jue** of the Daoist sect *Taiping Dao* (Way of Great Peace), with the slogan \"The blue heaven is dead; the yellow heaven will rise.\" It was crushed, but the generals and local strongmen who fought it became independent warlords, which led to the end of the Han in 220 and the Three Kingdoms.",
     "184年、道教系の教団・太平道の**張角**が率いた大農民反乱。合言葉は「蒼天すでに死す、黄天まさに立つべし」。鎮圧されたが、戦った将軍や地方の有力者が自立した軍閥になり、220年の漢の滅亡と三国時代につながった。"),
    ("Nine-rank system [[九品中正制]]",
     "A system for choosing officials introduced by Cao Pi's Wei in 220. Local \"impartial judges\" (*zhongzheng*) graded men into nine ranks. In practice, the judges came from great families and favoured them: \"no poor families in the upper ranks, no powerful families in the lower ranks.\" It created the hereditary aristocracy of the period of division.",
     "220年に魏（曹丕）が始めた役人の選び方。地方の中正官が人物を九つの等級に分けた。実際には中正官が名家の出で名家をひいきし、「上品に寒門なく、下品に勢族なし」と言われた。分裂期の世襲の貴族を生んだ。"),
    ("Equal-field system [[均田制]]",
     "A land system introduced by the **Northern Wei** in 485 (under Empress Dowager Feng and Emperor Xiaowen). The state gave each adult farmer a fixed amount of land, part of which returned to the state at death, in exchange for taxes and labour. It was continued by the Sui and Tang, together with the *zu-yong-diao* tax and the *fubing* militia.",
     "**北魏**が485年に始めた土地の制度（馮太后と孝文帝の時代）。国が大人の農民一人ひとりに決まった広さの土地を与え、一部は死後に国へ返させ、代わりに税と労役を負わせた。隋・唐が受け継ぎ、租庸調の税と府兵制と組になった。"),
    ("Grand Canal [[大运河]]",
     "A system of canals completed mainly under **Emperor Yang of Sui** (605–610), linking the Yellow River and the Yangtze. It carried rice and goods from the rich south to the political centres in the north and tied the reunited empire together. Its huge labour demands, along with the Korean wars, contributed to the fall of the Sui.",
     "主に**隋の煬帝**の時代（605〜610年）に完成した運河の網。黄河と長江をつなぎ、豊かな南の米や物資を北の政治の中心へ運び、再統一した国を結びつけた。膨大な労役は、高句麗遠征とともに隋の滅亡の原因になった。"),
    ("Imperial examination (keju) [[科举]]",
     "Selection of officials by written examinations, begun under the **Sui** (the *jinshi* degree from Emperor Yang's reign) and expanded under the Tang, especially by Wu Zetian. It replaced the nine-rank system in principle and opened office to talent, although in the Tang aristocrats still dominated. It lasted until 1905.",
     "筆記試験で役人を選ぶしくみ。**隋**で始まり（煬帝の時代に進士科）、唐、特に武則天の時代に広がった。原則として九品中正に代わり、才能のある人に官職への道を開いたが、唐ではまだ貴族が強かった。1905年まで続いた。"),
    ("Three Departments and Six Ministries [[三省六部]]",
     "The central government of the Sui and Tang. The Secretariat drafted edicts, the Chancellery reviewed them and could send them back, and the Department of State Affairs carried them out through six ministries (Personnel, Revenue, Rites, War, Justice, Works). The structure was copied by Japan, Silla and later dynasties.",
     "隋・唐の中央政府。中書省が詔を起草し、門下省が審査して差し戻すこともでき、尚書省が六部（吏・戸・礼・兵・刑・工）を通じて実行した。日本・新羅や後の王朝がまねた。"),
    ("An Lushan Rebellion [[安史之乱]]",
     "A rebellion (755–763) led by **An Lushan**, a frontier military governor (*jiedushi*) of Sogdian–Turkic origin, and later Shi Siming. Emperor Xuanzong fled to Sichuan and Yang Guifei was killed. The Tang survived only with Uyghur help, and afterwards regional military governors became semi-independent, so it is the turning point of Tang history.",
     "ソグド系・突厥系の辺境の節度使**安禄山**、のちに史思明が起こした反乱（755〜763年）。玄宗は四川へ逃れ、楊貴妃は殺された。唐はウイグルの助けでやっと生き残り、その後は地方の節度使が半ば独立した。唐の歴史の転換点。"),
    ("Two-tax system [[两税法]]",
     "A tax reform of 780 proposed by Yang Yan. Households were taxed twice a year (summer and autumn) according to the land and property they actually held, largely in money. It replaced the equal-field-based *zu-yong-diao*, admitting that the equal-field system had collapsed after the An Lushan Rebellion, and became the model for later dynasties.",
     "780年に楊炎が進めた税の改革。家ごとに実際に持っている土地と財産に応じて、年2回（夏と秋）、主にお金で税をとった。均田制にもとづく租庸調に代わり、安史の乱の後に均田制が崩れたことを認めたもので、後の王朝の手本になった。"),
    ("Huang Chao Rebellion [[黄巢起义]]",
     "A massive revolt (875–884) led by the salt smuggler **Huang Chao**, caused by high salt prices, famine and heavy taxes. The rebels took Luoyang and Chang'an in 880. It was suppressed with the help of military governors, one of whom, **Zhu Wen (Zhu Quanzhong)**, ended the Tang in 907.",
     "塩の密売商人**黄巣**が率いた大反乱（875〜884年）。高い塩の値段・飢饉・重税が原因。880年に洛陽と長安を落とした。節度使の力で鎮圧されたが、その一人**朱全忠（朱温）**が907年に唐を滅ぼした。"),
]

# B 選択: (問い, [選択肢4つ], 正解の記号, 日本語の説明)
MCQ = [
    ("Which archaeological site is most often linked to the Xia dynasty?", ["Banpo", "Erlitou", "Anyang", "Sanxingdui"], "B", "二里頭（河南）。半坡＝仰韶文化の村、安陽＝殷墟、三星堆＝四川の独自の青銅文化。"),
    ("Shang oracle bones were mainly used for:", ["recording taxes", "divination", "trade contracts", "law codes"], "B", "王の占い（ト占）。"),
    ("The Zhou defeated the Shang at the Battle of:", ["Muye", "Changping", "Red Cliffs", "Fei River"], "A", "牧野の戦い（前1046年ごろ）。長平＝秦と趙（前260）、赤壁＝208年、淝水＝383年。"),
    ("Why did the Zhou move their capital east to Luoyi in 770 BCE?", ["a great flood", "the capital Hao was sacked by the Quanrong", "to be closer to the sea", "Qin conquered the west"], "B", "犬戎が鎬京を攻め、幽王が殺された（前771）。翌年、平王が洛邑へ。"),
    ("Which thinker argued that human nature is good?", ["Xunzi", "Han Feizi", "Mencius", "Mozi"], "C", "孟子＝性善説、荀子＝性悪説。"),
    ("\"Impartial (universal) love\" was the key idea of:", ["Confucianism", "Daoism", "Legalism", "Mohism"], "D", "墨家の兼愛。"),
    ("Shang Yang carried out his reforms in the state of:", ["Qi", "Chu", "Qin", "Zhao"], "C", "秦の孝公の時代。"),
    ("The Qin unified China in:", ["256 BCE", "221 BCE", "206 BCE", "202 BCE"], "B", "前221年。前256年＝周の滅亡、前206年＝秦の滅亡、前202年＝漢の成立（垓下）。"),
    ("The First Emperor divided the empire into:", ["fiefs for his sons", "commanderies and counties", "military circuits", "tribal territories"], "B", "郡県制（最初は36郡）。"),
    ("Who founded the Han dynasty after defeating Xiang Yu?", ["Liu Bang", "Liu Xiu", "Wang Mang", "Cao Cao"], "A", "劉邦（高祖）。劉秀＝後漢の光武帝。"),
    ("The Rebellion of the Seven States (154 BCE) resulted in:", ["the fall of the Western Han", "stronger central control over the regional kings", "the division of China into three", "the adoption of Buddhism"], "B", "呉楚七国の乱を景帝が鎮圧 → 諸侯王の力が弱まり、実質は郡県制に近づいた。"),
    ("The Records of the Grand Historian (Shiji) was written by:", ["Ban Gu", "Sima Qian", "Dong Zhongshu", "Confucius"], "B", "司馬遷。班固は『漢書』。"),
    ("Which invention was improved by Cai Lun in the Eastern Han (105 CE)?", ["the compass", "gunpowder", "paper", "printing"], "C", "蔡倫の紙。羅針盤・火薬・印刷は唐〜宋。"),
    ("At the Battle of Red Cliffs (208 CE), Cao Cao was defeated by:", ["Sun Quan and Liu Bei", "the Xiongnu", "Sima Yi", "Dong Zhuo"], "A", "孫権と劉備の連合軍。これで三国の形が決まった。"),
    ("Which dynasty reunified China briefly in 280 CE?", ["Wei", "Western Jin", "Northern Wei", "Sui"], "B", "司馬炎の西晋（呉を滅ぼす）。八王の乱で崩れる。"),
    ("The Battle of the Fei River (383) was won by:", ["the Former Qin", "the Eastern Jin", "the Northern Wei", "the Xianbei"], "B", "東晋が前秦（苻堅）を破る → 南北の分かれが固まった。"),
    ("Emperor Xiaowen of the Northern Wei moved the capital from Pingcheng to:", ["Chang'an", "Jiankang", "Luoyang", "Kaifeng"], "C", "洛陽（494年）。漢化政策の一部。建康は南朝の都。"),
    ("The nine-rank system mainly benefited:", ["poor scholars", "merchants", "great aristocratic families", "Buddhist monks"], "C", "名門の家が官職を独占した。"),
    ("China was reunified in 589 when the Sui conquered the:", ["Northern Zhou", "Chen", "Liang", "Goguryeo"], "B", "南朝最後の陳。北周は隋がもともと受け継いだ王朝。"),
    ("Which was a major cause of the fall of the Sui?", ["Buddhist rebellions", "repeated failed campaigns against Goguryeo", "an invasion by the Arabs", "the Huang Chao Rebellion"], "B", "高句麗遠征3回の失敗＋大運河などの重い労役。"),
    ("Li Shimin (Emperor Taizong) took power after the:", ["Xuanwu Gate Incident", "Battle of Talas", "An Lushan Rebellion", "Rebellion of the Eight Princes"], "A", "玄武門の変（626年）で兄弟を倒した。"),
    ("The only woman in Chinese history to rule as emperor in her own name was:", ["Empress Lü", "Empress Dowager Feng", "Wu Zetian", "Yang Guifei"], "C", "武則天（690年に国号を周に）。呂后・馮太后は皇太后として実権を持っただけ。"),
    ("At the Battle of Talas (751), the Tang were defeated by the:", ["Tibetans", "Uyghurs", "Abbasid Caliphate", "Xiongnu"], "C", "アッバース朝。製紙法が西へ伝わったとされる。"),
    ("After the An Lushan Rebellion, real power in many provinces lay with:", ["Buddhist monasteries", "military governors (jiedushi)", "the Uyghur khan", "the examination graduates"], "B", "節度使（藩鎮）。"),
]

# C-1 正誤: (文, T/F, 正しい形・説明)
TF = [
    ("The Qin dynasty lasted for more than a century.", "F", "221〜206 BCE, about 15 years. （約15年しか続かなかった）"),
    ("Confucius lived during the Spring and Autumn period.", "T", "551–479 BCE.（春秋時代の末）"),
    ("Emperor Wu of Han made Legalism the official ideology.", "F", "He made **Confucianism** the orthodoxy, though Legalist methods continued in practice.（儒教を正統にした。ただし実際の統治には法家の方法が残った＝「外儒内法」）"),
    ("Buddhism entered China from India via Central Asia during the Han.", "T", "Traditionally in the 1st century CE.（伝来は1世紀ごろとされる）"),
    ("The nine-rank system helped poor commoners to enter government.", "F", "It favoured great families.（名家を有利にした）"),
    ("The equal-field system was first introduced by the Tang.", "F", "By the **Northern Wei** in 485.（北魏・485年）"),
    ("The Grand Canal linked the Yellow River and the Yangtze.", "T", "Built mainly under Emperor Yang of Sui.（主に隋の煬帝）"),
    ("The Mandate of Heaven meant that a dynasty would rule forever.", "F", "Heaven could withdraw the mandate from a bad ruler.（悪い君主からは天命が取り上げられる）"),
    ("Oracle-bone inscriptions are the earliest large body of Chinese writing.", "T", "Late Shang, c. 1250–1046 BCE.（殷後期）"),
    ("The Tang dynasty ended when the An Lushan Rebellion captured Chang'an.", "F", "The Tang survived the rebellion and ended in **907**, when Zhu Wen founded the Later Liang.（反乱の後も続き、907年に朱全忠が後梁を建てて滅んだ）"),
]

# C-2 穴埋め: (文 ___ 入り, 答え)
FILL = [
    ("The Zhou king was called the \"Son of ___\".", "Heaven（天子）"),
    ("The book attributed to Laozi is the ___.", "Daodejing（道徳経）"),
    ("The *Analects* record the sayings of ___.", "Confucius（孔子）"),
    ("The Qin chancellor who proposed burning the books was ___.", "Li Si（李斯）"),
    ("The usurper who founded the Xin dynasty was ___.", "Wang Mang（王莽）"),
    ("Liu Xiu restored the Han in 25 CE and is known as Emperor ___.", "Guangwu（光武帝）"),
    ("The Tang tax system linked to equal-field land was called zu-yong-___.", "diao（調）"),
    ("The Tang militia system of farmer-soldiers was called ___.", "fubing（府兵制）"),
    ("The monk who travelled to India in the 7th century and brought back sutras was ___.", "Xuanzang（玄奘）"),
    ("The Tang capital, with about one million people, was ___.", "Chang'an（長安）"),
]

# D 短い論述: (問い, 英語の答え, 和訳)
SHORT = [
    ("Why is the Shang regarded as the first historically confirmed dynasty?",
     "The Shang is the first dynasty supported by both written records and archaeology. Sima Qian's *Shiji* lists the Shang kings, and the **oracle bones** found at **Yinxu (Anyang)** from 1899 contain the names of almost the same kings, carved at the time. Excavations at Yinxu also revealed palaces, royal tombs such as that of Fu Hao, and fine bronzes. By contrast, the Xia appears only in later texts; Erlitou may be Xia, but no writing has been found there. Therefore the Shang is the first dynasty we can confirm.",
     "殷は、文字の記録と考古学の両方で裏づけられる最初の王朝だから。司馬遷の『史記』に殷の王の系譜があり、1899年から殷墟（安陽）で見つかった甲骨文には、ほぼ同じ王の名がその当時に刻まれていた。殷墟の発掘では宮殿、婦好墓などの王の墓、見事な青銅器も見つかった。これに対し夏は後の書物にしか出てこない。二里頭が夏かもしれないが、文字が見つかっていない。だから殷が確認できる最初の王朝とされる。"),
    ("How did the Western Zhou rule its large territory?",
     "The Western Zhou ruled through the **fengjian** system. The king kept the area around the capital Hao and granted other lands to relatives and allies as hereditary lords, who owed him military service and tribute. These ties were based on kinship: the **zongfa** system ranked the main and branch lines of the royal family. Rituals and music (*li* and *yue*), associated with the Duke of Zhou, expressed each person's rank. Finally, the **Mandate of Heaven** made the king the \"Son of Heaven\". This system worked while family ties were strong, but weakened over time.",
     "西周は封建制で治めた。王は都の鎬京のまわりを直接持ち、ほかの土地は一族や味方に世襲の諸侯として与え、諸侯は軍役と貢ぎ物を負った。このつながりは血縁にもとづき、宗法が王家の本家と分家の序列を決めた。周公に結びつけられる礼と楽が、一人ひとりの身分を表した。さらに天命が王を「天子」にした。この仕組みは血のつながりが強いうちは働いたが、時がたつと弱まった。"),
    ("Why did the Zhou king lose power during the Eastern Zhou?",
     "First, in 771 BCE the Quanrong sacked the capital Hao and killed King You, so the court moved east to Luoyi and lost its western lands and army. Second, as generations passed, the lords were no longer close relatives of the king, so the kinship ties of *fengjian* weakened. Third, the large states such as Qi, Jin, Chu and Qin grew richer and stronger than the king. In the Spring and Autumn period the hegemons acted in the king's name, and in the Warring States period the rulers even called themselves kings. The Zhou was finally ended by Qin in 256 BCE.",
     "第一に、前771年に犬戎が鎬京を攻めて幽王を殺し、朝廷は東の洛邑へ移って西の土地と軍を失った。第二に、代を重ねると諸侯はもはや王の近い親族ではなく、封建制の血縁のつながりが弱まった。第三に、斉・晋・楚・秦などの大国が王より豊かで強くなった。春秋時代には覇者が王の名で行動し、戦国時代には諸侯が自ら王を名のった。周は前256年に秦に滅ぼされた。"),
    ("What changes in warfare and society took place in the Warring States period?",
     "Warfare changed from small battles of aristocrats in chariots to huge wars of mass infantry armies, sometimes over 100,000 men, armed with **iron** weapons and crossbows; King Wuling of Zhao also adopted cavalry. To pay for these armies, states such as Qin introduced reforms: farmers were registered and taxed directly, land could be bought and sold, and counties were run by appointed officials instead of nobles. Talent began to matter more than birth, so a class of *shi* (educated men) travelled between courts. This competition produced the Hundred Schools of Thought.",
     "戦争は、戦車に乗った貴族の小さな戦いから、鉄の武器と弩を持った歩兵の大軍（時に10万人以上）の大戦争に変わった。趙の武霊王は騎兵も取り入れた。この軍を支えるため、秦などは改革を行った。農民を直接登録して税をとり、土地の売買を認め、県を貴族ではなく任命した役人に治めさせた。家柄より才能が重んじられ、士と呼ばれる知識人が国から国へ渡り歩いた。この競争が諸子百家を生んだ。"),
    ("What were the main ideas of Confucius?",
     "Confucius (551–479 BCE) wanted to restore the order of the early Zhou. He taught that society is held together by moral relationships, especially between ruler and subject and father and son. The key virtues are **ren** (humaneness), **li** (ritual propriety) and **xiao** (filial piety). A ruler should govern by moral example rather than by punishments, and officials should be *junzi* (gentlemen) chosen for their virtue and learning. He also stressed the \"rectification of names\": everyone must act according to their role. His sayings are recorded in the *Analects*.",
     "孔子（前551〜前479）は周の初めの秩序を取り戻したかった。社会は道徳的な関係、特に君臣と父子の関係でまとまると教えた。大事な徳は仁（思いやり）・礼（ふさわしい作法）・孝（親への孝行）。君主は刑罰でなく徳の手本で治め、役人は徳と学問で選ばれた君子であるべきだとした。「正名」も重んじ、誰もが自分の役割どおりにふるまうべきだと説いた。言葉は『論語』に残る。"),
    ("Why did the Han keep many Qin institutions?",
     "Although the Han criticised the Qin as cruel, the Qin system worked for ruling a unified empire. Liu Bang kept the emperor, the central bureaucracy, the Qin laws (made lighter) and the commandery-county system, but at first also gave kingdoms to his relatives and allies (the *junguo* system) to avoid the Qin's isolation. After the Rebellion of the Seven States (154 BCE), the kingdoms lost real power, so the Han became a centralised state like the Qin. The Han therefore combined a Confucian face with Legalist methods.",
     "漢は秦を残酷だと批判したが、秦の仕組みは統一国家を治めるのに役立った。劉邦は皇帝、中央の官僚制、（軽くした）秦の法、郡県制を残したが、秦が孤立した失敗を避けるため、最初は一族や味方にも国を与えた（郡国制）。呉楚七国の乱（前154）の後、諸侯王は実権を失い、漢は秦のような中央集権の国になった。こうして漢は、表は儒教・中身は法家の方法を組み合わせた。"),
    ("Describe the relationship between the Han and the Xiongnu.",
     "The Xiongnu were a powerful nomadic confederation on the northern steppe. In 200 BCE they surrounded Liu Bang at Baideng, so the early Han followed the **heqin** policy: it sent princesses, silk and food to keep peace. **Emperor Wu** changed this policy and launched great campaigns under Wei Qing and Huo Qubing, took the Hexi Corridor and sent Zhang Qian west to find allies. These wars expanded Han territory but emptied the treasury. Later the Xiongnu split, and in the Eastern Han the southern Xiongnu submitted to the Han.",
     "匈奴は北の草原の強い遊牧民の連合。前200年に白登山で劉邦を囲んだので、漢の初めは和親策をとり、王女・絹・食料を送って平和を保った。武帝はこの方針を変え、衛青・霍去病に大遠征をさせ、河西回廊を取り、張騫を西へ送って味方を探した。この戦争で領土は広がったが国の財政は空になった。のちに匈奴は分裂し、後漢では南匈奴が漢に従った。"),
    ("Why did the Eastern Han decline?",
     "The Eastern Han declined for several connected reasons. Many emperors came to the throne as children, so the empress's relatives (consort clans) and the eunuchs fought for control of the court. When officials and students protested, the eunuchs had them banned from office in the **Partisan Prohibitions** (166 and 169). Meanwhile, powerful landowning families took over land and peasants, so the state lost taxes. Famine and epidemics led to the **Yellow Turban Rebellion** in 184; the generals who crushed it became warlords, and the Han ended in 220.",
     "後漢はいくつもの原因が重なって衰えた。幼い皇帝が多く、外戚（皇后の一族）と宦官が朝廷の実権を争った。役人や学生が抗議すると、宦官は党錮の禁（166・169年）で彼らを官職から追放した。その間に豪族が土地と農民を囲い込み、国は税を失った。飢饉と疫病が184年の黄巾の乱を引き起こし、乱を鎮めた将軍が軍閥になり、漢は220年に終わった。"),
    ("What happened in North China after the fall of the Western Jin?",
     "The Western Jin was weakened by the Rebellion of the Eight Princes (291–306), and in 311 the Xiongnu captured Luoyang; by 316 the dynasty had fallen. The Jin court moved south to Jiankang (Nanjing) as the **Eastern Jin**, and many northern families fled with it. In the north, peoples known as the \"Five Barbarians\" (Xiongnu, Xianbei, Jie, Di and Qiang) founded short-lived states, the **Sixteen Kingdoms**. After the Former Qin lost the Battle of the Fei River (383), the Xianbei **Northern Wei** reunified the north in 439.",
     "西晋は八王の乱（291〜306）で弱り、311年に匈奴が洛陽を落とし（永嘉の乱）、316年に滅んだ。晋の朝廷は南の建康（南京）へ移って東晋となり、北の多くの家が一緒に逃れた。北では「五胡」（匈奴・鮮卑・羯・氐・羌）が短命な国々を建てた＝五胡十六国。前秦が淝水の戦い（383）で敗れた後、鮮卑の北魏が439年に華北を統一した。"),
    ("Describe the culture of the Southern Dynasties.",
     "In the south, the capital Jiankang became the centre of an aristocratic culture. Great families who had fled from the north held the top offices and enjoyed literature, calligraphy and philosophy. **Wang Xizhi** became the model of Chinese calligraphy, **Tao Yuanming** wrote poems about a simple rural life, and the *Wenxuan* anthology was compiled in the Liang. Educated men discussed \"Dark Learning\" (*xuanxue*), which mixed Daoism with Confucianism. **Buddhism** also flourished, especially under Emperor Wu of Liang. Meanwhile the south was developed agriculturally, preparing for its later economic leadership.",
     "南では都の建康が貴族文化の中心になった。北から逃れてきた名家が上の官職を占め、文学・書・哲学を楽しんだ。王羲之は書の手本になり、陶淵明は素朴な田園の暮らしを詩にし、梁では『文選』が編まれた。知識人は道家と儒家を混ぜた玄学（清談）を論じた。仏教も特に梁の武帝のもとで栄えた。その間に南の農業開発が進み、後に南が経済の中心になる準備ができた。"),
    ("How did the early Tang govern and defend its empire?",
     "The early Tang built on Sui institutions. In the capital, the **Three Departments and Six Ministries** divided the work of drafting, reviewing and carrying out policy. In the countryside, the **equal-field system** gave land to farmers, who paid the **zu-yong-diao** tax in grain, labour and cloth and served in the **fubing** militia. Officials were chosen partly through the examinations. On the frontiers, Emperor Taizong defeated the Eastern Turks and was called the \"Heavenly Khan\"; the Tang set up protectorates and ruled distant peoples loosely through their own chiefs (*jimi*).",
     "唐の初めは隋の制度を土台にした。都では三省六部が、政策の起草・審査・実行を分担した。地方では均田制で農民に土地を与え、農民は穀物・労役・布で租庸調を納め、府兵として兵役についた。役人の一部は科挙で選んだ。国境では太宗が東突厥を破って「天可汗」と呼ばれ、唐は都護府を置き、遠い民族はその首長を通じてゆるやかに治めた（羈縻政策）。"),
    ("Why is Tang Chang'an described as a cosmopolitan city?",
     "Chang'an had about one million people and a planned grid of wards and markets. Merchants from Central Asia, especially **Sogdians**, and Persians lived there, and the West Market sold goods from across Eurasia. Many religions were practised: Buddhism, Daoism, and also Zoroastrianism, Manichaeism and Nestorian Christianity. Envoys and students came from Japan (such as Abe no Nakamaro), Silla and other states, and some foreigners served as Tang officials. Its layout was copied in Nara and Heian-kyō. This openness reflected Tang power and the Silk Road trade.",
     "長安には約100万人が住み、坊と市が碁盤の目に計画されていた。中央アジアの商人、特にソグド人やペルシア人が住み、西市ではユーラシア各地の品が売られた。仏教・道教のほか、ゾロアスター教・マニ教・ネストリウス派キリスト教（景教）も行われた。日本（阿倍仲麻呂など）・新羅などから使者や留学生が来て、唐の役人になる外国人もいた。その町割りは平城京・平安京にまねられた。この開かれた姿は、唐の力とシルクロード交易を表していた。"),
    ("Assess the significance of Wu Zetian.",
     "Wu Zetian was a consort of Emperor Gaozong who ruled through her husband and sons and in 690 became emperor of her own **Zhou** dynasty, the only woman to do so. She expanded the examination system and promoted officials of humble origins, which weakened the old northwestern aristocracy. She also strongly supported Buddhism. However, she used secret police and cruel officials against opponents. Overall, her reign was a period of stability and social change, but later Confucian historians condemned her because she was a woman ruler. The Tang was restored in 705.",
     "武則天は高宗の后で、夫と息子を通じて政治を動かし、690年に自分の王朝「周」の皇帝になった。そうした女性はただ一人。科挙を広げて家柄の低い役人を取り立て、古い西北の貴族の力を弱めた。仏教も強く支えた。一方で密告と残酷な役人で反対派を弾圧した。全体として、安定と社会の変化の時代だったが、後の儒家の歴史家は女性の君主だという理由で非難した。705年に唐が復活した。"),
]

# E 長い論述: (問い, 組み立て（日本語）, 英語の答案, 要旨（日本語）)
ESSAY = [
    ("To what extent did the Warring States period lay the foundations of the Chinese empire?",
     ["主張：かなりの程度そう言える（制度・軍・思想の3つ）。ただし統一そのものは秦の力と始皇帝の政策による。",
      "段落1 制度：郡県・官僚・戸籍・土地売買（商鞅の改革）→ 秦の郡県制へ",
      "段落2 軍と経済：鉄・歩兵の大軍・農業の増産 → 統一戦争の力",
      "段落3 思想：儒・法・道 → 漢以後の国家の考え方。限界：統一の手段（文字の統一など）は前221年以後"],
     "The Warring States period (475–221 BCE) laid the foundations of the Chinese empire to a large extent, because the institutions, military methods and ideas of the later empire were created in this age of competition.\n\n"
     "First, states reformed their governments in order to survive. The most important example is **Shang Yang's reforms** in Qin from 356 BCE. Land was registered and could be bought and sold, families were grouped and taxed directly, and new **counties (xian)** were run by salaried officials appointed by the ruler instead of hereditary nobles. When Qin unified China in 221 BCE, it simply extended this **commandery-county system** to the whole country, and later dynasties kept it.\n\n"
     "Second, warfare and the economy were transformed. **Iron** tools increased farm output, and iron weapons and crossbows armed huge infantry armies of conscripted farmers. Only a state that could mobilise its whole population could win, so the strongest bureaucratic state, Qin, defeated the others one by one.\n\n"
     "Third, the **Hundred Schools of Thought** produced the ideas of the empire. Legalism, developed by Han Feizi, guided the Qin; Confucianism, refined by Mencius and Xunzi, became the orthodoxy under the Han; and Daoism offered an alternative way of life.\n\n"
     "However, the empire was not simply the result of the Warring States. Unification itself depended on the military success of the First Emperor, and many policies that held the empire together, such as the standard script, weights and coins, were introduced only after 221 BCE.\n\n"
     "In conclusion, the Warring States period created the tools of empire, but it took the Qin to use them to build one.",
     "戦国時代は、後の帝国の制度・軍・思想を生んだので、かなりの程度で帝国の土台を作った。①商鞅の改革（土地の登録と売買、直接の課税、役人が治める県）→ 秦がそれを全国に広げた郡県制となり、後の王朝も続けた。②鉄の農具と武器、農民を徴発した歩兵の大軍 → 全人口を動かせる官僚国家の秦が勝った。③諸子百家 → 法家が秦、儒家が漢の国家の考えに。ただし統一そのものは始皇帝の軍事の成功により、文字・度量衡・貨幣の統一は前221年以後。結論：戦国時代が帝国の道具を作り、秦がそれを使って帝国を作った。"),
    ("Compare the Qin and the Han as unified empires. Why did the Han last so much longer?",
     ["似た点：皇帝・郡県・官僚・法（漢は秦の制度を受け継いだ）",
      "違い1 思想：秦＝法家だけ／漢＝儒教を正統に（武帝・董仲舒）→ 正統性と役人の道徳",
      "違い2 民への負担：秦＝長城・阿房宮・陵墓で酷使／漢初＝軽い税・無為（文景の治）",
      "違い3 地方：漢初の郡国制で一族を味方に → 七国の乱の後に中央集権。結論：制度は同じ、使い方が違った"],
     "The Qin (221–206 BCE) and the Han (202 BCE–220 CE) were both centralised empires, but the Qin lasted only fifteen years while the Han lasted four centuries.\n\n"
     "The two empires were similar in structure. Both were ruled by an emperor who governed through salaried officials, both divided the country into **commanderies and counties**, and both used written law and household registers to tax and conscript the people. In fact, the Han inherited most of these institutions from the Qin.\n\n"
     "The first difference was ideology. The Qin relied only on **Legalism** and harsh punishments, and it attacked other schools in the **burning of the books**. The Han, especially under **Emperor Wu** and **Dong Zhongshu**, made **Confucianism** the official ideology. This gave the emperor moral legitimacy and trained officials in loyalty and filial piety, while Legalist methods were still used in practice.\n\n"
     "The second difference was the burden on the people. The Qin conscripted hundreds of thousands of people for the Great Wall, roads and the emperor's tomb, which caused the **Chen Sheng and Wu Guang uprising** in 209 BCE. The early Han lowered taxes and followed a policy of *wuwei*, allowing the economy to recover under Emperors Wen and Jing.\n\n"
     "Third, the Han was more flexible. Liu Bang first gave kingdoms to relatives and allies, and only after the **Rebellion of the Seven States** (154 BCE) did the Han fully centralise.\n\n"
     "In conclusion, the Han used the same machinery as the Qin but with more legitimacy and moderation, which is why it lasted much longer.",
     "似た点：どちらも皇帝が俸給の役人を通じて治め、郡県・法・戸籍で税と兵をとった。漢は秦の制度をほぼ受け継いだ。違い①思想：秦は法家と厳罰だけ（焚書）、漢は武帝・董仲舒のもと儒教を正統にし、正統性と忠孝の役人を得た（実際には法家の方法も使った）。②民の負担：秦は長城・道路・陵墓で大量に徴発 → 陳勝・呉広の乱。漢初は減税と無為で回復（文帝・景帝）。③柔軟さ：漢は最初は郡国制、呉楚七国の乱の後に中央集権。結論：同じ仕組みを、より正統性と節度をもって使ったから漢は長く続いた。"),
    ("\"The period of division (220–589) was an age of decline.\" Discuss.",
     ["見方A（衰退）：政治の分裂・戦争・人口の減少・北の荒廃・貴族の独占（九品中正）",
      "見方B（創造）：民族の融合（孝文帝）・均田制など隋唐につながる制度・仏教と道教・南の開発・書と詩",
      "結論：政治的には衰退、しかし社会・文化・制度の面では隋唐の繁栄を準備した時代"],
     "The period of division, from the end of the Han in 220 to the Sui reunification in 589, is often seen as an age of decline. This view is partly true politically, but in society, culture and institutions it was a creative period that prepared for the Sui and Tang.\n\n"
     "There is clear evidence of decline. China was divided among rival states for most of these 370 years: the Three Kingdoms, a brief reunification under the Western Jin, and then the Sixteen Kingdoms in the north and the Southern Dynasties in the south. Wars, famine and the sack of Luoyang in 311 reduced the population and drove many people south. In government, the **nine-rank system** allowed great aristocratic families to monopolise office.\n\n"
     "However, the period was also highly creative. First, peoples mixed. Northern rulers of Xianbei and other origins adopted Chinese institutions; **Emperor Xiaowen** of the Northern Wei moved the capital to Luoyang and adopted Chinese language, dress and surnames. Second, new institutions appeared, most importantly the Northern Wei **equal-field system** (485), which the Sui and Tang continued. Third, religion and culture flourished. **Buddhism** spread widely, producing the cave temples of Yungang and Longmen, and Daoism developed as an organised religion. In the south, Wang Xizhi's calligraphy and Tao Yuanming's poetry set lasting models, and the Yangtze region was developed economically.\n\n"
     "In conclusion, the statement is only partly correct. The period was one of political division, but the ethnic mixing, institutions, religions and southern development it produced were the foundations of the brilliant Sui–Tang empire.",
     "見方A：370年の大半が分裂（三国 → 西晋の短い統一 → 北の五胡十六国・南朝）。戦争・飢饉・311年の洛陽陥落で人口が減り、人々は南へ。九品中正で貴族が官職を独占。見方B：①民族の融合（孝文帝の洛陽遷都と漢化）②均田制（485）など隋唐に続く制度 ③仏教（雲岡・竜門）と道教、王羲之・陶淵明、長江流域の開発。結論：政治的には分裂の時代だが、民族の融合・制度・宗教・南の開発が隋唐の繁栄の土台になった。この文は一部だけ正しい。"),
    ("How did Tang China interact with the outside world?",
     ["軍事・外交：突厥を破る（天可汗）・都護府・羈縻・冊封（新羅・日本・渤海）・吐蕃とは和と戦（文成公主）",
      "交易：シルクロード・ソグド人・海の道（広州）",
      "文化と宗教：玄奘・仏教・外来の宗教・遣唐使と律令の伝播",
      "限界：タラス（751）・安史の乱（ソグド系の安禄山・ウイグルの助け）→ 開かれた姿が内向きに"],
     "Tang China (618–907) was one of the most outward-looking periods in Chinese history. It interacted with the outside world through military power and diplomacy, trade, and the exchange of religion and culture.\n\n"
     "In politics, Emperor **Taizong** defeated the Eastern Turks in 630 and was given the title \"Heavenly Khan\" by the steppe peoples. The Tang set up **protectorates** in Central Asia and ruled distant peoples loosely through their own leaders. Neighbouring states such as Silla, Bohai and Japan sent envoys and accepted a place in the Tang-centred **tributary system**. With Tibet, the Tang combined war with marriage alliances, such as the marriage of Princess Wencheng.\n\n"
     "In trade, the **Silk Road** brought merchants, horses, silver and new foods to Chang'an. **Sogdian** merchants were especially important, and maritime trade grew through the port of Guangzhou, where Arab and Persian merchants lived.\n\n"
     "In culture, the monk **Xuanzang** travelled to India and brought back Buddhist texts, and Zoroastrianism, Manichaeism and Nestorian Christianity were practised in Chang'an. In the other direction, Japan and Silla copied Tang law codes, the examination idea, the layout of Chang'an and Buddhism.\n\n"
     "However, contact also brought conflict. The Tang lost to the Abbasid Caliphate at the **Battle of Talas** in 751, and the **An Lushan Rebellion** (755–763), led by a general of Sogdian–Turkic origin, was defeated only with Uyghur help. After this, the Tang became more suspicious of foreigners, and in the 840s it persecuted Buddhism and other foreign religions.\n\n"
     "In conclusion, the Tang was open and confident at its height, but its openness declined with its power.",
     "政治：太宗が東突厥を破り（630）「天可汗」に。中央アジアに都護府、遠い民族は首長を通じてゆるやかに支配。新羅・渤海・日本は使者を送り、唐中心の冊封の秩序に入った。吐蕃とは戦争と婚姻（文成公主）。交易：シルクロード（ソグド商人）と海の道（広州のアラブ・ペルシア商人）。文化：玄奘がインドから経典を持ち帰り、長安でゾロアスター教・マニ教・景教。日本・新羅は律令・都の形・仏教をまねた。限界：タラスの戦い（751）で敗北、安史の乱はウイグルの助けで鎮圧 → 外国への警戒が強まり、840年代には仏教など外来の宗教を弾圧。結論：最盛期は開かれていたが、力とともに開かれた姿も弱まった。"),
    ("Trace the development of land and tax systems from the Zhou to the late Tang.",
     ["周：井田制（理想の形）・封建の土地",
      "戦国〜漢：商鞅で土地の私有と売買・直接の課税 → 漢は土地税＋人頭税＋労役 → 豪族の大土地所有",
      "北魏〜唐前期：均田制（485）＋租庸調＋府兵制 → 国が土地を配る",
      "唐後期：安史の乱の後に崩れる → 両税法（780）＝実際の財産に、年2回、お金で"],
     "The relationship between the state, the land and the farmers changed several times between the Zhou and the late Tang, swinging between state control and private ownership.\n\n"
     "Under the **Western Zhou**, land belonged in theory to the king and was granted to lords under the *fengjian* system. Mencius later described an ideal **well-field system**, in which eight families farmed their own plots and worked a central public field together, although historians doubt that it was ever practised widely.\n\n"
     "In the **Warring States period**, states needed revenue for war. **Shang Yang's reforms** in Qin abolished the old field boundaries, allowed land to be bought and sold, and taxed registered farmers directly. The **Han** continued this system with a light land tax, a poll tax and labour service. But because land could be sold, powerful families gradually built up large estates and turned poor farmers into tenants, reducing state revenue. Wang Mang's attempt to nationalise land failed.\n\n"
     "After centuries of war left much land empty, the **Northern Wei** introduced the **equal-field system** in 485: the state allocated land to each adult farmer. The **Sui and Tang** continued it, linking it to the **zu-yong-diao** tax (grain, labour and cloth) and to the *fubing* militia.\n\n"
     "This system depended on accurate registers and enough land. After the **An Lushan Rebellion**, registers were lost and many farmers fled, so the Tang adopted the **two-tax system** in 780, taxing households twice a year according to the property they actually held, mostly in money.\n\n"
     "In conclusion, land and tax systems moved from Zhou ideals of royal land, to private ownership, back to state allocation, and finally to taxing private property, a pattern later dynasties followed.",
     "周：土地は理論上は王のもので封建で諸侯に与えた。孟子は井田制を理想として述べた（実際に広く行われたかは疑わしい）。戦国〜漢：商鞅の改革で区画を壊し、土地の売買を認め、農民に直接課税。漢は軽い土地税＋人頭税＋労役。売買できたため豪族が大土地を集め、農民は小作人になり税収が減った。王莽の土地の国有化は失敗。北魏〜唐前期：戦乱で空いた土地に均田制（485）。隋唐は租庸調と府兵制と組にした。唐後期：安史の乱で戸籍が失われ農民が逃げ、780年に両税法（実際の財産に年2回、主にお金で）。結論：王の土地の理想 → 私有 → 国が配る → 私有財産への課税、と移り、後の王朝もこの形を受け継いだ。"),
]
