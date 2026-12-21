# -*- coding: utf-8 -*-
"""物語で読む教科書＋予想問題集（約90分）を作る。
使い方: python -I build_yosou.py
  → yosou.html（ウェブ版）→ html_to_pdf.py → stamp.py で 中国古代史_教科書と予想問題.pdf
  → dl/ancient-china-textbook.docx（Word 版）
中身: yosou_content.py（問題と答え）＋ yosou_story.py（章ごとの物語と問題の割り当て）
"""
import html
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import yosou_content as Y  # noqa: E402
import yosou_story as S  # noqa: E402
from build import md  # noqa: E402
import figs as F  # noqa: E402
import maps as M  # noqa: E402
import base64  # noqa: E402
import json  # noqa: E402

IMG = HERE / "img"
CREDITS = json.loads((IMG / "credits.json").read_text(encoding="utf-8"))

PDF_NAME = "中国古代史_教科書と予想問題.pdf"
TOOL = Path(r"C:\システム管理\_共通デザイン\html_to_pdf.py")
TITLE = "中国古代史 物語で読む教科書と予想問題"
SUB = "基礎知識を時代順の物語で読み、各章の終わりで英語の予想問題と模範解答を確かめる ― 約90分で読み切る版"

KINDS = [("terms", "A 用語説明", Y.TERMS), ("mcq", "B 選択", Y.MCQ), ("tf", "C 正誤", Y.TF),
         ("fill", "C 穴埋め", Y.FILL), ("short", "D 短い論述", Y.SHORT), ("essay", "E 長い論述", Y.ESSAY)]


def check_assignment():
    """全部の問題がどこかの章にちょうど1回ずつ入っているか。"""
    for key, _, items in KINDS:
        used = sorted(i for ch in S.CHAPTERS for i in ch[key])
        if used != list(range(len(items))):
            raise SystemExit(f"{key} の割り当てが合わない: {used}")


# ---- 読む時間の見積もり（日本語 450字/分・英語 110語/分・選択と正誤は1問15秒の考える時間）----
def strip(s):
    return re.sub(r"<[^>]+>|\*\*|\*|\[\[|\]\]", "", s)


def ja_chars(s):
    return len(re.findall(r"[\u3000-\u30ff\u3400-\u9fff\uff00-\uffef]", strip(s)))


def en_words(s):
    return len(re.findall(r"[A-Za-z][A-Za-z'’\-]*", strip(s)))


def chapter_texts(ch):
    t = list(ch["story"]) + [ch["bridge"]]
    for i in ch["terms"]:
        t += list(Y.TERMS[i])
    for i in ch["mcq"]:
        q, opts, a, ex = Y.MCQ[i]
        t += [q, " ".join(opts), ex]
    for i in ch["tf"]:
        t += list(Y.TF[i])
    for i in ch["fill"]:
        t += list(Y.FILL[i])
    for i in ch["short"]:
        t += list(Y.SHORT[i])
    for i in ch["essay"]:
        q, outline, ans, gist = Y.ESSAY[i]
        t += [q, ans, gist] + outline
    return t


def minutes(texts, n_think=0):
    ja = sum(ja_chars(x) for x in texts)
    en = sum(en_words(x) for x in texts)
    return ja / 450 + en / 110 + n_think * 0.25, ja, en


def intro_texts():
    t = list(Y.INTRO)
    for v in Y.VERBS:
        t += list(v)
    for f in Y.FORMATS:
        t += list(f)
    return t


CSS = r"""
/* Hallmark · macrostructure: Long Document（教科書）· 持ち込み資料と同じ紺 #1f4e6b の系統 · 本文は日本語ゴシック、英文は Georgia */
:root{
  --ink:#1b1d22; --ink-soft:#3a404c; --muted:#646b78;
  --brand:#1f4e6b; --brand-soft:#eef3f6; --line:#d9dde3; --line-soft:#eceef1; --ok:#2f6b3a;
  --font-zh:"Noto Sans SC","Microsoft YaHei",sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink)}
body{font-family:"BIZ UDPGothic","Yu Gothic","Hiragino Kaku Gothic ProN","Meiryo",sans-serif;font-size:13.4px;line-height:1.75;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{max-width:720px;margin:0 auto;padding:8px 16px 40px}
.zh{font-family:var(--font-zh)}
h1,h2,h3,h4{line-height:1.35;margin:0;word-break:auto-phrase}
b{font-weight:700}
.en,.en-block{font-family:Georgia,"Times New Roman",serif}

.head{padding:4px 0 14px;border-bottom:3px solid var(--brand);margin-bottom:14px}
.head h1{font-size:24px}
.head .sub{margin-top:6px;font-size:13.5px;color:var(--ink-soft)}
.head .meta{margin-top:2px;font-size:12px;color:var(--muted)}

table{border-collapse:collapse;width:100%;margin:6px 0 12px;font-size:12.2px;line-height:1.5}
th,td{padding:4px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th{background:var(--brand-soft);color:var(--brand);border-bottom:1.5px solid var(--brand)}
tr{break-inside:avoid}
td.num{white-space:nowrap;font-variant-numeric:tabular-nums;text-align:right}
td.v{font-family:Georgia,serif;white-space:nowrap}
.intro p{margin:0 0 6px}

/* 章 */
.chap{margin-top:30px}
.chap-head{display:flex;gap:14px;align-items:flex-end;border-bottom:2px solid var(--brand);padding-bottom:6px;margin-bottom:12px;break-after:avoid}
.chap-no{font-size:34px;font-weight:700;color:var(--brand);line-height:1;font-variant-numeric:tabular-nums;min-width:1.4em}
.chap-head h2{font-size:20px}
.chap-head .en-t{display:block;font-family:Georgia,serif;font-size:12.5px;color:var(--muted);font-weight:400;margin-top:2px}
.chap-head .when{margin-left:auto;text-align:right;font-size:11.5px;color:var(--muted);white-space:nowrap}
.story p{margin:0 0 9px;text-indent:1em}
.bridge{margin:10px 0 0;color:var(--brand);font-weight:700}
.bridge::before{content:"→ "}

/* 予想問題 */
.qs{margin-top:16px;padding:12px 16px 4px;background:var(--brand-soft);border-radius:6px}
.qs > h3{font-size:15px;color:var(--brand);margin-bottom:6px;break-after:avoid}
.qs h4{font-size:13px;color:var(--ink-soft);margin:12px 0 4px;padding-top:6px;border-top:1px solid var(--line);break-after:avoid}
.qs h4:first-of-type{border-top:0;padding-top:0}
.item{margin:0 0 10px;break-inside:avoid}
.item .q{font-weight:700}
.item .ans{margin:2px 0 0}
.item .ja{margin:3px 0 0;font-size:12.4px;color:var(--ink-soft);padding-left:10px;border-left:2px solid var(--line)}
.opts{display:flex;flex-wrap:wrap;gap:2px 18px;margin:2px 0}
.right{color:var(--ok);font-weight:700}
.item.essay,.item.long{break-inside:auto}
.item .q{break-after:avoid}
.essay .en-block p{break-inside:avoid}
.essay .outline{margin:4px 0 6px;padding-left:1.2em;font-size:12.4px}
.essay .en-block p{margin:0 0 7px;text-align:justify}
.label{font-size:11.5px;color:var(--muted);font-weight:700;margin-top:6px}
/* 図（地図・写真） */
figure.fig{margin:14px 0 16px;break-inside:avoid}
figure.fig > img{display:block;margin:0 auto;max-width:100%;height:auto;max-height:260px;border-radius:3px}
figure.fig > svg.map{max-width:580px;margin:0 auto}
figure.fig > figcaption{max-width:580px;margin-left:auto;margin-right:auto}
.fig-row{display:flex;gap:10px;align-items:flex-end;justify-content:center}
.fig-row .cell{flex:1 1 0;min-width:0;text-align:center}
.fig-row .cell img{display:block;margin:0 auto;max-width:100%;height:auto;max-height:290px;border-radius:3px}
.fig-row.n3 .cell img{max-height:250px}
figcaption{margin-top:6px;font-size:11.8px;line-height:1.55;color:var(--ink-soft)}
figcaption b{color:var(--brand)}
.cell figcaption{text-align:left}
.credit{display:block;font-size:10px;color:var(--muted);margin-top:1px}
.credits li{font-size:11px;line-height:1.5;color:var(--ink-soft);margin:2px 0;overflow-wrap:anywhere}
@media (max-width:560px){
  .fig-row{flex-direction:column;align-items:stretch}
  .fig-row .cell img,.fig-row.n3 .cell img{max-height:360px}
  .sheet{padding:8px 14px 32px}
  .chap-head{flex-wrap:wrap}
  .chap-head .when{margin-left:0;text-align:left;width:100%}
  td.v{white-space:normal}
}
"""


def item(q, ans_en, ja=None, qcls="q en", cls="item"):
    s = f'<div class="{cls}"><div class="{qcls}">{q}</div><div class="ans en">{md(ans_en)}</div>'
    if ja:
        s += f'<div class="ja">{md(ja)}</div>'
    return s + "</div>"


COUNT = {"map": 0, "img": 0}


def data_uri(path: Path) -> str:
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()


def credit_line(key):
    c = CREDITS[key]
    return f'出典：{html.escape(c["artist"])} ／ {html.escape(c["license"])}（Wikimedia Commons）'


def fig_html(group):
    cells = []
    keys = tuple(k for _, k in group)
    for kind, key in group:
        COUNT[kind] += 1
        if kind == "map":
            m = M.MAPS[key]
            cap = f'<b>地図{COUNT["map"]}</b>　{html.escape(m["title"])}' + (f'。{html.escape(m["caption"])}' if m["caption"] else "")
            body = M.render(key)
        else:
            cap = f'<b>写真{COUNT["img"]}</b>　{html.escape(F.IMG_CAPTION[key])}<span class="credit">{credit_line(key)}</span>'
            body = f'<img src="{data_uri(IMG / (key + ".jpg"))}" alt="{html.escape(F.IMG_CAPTION[key][:40])}">'
        cells.append((body, cap))
    if len(cells) == 1:
        return f'<figure class="fig">{cells[0][0]}<figcaption>{cells[0][1]}</figcaption></figure>'
    pair = F.PAIR_CAPTION.get(keys)
    inner = "".join(f'<div class="cell">{b}' + ("" if pair else f"<figcaption>{c}</figcaption>") + "</div>" for b, c in cells)
    tail = ""
    if pair:
        nums = "・".join(c.split("</b>")[0].replace("<b>", "") for _, c in cells)
        tail = f"<figcaption><b>{nums}</b>　{html.escape(pair)}</figcaption>"
    return f'<figure class="fig"><div class="fig-row n{len(cells)}">{inner}</div>{tail}</figure>'


def story_with_figs(ch):
    after = {}
    for idx, group in F.FIGS.get(ch["no"], []):
        after.setdefault(idx, []).append(group)
    out = []
    for i, p in enumerate(ch["story"]):
        out.append(f"<p>{md(p)}</p>")
        for g in after.get(i, []):
            out.append(fig_html(g))
    return "".join(out)


def credits_html():
    items = [f'<li>写真「{html.escape(F.IMG_CAPTION[k].split("（")[0].split("。")[0])}」― {html.escape(c["artist"])}、{html.escape(c["license"])}'
             f'{("（" + html.escape(c["license_url"]) + "）") if c["license_url"] else ""}、{html.escape(c["page"])}</li>'
             for k, c in CREDITS.items()]
    return ('<section class="chap"><div class="chap-head"><span class="chap-no">＊</span><h2>図版の出典<span class="en-t">Image credits</span></h2></div>'
            '<p style="font-size:12px">地図の土台（陸地・川・湖）は Natural Earth（パブリックドメイン）。王朝の範囲・国の位置・道すじは、この資料のために描いたおおよその図。'
            '写真は Wikimedia Commons から、作者と使用条件を確かめて使用した（CC BY / CC BY-SA は表示された条件で利用可、パブリックドメインと CC0 は自由に利用可）。</p>'
            '<ul class="credits">' + "".join(items) + "</ul></section>")


def chapter_html(ch, mins):
    out = [f'<section class="chap" id="ch{ch["no"]}">',
           f'<div class="chap-head"><span class="chap-no">{ch["no"]}</span>'
           f'<h2>{html.escape(ch["ja"])}<span class="en-t">{html.escape(ch["en"])}</span></h2>'
           f'<span class="when">{html.escape(ch["years"])}<br>{ch["weeks"]}・約{mins}分</span></div>',
           '<div class="story">' + story_with_figs(ch) + "</div>"]
    if ch["bridge"]:
        out.append(f'<p class="bridge">{md(ch["bridge"])}</p>')
    out.append(f'<div class="qs"><h3>第{ch["no"]}章の予想問題</h3>')
    if ch["terms"]:
        out.append('<h4>A 用語説明 ― <span class="en">Identify and explain the significance of …</span></h4>')
        for i in ch["terms"]:
            t, en, ja = Y.TERMS[i]
            out.append(item(md(t), en, ja))
    if ch["mcq"]:
        out.append('<h4>B 選択 ― <span class="en">Choose the best answer.</span></h4>')
        for i in ch["mcq"]:
            q, opts, a, ex = Y.MCQ[i]
            o = "".join(f'<span class="{"right" if "ABCD"[k] == a else ""}">{"ABCD"[k]}. {html.escape(x)}</span>' for k, x in enumerate(opts))
            out.append(f'<div class="item"><div class="q en">{html.escape(q)}</div><div class="opts en">{o}</div>'
                       f'<div class="ja"><b>答え {a}</b>　{md(ex)}</div></div>')
    if ch["tf"]:
        out.append('<h4>C 正誤 ― <span class="en">True or False? Correct the false statements.</span></h4>')
        for i in ch["tf"]:
            s, tf, fix = Y.TF[i]
            word = "True（正しい）" if tf == "T" else "False（誤り）"
            out.append(f'<div class="item"><div class="q en">{md(s)}</div><div class="ja"><b>{word}</b>　{md(fix)}</div></div>')
    if ch["fill"]:
        out.append('<h4>C 穴埋め ― <span class="en">Fill in the blanks.</span></h4>')
        for i in ch["fill"]:
            s, a = Y.FILL[i]
            out.append(f'<div class="item"><div class="q en">{md(s)}</div><div class="ja"><b>答え</b>　{md(a)}</div></div>')
    if ch["short"]:
        out.append('<h4>D 短い論述 ― <span class="en">Answer in one paragraph (about 100 words).</span></h4>')
        for i in ch["short"]:
            q, en, ja = Y.SHORT[i]
            out.append(item(html.escape(q), en, ja, cls="item long"))
    if ch["essay"]:
        out.append('<h4>E 長い論述 ― <span class="en">Write an essay.</span></h4>')
        for i in ch["essay"]:
            q, outline, ans, gist = Y.ESSAY[i]
            out.append(f'<div class="item essay"><div class="q en">{html.escape(q)}</div>'
                       f'<div class="label">答案の組み立て</div><ul class="outline">' + "".join(f"<li>{md(x)}</li>" for x in outline) + "</ul>"
                       f'<div class="label">模範解答（英語）</div><div class="en-block">' + "".join(f"<p>{md(p)}</p>" for p in ans.split("\n\n")) + "</div>"
                       f'<div class="ja"><b>要旨</b>　{md(gist)}</div></div>')
    out.append("</div></section>")
    return "\n".join(out)


def page():
    check_assignment()
    rows, total = [], 0
    m0, _, _ = minutes(intro_texts())
    rows.append(("序", "出題の形と英語の問い方", round(m0)))
    total += m0
    chmins = {}
    for ch in S.CHAPTERS:
        m, _, _ = minutes(chapter_texts(ch), len(ch["mcq"]) + len(ch["tf"]) + len(ch["fill"]))
        chmins[ch["no"]] = max(1, round(m))
        rows.append((str(ch["no"]), ch["ja"], chmins[ch["no"]]))
        total += m
    out = [f'<!doctype html><html lang="ja"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width, initial-scale=1">'
           f'<title>{TITLE}</title><style>{CSS}{M.SVG_CSS}</style></head><body><div class="sheet">',
           f'<header class="head"><h1>{TITLE}</h1><div class="sub">{SUB}</div>'
           f'<div class="meta">南京大学 中国古代史・期末試験 2026-12-22（火）・範囲 三皇五帝〜唐の滅亡（Week 1〜12）・読む時間の合計 約{round(total)}分</div></header>']
    out.append('<table><thead><tr><th>章</th><th>内容</th><th style="text-align:right">目安</th></tr></thead><tbody>' +
               "".join(f'<tr><td>{a}</td><td>{html.escape(b)}</td><td class="num">{c}分</td></tr>' for a, b, c in rows) + "</tbody></table>")
    # 序
    out.append('<section class="chap"><div class="chap-head"><span class="chap-no">序</span><h2>出題の形と英語の問い方'
               '<span class="en-t">How questions are asked</span></h2></div><div class="intro">' + "".join(f"<p>{md(p)}</p>" for p in Y.INTRO) + "</div>")
    out.append('<table><thead><tr><th>形</th><th>英語の問題文の例</th><th>書く量</th></tr></thead><tbody>' +
               "".join(f'<tr><td><b>{k} {html.escape(n)}</b></td><td class="en">{md(e)}</td><td>{md(h)}</td></tr>' for k, n, e, h in Y.FORMATS) + "</tbody></table>")
    out.append('<table><thead><tr><th>問題文の動詞</th><th>意味</th><th>答え方</th></tr></thead><tbody>' +
               "".join(f'<tr><td class="v">{html.escape(a)}</td><td>{html.escape(b)}</td><td>{md(c)}</td></tr>' for a, b, c in Y.VERBS) + "</tbody></table></section>")
    COUNT.update(map=0, img=0)
    for ch in S.CHAPTERS:
        out.append(chapter_html(ch, chmins[ch["no"]]))
    out.append(credits_html())
    out.append("</div></body></html>")
    return "\n".join(out), rows, total


# ---- Word ----
def build_docx(path: Path):
    from docx import Document
    from docx.shared import Mm, Pt, RGBColor
    import make_docx as W
    ja = True
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Mm(16))
    doc.styles["Normal"].font.size = Pt(10.5)
    doc.styles["Normal"].paragraph_format.space_after = Pt(3)
    grey = RGBColor(0x3A, 0x40, 0x4C)

    def p(text, size=None, color=None, en=False, bold=False, indent=None):
        par = doc.add_paragraph()
        W.add_rich(par, text, ja, size=size, color=color)
        for r in par.runs:
            if en:
                W.set_fonts(r, ja, latin="Georgia")
            if bold:
                r.bold = True
        if indent:
            par.paragraph_format.left_indent = Mm(indent)
        return par

    p(TITLE, size=18, color=W.BRAND, bold=True)
    p(SUB, size=10, color=W.MUTED)
    p("序　出題の形と英語の問い方", size=14, color=W.BRAND, bold=True)
    for x in Y.INTRO:
        p(x)
    for k, n, e, h in Y.FORMATS:
        p(f"**{k} {n}**　*{e}*　― {h}")
    for a, b, c in Y.VERBS:
        p(f"**{a}**（{b}）　{c}", size=9.5)
    for ch in S.CHAPTERS:
        doc.add_page_break()
        p(f"{ch['no']}　{ch['ja']}", size=15, color=W.BRAND, bold=True)
        p(f"{ch['en']}　{ch['years']}　{ch['weeks']}", size=9, color=W.MUTED)
        after = {}
        for idx, group in F.FIGS.get(ch["no"], []):
            after.setdefault(idx, []).append(group)
        for si, x in enumerate(ch["story"]):
            p(x)
            for group in after.get(si, []):
                for kind, key in group:
                    if kind == "map":
                        doc.add_picture(str(IMG / f"map_{key}.png"), width=Mm(150 if len(group) == 1 else 110))
                        p(f"地図　{M.MAPS[key]['title']}。{M.MAPS[key]['caption']}", size=8.5, color=grey)
                    else:
                        im_w, im_h = CREDITS[key]["w"], CREDITS[key]["h"]
                        w = 110 if im_w >= im_h else 65
                        doc.add_picture(str(IMG / f"{key}.jpg"), width=Mm(w))
                        p(f"写真　{F.IMG_CAPTION[key]}　{credit_line(key).replace('出典：', '出典 ')}", size=8.5, color=grey)
        if ch["bridge"]:
            p("→ " + ch["bridge"], color=W.BRAND, bold=True)
        p(f"第{ch['no']}章の予想問題", size=12.5, color=W.BRAND, bold=True)
        for i in ch["terms"]:
            t, en, jx = Y.TERMS[i]
            p(f"［用語］{t}", bold=True)
            p(en, en=True)
            p(jx, size=9.5, color=grey, indent=4)
        for i in ch["mcq"]:
            q, opts, a, ex = Y.MCQ[i]
            p(f"［選択］{q}", bold=True, en=True)
            p("　".join(f"{'ABCD'[k]}. {x}" for k, x in enumerate(opts)), en=True)
            p(f"答え {a}　{ex}", size=9.5, color=grey, indent=4)
        for i in ch["tf"]:
            s, tf, fix = Y.TF[i]
            p(f"［正誤］{s}", bold=True, en=True)
            p(("True（正しい）" if tf == "T" else "False（誤り）") + "　" + fix, size=9.5, color=grey, indent=4)
        for i in ch["fill"]:
            s, a = Y.FILL[i]
            p(f"［穴埋め］{s}", bold=True, en=True)
            p("答え　" + a, size=9.5, color=grey, indent=4)
        for i in ch["short"]:
            q, en, jx = Y.SHORT[i]
            p(f"［短い論述］{q}", bold=True, en=True)
            p(en, en=True)
            p(jx, size=9.5, color=grey, indent=4)
        for i in ch["essay"]:
            q, outline, ans, gist = Y.ESSAY[i]
            p(f"［長い論述］{q}", bold=True, en=True)
            for x in outline:
                p("・" + x, size=9.5)
            for para in ans.split("\n\n"):
                p(para, en=True)
            p("要旨　" + gist, size=9.5, color=grey, indent=4)
    doc.add_page_break()
    p("図版の出典", size=14, color=W.BRAND, bold=True)
    p("地図の土台は Natural Earth（パブリックドメイン）。範囲・位置・道すじはこの資料のために描いたおおよその図。写真は Wikimedia Commons から作者と使用条件を確かめて使用。", size=9)
    for k, c in CREDITS.items():
        p(f"{F.IMG_CAPTION[k].split('（')[0].split('。')[0]} ― {c['artist']}、{c['license']} {c['license_url']} {c['page']}", size=8.5)
    doc.save(path)


def render_map_pngs():
    """Word 用に地図を PNG にする（2倍の細かさ）。"""
    from playwright.sync_api import sync_playwright
    html_s = ("<html><head><meta charset='utf-8'><style>body{margin:0;width:760px;background:#fff}" + M.SVG_CSS + "</style></head><body>"
              + "".join(f"<div id='{k}' style='width:760px'>{M.render(k)}</div>" for k in M.MAPS) + "</body></html>")
    tmp = HERE / "_maps_tmp.html"
    tmp.write_text(html_s, encoding="utf-8")
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 760, "height": 900}, device_scale_factor=2)
        pg.goto(tmp.as_uri())
        for k in M.MAPS:
            pg.locator(f"#{k}").screenshot(path=str(IMG / f"map_{k}.png"))
        b.close()
    tmp.unlink()


def drop_blank_tail(src: Path, dst: Path):
    """本文の下の余白がはみ出してできた最後の白紙ページを消す（ページ番号を打つ前に）。"""
    import pymupdf
    d = pymupdf.open(src)
    while d.page_count > 1 and not d[-1].get_text().strip():
        d.delete_page(-1)
    d.save(dst)
    return d.page_count


if __name__ == "__main__":
    text, rows, total = page()
    (HERE / "yosou.html").write_text(text, encoding="utf-8")
    for a, b, c in rows:
        print(f"{a:>2} {c:>3}分 {b}")
    print(f"合計 約{total:.0f}分")
    raw = HERE / "_raw_yosou.pdf"
    r = subprocess.run([sys.executable, "-I", str(TOOL), str(HERE / "yosou.html"), str(raw), "--scale", "1"])
    if r.returncode != 0:
        raise SystemExit("html_to_pdf.py が余白のずれを報告した")
    trimmed = HERE / "_raw_yosou2.pdf"
    print("白紙を除いたページ数", drop_blank_tail(raw, trimmed))
    subprocess.run([sys.executable, "-I", str(HERE / "stamp.py"), str(trimmed), str(HERE / PDF_NAME), "中国古代史 教科書と予想問題"], check=True)
    raw.unlink()
    trimmed.unlink()
    (HERE / "dl").mkdir(exist_ok=True)
    render_map_pngs()
    build_docx(HERE / "dl" / "ancient-china-textbook.docx")
    print("wrote", HERE / PDF_NAME)
