# rime-inputs

我的 [Rime / 中州韻](https://rime.im) 用户目录：一套自己维护、按语言拆分的输入方案集。
主力环境是 Windows + [Weasel](https://github.com/rime/weasel)，同一份目录也会被软链到
macOS 的 `~/Library/Rime` 和 Linux 的 `~/.local/share/fcitx5/rime`。

* 这个目录**就是** Rime 的「用户文件夹」，clone 下来即可直接用，没有构建步骤。
* 只发布**配置与方案**：`build/`、`*.userdb/`、`user.yaml`、`installation.yaml` 属于机器本地状态，不入库。
* 体积较大的词典交给 **Git LFS**（列表见 [体积与 LFS](#体积与-lfs)）。

> **English** — My personal Rime (input method engine) user directory: per-language schemas I maintain
> myself — 虎码 Tiger (Chinese shape code), 한글 hangyl (Korean), 日本語 (Japanese), APL symbols, plus
> 拼音++ pinyin for reverse lookup. Clone it into Rime's user directory, deploy, done. Large
> dictionaries live in Git LFS. Upstream credits and licences: [docs/SOURCES.md](docs/SOURCES.md).

---

## 1. 当前启用的方案

启用的方案由 `default.custom.yaml` 的 `schema_list` 决定，运行时用 `Ctrl+```（或 Weasel 托盘菜单）切换。

| # | 方案 | `schema_id` | 编码方式 | 反查与辅助 |
|---|------|--------------|----------|------------|
| 1 | 한글 ₀.₉₃ | `hangyl` | 谚文字母按罗马字母布键：`ㄱg ㄴn ㄷd ㄹlr ㅁm ㅂbv ㅅs ㅇqx` | 汉字反查用 `hangyl_hanja` |
| 2 | 日本語 v0.2 | `japanese` | かな罗马字，`'` 分音节，`-`→`ー` | `` ` `` + 拼音 → 汉字（词典已补，prism 待修）；`` ` ``H 笔画；`` ` ``K 韩语汉字；`` ` ``V 喃字（词典缺失）——三条都见 §6 |
| 3 | 虎码官方单字 | `tiger` | 4 码定长形码，`;` 引导串自动上屏；默认**西文**状态 | ` ` + 拼音反查（词典 `PY_c`）、`core2022` 字集过滤、`easy_english` 临时英文 |
| 4 | APL Boot | `apl_boot` | — | 只为生成 `apl` 需要的 prism，平时不用选它 |
| 5 | APL | `apl` | APL 符号直出，仅需 ASCII 键位 | 需安装 `APL385 Unicode` 字体（[Dyalog](https://www.dyalog.com/apl-font-keyboard.htm)） |

`tiger` 额外挂了几个 Lua 小工具（见 `lua/`、`rime.lua`）：数字转大写、简易计算器、高级时间、
Unicode 编码提示、字符集分区提示、常用字集过滤。

> 虎码的**反查是真的能用**：`tiger.schema.yaml` 里 `reverse_lookup` 指向 `PY_c`，
> 前缀是反引号 `` ` ``，即先敲 ` ` ` 再敲拼音。所以 `PY_c` 与 `core2022` 是 `tiger` 的
> **运行期依赖**，不能为了「只要形码、不要词库」而删掉它们。

## 2. 仓库内还有、但当前没有启用的方案

都留在目录里，随时可以加进 `schema_list`；下一轮会按语言逐个裁剪（见 §7）。

| 语言 / 用途 | 方案（`schema_id`） |
|-------------|----------------------|
| 中文 · 形码 | `tigress` 虎码官方词库、`huma_trad` 虎碼·繁、`cangjie5` / `cangjie5_express` 倉頡五代、`stroke` 五筆畫 |
| 中文 · 拼音 | `luna_pinyin` 及其变体 `luna_pinyin_simp` / `_tw` / `_fluency` / `luna_quanpin`、`terra_pinyin` 地球拼音、`PY_c` 拼音++、`easy_english` 英语词库 |
| 中文 · 注音 | `bopomofo` / `bopomofo_tw` / `bopomofo_express` |
| 粵語 | `jyut6ping3` / `jyut6ping3_ipa`、`loengfan` 粵語兩分 |
| 韓語 | `hangeul`、`hangeul2set`、`hangyl_hanja` |
| 中古漢語 / 域外 | `sampheng`、`triungkoxsampheng`、`zyenpheng`、`tiingkin`（𡦂喃） |
| 内部工具 | `core2022`（字集过滤伪方案）、`huma_spelling_pseudo`（虎碼僞方案） |

后两个名字里带「僞方案／勿用」的是**辅助方案**：本身不能直接打字，只为给别的方案生成
`build/*.reverse.bin` 之类的查表数据，别加进 `schema_list`。

## 3. 安装

前置：Rime 前端（Windows [Weasel](https://github.com/rime/weasel) / macOS
[Squirrel](https://github.com/rime/squirrel) / Linux `fcitx5-rime`）+ `git` + `git-lfs`。

```powershell
# Windows
git lfs install
git clone https://github.com/Pilrymage/rime-inputs.git "$HOME\.config\rime"
# 让 Rime 前端把用户目录指向它（符号链接；需要开发者模式或管理员）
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

**重新部署**：Weasel 托盘 →「重新部署」；或命令行
`& "$env:ProgramFiles\Rime\weasel-0.17.4\WeaselDeployer.exe" /deploy`。改完任何 YAML 都要重新部署一次。

## 4. 目录结构

```
.
├── default.custom.yaml      # 方案列表、页面大小（patch 入口）
├── weasel.custom.yaml       # Weasel 外观：配色 aqua
├── *.schema.yaml            # 方案定义
├── *.dict.yaml              # 词典（大文件在 LFS）
├── terra_pinyin.extended.dict.yaml   # 派生词典（import terra_pinyin），供日本語的普通话反查
├── terra_pinyin.extended.schema.yaml # 配套伪方案，只为编译上面那本词典
├── rime.lua + lua/          # Lua 过滤器／翻译器
├── opencc/                  # 繁简、转写、emoji 映射表（.txt 为源，.ocd 由部署生成）
├── punctuation.yaml         # 标点预设（punctuator 的 full_shape / half_shape）
├── symbols.yaml             # 符号预设（import_preset: default / symbols）
├── symbols_cantonese.yaml   # 粵語符号补丁（jyut6ping3 用）
├── key_bindings.yaml        # 键位预设
├── pinyin.yaml zhuyin.yaml grammar.yaml emoji_suggestion.yaml  # 备用模板，当前无方案引用
└── docs/SOURCES.md          # 上游来源与许可
```

`build/` 与 `*.userdb/` 部署后自动生成，已被忽略。

## 5. 定制方式

本仓库是配置的**单一真相**，不走 plum（東風破）覆盖安装，改就直接改：

* **小改动**：写在 `<方案>.custom.yaml` 里的 `patch:`，不动上游 `*.schema.yaml`。例如

  ```yaml
  # tiger.custom.yaml
  patch:
    menu/page_size: 9
  ```

* **换配色**：编辑 `weasel.custom.yaml` 的 `style/color_scheme`。
* **加减方案**：编辑 `default.custom.yaml` 的 `schema_list`，然后重新部署。
* **加新语言**：放 `<name>.schema.yaml` + `<name>.dict.yaml`，再进 `schema_list`；
  `docs/SOURCES.md` 里登记上游与许可。

## 6. 已知问题

1. **日本語的喃字反查（` `V）没有词典。** `japanese.schema.yaml` 引用了 `hannomPS`，但目录里只有
   `hannomPS.userdb`，没有 `hannomPS.dict.yaml`（上游整合包缺文件）。部署不报错，只是该反查面板为空，
   日文输入本体不受影响。
2. **日本語普通话反查（` ` + 拼音）。** 上游把 `dependencies` 与 `dictionary` 都写成了
   `terra_pinyin.extended`，而 rime-terra-pinyin 只发布 `terra_pinyin`，所以直接搬过来会缺文件。
   本仓库补了两样东西把它补齐：`terra_pinyin.extended.dict.yaml`（5 行派生词典）
   + `terra_pinyin.extended.schema.yaml`（伪方案，只负责编译）。部署日志里
   `dictionary 'terra_pinyin.extended' is ready` 即表示生效，`missing input schema` 警告随之消失。
3. **同一反查的 prism 仍缺。** `putonghua_to_kanji_lookup` 写死了 `prism: td_pinyin_flypy`
   （rime-terra-pinyin 的「地球双拼·小鹤」系列），本目录没有它，所以按双拼编码输入的切分
   未必对得上；**该反查目前只算「数据到位、编码映射未通」**。两条修法：补 `td_pinyin_flypy`
   的 prism 源，或把 lookup 的 `dictionary` 改成已验证可用的 `PY_c`（`tiger` 用的那套）。
4. `tigress`、`huma_trad` 等未启用方案的词典仍在库里，占体积但不加载。

## 7. 路线图

* [x] 清掉无引用的死文件（八股文语言模型 `essay*.txt`、`*.gram`、`PY_c.txt`）与 `build/`
* [ ] 按语言裁方案：只保留实际使用的方案与其依赖，去掉 28 个闲置方案
* [ ] 补 `hannomPS` 喃字词典，恢复日本語的 ` `V 反查
* [ ] 给 `putonghua_to_kanji_lookup` 补 `td_pinyin_flypy` prism，或改指 `PY_c`
* [ ] 每门语言各自的 `*.custom.yaml`（页大小、配色、开关默认值）

## 8. 体积与 LFS

仓库工作区约 118 MB（不含 `build/`），其中 112 MB 是词典；`build/` 部署后另外生成约 205 MB，可随时删。

以下文件由 **Git LFS** 托管（`.gitattributes`，阈值 1 MiB）：`japanese.mozc`、`PY_c`、
`easy_english`、`japanese.jmdict`、`jyut6ping3.phrase`、`phrases.kr_more`、`tigress_ci`、
`hangyl`、`jyut6ping3.words`、`huma_spelling_pseudo`、`stroke`、`huma.phrase`、`terra_pinyin`、
`loengfan`、`tiger`、`tigress`、`huma.char`（均为 `*.dict.yaml`）。

没装 `git-lfs` 就克隆，会拿到指针文件（几十字节的 `version https://git-lfs...`），部署时词典为空 ——
先 `git lfs install` 再 clone，或者 `git lfs pull`。

## 9. 上游与许可

各方案／词典的上游仓库、作者与许可条款见 **[docs/SOURCES.md](docs/SOURCES.md)**。
简而言之：这里的配置层（自定义 patch、Lua、目录结构）由我维护；各方案与词典版权归各自上游，
其中 `japanese.mozc`（Google mozc）、`japanese.jmdict`（EDRDG / JMdict）、`terra_pinyin`、
`jyut6ping3.*`（CanCLID / CC BY-SA）等数据带有各自的再分发条款，商用或二次分发前请先读原文。
