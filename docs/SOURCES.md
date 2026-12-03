# 上游来源与许可 / Upstream sources and licences

本仓库是**配置层**：目录结构、lua 脚本、自定义 patch 由我维护。
下面每个方案与词典都来自上游项目，版权归原作者，按各自条款再分发。
表中「本仓库文件」只列实际存在于根目录的文件；标 ⚠ 的是我按上游补齐或改写过的。

## 1. 中文 · 形码（虎码）

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 虎码官方 | [humatiger/huma](https://github.com/humatiger/huma) · [gitee 镜像](https://gitee.com/ywxt/rime-huma) | `tiger.schema.yaml` `tiger.dict.yaml` `tiger.extended.dict.yaml` |
| 虎碼（三重註解、字集切換、雙重反查） | [ywxt/rime-huma](https://github.com/ywxt/rime-huma) | `huma_trad.schema.yaml` `huma.char/phrase/short/short.extended/short.phrase/short.punct/extended/spelling_pseudo.dict.yaml` `huma.symbols.yaml` `tigress*` ⚠ |
| 整合包（本目录大部分文件的实际出处） | [rwerplus/rime](https://github.com/rwerplus/rime) · [fcxxxz/rime-tiger](https://github.com/fcxxxz/rime-tiger) | `tiger.schema.yaml` `tigress.schema.yaml` `tigress_ci.dict.yaml` `tigress_simp_ci.dict.yaml` `core2022.*` `PY_c.*` `easy_english.*` `default.custom.yaml` 的结构 |

> `tiger.schema.yaml` 的 `schema:` 块（`author: [{}]`、dependencies 三条、version 0.9）与
> [rwerplus/rime](https://github.com/rwerplus/rime) 逐字一致，所以整合包是该文件最可能的直接来源；
> 码表内容仍归虎码官方项目。`tigress`（官方词库）同理。

**许可**：虎码码表由虎码项目发布，未随文件附带明确的 OSI 许可声明。
仅个人使用无碍；**再分发或商用前请找上游确认**。

## 2. 中文 · 拼音与英文

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 朙月拼音 | [rime/rime-luna-pinyin](https://github.com/rime/rime-luna-pinyin) | `luna_pinyin.schema.yaml` `luna_pinyin.dict.yaml` `luna_pinyin_simp/_tw/_fluency` `luna_quanpin` |
| 地球拼音 | [rime/rime-terra-pinyin](https://github.com/rime/rime-terra-pinyin) | `terra_pinyin.schema.yaml` `terra_pinyin.dict.yaml` `terra_pinyin.extended.dict.yaml` ⚠（我写的派生词典，见下） |
| 五筆畫 | [rime/rime-stroke](https://github.com/rime/rime-stroke) | `stroke.schema.yaml` `stroke.dict.yaml` |
| Easy English | [BlindingDark/rime-easy-en](https://github.com/BlindingDark/rime-easy-en) · [ufo169/rime-easy_english](https://github.com/ufo169/rime-easy_english) | `easy_english.schema.yaml` `easy_english.dict.yaml` |
| 注音 | [rime/rime-bopomofo](https://github.com/rime/rime-bopomofo) | `bopomofo.schema.yaml` `bopomofo_tw` `bopomofo_express` |
| 倉頡五代 | [rime/rime-cangjie](https://github.com/rime/rime-cangjie) | `cangjie5.schema.yaml` `cangjie5.dict.yaml` `cangjie5_express` |

⚠ **`terra_pinyin.extended.dict.yaml`** 不是上游文件，是我为了补
`japanese.schema.yaml` 里 `putonghua_to_kanji_lookup` 的依赖而写的 5 行派生词典
（`import_tables: [terra_pinyin]`）。上游 rime-terra-pinyin 只发布 `terra_pinyin`，
所以任何直接搬 japanese 方案的人都会遇到这个缺文件。

`luna_pinyin.dict.yaml` 的数据源头在文件头注释里列出：CC-CEDICT、Android PinyinIME、
新酷音、OpenCC、萌典等，按其原始许可（多为 CC BY-SA 3.0）使用。

## 3. 粵語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 粵拼 | [rime/rime-cantonese](https://github.com/rime/rime-cantonese) · [CanCLID/rime-cantonese-upstream](https://github.com/CanCLID/rime-cantonese-upstream) | `jyut6ping3.schema.yaml` `jyut6ping3.chars/words/phrase/lettered/maps.dict.yaml` `jyut6ping3_ipa` |
| 粵語兩分 | [ayaka14732/liangfen](https://github.com/ayaka14732/liangfen) | `loengfan.schema.yaml` `loengfan.dict.yaml` |
| 粵語符号补丁 | 亶父 `tanxpyox@gmail.com`（随 rime-cantonese 分发） | `symbols_cantonese.yaml` |

**许可**：rime-cantonese 为 **CC BY-SA 4.0**；词表另引 LSHK Jyutping Word List、words.hk、
开放粤语词典、CC-Canto，各有条款（见各 `*.dict.yaml` 文件头）。

## 4. 韓語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 한글（谚文罗马字布键） | [rime-aca/rime-hangyl](https://github.com/rime-aca/rime-hangyl) | `hangyl.schema.yaml` `hangyl.dict.yaml` `hangyl_hanja.*` |
| 訓民正音形码 | [rime/rime-hangeul](https://github.com/rime/rime-hangeul) | `hangeul.schema.yaml` `hangeul.dict.yaml` `hangeul.extended.dict.yaml` `hangeul2set.*` |
| 韩语扩充词表 | 随 hangeul 分发 | `phrases.kr_more.dict.yaml` `hangeul_phrase.txt` `hangeul2set_phrase.txt` |

**作者**：`hangyl` 由 Patrick `ipatrickmac@me.com` 与 雪齋 `lyc20041@gmail.com` 编写（见 schema 头）。

## 5. 日本語

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| rime-japanese | [gkovacs/rime-japanese](https://github.com/gkovacs/rime-japanese) · [DreamAfar/Rime-Japanese](https://github.com/DreamAfar/Rime-Japanese) | `japanese.schema.yaml` `japanese.dict.yaml` `japanese.kana.dict.yaml` |
| 作者 | ensigma96 `ensigma96@gmail.com`（schema 头标 `v0.2`） | — |
| 词表 · mozc | [google/mozc](https://github.com/google/mozc) | `japanese.mozc.dict.yaml` |
| 词表 · JMdict | [EDRDG / JMdict](https://www.edrdg.org/jmdict/j_jmdict.html) | `japanese.jmdict.dict.yaml` |

**许可**：
* **JMdict** © Electronic Dictionary Research and Development Group，
  按 [EDRDG 许可](https://www.edrdg.org/edrdg/licence.html)（CC BY-SA 风格）使用，**必须保留署名**。
* **mozc** 词表源自 Google mozc（Apache-2.0 代码库；词典数据部分来自 OSS 词表，条款以 mozc 仓库为准）。
* 喃字反查所用 `hannomPS` 词典**上游整合包即缺**，本仓库也没有 —— 见 README §6。

## 6. 中古漢語 / 域外方音

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| 中古漢語（切韻音系）全拼+三拼 | [rime/rime-middle-chinese](https://github.com/rime/rime-middle-chinese) · [biopolyhedron/rime-middle-chinese](https://github.com/biopolyhedron/rime-middle-chinese) | `zyenpheng.*` `sampheng.schema.yaml` `triungkoxsampheng.schema.yaml` |
| 非普通話漢語方案全集 | [laubonghaudoi/Chinese_Rime](https://github.com/laubonghaudoi/Chinese_Rime) | `tiingkin.schema.yaml` `tiingkin.dict.yaml`（𡦂喃㗂京中國） |

**作者**：中古漢語系列由 Polyhedron 制作（`sampheng` 键盘图另见其旧 code.google.com 项目页）。

## 7. APL

| 上游 | 链接 | 本仓库文件 |
|------|------|-----------|
| rime-apl | [mg-zsyo/rime-apl](https://github.com/mg-zsyo/rime-apl) | `apl.schema.yaml` `apl_boot.schema.yaml` `apl.dict.yaml` `alphabet.dict.yaml` |
| 字体 | [Dyalog APL385 Unicode](https://www.dyalog.com/apl-font-keyboard.htm) | —（需自行安装） |
| 数据参考 | [aplcart.info](https://aplcart.info/) · [aplwiki.com](https://aplwiki.com/) · [Dyalog 文档](https://help.dyalog.com/18.0/) | `apl.dict.yaml` |

**作者**：zmg `moonpostman3@gmail.com`。`apl_boot` 只为生成 `apl` 所需 prism，不可直接打字。

## 8. 通用组件

| 组件 | 上游 | 本仓库文件 |
|------|------|-----------|
| 标点 | [rime/rime-prelude](https://github.com/rime/rime-prelude) | `punctuation.yaml` `key_bindings.yaml` `symbols.yaml` |
| 繁简 / 转写映射 | [BYVoid/OpenCC](https://github.com/BYVoid/OpenCC) | `opencc/*.txt`（`*.ocd` 由部署生成，不入库） |
| 双拼反查模板 | [lotem 的朙月拼音模糊音模板](https://gist.github.com/lotem/2320943) | `pinyin.yaml` `zhuyin.yaml`（当前无方案引用，备用） |
| 语言模型相关 | rime-lmdg 系列八股文 `.gram` | **已删除**（无引用，见 README §7） |
| Lua 工具 | 随整合包分发，作者见各文件头 | `rime.lua` `lua/*.lua` |

`lua/shijian2.lua`（高级时间）、`lua/charset_comment_filter.lua`、`lua/core2022_filter.lua` 等
均来自虎码整合包生态；`lua/dz_ci_filter.lua` 上游自述「有问题，别用」，仓库里保留但未加载。

## 9. 本仓库自有内容

以下由我编写／改写。**本仓库不另设整体 LICENSE**：因为仓库主体是上游数据，
统一挂一个许可证会对上游条款造成误述；自有部分按 MIT 使用即可。

* `README.md`、`docs/SOURCES.md`、`.gitignore`、`.gitattributes`
* `terra_pinyin.extended.dict.yaml`（5 行派生词典，补 japanese 依赖）
* `default.custom.yaml` / `weasel.custom.yaml` 的 patch 内容
* 后续对方案的裁剪与每语言 `*.custom.yaml`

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
