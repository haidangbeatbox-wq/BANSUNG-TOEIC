# Bắn từ vựng ETS

Game bắn bóng bay để học từ vựng TOEIC. Nghĩa tiếng Việt hiện ở trên, các quả bóng mang từ tiếng Anh trôi xuống thành phố — bắn đúng quả bóng trước khi nó chạm mái nhà.

Danh sách 1714 từ được trích từ sách *Từ Vựng ETS 2023* (Tiếng Anh Cô Hà Hà), học theo Part 1–7 của đề TOEIC:

| Part | Dạng bài | Số từ |
| --- | --- | --- |
| Part 1 | Nghe · Mô tả tranh | 109 |
| Part 2 | Nghe · Hỏi – đáp | 94 |
| Part 3 | Nghe · Hội thoại | 295 |
| Part 4 | Nghe · Bài nói ngắn | 236 |
| Part 5 | Đọc · Điền vào câu | 220 |
| Part 6 | Đọc · Điền đoạn văn | 130 |
| Part 7 | Đọc hiểu | 630 |

## Cách chơi

- **Chọn Part, rồi chọn Test** (Test 1–10 trong Part đó) ở trang chủ. Mỗi Part và mỗi Test có thanh tiến độ riêng. Học xong một Test thì game tự chuyển sang Test tiếp theo, hết Test cuối thì sang Part kế tiếp.
- **Học từ mới** (nên bắt đầu ở đây): mỗi chặng 6 từ. Xem thẻ, nghe phát âm, rồi bắn. Mỗi từ phải bắn đúng ngay lần đầu 2 lần mới tính là thuộc.
- **Ôn từ hay sai**: chỉ đấu lại những từ bạn từng bắn sai.
- **Thử thách tốc độ**: 3 mạng, bóng rơi nhanh dần, có combo và kỷ lục.

Bắn sai không mất điểm ở chế độ học: game dừng lại, giải thích nghĩa của từ bạn vừa bắn và từ đúng, đọc phát âm cho bạn nghe.

| Phím | Tác dụng |
| --- | --- |
| Chuột / chạm | Ngắm và bắn (chạm thẳng vào bóng là trúng bóng đó) |
| `1`–`5` | Bắn thẳng quả bóng số n |
| `H` | Gợi ý: loại bớt một đáp án sai |
| `Enter` | Đóng bảng sửa sai |
| `P` / `Esc` | Tạm dừng |
| `R` | Nghe lại phát âm trên thẻ học |

## Lưu tiến độ

- Tiến độ **tự lưu trong trình duyệt** (localStorage), không cần tài khoản. Tắt máy mở lại vẫn còn, miễn là không xoá dữ liệu trình duyệt và không chơi ở chế độ ẩn danh.
- **Chuyển sang máy khác:** ở trang chủ mở mục "Chuyển tiến độ sang máy khác bằng mã". Máy cũ bấm *Tạo mã* → *Sao chép* rồi gửi mã cho chính mình. Máy mới dán mã vào ô rồi bấm *Nhập mã*. Với mỗi từ, bản học gần đây hơn được giữ lại.

## Danh sách từ vựng

- **[TU-VUNG.md](TU-VUNG.md)** — toàn bộ 1714 từ, xếp theo Part rồi Test, xem thẳng trên GitHub.
- **[tu-vung.csv](tu-vung.csv)** — cùng danh sách, mở bằng Excel hoặc Google Sheets (cột Part, Test, Từ, Từ loại, Nghĩa).

## Chạy trên máy

Từ vựng đã nằm sẵn trong `index.html`, nên chỉ cần mở file đó bằng trình duyệt là chơi được, không cần server.

## Tệp

- `index.html` — toàn bộ game (HTML, CSS, JavaScript, vẽ bằng Canvas) và 1714 từ nhúng sẵn trong thẻ `<script id="vocab-data">`
- `vocab.json` — danh sách từ gốc: `w` từ, `p` từ loại, `m` nghĩa, `t` đề, `s` part
- `tools/extract_vocab.py` — lọc từ vựng từ file PDF ra `vocab.json` (cần `pip install pymupdf`)
- `tools/embed_vocab.py` — nhúng `vocab.json` vào `index.html` và xuất `tu-vung.csv`, `TU-VUNG.md`

Sửa hoặc thêm từ: sửa `vocab.json` (hoặc chạy lại `extract_vocab.py` với file PDF), rồi chạy `python tools/embed_vocab.py .`
