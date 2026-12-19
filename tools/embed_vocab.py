"""Nhúng vocab.json vào index.html và xuất danh sách từ dễ đọc (CSV + Markdown).

Chạy: python embed_vocab.py <thư mục dự án>
"""
import csv, json, re, sys
from pathlib import Path

root = Path(sys.argv[1])
vocab = json.loads((root / "vocab.json").read_text(encoding="utf-8"))

# ---------- 1. nhúng vào index.html ----------
START, END = "<!-- VOCAB:START -->", "<!-- VOCAB:END -->"
lines = ",\n".join(json.dumps(v, ensure_ascii=False).replace("<", "\\u003c") for v in vocab)
block = (f'{START}\n<script id="vocab-data" type="application/json">\n[\n{lines}\n]\n</script>\n{END}')
html = (root / "index.html").read_text(encoding="utf-8")
if START in html:
    html = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, html, flags=re.S)
else:
    anchor = "<script>\n(() => {"
    assert html.count(anchor) == 1, "không tìm thấy chỗ chèn"
    html = html.replace(anchor, block + "\n" + anchor)
(root / "index.html").write_text(html, encoding="utf-8", newline="\n")

# ---------- 2. danh sách từ theo Part / Test ----------
POS = {"n": "danh từ", "v": "động từ", "adj": "tính từ", "adv": "trạng từ", "prep": "giới từ"}
DESC = {1: "Mô tả tranh", 2: "Hỏi – đáp", 3: "Hội thoại", 4: "Bài nói ngắn",
        5: "Điền vào câu", 6: "Điền đoạn văn", 7: "Đọc hiểu"}
num = lambda s: int(re.search(r"\d+", s).group())
rows = sorted(vocab, key=lambda v: (num(v["s"]), num(v["t"])))  # sort ổn định: giữ thứ tự trong sách

with open(root / "tu-vung.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Part", "Test", "Từ", "Từ loại", "Nghĩa"])
    for v in rows:
        w.writerow([num(v["s"]), num(v["t"]), v["w"], POS.get(v["p"], "cụm từ"), v["m"]])

md = ["# Từ vựng ETS 2023 theo Part và Test", "",
      f"{len(vocab)} từ, xếp theo Part 1–7 rồi Test 1–10. Bản bảng tính: `tu-vung.csv`.", ""]
cur = None
for v in rows:
    p, t = num(v["s"]), num(v["t"])
    if p != (cur or (None,))[0]:
        md += ["", f"## Part {p} · {DESC[p]}"]
    if (p, t) != cur:
        md += ["", f"### Part {p} · Test {t}", "", "| Từ | Từ loại | Nghĩa |", "| --- | --- | --- |"]
        cur = (p, t)
    cell = lambda s: s.replace("|", "\\|")
    md.append(f"| {cell(v['w'])} | {POS.get(v['p'], 'cụm từ')} | {cell(v['m'])} |")
(root / "TU-VUNG.md").write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")

print("embedded", len(vocab), "words; index.html", (root / "index.html").stat().st_size, "bytes")
