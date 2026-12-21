# -*- coding: utf-8 -*-
"""PDF の各ページ下にページ番号を入れる（持ち込み資料で「何ページ目」と探せるように）。
使い方: python -I stamp.py <入力.pdf> <出力.pdf> <左下に出す短い題>
"""
import sys
import pymupdf

src, out, label = sys.argv[1], sys.argv[2], sys.argv[3]
FONT = r"C:\Windows\Fonts\NotoSansJP-VF.ttf"
doc = pymupdf.open(src)
n = len(doc)
measure = pymupdf.Font(fontfile=FONT)
grey = (0.39, 0.42, 0.47)
for i, page in enumerate(doc, 1):
    page.wrap_contents()  # Chrome の PDF は座標の向きが残っているので包んでから書く
    w, h = page.rect.width, page.rect.height
    txt = f"{i} / {n}"
    page.insert_text((w - 34 - measure.text_length(txt, 8), h - 16), txt,
                     fontname="pgno", fontfile=FONT, fontsize=8, color=grey)
    page.insert_text((34, h - 16), label, fontname="pgno", fontfile=FONT, fontsize=8, color=grey)
doc.save(out)
print("stamped", n, "pages ->", out)
