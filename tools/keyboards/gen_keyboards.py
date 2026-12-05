#!/usr/bin/env python3
"""生成三个「键盘型」Rime 方案：俄语助记 / 希腊助记 / 拉丁扩展附标。

设计约束（重要，改之前先读）
--------------------------
这些方案是「键盘」而不是「输入法」：**一键一个字，按下即上屏**，不按空格。
这依赖 `speller/auto_select: true`，而 auto_select 只在**编码无歧义**时触发
（某一码是另一码的严格前缀时，Rime 会等你继续打）。所以编码必须分组设计：

    拉丁字母 a–z        单键            → 立即上屏
    `;` + 码            第二层           → 稀用字母（俄语 ё/ы/э/ю/я/щ/ч、希腊 ς、
                                          拉丁附标 ás 的 ;a'）
    `;;` + 码           第三层           → 叠附标（越南语 Ấ = A+circumflex+acute）

`;` 本身、`;a` 这样的半成品都不建条目，所以不会提前上屏；两层前缀互不为前缀，
保证常用字符都是叶子节点。唯一例外是拉丁扩展里的叠附标，被隔离到 `;;` 层。

用法：python tools/keyboards/gen_keyboards.py   （仓库根目录执行，幂等）
"""

from __future__ import annotations

import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# --------------------------------------------------------------------------
# 1. 俄语助记（фонетическая раскладка，仿 Windows「助记键」俄语键盘）
# --------------------------------------------------------------------------
# 单键层：26 个拉丁键 → 26 个西里尔字母，一键一字
RUSSIAN_SINGLE = {
    "a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "e": "е",
    "j": "ж", "z": "з", "i": "и", "y": "й", "k": "к", "l": "л",
    "m": "м", "n": "н", "o": "о", "p": "п", "r": "р", "s": "с",
    "t": "т", "u": "у", "f": "ф", "h": "х", "w": "ш", "'": "ь",
    '"': "ъ",
}
# `;` 层：26 键放不下的 7 个字母 + 双字母音
RUSSIAN_EXTRA = {
    ";e": "ё",   # yo
    ";c": "ч",   # ch（ц 占了 c）
    ";x": "щ",   # shch
    ";y": "ы",   # yery
    ";q": "э",   # e-oborotnoye
    ";u": "ю",   # yu
    ";a": "я",   # ya
}

# --------------------------------------------------------------------------
# 2. 希腊语助记（ελληνικό πληκτρολόγιο）
# --------------------------------------------------------------------------
# 24 个字母全部单键，一键一字
GREEK_SINGLE = {
    "a": "α", "b": "β", "g": "γ", "d": "δ", "e": "ε", "z": "ζ",
    "h": "η", "q": "θ", "i": "ι", "k": "κ", "l": "λ", "m": "μ",
    "n": "ν", "j": "ξ", "o": "ο", "p": "π", "r": "ρ", "s": "σ",
    "t": "τ", "y": "υ", "f": "φ", "x": "χ", "u": "ψ", "w": "ω",
}
GREEK_EXTRA = {
    ";s": "ς",   # 词尾 sigma
}
# `;` + 元音 + `'` = tonos（单调拼写）；`;` + 元音 + `"` = 分音符
GREEK_ACCENT = {
    ";a'": "ά", ";e'": "έ", ";h'": "ή", ";i'": "ί",
    ";o'": "ό", ";y'": "ύ", ";w'": "ώ",
    ";i\"": "ϊ", ";y\"": "ϋ",
}

# --------------------------------------------------------------------------
# 3. 拉丁扩展附标（西欧 / 北欧 / 中欧 / 波罗的 / 土耳其 / 越南）
# --------------------------------------------------------------------------
MARK_KEYS = {
    "ACUTE ACCENT": "'",
    "GRAVE ACCENT": "`",
    "CIRCUMFLEX ACCENT": "^",
    "TILDE": "~",
    "DIAERESIS": "\"",
    "RING ABOVE": "o",
    "CEDILLA": ",",
    "MACRON": "-",
    "DOT ABOVE": ".",
    "BREVE": "u",
    "CARON": "v",
    "STROKE": "/",
    "OGONEK": "k",
    "DOUBLE ACUTE ACCENT": "=",
    "COMMA BELOW": "b",
    "DOT BELOW": "d",
    "HOOK ABOVE": "h",
    "HORN": "+",
}
# 只用字母 + 附标键之外的键做附标，避免和 `;`/`;;` 分组前缀打架
LATIN_RANGES = (
    (0x00C0, 0x024F),   # Latin-1 Supplement（字母部分）+ Latin Extended-A/B
    (0x1E00, 0x1EFF),   # Latin Extended Additional（越南语等叠附标）
)
# 有 157 个拉丁字母**没有规范分解**（NFD 不拆），Unicode 推导拿不到它们。
# 这里手工补齐欧洲语言真正会用到的那一批；其余是音标/点击音/古文字，不补。
MANUAL_LATIN = {
    "æ": ";ae", "Æ": ";AE",      # 丹麦/挪威/冰岛
    "ø": ";o/", "Ø": ";O/",      # 丹麦/挪威
    "đ": ";d/", "Đ": ";D/",      # 越南/克罗地亚
    "ł": ";l/", "Ł": ";L/",      # 波兰
    "ħ": ";h/", "Ħ": ";H/",      # 马耳他
    "ŧ": ";t/", "Ŧ": ";T/",      # 北萨米
    "þ": ";th", "Þ": ";TH",      # 冰岛
    "ð": ";dh", "Ð": ";DH",      # 冰岛/法罗
    "ß": ";ss", "ẞ": ";SS",      # 德语
    "œ": ";oe", "Œ": ";OE",      # 法语
    "ı": ";i,", "İ": ";I,",      # 土耳其（无点 i / 有点 I）；不能占 ;i. 那是 ị
    "ŋ": ";ng", "Ŋ": ";NG",      # 萨米/非洲
    "ĸ": ";k.",                  # 格陵兰
    "ĳ": ";ij", "Ĳ": ";IJ",      # 荷兰
    "ŉ": ";'n",                  # 南非荷兰语
    "ſ": ";s-" ,                 # 长 s（古籍）；不能占 ;s. 那是 ṡ
}
# 会被当作「直接透传」的单字符。刻意不含 - . , / = + ~ ^ ` " 这些标点键：
# 它们在 latin_ext 里是附标键，若同时是完整码就会被 auto_select 吞掉，打不出标点。
PASSTHROUGH = ["'"]


def latin_ext_entries() -> list[tuple[str, str]]:
    """从 Unicode 数据推导「基字母 + 附标」码。叠附标落到 `;;` 层。"""
    out: list[tuple[str, str]] = []
    for lo, hi in LATIN_RANGES:
        for cp in range(lo, hi + 1):
            ch = chr(cp)
            if not ch.isalpha() or "LATIN" not in unicodedata.name(ch, ""):
                continue
            decomp = unicodedata.normalize("NFD", ch)
            if len(decomp) < 2:
                continue
            base = decomp[0]
            if not ("a" <= base.lower() <= "z"):
                continue
            keys = []
            ok = True
            for m in decomp[1:]:
                name = unicodedata.name(m, "").replace("COMBINING ", "")
                key = MARK_KEYS.get(name)
                if key is None:
                    ok = False
                    break
                keys.append(key)
            if not ok or not keys:
                continue
            prefix = ";" if len(keys) == 1 else ";;"
            out.append((ch, prefix + base + "".join(keys)))
    return out


# --------------------------------------------------------------------------
# 输出
# --------------------------------------------------------------------------
def pairs_from(single: dict[str, str], extra: dict[str, str]) -> list[tuple[str, str]]:
    """单键层 + 大写 + `;` 层。

    大写码不是简单地把码大写：若码里没有字母（如 ь 的 `'`、ъ 的 `"`），
    `.upper()` 不变化，会让小写和大写撞在同一码上。这种情况下大写改用 `;` 前缀。
    """
    out: list[tuple[str, str]] = []
    for code, letter in single.items():
        out.append((letter, code))
        upper_code = code.upper()
        if upper_code == code:          # `'` / `"` 这类无大小写的键
            upper_code = ";" + code
            if upper_code in single or upper_code in extra:
                raise ValueError(f"大写码冲突：{letter} -> {upper_code}")
        out.append((letter.upper(), upper_code))
    for code, letter in extra.items():
        out.append((letter, code))
        # ς 的大写就是 Σ，已由 σ 覆盖，不重复登记
        if letter.upper() == letter:
            continue
        upper = ";" + code[1:].upper()
        out.append((letter.upper(), upper))
    return out


def write_dict(path: Path, name: str, pairs: list[tuple[str, str]], header: str) -> None:
    seen: set[tuple[str, str]] = set()
    rows: list[tuple[str, str]] = []
    for text, code in pairs:
        if not text or not code or (text, code) in seen:
            continue
        seen.add((text, code))
        rows.append((text, code))
    lines = [
        "# Rime dictionary —— 由 tools/keyboards/gen_keyboards.py 生成，请改生成器",
        "# encoding: utf-8",
        header,
        "---",
        f"name: {name}",
        'version: "1.0"',
        "sort: original",
        "use_preset_vocabulary: false",
        "...",
        "",
    ]
    lines += [f"{t}\t{c}" for t, c in rows]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"  {path.name}: {len(rows)} 条")


def yaml_dq(s: str) -> str:
    """把任意字符串安全地放进 YAML 双引号标量里（alphabet 含 ' 和 " 的时候需要）。"""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_schema(path: Path, *, sid: str, name: str, desc: str, dict_name: str,
                 alphabet: str, menu_page: int = 5) -> None:
    path.write_text(f"""# Rime schema —— 由 tools/keyboards/gen_keyboards.py 生成，请改生成器
# encoding: utf-8

schema:
  schema_id: {sid}
  name: {name}
  version: "1.0"
  description: |
{desc}

switches:
  - name: ascii_mode
    reset: 0
    states: [ 開, 英 ]
  - name: ascii_punct
    reset: 1
    states: [ ，。, ,. ]

engine:
  processors:
    - ascii_composer
    - key_binder
    - speller
    - punctuator
    - selector
    - navigator
    - express_editor
  segmentors:
    - ascii_segmentor
    - abc_segmentor
    - punct_segmentor
    - fallback_segmentor
  translators:
    - punct_translator
    - table_translator

menu:
  page_size: {menu_page}

speller:
  # 单键即时上屏；`;` 为第二层、`;;` 为第三层分组，均不为完整码
  alphabet: {yaml_dq(alphabet)}
  delimiter: ""
  auto_select: true
  max_code_length: 5

translator:
  dictionary: {dict_name}
  enable_user_dict: false
  enable_completion: false
  enable_sentence: false
  initial_quality: 1

punctuator:
  import_preset: default

key_binder:
  import_preset: default

recognizer:
  import_preset: default
""", encoding="utf-8")
    print(f"  {path.name}")


RU_DESC = """    在英文布局上直接敲俄语（仿 Windows 助记键俄语键盘）：
      a=а b=б v=в g=г d=д e=е j=ж z=з i=и y=й k=к l=л m=м n=н o=о p=п
      r=р s=с t=т u=у f=ф h=х w=ш '=ь "=ъ
      ;e=ё ;c=ч ;x=щ ;y=ы ;q=э ;u=ю ;a=я
    Shift 出大写。每键即时上屏，不需要按空格确认。"""

GR_DESC = """    在英文布局上直接敲希腊语（助记式）：
      a=α b=β g=γ d=δ e=ε z=ζ h=η q=θ i=ι k=κ l=λ m=μ n=ν j=ξ o=ο p=π
      r=ρ s=σ t=τ y=υ f=φ x=χ u=ψ w=ω  ;s=ς
      重音：;a'=ά ;e'=έ ;h'=ή ;i'=ί ;o'=ό ;y'=ύ ;w'=ώ ；分音：;i"=ϊ ;y"=ϋ
    Shift 出大写。每键即时上屏。"""

LA_DESC = """    英文布局照常连打；附标用「`;` + 基字母 + 附标键」：
      ' 锐   ` 钝   ^ 抑扬   ~ 波浪   " 分音   o 上圈   , 下加符   - 长音
      . 上点  u 短音  v 抑扬符  / 斜线  k 反尾形  = 双锐  b 下逗  d 下点  h 上钩  + 角
    例：á=;a'  à=;a`  â=;a^  ã=;a~  ä=;a"  å=;ao  ç=;c,  ł=;l/  ş=;s,  ø=;o/
        đ=;d/  ő=;o=  ș=;s,  ạ=;ad  ả=;ah
    叠附标（越南语）用第三层：Ấ=;;a^'  ậ=;;ad^  ể=;;e^h
    覆盖 Latin-1、Latin Extended-A/B、Latin Extended Additional。"""


def main() -> None:
    print("生成俄语助记 · russian_mnemonic")
    ru = pairs_from(RUSSIAN_SINGLE, RUSSIAN_EXTRA)
    write_dict(ROOT / "russian_mnemonic.dict.yaml", "russian_mnemonic", ru,
               "# 拉丁 → 西里尔（助记式）：'=ь \"=ъ ;e=ё ;c=ч ;x=щ ;y=ы ;q=э ;u=ю ;a=я")
    write_schema(ROOT / "russian_mnemonic.schema.yaml", sid="russian_mnemonic",
                 name="Русский · 助记", desc=RU_DESC, dict_name="russian_mnemonic",
                 alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ;'\"")

    print("生成希腊语助记 · greek_mnemonic")
    gr = pairs_from(GREEK_SINGLE, GREEK_EXTRA)
    # 重音：小写 = `;` + 基字母 + 附加键；大写 = 同构但基字母大写（`;A'`）。
    # 不能把码尾再补一个 Shift 键，否则 `;a'` 会成为 `;a'"` 的前缀，auto_select 失效。
    for k, v in GREEK_ACCENT.items():
        gr.append((v, k))
        gr.append((v.upper(), ";" + k[1].upper() + k[2:]))
    write_dict(ROOT / "greek_mnemonic.dict.yaml", "greek_mnemonic", gr,
               "# 拉丁 → 希腊（助记式）：η=h θ=q ξ=j χ=x ψ=u ω=w；ς=;s；'=tonos，Shift 出大写")
    write_schema(ROOT / "greek_mnemonic.schema.yaml", sid="greek_mnemonic",
                 name="Ελληνικά · 助记", desc=GR_DESC, dict_name="greek_mnemonic",
                 alphabet="abdefghijklmnopqrstuwxyzABDEFGHIJKLMNOPQRSTUWXYZ;'\"",
                 menu_page=6)

    print("生成拉丁扩展 · latin_ext")
    latin = [(c, c) for c in "abcdefghijklmnopqrstuvwxyz"]
    latin += [(c.upper(), c.upper()) for c in "abcdefghijklmnopqrstuvwxyz"]
    latin += [(c, c) for c in PASSTHROUGH]
    latin += latin_ext_entries()
    latin += list(MANUAL_LATIN.items())
    write_dict(ROOT / "latin_ext.dict.yaml", "latin_ext", latin,
               "# 英文直输 + ;基字母附标；叠附标走 ;; 层（越南语）。例：;a'=á ;c,=ç ;o/=ø ;;a^'=Ấ")
    write_schema(ROOT / "latin_ext.schema.yaml", sid="latin_ext",
                 name="Latin · 欧洲附标", desc=LA_DESC, dict_name="latin_ext",
                 alphabet="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ;'\"`^~/=+-.",
                 menu_page=9)

    print("完成。")


if __name__ == "__main__":
    main()
