# -*- coding: utf-8 -*-
"""content.py から 日本語版・英語版の Word（.docx）を作る。
使い方: python -I make_docx.py  → dl/ancient-china-exam-ja.docx / -en.docx
スマホの Word・Google ドキュメント・Pages で開いて、直したり印刷したりできる。
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402

BRAND = RGBColor(0x1F, 0x4E, 0x6B)
MUTED = RGBColor(0x64, 0x6B, 0x78)
SOFT = "EEF3F6"

TOKEN = re.compile(r"(\*\*.+?\*\*|\*.+?\*|\[\[.+?\]\]|<b>.+?</b>|<i>.+?</i>)")


def set_fonts(run, ja: bool, latin: str | None = None, east: str | None = None):
    latin = latin or ("BIZ UDPGothic" if ja else "Georgia")
    east = east or ("BIZ UDPGothic" if ja else "Yu Gothic")
    run.font.name = latin
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), latin)
    rfonts.set(qn("w:hAnsi"), latin)
    rfonts.set(qn("w:eastAsia"), east)


def add_rich(par, text: str, ja: bool, size=None, color=None):
    """**太字** *斜体* [[中文]] <b> <i> を run に分けて入れる。"""
    for part in TOKEN.split(text):
        if not part:
            continue
        bold = italic = zh = False
        if part.startswith("**") and part.endswith("**"):
            part, bold = part[2:-2], True
        elif part.startswith("<b>"):
            part, bold = part[3:-4], True
        elif part.startswith("<i>"):
            part, italic = part[3:-4], True
        elif part.startswith("[[") and part.endswith("]]"):
            part, zh = part[2:-2], True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            part, italic = part[1:-1], True
        r = par.add_run(part)
        r.bold = bold or None
        r.italic = italic or None
        if zh:
            set_fonts(r, ja, latin="Microsoft YaHei", east="Microsoft YaHei")
        else:
            set_fonts(r, ja)
        if size:
            r.font.size = Pt(size)
        if color is not None:
            r.font.color.rgb = color
    return par


def shade(cell, hex_fill):
    tcpr = cell._element.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcpr.append(shd)


def table(doc, head, rows, ja, size=8.5):
    t = doc.add_table(rows=1, cols=len(head))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(head):
        c = t.rows[0].cells[i]
        c.text = ""
        add_rich(c.paragraphs[0], h, ja, size=size, color=BRAND).runs and None
        for r in c.paragraphs[0].runs:
            r.bold = True
        shade(c, SOFT)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            add_rich(cells[i].paragraphs[0], v, ja, size=size)
    doc.add_paragraph()
    return t


def build(lang: str) -> Path:
    ja = lang == "ja"
    L = (lambda a, b: a if ja else b)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Mm(15))

    normal = doc.styles["Normal"]
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(2)
    normal.paragraph_format.line_spacing = 1.2
    for name in ("Normal", "Heading 1", "Heading 2", "Heading 3", "Title"):
        st = doc.styles[name]
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.append(rf)
        f = "BIZ UDPGothic" if ja else ("Georgia" if name == "Normal" else "Bahnschrift")
        for k in ("w:ascii", "w:hAnsi"):
            rf.set(qn(k), f)
        rf.set(qn("w:eastAsia"), "BIZ UDPGothic" if ja else "Yu Gothic")
        for k in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme"):
            if rf.get(qn(k)) is not None:
                del rf.attrib[qn(k)]
        if name != "Normal":
            st.font.color.rgb = BRAND

    # 表紙
    h = doc.add_heading(level=0)
    add_rich(h, L(C.TITLE_JA, C.TITLE_EN), ja, size=20, color=BRAND)
    add_rich(doc.add_paragraph(), L(C.SCOPE_JA, C.SCOPE_EN), ja, size=11)
    add_rich(doc.add_paragraph(), L("南京大学 中国古代史（Chinese History）・試験日 2026-12-22（火）・問題は英語",
                                    "Nanjing University, Chinese History · Exam: Tue 22 Dec 2026"), ja, size=9, color=MUTED)

    secs = [L("英語の答え方と便利な言い回し", "How to write the answer"),
            L("年表（神話〜907年）", "Master timeline"),
            L("週ごとの要点（Week 1〜12）", "Week-by-week key points"),
            L("比較表（思想・制度）", "Comparison tables"),
            L("予想問題と英語の答案例", "Likely questions & model answers"),
            L("用語集（中・ピンイン・英・日）", "Glossary"),
            L("人物一覧", "Key people")]

    def h1(i):
        p = doc.add_heading(level=1)
        add_rich(p, f"{i}  {secs[i - 1]}", ja, size=14, color=BRAND)

    # 1
    h1(1)
    for a, b in (C.FRAME_JA if ja else C.FRAME_EN):
        p = doc.add_paragraph()
        r = p.add_run(a + "：" if ja else a + ": ")
        r.bold = True
        r.font.color.rgb = BRAND
        set_fonts(r, ja)
        add_rich(p, b, ja)
    for e, j in C.PHRASES:
        p = doc.add_paragraph(style="List Bullet")
        add_rich(p, f"*{e}*", ja)
        if ja:
            add_rich(p, f"　{j}", ja, color=MUTED, size=9)

    # 2
    h1(2)
    table(doc, L(["時代", "年代", "主な出来事"], ["Period", "Dates", "Key events"]),
          [(L(pj, pe), yr, L(ej, ee)) for pj, pe, yr, ej, ee in C.TIMELINE], ja)

    # 3
    doc.add_page_break()
    h1(3)
    for w in C.WEEKS:
        p = doc.add_heading(level=2)
        add_rich(p, f"W{w['no']}  " + (w["ja"] if ja else w["en"]), ja, size=12, color=BRAND)
        if ja:
            add_rich(doc.add_paragraph(), w["en"], ja, size=8.5, color=MUTED)
        for a, b in w["points"]:
            add_rich(doc.add_paragraph(style="List Bullet"), L(a, b), ja)
        hj, he = w["hook"]
        p = doc.add_paragraph()
        r = p.add_run(L("試験でこう聞かれたら：", "If asked: "))
        r.bold = True
        r.font.color.rgb = BRAND
        set_fonts(r, ja)
        add_rich(p, L(hj, he), ja)
        p.paragraph_format.left_indent = Mm(4)

    # 4
    h1(4)
    add_rich(doc.add_heading(level=2), L("諸子百家の比較", "The four main schools"), ja, size=12, color=BRAND)
    table(doc, L(C.SCHOOLS_HEAD_JA, C.SCHOOLS_HEAD_EN), [[L(a, b) for a, b in row] for row in C.SCHOOLS], ja, size=8)
    add_rich(doc.add_heading(level=2), L("制度の移り変わり（地方・土地・税・兵・登用）", "How institutions changed"), ja, size=12, color=BRAND)
    table(doc, L(C.SYSTEMS_HEAD_JA, C.SYSTEMS_HEAD_EN), [[L(a, b) for a, b in row] for row in C.SYSTEMS], ja, size=8)

    # 5
    h1(5)
    for i, q in enumerate(C.ESSAYS, 1):
        p = doc.add_heading(level=3)
        add_rich(p, f"Q{i}  {q['q_en']}", ja, size=11, color=BRAND)
        if ja:
            add_rich(doc.add_paragraph(), q["q_ja"], ja, size=9, color=MUTED)
        p = doc.add_paragraph()
        for r_ in add_rich(p, q["a_en"], ja).runs:
            set_fonts(r_, ja, latin="Georgia")
        if ja:
            p = doc.add_paragraph()
            add_rich(p, q["a_ja"], ja, size=9, color=RGBColor(0x3A, 0x40, 0x4C))
            p.paragraph_format.left_indent = Mm(4)

    # 6
    h1(6)
    if ja:
        table(doc, ["中国語", "ピンイン", "英語", "日本語"], [(f"[[{zh}]]", py, en, jp) for zh, py, en, jp in C.GLOSSARY], ja)
    else:
        table(doc, ["Chinese", "Pinyin", "English"], [(f"[[{zh}]]", py, en) for zh, py, en, jp in C.GLOSSARY], ja)

    # 7
    h1(7)
    table(doc, L(["人物", "ピンイン", "年代", "ひとこと"], ["Name", "Pinyin", "Dates", "Who"]),
          [(f"[[{zh}]]", py, yr, L(jp, en)) for zh, py, yr, en, jp in C.PEOPLE], ja)

    out = HERE / "dl" / f"ancient-china-exam-{lang}.docx"
    out.parent.mkdir(exist_ok=True)
    doc.save(out)
    return out


if __name__ == "__main__":
    for lang in ("ja", "en"):
        print("wrote", build(lang))
