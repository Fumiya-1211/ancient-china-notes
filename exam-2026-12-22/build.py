# -*- coding: utf-8 -*-
"""content.py から 日本語版・英語版の印刷用 HTML を作る。
使い方: python -I build.py   → ja.html / en.html（同じフォルダ）
PDF は html_to_pdf.py で作り、stamp.py でページ番号を入れる。
"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402


def md(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="zh">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    return s


CSS = r"""
:root{
  --ink:#1b1d22; --ink-soft:#3a404c; --muted:#646b78;
  --brand:#1f4e6b; --brand-soft:#eef3f6; --line:#d9dde3; --line-soft:#eceef1;
  --font-zh:"Noto Sans SC","Microsoft YaHei",sans-serif;
}
[hidden]{display:none !important}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink)}
body{font-size:13.2px;line-height:1.62;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body.ja{font-family:"BIZ UDPGothic","Yu Gothic","Meiryo",sans-serif}
body.en{font-family:Georgia,"Times New Roman",serif;font-size:13.4px}
.sheet{max-width:720px;margin:0 auto;padding:8px 0 24px}
.zh{font-family:var(--font-zh)}
h1,h2,h3{line-height:1.3;word-break:auto-phrase;margin:0}
body.en h1,body.en h2,body.en h3,body.en .wk-no,body.en th{font-family:Bahnschrift,"Segoe UI",sans-serif}
b{font-weight:700}

/* 表紙ブロック */
.head{padding:4px 0 14px;border-bottom:3px solid var(--brand);margin-bottom:16px}
.head h1{font-size:25px;letter-spacing:.01em}
.head .scope{margin-top:6px;font-size:14px;color:var(--ink-soft)}
.head .meta{margin-top:2px;font-size:12px;color:var(--muted)}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:2px 24px;margin:0 0 18px;padding:0;list-style:none;font-size:12.5px}
.toc li{display:flex;gap:8px;border-bottom:1px solid var(--line-soft);padding:3px 0}
.toc li span:first-child{color:var(--brand);font-weight:700;min-width:1.4em}

/* 見出し */
h2.sec{font-size:18px;color:var(--brand);margin:22px 0 10px;padding-bottom:4px;border-bottom:1px solid var(--line);break-after:avoid}
h2.sec .n{display:inline-block;min-width:1.6em}
.sec-break{break-before:page}

/* 週 */
.wk{margin:0 0 14px;break-inside:auto}
.wk-head{display:flex;align-items:baseline;gap:12px;border-bottom:1px solid var(--line);padding-bottom:3px;margin-bottom:6px;break-after:avoid}
.wk-no{font-size:20px;font-weight:700;color:var(--brand);min-width:2.6em;font-variant-numeric:tabular-nums}
.wk-head h3{font-size:15.5px}
.wk-head .sub{font-size:11.5px;color:var(--muted);margin-left:auto;text-align:right}
ul.pts{margin:0;padding-left:1.15em}
ul.pts li{margin:2px 0;break-inside:avoid}
.hook{margin:6px 0 0;padding:6px 10px;background:var(--brand-soft);border-left:3px solid var(--brand);font-size:12.5px;break-inside:avoid}
.hook b{color:var(--brand)}

/* 表 */
table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:12px;line-height:1.45}
th,td{padding:4px 7px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th{background:var(--brand-soft);color:var(--brand);font-weight:700;border-bottom:1.5px solid var(--brand)}
tr{break-inside:avoid}
td.era{font-weight:700;white-space:nowrap}
td.yr{white-space:nowrap;color:var(--ink-soft);font-variant-numeric:tabular-nums}
table.gl td:nth-child(1){font-size:13px;white-space:nowrap}
table.gl td:nth-child(2){color:var(--ink-soft);white-space:nowrap}
.py{font-family:"Segoe UI",Arial,sans-serif;font-size:11.5px}
table.gl td{padding:3px 7px}
table.cmp td:first-child{font-weight:700;white-space:nowrap}

/* 答え方 */
.frame{display:grid;grid-template-columns:9.5em 1fr;gap:4px 14px;margin:4px 0 10px;font-size:12.8px}
.frame dt{font-weight:700;color:var(--brand)}
.frame dd{margin:0}
.phr{columns:2;column-gap:22px;font-size:12.2px;margin:0;padding-left:1.1em}
.phr li{break-inside:avoid;margin:1px 0}
.phr .t{color:var(--muted)}

/* 答案例 */
.qa{margin:0 0 14px;break-inside:auto}
.qa h3{font-size:14.5px;margin:0 0 4px;break-after:avoid}
.qa h3 .qn{color:var(--brand);margin-right:6px}
.qa .qja{display:block;font-size:12px;color:var(--muted);font-weight:400;margin-top:1px}
.qa .ans{margin:0 0 4px;text-align:justify}
body.ja .qa .ans{font-family:Georgia,serif;font-size:13px}
.qa .tr{font-size:12.2px;color:var(--ink-soft);padding-left:10px;border-left:2px solid var(--line);margin:0}
.note{font-size:12px;color:var(--muted);margin:4px 0 10px}
"""


def page(lang: str) -> str:
    ja = lang == "ja"
    L = (lambda a, b: a if ja else b)
    out = []
    out.append(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
               f'<meta name="viewport" content="width=device-width, initial-scale=1">'
               f'<title>{L(C.TITLE_JA, C.TITLE_EN)}</title><style>{CSS}</style></head>'
               f'<body class="{lang}"><div class="sheet">')
    out.append('<header class="head">')
    out.append(f'<h1>{L(C.TITLE_JA, C.TITLE_EN)}</h1>')
    out.append(f'<div class="scope">{L(C.SCOPE_JA, C.SCOPE_EN)}</div>')
    out.append(f'<div class="meta">{L("南京大学 中国古代史（Chinese History）・試験日 2026-12-22（火）・問題は英語", "Nanjing University, Chinese History · Exam: Tue 22 Dec 2026")}</div>')
    out.append('</header>')

    secs = [L("英語の答え方と便利な言い回し", "How to write the answer"),
            L("年表（神話〜907年）", "Master timeline"),
            L("週ごとの要点（Week 1〜12）", "Week-by-week key points"),
            L("比較表（思想・制度）", "Comparison tables"),
            L("予想問題と英語の答案例", "Likely questions & model answers"),
            L("用語集（中・ピンイン・英・日）", "Glossary"),
            L("人物一覧", "Key people")]
    out.append('<ul class="toc">' + "".join(f"<li><span>{i}</span><span>{s}</span></li>" for i, s in enumerate(secs, 1)) + "</ul>")

    def h2(i, cls=""):
        return f'<h2 class="sec {cls}"><span class="n">{i}</span>{secs[i-1]}</h2>'

    # 1 答え方
    out.append(h2(1))
    frame = C.FRAME_JA if ja else C.FRAME_EN
    out.append('<dl class="frame">' + "".join(f"<dt>{html.escape(a)}</dt><dd>{b}</dd>" for a, b in frame) + "</dl>")
    if ja:
        out.append('<ul class="phr">' + "".join(f"<li><i>{html.escape(e)}</i><br><span class=\"t\">{html.escape(j)}</span></li>" for e, j in C.PHRASES) + "</ul>")
    else:
        out.append('<ul class="phr">' + "".join(f"<li><i>{html.escape(e)}</i></li>" for e, j in C.PHRASES) + "</ul>")

    # 2 年表
    out.append(h2(2))
    out.append("<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in L(["時代", "年代", "主な出来事"], ["Period", "Dates", "Key events"])) + "</tr></thead><tbody>")
    for pj, pe, yr, ej, ee in C.TIMELINE:
        out.append(f'<tr><td class="era">{html.escape(L(pj, pe))}</td><td class="yr">{html.escape(yr)}</td><td>{md(L(ej, ee))}</td></tr>')
    out.append("</tbody></table>")

    # 3 週
    out.append(h2(3, "sec-break"))
    for w in C.WEEKS:
        title = w["ja"] if ja else w["en"]
        sub = f'<span class="sub">{html.escape(w["en"])}</span>' if ja else ""
        out.append(f'<section class="wk"><div class="wk-head"><span class="wk-no">W{w["no"]}</span><h3>{md(title)}</h3>{sub}</div>')
        out.append('<ul class="pts">' + "".join(f"<li>{md(L(a, b))}</li>" for a, b in w["points"]) + "</ul>")
        hj, he = w["hook"]
        out.append(f'<p class="hook"><b>{L("試験でこう聞かれたら：", "If asked: ")}</b>{md(L(hj, he))}</p></section>')

    # 4 比較
    out.append(h2(4))
    out.append(f'<h3 style="font-size:14px;margin:4px 0">{L("諸子百家の比較", "The four main schools")}</h3>')
    out.append('<table class="cmp"><thead><tr>' + "".join(f"<th>{h}</th>" for h in L(C.SCHOOLS_HEAD_JA, C.SCHOOLS_HEAD_EN)) + "</tr></thead><tbody>")
    for row in C.SCHOOLS:
        out.append("<tr>" + "".join(f"<td>{md(L(a, b))}</td>" for a, b in row) + "</tr>")
    out.append("</tbody></table>")
    out.append(f'<h3 style="font-size:14px;margin:12px 0 4px">{L("制度の移り変わり（地方・土地・税・兵・登用）", "How institutions changed")}</h3>')
    out.append('<table class="cmp"><thead><tr>' + "".join(f"<th>{h}</th>" for h in L(C.SYSTEMS_HEAD_JA, C.SYSTEMS_HEAD_EN)) + "</tr></thead><tbody>")
    for row in C.SYSTEMS:
        out.append("<tr>" + "".join(f"<td>{md(L(a, b))}</td>" for a, b in row) + "</tr>")
    out.append("</tbody></table>")
    out.append(f'<p class="note">{L("流れで覚える：血縁で治める（周）→ 官僚で治める（秦漢）→ 貴族の時代（魏晋南北朝）→ 試験と律令で再び中央集権（隋唐）→ 地方の軍人が強くなり分裂（唐後期）。", "Big picture: rule through kinship (Zhou) → rule through bureaucracy (Qin–Han) → age of aristocrats (division) → re-centralisation by law and exams (Sui–Tang) → regional military power and fragmentation (late Tang).")}</p>')

    # 5 答案例
    out.append(h2(5))
    if ja:
        out.append('<p class="note">英語の答案例（そのまま書ける長さ・約150〜200語）＋和訳。数字・人名・用語を入れ替えて他の問いにも使える。</p>')
    for i, q in enumerate(C.ESSAYS, 1):
        qja = f'<span class="qja">{html.escape(q["q_ja"])}</span>' if ja else ""
        out.append(f'<div class="qa"><h3><span class="qn">Q{i}</span>{html.escape(q["q_en"])}{qja}</h3>')
        out.append(f'<p class="ans">{md(q["a_en"])}</p>')
        if ja:
            out.append(f'<p class="tr">{md(q["a_ja"])}</p>')
        out.append("</div>")

    # 6 用語集
    out.append(h2(6))
    head = L(["中国語", "ピンイン", "英語", "日本語"], ["Chinese", "Pinyin", "English", "Japanese"])
    if not ja:
        head = ["Chinese", "Pinyin", "English"]
    out.append('<table class="gl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>")
    for zh, py, en, jp in C.GLOSSARY:
        cells = [f'<span class="zh">{html.escape(zh)}</span>', f'<span class="py">{html.escape(py)}</span>', html.escape(en)]
        if ja:
            cells.append(html.escape(jp))
        out.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
    out.append("</tbody></table>")

    # 7 人物
    out.append(h2(7))
    head = L(["人物", "ピンイン", "年代", "ひとこと"], ["Name", "Pinyin", "Dates", "Who"])
    out.append('<table class="gl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>")
    for zh, py, yr, en, jp in C.PEOPLE:
        out.append(f'<tr><td><span class="zh">{html.escape(zh)}</span></td><td><span class="py">{html.escape(py)}</span></td>'
                   f'<td class="yr">{html.escape(yr)}</td><td>{html.escape(jp if ja else en)}</td></tr>')
    out.append("</tbody></table>")

    out.append("</div></body></html>")
    return "\n".join(out)


if __name__ == "__main__":
    for lang in ("ja", "en"):
        p = HERE / f"{lang}.html"
        p.write_text(page(lang), encoding="utf-8")
        print("wrote", p)
