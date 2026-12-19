"""Lọc từ vựng từ file PDF "Từ Vựng ETS 2023" ra vocab.json.

Cần: pip install pymupdf
Chạy: python tools/extract_vocab.py "đường/dẫn/sách.pdf" vocab.json
Sau đó: python tools/embed_vocab.py .   (nhúng từ vào index.html, xuất tu-vung.csv và TU-VUNG.md)

Mỗi trang của sách là một bảng: STT | Từ | (từ loại) | Nghĩa, đầu trang ghi
"TEST n – Listening/Reading" và "Part n". Mỗi từ chỉ lấy lần xuất hiện đầu tiên.
"""
import json, re, sys
import pymupdf

pdf, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "vocab.json")
doc = pymupdf.open(pdf)

# chữ watermark của trang tải về lẫn vào ô bảng: bỏ các dòng đó
JUNK = re.compile(r"Scan|Stude|Download|lOMoAR|open on", re.I)
POS = re.compile(r"\(?\s*(n|v|adj|adv|prep|conj|pron)\.?\s*\)?", re.I)

words, seen = [], set()
test, part = "?", "?"
for page in doc:
    text = page.get_text()
    m = re.search(r"TEST\s*(\d+)\s*[–-]\s*(\w+)", text, re.I)
    if m:
        test = f"Test {m.group(1)} – {m.group(2).capitalize()}"
    m = re.search(r"Part\s*(\d)", text)
    if m:
        part = "Part " + m.group(1)
    try:
        tables = page.find_tables().tables
    except Exception:
        continue
    for table in tables:
        for row in table.extract():
            cells = [re.sub(r"\s+", " ", c or "").strip() for c in row]
            cells = [c for c in cells if c]
            if len(cells) < 3 or not cells[0].isdigit():   # hàng tiêu đề hoặc hàng hỏng
                continue
            rest = cells[1:]
            word, pos = rest[0], ""
            if len(rest) >= 3 and POS.fullmatch(rest[1]):
                pos, meaning = rest[1].strip("() ").lower(), " ".join(rest[2:])
            else:
                meaning = " ".join(rest[1:])
            meaning = meaning.strip()
            if not meaning or JUNK.search(word) or JUNK.search(meaning):
                continue
            if not re.fullmatch(r"[A-Za-z][A-Za-z\-' ]{1,30}", word):
                continue
            if word.lower() in seen:
                continue
            seen.add(word.lower())
            words.append({"w": word, "p": pos, "m": meaning, "t": test, "s": part})

with open(out, "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(w, ensure_ascii=False) for w in words) + "\n]\n")
print(len(words), "words ->", out)
