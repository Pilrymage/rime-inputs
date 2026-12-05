# 上游来源与许可 / Upstream sources and licences

本仓库 = **配置层**（目录结构、`default.custom.yaml`、Lua 接线、`terra_pinyin.extended.*`、文档，
以及后续每门语言的 `*.custom.yaml`）+ **上游方案与词表**。后者版权归原作者，按各自条款再分发。

整体许可：根目录 [`LICENSE`](../LICENSE) 为 **GPL-3.0**，因为仓库内含
`double_pinyin.schema.yaml`（GPL-3.0 的方案代码，见 §2）；词表类文件仍各自保留上游条款（下文逐条注明）。

---

## 1. 中文 · 形码（虎码）

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 虎码官方 | [humatiger/huma](https://github.com/humatiger/huma) · [gitee 镜像](https://gitee.com/ywxt/rime-huma) | `tiger.schema.yaml` `tiger.dict.yaml` |
| 整合包（本目录大部分文件的直接出处） | [rwerplus/rime](https://github.com/rwerplus/rime) · [fcxxxz/rime-tiger](https://github.com/fcxxxz/rime-tiger) | `tiger.schema.yaml` 的 `schema:` 块与依赖三条、`core2022.*`、`PY_c.*`、`easy_english.*`、`lua/`、`rime.lua` |
| 同族（三重註解、字集切換、雙重反查） | [ywxt/rime-huma](https://github.com/ywxt/rime-huma) | **已移除**（`huma_*`、`tigress*`），需要时从 git 历史取回 |

**许可**：虎码项目未随码表附带明确的 OSI 许可声明。个人使用无碍；
**再分发或商用前请找上游确认**。

## 2. 中文 · 双拼（自然码）

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 雙拼方案集 | [rime/rime-double-pinyin](https://github.com/rime/rime-double-pinyin)（作者 Gong Chen / 佛振，**GPL-3.0**） | `double_pinyin.schema.yaml`（自然碼雙拼 `v0.15`）、`licenses/rime-double-pinyin-LICENSE.txt` |
| 词库 | [rime/rime-luna-pinyin](https://github.com/rime/rime-luna-pinyin) | `luna_pinyin.dict.yaml`（**只留词表**，方案文件已剪） |

`luna_pinyin.dict.yaml` 的数据源头在文件头注释里列出：CC-CEDICT、Android PinyinIME、新酷音、
OpenCC、萌典等，按其原始许可（多为 CC BY-SA 3.0）使用。

## 3. 拼音与工具（作为依赖保留）

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 拼音++（虎码整合包内） | [rwerplus/rime](https://github.com/rwerplus/rime) | `PY_c.schema.yaml` `PY_c.dict.yaml` |
| 字集过滤伪方案 | 同上（`lua/core2022_filter.lua` 配套） | `core2022.schema.yaml` `core2022.dict.yaml` |
| Easy English | [BlindingDark/rime-easy-en](https://github.com/BlindingDark/rime-easy-en) · [ufo169/rime-easy_english](https://github.com/ufo169/rime-easy_english) | `easy_english.schema.yaml` `easy_english.dict.yaml` |
| 五筆畫 | [rime/rime-stroke](https://github.com/rime/rime-stroke) | `stroke.schema.yaml` `stroke.dict.yaml` |
| 地球拼音 | [rime/rime-terra-pinyin](https://github.com/rime/rime-terra-pinyin) | `terra_pinyin.dict.yaml`（方案文件已剪） |

⚠ **`terra_pinyin.extended.dict.yaml` / `.schema.yaml` 不是上游文件，是本仓库自写**：
上游只发布 `terra_pinyin`，而 `japanese.schema.yaml` 的 `dependencies` 与
`putonghua_to_kanji_lookup.dictionary` 都写的是 `terra_pinyin.extended`，直接搬会缺文件。
派生词典是 5 行 `import_tables: [terra_pinyin]`；伪方案只负责为它编译 prism/table/reverse。

## 4. 粵語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 粵拼 | [rime/rime-cantonese](https://github.com/rime/rime-cantonese) · [CanCLID/rime-cantonese-upstream](https://github.com/CanCLID/rime-cantonese-upstream) | `jyut6ping3.schema.yaml` `jyut6ping3.chars/words/phrase/lettered/maps.dict.yaml` `jyut6ping3_ipa.schema.yaml` |
| 粵語兩分 | [ayaka14732/liangfen](https://github.com/ayaka14732/liangfen) | `loengfan.schema.yaml` `loengfan.dict.yaml` |
| 粵語符号补丁 | 亶父 `tanxpyox@gmail.com`（随 rime-cantonese 分发） | `symbols_cantonese.yaml` |
| 倉頡詞表（被粵語借作形码反查） | [rime/rime-cangjie](https://github.com/rime/rime-cangjie) | `cangjie5.dict.yaml`（**方案文件已剪**） |

**许可**：rime-cantonese 为 **CC BY-SA 4.0**；词表另引 LSHK Jyutping Word List、words.hk、
开放粤语词典、CC-Canto，各自条款见各 `*.dict.yaml` 文件头。

## 5. 韓語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 한글（谚文按罗马字母布键） | [rime-aca/rime-hangyl](https://github.com/rime-aca/rime-hangyl) | `hangyl.schema.yaml` `hangyl.dict.yaml` `hangyl_hanja.schema.yaml` `hangyl_hanja.dict.yaml` |
| 作者 | Patrick `ipatrickmac@me.com`、雪齋 `lyc20041@gmail.com`（见 schema 头） | — |
| 訓民正音形码（2-set） | [rime/rime-hangeul](https://github.com/rime/rime-hangeul) | **已移除**（`hangeul*`、`phrases.kr_more`） |

## 6. 日本語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| rime-japanese `v0.2` | [gkovacs/rime-japanese](https://github.com/gkovacs/rime-japanese)（作者 ensigma96 `ensigma96@gmail.com`） | `japanese.schema.yaml` `japanese.dict.yaml` `japanese.kana.dict.yaml` |
| 较新维护版 `v1.0` | [DreamAfar/Rime-Japanese](https://github.com/DreamAfar/Rime-Japanese) | —（README §8 推荐先试的一支） |
| 词表 · mozc | [google/mozc](https://github.com/google/mozc) | `japanese.mozc.dict.yaml` |
| 词表 · JMdict | [EDRDG / JMdict](https://www.edrdg.org/jmdict/j_jmdict.html) | `japanese.jmdict.dict.yaml` |

**许可**：JMdict © Electronic Dictionary Research and Development Group，按
[EDRDG 许可](https://www.edrdg.org/edrdg/licence.html) 使用，**必须保留署名**；
mozc 词表源自 Google mozc（代码库 Apache-2.0，词典数据条款以 mozc 仓库为准）。

**缺口**：`hannomPS`（喃字反查 `\``V`）上游整合包即缺，本仓库也没有；
`putonghua_to_kanji_lookup` 的 `prism: td_pinyin_flypy` 同样缺（详见 README §7）。

**可选升级**：[rimeinn/rime-kagiroi](https://github.com/rimeinn/rime-kagiroi)（mozc 词典 + 连接矩阵 +
Viterbi，**GPL-3.0**）、[lazyfoxchan/rime-jaroomaji](https://github.com/lazyfoxchan/rime-jaroomaji)
（MS-IME 风格罗马字）。评估见 README §8。

## 7. 中古漢語 / 域外方音

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 中古漢語（切韻音系）全拼+三拼 | [rime/rime-middle-chinese](https://github.com/rime/rime-middle-chinese) · [biopolyhedron/rime-middle-chinese](https://github.com/biopolyhedron/rime-middle-chinese)（作者 Polyhedron） | `zyenpheng.*` `sampheng.schema.yaml` `triungkoxsampheng.schema.yaml` |
| 非普通話漢語方案全集 | [laubonghaudoi/Chinese_Rime](https://github.com/laubonghaudoi/Chinese_Rime) | `tiingkin.schema.yaml` `tiingkin.dict.yaml`（𡦂喃㗂京中國） |

## 8. APL

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| rime-apl（作者 zmg `moonpostman3@gmail.com`） | [mg-zsyo/rime-apl](https://github.com/mg-zsyo/rime-apl) | `apl.schema.yaml` `apl_boot.schema.yaml` `apl.dict.yaml` `alphabet.dict.yaml` |
| 字体 | [Dyalog APL385 Unicode](https://www.dyalog.com/apl-font-keyboard.htm) | —（需自行安装） |
| 数据参考 | [aplcart.info](https://aplcart.info/) · [aplwiki.com](https://aplwiki.com/) · [Dyalog 文档](https://help.dyalog.com/18.0/) | `apl.dict.yaml` |

## 9. 通用组件

| 组件 | 上游 | 本仓库文件 |
|------|------|-----------|
| 标点／键位／符号预设 | [rime/rime-prelude](https://github.com/rime/rime-prelude) | `punctuation.yaml` `key_bindings.yaml` `symbols.yaml` |
| 繁简／转写／emoji 映射 | [BYVoid/OpenCC](https://github.com/BYVoid/OpenCC) | `opencc/*.txt` + `*.json`（`*.ocd` 由部署生成，不入库） |
| 模糊音／双拼 algebra 模板 | [lotem 的朙月拼音模糊音模板](https://gist.github.com/lotem/2320943) | `pinyin.yaml`（备用，当前无方案直接引用） |
| Lua 工具 | 随虎码整合包分发，作者见各文件头 | `rime.lua` `lua/*.lua`（`dz_ci_filter.lua` 上游自述「有问题，别用」，保留但未加载） |

## 10. 本仓库自有内容

* `README.md`、`docs/SOURCES.md`、`.gitignore`、`.gitattributes`、`LICENSE`（GPL-3.0，见文首说明）
* `default.custom.yaml`、`weasel.custom.yaml` 的 patch 内容
* `terra_pinyin.extended.dict.yaml` + `terra_pinyin.extended.schema.yaml`（补 `japanese` 依赖）
* `licenses/rime-double-pinyin-LICENSE.txt`（上游许可证原文留档）
* 后续每门语言的 `*.custom.yaml` 与方案裁剪

## 11. 已移除的部分

`luna_pinyin.schema.yaml`（及 `_simp`/`_tw`/`_fluency`/`luna_quanpin`）、`terra_pinyin.schema.yaml`、
`bopomofo*`、`cangjie5.schema.yaml`/`cangjie5_express`、`tigress*`、`huma_*`、`hangeul*`、
`phrases.kr_more`、`essay*.txt`、`zh-hant-t-essay-*.gram`、`grammar.yaml`、`emoji_suggestion.yaml`、
`zhuyin.yaml`、`PY_c.txt`。

它们全部可以从 git 历史取回：

```bash
git log --diff-filter=D --name-only --format='%h %s' -- '*.schema.yaml'
git checkout <sha>~ -- luna_pinyin.schema.yaml
```

---

## 更新策略 / Keeping upstream in sync

本仓库**不**用 plum（東風破）覆盖安装，配置以本仓库为准。要跟进上游时：

```bash
# 例：只取虎码官方码表的更新，人工比对后合并
git remote add huma-upstream https://github.com/humatiger/huma.git
git fetch huma-upstream
git diff --stat HEAD huma-upstream/main -- '*.dict.yaml' 'tiger.schema.yaml'
```

大词典在 LFS 里，`git diff` 只比指针 —— 真要逐字比对得先 `git lfs pull` 拿内容。

## 12. 键盘型方案（本仓库自有，参考了社区思路）

三个 `*_mnemonic` / `latin_ext` 方案由本仓库的 `tools/keyboards/gen_keyboards.py` 生成，
是**原创实现**；但码位设计参考了下列项目，特此注明：

| 项目 | 借鉴了什么 | 许可 |
|------|-----------|------|
| [洋蔥 Onion_Rime_Files](https://github.com/oniondelta/Onion_Rime_Files) 的 `greek` / `cyrillic` | 希腊语助记码位（`h`=η `q`=θ `j`=ξ `u`=ψ `w`=ω）、`;` 作分组前缀的思路 | 上游未声明明确许可 |
| [AlephAlpha 的 `jcuken` gist](https://gist.github.com/AlephAlpha/0f2c1286a69b5f1d15daf95b11d2f8a4) | 「用 Rime 直接出西里尔」的可行性验证（用 punctuator 替换键位） | 未声明 |
| [lingrottin/tienyu_rus](https://github.com/lingrottin/tienyu_rus) | 拉丁→西里尔的助记映射表（本仓库改成了单键即时上屏） | MIT |
| [biopolyhedron/rime-latin-international](https://github.com/biopolyhedron/rime-latin-international) | `;` + 基字母 + 附标键的整体编码范式 | 未声明（作者保留版权） |
| [Unicode Character Database](https://www.unicode.org/ucd/) | 附标字母的分解数据（生成器用 `unicodedata` 推导码位） | Unicode License |

差异说明：上述项目多为「词库型」（要按空格确认、可选候选），本仓库三个方案是
**单键即时上屏的键盘型**，靠 `speller/auto_select` + 前缀无歧义码实现，
因此码表更小（俄 64 / 希 68 / 拉丁 505 条）且不需要词库。