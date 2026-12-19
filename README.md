# Bắn từ vựng ETS

Game bắn bóng bay để học từ vựng TOEIC. Nghĩa tiếng Việt hiện ở trên, các quả bóng mang từ tiếng Anh trôi xuống thành phố — bắn đúng quả bóng trước khi nó chạm mái nhà.

Danh sách 1714 từ được trích từ sách *Từ Vựng ETS 2023* (Tiếng Anh Cô Hà Hà), chia theo Test 1–10 (Listening / Reading) và Part 1–7.

## Cách chơi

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

## Chạy trên máy

Trang tải `vocab.json` bằng `fetch`, nên cần mở qua một web server, không mở thẳng file:

```
python -m http.server 8000
```

rồi vào http://localhost:8000.

## Tệp

- `index.html` — toàn bộ game (HTML, CSS, JavaScript, vẽ bằng Canvas)
- `vocab.json` — danh sách từ: `w` từ, `p` từ loại, `m` nghĩa, `t` đề, `s` part
