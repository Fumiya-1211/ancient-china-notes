# -*- coding: utf-8 -*-
"""ウェブに置くダウンロード用のファイル一式（dl/）と、ダウンロードページ（index.html）を作る。
使い方: python -I make_dl.py
  前提: build.py → html_to_pdf.py → stamp.py で日本語版・英語版の PDF ができていること。
  dl/ に入るもの: PDF（書体を詰めて軽くした版）・Word・HTML・動画リスト（.txt）
公開: このフォルダごと git push すると https://ancient-china-notes.onrender.com/exam-2026-12-22/ に出る。
"""
import html
import re
import shutil
import sys
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
DL = HERE / "dl"
sys.path.insert(0, str(HERE))
import make_docx  # noqa: E402

NAME_JA = "中国古代史_持ち込み資料_日本語版"
NAME_EN = "中国古代史_持ち込み資料_英語版"
NAME_TB = "中国古代史_教科書と予想問題"


def slim_pdf(src: Path, dst: Path):
    d = pymupdf.open(src)
    d.subset_fonts()  # ページ番号の書体が丸ごと入っていて 10MB あった
    d.save(dst, garbage=4, deflate=True, clean=True)


def size(p: Path) -> str:
    n = p.stat().st_size
    return f"{n / 1024 / 1024:.1f}MB" if n >= 1024 * 1024 else f"{round(n / 1024)}KB"


def videos_html(md: str) -> str:
    """動画リスト.md の見出しと URL を、スマホで押せるリストにする。"""
    out, in_list = [], False

    def close():
        nonlocal in_list
        if in_list:
            out.append("</ol>")
            in_list = False

    for line in md.splitlines():
        line = line.strip()
        if not line or line.startswith("# ") or line.startswith("|---") or line.startswith("| # |") or line.startswith("| 回 |"):
            continue
        if line.startswith("## "):
            close()
            out.append(f"<h3>{html.escape(line[3:])}</h3>")
            continue
        urls = re.findall(r"https://www\.youtube\.com/watch\?v=[\w-]+", line)
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            label, url = f"{cells[0]}　{cells[1]}（{cells[2]}）", cells[3]
            if not in_list:
                out.append('<ol class="vids">')
                in_list = True
            out.append(f'<li><a href="{url}">{html.escape(label)}</a></li>')
        elif line.startswith("- ") and len(urls) == 1:
            if not in_list:
                out.append('<ol class="vids">')
                in_list = True
            label = line[2:].replace(urls[0], "").strip()
            out.append(f'<li><a href="{urls[0]}">{html.escape(label)}</a></li>')
        elif line.startswith("- ") and len(urls) > 1:
            close()
            head = html.escape(line[2:].split("：")[0])
            links = " ".join(f'<a class="chip" href="{u}">{"①②③④⑤⑥⑦⑧⑨"[i]}</a>' for i, u in enumerate(urls))
            out.append(f'<p class="multi">{head}　{links}</p>')
        elif urls:
            close()
            out.append(f'<p class="big"><a href="{urls[0]}">YouTube で開く</a></p>')
        else:
            close()
            out.append(f'<p class="note">{html.escape(line)}</p>')
    close()
    return "\n".join(out)


def row(title, desc, href, fname, fmt, open_href=None):
    open_btn = f'<a class="btn ghost" href="{open_href}">開いて見る</a>' if open_href else ""
    return (f'<li class="file"><div class="info"><div class="ttl">{title}</div>'
            f'<div class="desc">{desc}</div><div class="meta">{fmt}・{size(DL / href.split("/")[-1])}</div></div>'
            f'<div class="acts"><a class="btn" href="{href}" download="{html.escape(fname)}">ダウンロード</a>{open_btn}</div></li>')


CSS = r"""
/* Hallmark · macrostructure: Long Document（一覧）を踏襲 · 授業ノート一覧と同じ墨×朱の配色・同じ紙の版面 */
:root{
  --brand:#33312b; --accent:#a8342a; --accent-strong:#8a2a22;
  --ink:#1c1b17; --ink-soft:#43413a; --muted:#7b766a;
  --bg:#ffffff; --bg-subtle:#f6f3ec; --line:#e2ddd0;
  --font-sans:"Hiragino Kaku Gothic ProN","Yu Gothic","Meiryo",system-ui,sans-serif;
  --shadow-lg:0 12px 32px rgba(28,27,23,.10);
}
*{box-sizing:border-box}
html,body{overflow-x:clip}
body{font-family:var(--font-sans);color:var(--ink);background:var(--bg-subtle);margin:0;line-height:1.7}
.page{max-width:680px;margin:32px auto;background:#fff;padding:48px 56px;box-shadow:var(--shadow-lg);border-radius:4px}
header{border-bottom:3px solid var(--brand);padding-bottom:16px;margin-bottom:8px}
.back{font-size:.85rem;color:var(--muted);text-decoration:none}
.back:hover{color:var(--accent)}
h1{font-size:1.6rem;margin:6px 0 6px;line-height:1.35;word-break:auto-phrase}
.sub{color:var(--ink-soft);font-size:.92rem}
h2{font-size:1.1rem;margin:32px 0 4px;color:var(--brand)}
h2 + .lead{margin:0 0 6px;color:var(--muted);font-size:.88rem}
ul.files{list-style:none;margin:0;padding:0}
li.file{display:flex;gap:16px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding:16px 0}
.ttl{font-weight:700}
.desc{font-size:.88rem;color:var(--ink-soft)}
.meta{font-size:.78rem;color:var(--muted);margin-top:2px}
.acts{display:flex;flex-direction:column;gap:6px;flex:none}
.btn{display:inline-block;text-align:center;min-width:8.5em;padding:11px 14px;border-radius:6px;background:var(--accent);color:#fff;font-weight:700;font-size:.92rem;text-decoration:none;line-height:1.2}
.btn:hover{background:var(--accent-strong)}
.btn.ghost{background:#fff;color:var(--accent);border:1.5px solid var(--accent);padding:9px 14px}
.btn:focus-visible,.vids a:focus-visible,.chip:focus-visible{outline:2px solid var(--brand);outline-offset:3px}
.tip{margin:24px 0 0;padding:12px 14px;background:var(--bg-subtle);border-radius:6px;font-size:.88rem;color:var(--ink-soft)}
.vbox h3{font-size:.98rem;margin:22px 0 6px}
ol.vids{margin:0;padding-left:1.4em}
ol.vids li{padding:5px 0;border-bottom:1px solid var(--line)}
ol.vids a,.big a{color:var(--ink);text-decoration-color:var(--accent);text-underline-offset:3px}
.big a{font-weight:700}
.note{font-size:.86rem;color:var(--muted);margin:4px 0}
.multi{margin:6px 0}
.chip{display:inline-block;min-width:2.2em;text-align:center;padding:4px 6px;margin:2px;border:1px solid var(--line);border-radius:4px;color:var(--accent);text-decoration:none}
@media (max-width:520px){
  .page{padding:24px 18px;margin:0;box-shadow:none}
  h1{font-size:1.35rem}
  li.file{flex-direction:column;align-items:stretch;gap:10px}
  .acts{flex-direction:row}
  .acts .btn{flex:1}
}
"""


def page() -> str:
    md = (HERE / "動画リスト.md").read_text(encoding="utf-8")
    tbs = [row("PDF（印刷用）", "時代順の物語で基礎を読み、各章の終わりで英語の予想問題と模範解答を確かめる。地図9枚・写真13枚入り。A4 34ページ・約90分",
               "dl/ancient-china-textbook.pdf", NAME_TB + ".pdf", "PDF", "dl/ancient-china-textbook.pdf"),
           row("Word 版", "中身は PDF と同じ（地図・写真入り）。書き足したいとき用",
               "dl/ancient-china-textbook.docx", NAME_TB + ".docx", "Word（.docx）"),
           row("ウェブ版", "スマホでそのまま読む用",
               "dl/ancient-china-textbook.html", NAME_TB + ".html", "HTML", "dl/ancient-china-textbook.html")]
    pdfs = [row("日本語版（印刷用）", "英語の答え方・年表・Week 1〜12・比較表・予想問題11問（英語答案＋和訳）・用語集・人物。A4 14ページ",
                "dl/ancient-china-exam-ja.pdf", NAME_JA + ".pdf", "PDF", "dl/ancient-china-exam-ja.pdf"),
            row("英語版（印刷用）", "同じ中身の英語だけの版。答案例と用語集はこちらから書き写す。A4 14ページ",
                "dl/ancient-china-exam-en.pdf", NAME_EN + ".pdf", "PDF", "dl/ancient-china-exam-en.pdf")]
    words = [row("日本語版（Word）", "スマホの Word・Googleドキュメントで開いて、書き足してから印刷できる",
                 "dl/ancient-china-exam-ja.docx", NAME_JA + ".docx", "Word（.docx）"),
             row("英語版（Word）", "同上・英語だけの版",
                 "dl/ancient-china-exam-en.docx", NAME_EN + ".docx", "Word（.docx）")]
    webs = [row("日本語版（ウェブ）", "スマホでそのまま読む用。文字の拡大や検索ができる",
                "dl/ancient-china-exam-ja.html", NAME_JA + ".html", "HTML", "dl/ancient-china-exam-ja.html"),
            row("英語版（ウェブ）", "同上・英語だけの版",
                "dl/ancient-china-exam-en.html", NAME_EN + ".html", "HTML", "dl/ancient-china-exam-en.html"),
            row("YouTube 動画リスト", "日本語の動画の一覧（下にも同じものを押せる形で載せています）",
                "dl/ancient-china-videos.txt", "中国古代史_動画リスト.txt", "テキスト（.txt）")]
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>中国古代史 期末試験 持ち込み資料（ダウンロード）</title>
<style>{CSS}</style>
</head>
<body>
<div class="page">
  <header>
    <a class="back" href="../index.html">← 授業ノート一覧</a>
    <h1>中国古代史 期末試験の持ち込み資料</h1>
    <div class="sub">試験 2026-12-22（火）・範囲は三皇五帝〜唐の滅亡（Week 1〜12）。「ダウンロード」を押すとスマホにそのまま保存されます。</div>
  </header>

  <h2>物語で読む教科書と予想問題（約90分）</h2>
  <p class="lead">試験対策はまずこれ。12章を時代順に読み、章ごとに英語の問題と答えを確かめる。</p>
  <ul class="files">
{chr(10).join(tbs)}
  </ul>

  <h2>持ち込み資料（PDF）</h2>
  <p class="lead">コンビニ・図書館で印刷するならこれ。</p>
  <ul class="files">
{chr(10).join(pdfs)}
  </ul>

  <h2>Word 版</h2>
  <p class="lead">中身は PDF と同じ。自分で書き足したいとき用。</p>
  <ul class="files">
{chr(10).join(words)}
  </ul>

  <h2>ウェブ版・動画リスト</h2>
  <ul class="files">
{chr(10).join(webs)}
  </ul>

  <p class="tip">iPhone で「ダウンロード」を押すと、画面右上（または下）に保存の知らせが出て、「ファイル」アプリの「ダウンロード」に入ります。Android は「Files」アプリの「ダウンロード」です。</p>

  <h2>YouTube 動画（押すとそのまま開きます）</h2>
  <div class="vbox">
{videos_html(md)}
  </div>
</div>
</body>
</html>
"""


if __name__ == "__main__":
    DL.mkdir(exist_ok=True)
    slim_pdf(HERE / f"{NAME_JA}.pdf", DL / "ancient-china-exam-ja.pdf")
    slim_pdf(HERE / f"{NAME_EN}.pdf", DL / "ancient-china-exam-en.pdf")
    slim_pdf(HERE / f"{NAME_TB}.pdf", DL / "ancient-china-textbook.pdf")
    shutil.copyfile(HERE / "yosou.html", DL / "ancient-china-textbook.html")
    shutil.copyfile(HERE / "ja.html", DL / "ancient-china-exam-ja.html")
    shutil.copyfile(HERE / "en.html", DL / "ancient-china-exam-en.html")
    # .txt にするとスマホでもそのまま開ける。Windows のメモ帳でも崩れないよう CRLF にする
    txt = (HERE / "動画リスト.md").read_text(encoding="utf-8").replace("\r\n", "\n").replace("\n", "\r\n")
    (DL / "ancient-china-videos.txt").write_bytes(txt.encode("utf-8-sig"))
    for lang in ("ja", "en"):
        make_docx.build(lang)
    (HERE / "index.html").write_text(page(), encoding="utf-8")
    for p in sorted(DL.iterdir()):
        print(p.name, size(p))
    print("wrote", HERE / "index.html")
