# rime-inputs

我的 [Rime / 中州韻](https://rime.im) 用户目录：按语言拆分的输入方案集。
主力环境是 Windows + [Weasel](https://github.com/rime/weasel)，同一份目录也被软链到 macOS 的
`~/Library/Rime` 与 Linux 的 `~/.local/share/fcitx5/rime`。

* 这个目录**就是** Rime 的「用户文件夹」，clone 下来即可直接用，没有构建步骤。
* 只发布**配置与方案**：`build/`、`*.userdb/`、`user.yaml`、`installation.yaml` 属于机器本地状态，不入库。
* 体积较大的词典交给 **Git LFS**（清单见 [体积与 LFS](#11-体积与-lfs)）。
* 上游来源与许可见 **[docs/SOURCES.md](docs/SOURCES.md)**。

> **English** — My personal Rime user directory, one schema per language: 虎码 Tiger (Chinese shape
> code), 自然碼雙拼 (natural-code double pinyin), 日本語, 한글 (Korean), APL symbols. Reverse lookups
> are kept where they work. Clone into Rime's user directory, `git lfs install` first, deploy, done.
> Upstream credits: [docs/SOURCES.md](docs/SOURCES.md).

---

## 1. 当前启用的方案

启用的方案由 `default.custom.yaml` 的 `schema_list` 决定（顺序即切换顺序）。运行时按
`Ctrl+\``` 或点 Weasel 托盘菜单切换。

| # | 方案 | `schema_id` | 语言 | 编码方式 | 反查与辅助 |
|---|------|--------------|------|----------|------------|
| 1 | 虎码官方单字 | `tiger` | 中文（形码） | 4 码定长，`;` 引导串自动上屏；默认 **西文** 状态 | `\`` + 拼音反查（词典 `PY_c`）；`core2022` 字集过滤；`easy_english` 临时英文 |
| 2 | 自然碼雙拼 | `double_pinyin` | 中文（拼音） | 自然码双拼，词库 `luna_pinyin`，整句 | `\`` + 笔画反查（词典 `stroke`，后缀 `'`） |
| 3 | 日本語 | `japanese` | 日語 | かな罗马字，`'` 分音节，`-`→`ー` | `\`` + 拼音转汉字（`terra_pinyin.extended`）；`\``H 笔画；`\``K 韩语汉字；`\``V 喃字（缺词典） |
| 4 | 한글 ₀.₉₃ | `hangyl` | 韓語 | 谚文按罗马字母布键：`ㄱg ㄴn ㄷd ㄹlr ㅁm ㅂbv ㅅs ㅇqx` / `ㅈjz ㅊc ㅋk ㅌt ㅍpf ㅎh` | 汉字反查走 `hangyl_hanja` |
| 5 | Русский · 助记 | `russian_mnemonic` | 俄語 | 英文布局一键一字母：`a=а b=б v=в …`，`;` 层补 `ё ч щ ы э ю я` | 无（纯键盘映射） |
| 6 | Ελληνικά · 助记 | `greek_mnemonic` | 希臘語 | `a=α b=β g=γ …` 24 字母全单键，`;s=ς`，`;`+元音+`'` 打 tonos | 无 |
| 7 | Latin · 欧洲附标 | `latin_ext` | 歐洲諸語 | 英文照常连打；附标 `;a'`=á `;c,`=ç `;o/`=ø `;ae`=æ | 无 |
| 8 | APL Boot | `apl_boot` | APL | — | **不要选它**，只为生成 `apl` 需要的 prism |
| 9 | APL | `apl` | APL | APL 符号直出，只用 ASCII 键位 | 需装 `APL385 Unicode` 字体（[Dyalog](https://www.dyalog.com/apl-font-keyboard.htm)） |

想做**词组**中文输入请用 `double_pinyin`（带 `luna_pinyin` 词库）；`tiger` 是**官方单字**方案，
不带词组，这也是它体积小、重码低的原因。

`tiger` 还挂了几个 Lua 小工具（`rime.lua` + `lua/`）：数字转大写、简易计算器、高级时间、
Unicode 编码提示、字符集分区提示、常用字集过滤。

### 1.1 三套「键盘型」方案（5–7）

这三个和上面的中文/日文方案性质不同：它们**不是**在词库里查候选，而是**一键一个字符立即上屏**，
行为与系统键盘一致。实现方式是单键 1:1 映射 + `speller/auto_select: true`。

**为什么用 `;` 分组？** 26 个拉丁键放不下西里尔 33 字母；而 auto_select 要求编码
**前缀无歧义**（若 `s` 已上屏，就不存在 `sh` 这种两字符码）。所以：

```
a..z          第一层，单键，立即上屏
; + 码        第二层，放放不下的字母（俄 ё ч щ ы э ю я、希 ς、拉丁 á=;a'）
;; + 码       第三层，只给叠附标（越南语 Ấ=;;a^'）
```

`;` 本身、`;a` 这种半成品都不是完整码，所以不会提前吞键。三个方案的码表都由
`tools/keyboards/gen_keyboards.py` 生成（含「无重复码 / 无前缀冲突」自检），改映射请改生成器再重跑：

```powershell
python tools/keyboards/gen_keyboards.py
& "$env:ProgramFiles\Rime\weasel-0.17.4\WeaselDeployer.exe" /deploy
```

**俄语** `russian_mnemonic`（仿 Windows 助记键俄语键盘）：

| 拉丁 | а | б | в | г | д | е | ж | з | и | й | к | л | м | н | о | п | р | с | т | у | ф | х | ц | ш | ь | ъ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 键 | a | b | v | g | d | e | j | z | i | y | k | l | m | n | o | p | r | s | t | u | f | h | c | w | ' | " |

`;e`=ё `;c`=ч `;x`=щ `;y`=ы `;q`=э `;u`=ю `;a`=я。Shift 出大写。
所以 `привет` = `privet`，`щё` = `;x;e`。

**希腊语** `greek_mnemonic`（24 字母全部单键）：

| 拉丁 | α | β | γ | δ | ε | ζ | η | θ | ι | κ | λ | μ | ν | ξ | ο | π | ρ | σ | τ | υ | φ | χ | ψ | ω |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 键 | a | b | g | d | e | z | h | q | i | k | l | m | n | j | o | p | r | s | t | y | f | x | u | w |

`;s`=ς；重音 `;a'`=ά `;e'`=έ `;h'`=ή `;i'`=ί `;o'`=ό `;y'`=ύ `;w'`=ώ；分音 `;i"`=ϊ `;y"`=ϋ。
（`c` `v` 两个键空着 —— 希腊语没有对应字母。）

**拉丁扩展** `latin_ext`：英文照常连打，附标走「`;` + 基字母 + 附标键」：

| 附标键 | `'` 锐 | `` ` `` 钝 | `^` 抑扬 | `~` 波浪 | `"` 分音 | `o` 上圈 | `,` 下加符 | `-` 长音 |
|---|---|---|---|---|---|---|---|---|
| 例 | á | à | â | ã | ä | å | ç | ā |

| 附标键 | `.` 上点 | `u` 短音 | `v` 抑扬符 | `/` 斜线 | `k` 反尾形 | `=` 双锐 | `b` 下逗 | `d` 下点 | `h` 上钩 | `+` 角 |
|---|---|---|---|---|---|---|---|---|---|---|
| 例 | ė | ă | č | ø ł đ | ą | ő | ș | ạ | ả | ơ |

无分解字母（Unicode 里拆不开的）单列：`;ae`=æ `;oe`=œ `;ss`=ß `;th`=þ `;dh`=ð `;ng`=ŋ
`;ij`=ĳ `;i,`=ı `;I,`=İ `;k.`=ĸ `;'n`=ŉ `;s-`=ſ。

覆盖 Latin-1、Latin Extended-A/B、Latin Extended Additional（越南语全套声调）。
标点键 `- . , / = + ~ ^ \` "` **不做单键映射**，因此在英文里照常打标点，不会被吞。

> 局限：越南语的六声调 + 元音变体共 134 个字母，用 `;;` 三层码可以打全，但需要记码。
> 如果你要长文写越南语，建议用 Telex/VNI 式方案（见 §9 的社区方案对比）。

## 2. 只作依赖、不进 `schema_list` 的方案

这些被上面的方案引用，**删掉就会连带坏掉反查或滤镜**，所以留在库里但不出现在方案选单：

| 文件 | 谁在用它 |
|------|-----------|
| `PY_c.*` | `tiger` 的拼音反查（`\`` 前缀） |
| `core2022.*` | `tiger` 的字集过滤（伪方案，本身不能打字） |
| `easy_english.*` | `tiger` 的 `'` 临时英文 |
| `stroke.*` | `double_pinyin` 的笔画反查、`japanese` 的 `\``H |
| `terra_pinyin.*` + `terra_pinyin.extended.*` | `japanese` 的普通话转汉字 |
| `alphabet.dict.yaml` | `apl` 的字母表 |
| `hangyl_hanja.*` | `hangyl` 的汉字反查（也被 `japanese` 的 `\``K 用） |

## 3. 保留待修订的其他语言

按语言留着、随时可以启用；下一轮会逐个收尾（见 §10 路线图）：

| 语言 | 方案（`schema_id`） |
|------|----------------------|
| 粵語 | `jyut6ping3`、`jyut6ping3_ipa`、`loengfan`（粵語兩分） |
| 中古漢語 | `sampheng`（三拼）、`triungkoxsampheng`、`zyenpheng`（全拼） |
| 越南語／域外 | `tiingkin`（𡦂喃㗂京中國） |

`jyut6ping3`、`loengfan`、`tiingkin` 都借用 `cangjie5` 词表做形码反查，所以 `cangjie5.dict.yaml`
保留 —— **倉頡方案本身（`cangjie5.schema.yaml` / `cangjie5_express`）已剪掉**。

### 已剪掉的方案（可从 git 历史取回）

| 类别 | 剪掉的东西 | 理由 |
|------|------------|------|
| 中文全拼系 | `luna_pinyin.schema.yaml` 及 `_simp` / `_tw` / `_fluency` / `luna_quanpin`、`terra_pinyin.schema.yaml` | 双拼已经覆盖拼音输入；`luna_pinyin.dict.yaml` 仍保留（双拼的词库） |
| 注音 | `bopomofo` / `bopomofo_tw` / `bopomofo_express` + `zhuyin.yaml` | 不用注音 |
| 倉頡 | `cangjie5.schema.yaml` / `cangjie5_express` | 不用倉頡；词表留给粵語反查 |
| 虎码词库与虎碼繁 | `tigress*`、`huma_*` | 只用官方单字 `tiger`，词组交给双拼 |
| 韓語形码 | `hangeul` / `hangeul2set` / `phrases.kr_more` | 韓語只用罗马字布键的 `hangyl` |
| 语言模型 | `essay*.txt`、`zh-hant-t-essay-*.gram`、`grammar.yaml` | 八股文语言模型，无方案引用 |
| 备用模板 | `emoji_suggestion.yaml`、`zhuyin.yaml`、`PY_c.txt`、`01 双拼反查配置…/` | 无引用（`pinyin.yaml` 保留，见 §6） |

取回方式：`git log --diff-filter=D --name-only` 找到删除它的提交，`git checkout <sha>~ -- <文件>`。

## 4. 安装

前置：Rime 前端（Windows [Weasel](https://github.com/rime/weasel) / macOS
[Squirrel](https://github.com/rime/squirrel) / Linux `fcitx5-rime`）+ `git` + `git-lfs`。

```powershell
# Windows
git lfs install
git clone https://github.com/Pilrymage/rime-inputs.git "$HOME\.config\rime"
# 让 Rime 前端把用户目录指向它（符号链接；需开发者模式或管理员）
New-Item -ItemType SymbolicLink -Path "$env:APPDATA\Rime" -Target "$HOME\.config\rime"
& "$env:ProgramFiles\Rime\weasel-0.17.4\WeaselDeployer.exe" /deploy
```

```bash
# macOS
git lfs install
git clone https://github.com/Pilrymage/rime-inputs.git ~/.config/rime
ln -sfn ~/.config/rime ~/Library/Rime

# Linux (fcitx5-rime)
ln -sfn ~/.config/rime ~/.local/share/fcitx5/rime
```

**重新部署**（改完任何 YAML 都要做）：Weasel 托盘 →「重新部署」，或

```powershell
& "$env:ProgramFiles\Rime\weasel-0.17.4\WeaselDeployer.exe" /deploy
```

`build/` 里被占用的 `.bin` 会导致删除失败（`WeaselServer` 持有句柄），先
`Stop-Process -Name WeaselServer -Force` 再删。

## 5. 目录结构

```
.
├── default.custom.yaml       # schema_list（本仓库的「主开关」）
├── weasel.custom.yaml        # Weasel 外观：配色 aqua
├── *.schema.yaml             # 方案定义（9 个启用 + 依赖/待修订方案）
├── *.dict.yaml               # 词表（≥1 MiB 的在 LFS）
├── terra_pinyin.extended.*   # 派生词典 + 配套伪方案，供日本語的普通话反查
├── russian_mnemonic.* greek_mnemonic.* latin_ext.*   # 三套键盘型方案（生成器产出）
├── tools/keyboards/gen_keyboards.py                  # 上面三套码表的生成器（含自检）
├── rime.lua + lua/           # Lua 过滤器／翻译器
├── opencc/                   # 繁简、转写、emoji 映射（.txt 为源，.ocd 由部署生成）
├── punctuation.yaml symbols.yaml symbols_cantonese.yaml key_bindings.yaml
├── pinyin.yaml               # 模糊音／双拼 algebra 模板（备用，无方案引用）
├── licenses/                 # 上游许可证原文（rime-double-pinyin）
└── docs/SOURCES.md           # 上游来源与许可
```

## 6. 定制方式

本仓库是配置的**单一真相**，不走 plum（東風破）覆盖安装，改就直接改：

* **小改动**写在 `<方案>.custom.yaml` 的 `patch:` 里，不动上游 `*.schema.yaml`：

  ```yaml
  # double_pinyin.custom.yaml —— 候选数、模糊音
  patch:
    menu/page_size: 9
    speller/algebra:
      __patch:
        - pinyin:/fuzzy_zh_z  # 需要的话从 pinyin.yaml 里挑
  ```

* **换配色**：`weasel.custom.yaml` 的 `style/color_scheme`。
* **加减方案**：改 `default.custom.yaml` 的 `schema_list`，重新部署。
* **加新语言**：放 `<name>.schema.yaml` + `<name>.dict.yaml`，进 `schema_list`，
  再到 `docs/SOURCES.md` 登记上游与许可。
* **改键盘映射**：改 `tools/keyboards/gen_keyboards.py` 里的映射表，重跑生成器。
  生成器自带「同码 / 前缀冲突」自检，冲突会直接抛错而不是静默产出坏码表。

每门语言各自的 `*.custom.yaml`（页大小、开关默认值）是下一步要补的，见 §10。

## 7. 已知问题

1. **日本語的喃字反查（`\``V）没有词典。** `japanese.schema.yaml` 引用 `hannomPS`，目录里没有
   `hannomPS.dict.yaml`（上游整合包即缺）。部署不报错，只是该面板为空。
2. **日本語普通话反查的 prism 仍是上游写死的 `td_pinyin_flypy`。** 数据（`terra_pinyin.extended`）
   已补齐并成功编译，但该 prism 本仓库没有，按双拼编码输入的切分未必对得上 ——
   目前算「数据到位、编码映射未通」，见 §10。
3. **部署日志里的 `missing input schema; skipped unsatisfied dependency`** 若重新出现，说明
   `terra_pinyin.extended.schema.yaml` 丢了；它不是警告而是真缺编译产物（反查会没数据）。
4. **`hangyl` 编译时有 `Encode failure` 噪音**（`무등`、`청개비` 等几条）：上游词表里混了坏字节，
   只影响那几条，不影响方案可用性。

## 8. 日本語方案的升级选项

现状是 ensigma96 的 `v0.2`（[gkovacs/rime-japanese](https://github.com/gkovacs/rime-japanese) 一支）：
`script_translator` 直接用 `japanese` 词表（mozc + JMdict + kana）做罗马字→汉字，**没有连接矩阵**，
所以长句的假名漢字转换准确度一般，靠词表匹配。

网上更活跃的几条路：

| 方案 | 特点 | 代价 |
|------|------|------|
| [rimeinn/rime-kagiroi](https://github.com/rimeinn/rime-kagiroi)（119★, GPL-3.0） | 用 **mozc 词典 + 连接矩阵**跑 Viterbi 分词转换，接近 MS-IME 的转换质量；罗马字／かな／AZIK 多套布局；`lua/kagiroi/*.lua` 实现转换器；可用自然码辅码做候选筛选（配 [rime-mkm](https://github.com/rimeinn/rime-mkm)） | 需要 `lua/`、`opencc/` 一整套 + 词表；**GPL-3.0**，本仓库是公开库，混入即受传染性条款约束（只自用无所谓） |
| [lazyfoxchan/rime-jaroomaji](https://github.com/lazyfoxchan/rime-jaroomaji)（54★） | MS-IME 风格罗马字，纯 schema 派，结构简单 | 转换能力与现方案同级，主要提升在键位习惯 |
| [DreamAfar/Rime-Japanese](https://github.com/DreamAfar/Rime-Japanese) `v1.0` | 同一支的较新维护版（`v1.0 2023.4.10`），改成 `日本語入力` 名字 | 最省事的「原地升级」，值得先试 |

我的建议：**先换 DreamAfar 的 `v1.0`（同源、零学习成本），若转换质量仍不满意再上 kagiroi**，
并注意 kagiroi 的 GPL-3.0 会约束整个公开库的再分发。

## 9. 其他语言的社区方案（选型记录）

做这三套键盘前我把社区的现成方案过了一遍。结论是：**俄/希没有比自建更合适的**，
拉丁附标社区有成熟方案但覆盖面对不上，所以三个方案都由本仓库自写生成器产出。

### 俄语

| 方案 | 做法 | 评价 |
|------|------|------|
| [AlephAlpha 的 `jcuken` gist](https://gist.github.com/AlephAlpha/0f2c1286a69b5f1d15daf95b11d2f8a4) | 用 `punctuator` 把每个键**替换**成俄文字母（ЙЦУКЕН 标准布局） | 最巧、零词典；但它是**标准俄语键盘位置**（`q`→`й`），对拉丁字母记忆没有助记性，且会吃掉该方案的标点 |
| [lingrottin/tienyu_rus](https://github.com/lingrottin/tienyu_rus)（MIT, 4★） | 罗马字→西里尔，`table_translator` 两码 | 思路对，但作者自己列了 5 条 todo：**不能有多个候选、要按两下空格、标点被吃、打不出 ь/ъ**。`max_code_length: 2` 也决定了它没法正常连打 |
| [K-PK66/Rime-Russkij](https://github.com/K-PK66/Rime-Russkij) | GOST 1971 + 英标改良，带自动联想 | 词库型（要选候选），不是键盘型；作者自述词库仍在开发 |
| **本仓库 `russian_mnemonic`** | 单键 1:1 + `;` 层，`auto_select` | 一键一字真实上屏，`ь ъ ё ы э ю я ч щ` 全可打，标点不受影响 |

### 希腊语

| 方案 | 做法 | 评价 |
|------|------|------|
| [洋蔥 `Onion_Rime_Files` 的 `greek`](https://github.com/oniondelta/Onion_Rime_Files) | 形码式词典（`a`=α `h`=η `q`=θ …），带 `greek.extended` 扩展 | 映射和助记思路一致，但它是**词库型**（要按空格/选候选），且捎带了一堆注音生态的东西 |
| **本仓库 `greek_mnemonic`** | 同上映射，改成单键即时上屏 + `;` 层 + tonos | 24 字母全单键；`;a'`=ά 这类重音直接合成 |

洋蔥那套的**码位思路值得抄**（我采用的就是它的 `h=η q=θ j=ξ u=ψ w=ω` 布局），
只是把「查词典」换成「直接上屏」。

### 拉丁 / 欧洲附标

| 方案 | 做法 | 评价 |
|------|------|------|
| [biopolyhedron/rime-latin-international](https://github.com/biopolyhedron/rime-latin-international)（25★, 2025 更新） | `;` 前缀 + 基字母 + 附标键（`;as`=á `;af`=à `;ax`=ã `;aw`=ă），825 行码表 | **最接近我想要的**，覆盖西欧/土耳其/越南/梵文转写/部分 IPA。缺点是码位顺序是「`;` + 基字母 + **韵母式**后缀」（`s`=锐、`f`=钝），要背一套；且 dict 只有 210 个带附标拉丁字母 |
| [gkovacs/rime-international](https://github.com/gkovacs/rime-international)（2021, 2★） | 同上思路的早期版 + Colemak 变体 | 维护停滞，码表更小 |
| [rimeinn/rime-kagiroi](https://github.com/rimeinn/rime-kagiroi) 的 `szromaji` | 日语里用**自然码辅码**筛候选 | 思路可借鉴（附标当辅码），但绑定日语体系 |
| **本仓库 `latin_ext`** | 同 `;`+基字母+附标键，但**附标键取附标本身的形状**（`'` 锐 `` ` `` 钝 `^` 抑扬 `~` 波浪 `"` 分音 `o` 上圈 `,` 下加符） | 505 个字符（含 157 个无分解字母里欧洲常用的 40 个）；标点键不吞；越南语叠附标隔离到 `;;` 层 |

关键差别：polyhedron 的 `;as`=á 要记「s 是锐音符」，我的 `;a'`=á 是按**看到什么按什么**。
两种都要学，但后者与 [US-International / macOS 长按](https://en.wikipedia.org/wiki/QWERTY#US-International)的直觉一致。

### 如果想要「真·键盘」而不是输入法

Weasel 支持 `style/vertical_text` 之类的外观，但**不能**真正改变系统键盘布局（那是
[MSKLC](https://learn.microsoft.com/en-us/globalization/keyboards/kbdmkl) 的活，需要编译 DLL + 管理员安装）。
Rime 方案的好处是跨平台、可按应用切换、可随时改映射；代价是有一个 `;` 前缀层。
如果你确实需要零前缀的纯系统键盘，俄语/希腊语用 Windows 自带的「Русская (фонетическая)」与
「Greek (mnemonic)」即可 —— 但那样就只能在本机用，且不能和 Rime 的其他方案统一管理。

## 10. 路线图

* [x] 清掉无引用的死文件（八股文 `.gram`、`essay*.txt`、`PY_c.txt`、空的双拼反查目录）
* [x] 按语言裁方案：全拼系／注音／倉頡／虎码词库／韓語形码全部剪掉，补入自然码双拼
* [x] 补齐 `terra_pinyin.extended`（派生词典 + 伪方案），日本語普通话反查有数据
* [x] 新增三套键盘型方案：`russian_mnemonic` / `greek_mnemonic` / `latin_ext`
* [ ] 给 `putonghua_to_kanji_lookup` 补 `td_pinyin_flypy` prism，或改指已验证的 `PY_c`
* [ ] 补 `hannomPS` 喃字词典，恢复日本語的 `` ` ``V 反查
* [ ] 每门语言各自的 `*.custom.yaml`（页大小、开关默认值、配色）
* [ ] 粵語／中古漢語／越南語三支的取舍（要么启用，要么连词表一起剪）
* [ ] 视需要给 `latin_ext` 补希腊/西里尔以外的其它字母表（如希伯来、阿拉伯转写）

## 11. 体积与 LFS

配置工作区约 **103 MB / 104 个文件**（不含 `build/`），其中约 100 MB 是词典；
`build/` 部署后另外生成约 200 MB，可随时删、会自动重建。

以下 11 个文件由 **Git LFS** 托管（`.gitattributes`，阈值 1 MiB）：
`japanese.mozc`、`PY_c`、`easy_english`、`japanese.jmdict`、`jyut6ping3.phrase`、
`hangyl`、`jyut6ping3.words`、`stroke`、`terra_pinyin`、`loengfan`、`tiger`（均为 `*.dict.yaml`）。

没装 `git-lfs` 就克隆会拿到 132 字节的指针文件，部署时词表为空 —— 先 `git lfs install` 再 clone，
或 `git lfs pull`。

## 12. 上游与许可

各方案／词表的上游仓库、作者与许可条款见 **[docs/SOURCES.md](docs/SOURCES.md)**。
配置层（`default.custom.yaml`、Lua 接线、`terra_pinyin.extended.*`、目录结构、文档）由我维护。

**关于整体许可**：本仓库包含 `double_pinyin.schema.yaml`（佛振 / Gong Chen，**GPL-3.0**，
原文见 `licenses/rime-double-pinyin-LICENSE.txt`），而它是方案代码而不是数据，因此仓库根目录的
[`LICENSE`](LICENSE) 也定为 **GPL-3.0**，避免出现"打包分发 GPL 代码却不遵守其条款"的状态。
词表类文件（`*.dict.yaml`）仍各自保留上游条款：`japanese.mozc`（Google mozc，Apache-2.0 系）、
`japanese.jmdict`（EDRDG / JMdict，需署名）、`jyut6ping3.*`（CanCLID / CC BY-SA 4.0）、
`tiger`（虎码项目，见 SOURCES）、`terra_pinyin`（CC BY-SA）等。二次分发或商用前请逐条读原文。
