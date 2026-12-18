# Chỗ để tệp và mã

Đọc khi bắt đầu một tập mới hoặc khi không biết một tệp, một đoạn mã nằm ở đâu. Skill này không tự chứa kịch bản, sổ hay mã của từng tập: chúng nằm trong kho dự án. Đường dẫn dưới đây đúng ngày 18/12/2026; kiểm lại trước khi dùng.

## Kho dự án và thư mục của tập

- Kho dự án là thư mục dùng chung `/mnt/project-files/`. Tệp gửi người dùng và gói bàn giao đều đặt ở đó; liên kết trong tin nhắn trỏ thẳng vào tệp.
- Thư mục của một tập: `/mnt/project-files/tiktok/hanh-tinh/<tên-tập>/`. Tập 1: `.../hanh-tinh/mot-cai-tivi/`.
- Trong thư mục tập: `CHOT_tap<số>.md`, `SO_TEP_DUYET_tap<số>.md`, kịch bản đã duyệt, và `giong/` cho mọi thứ của khâu giọng.
- Trong `giong/`: mỗi đợt gửi một thư mục con; tệp có mã duyệt ở đầu tên, hai chữ số (`T2-G-01_...`); tệp gốc của đợt đó nằm chung trong MỘT zip, sổ ghi sha của từng tệp bên trong.
- File giọng đã chốt của series: `giong/GIONG_CHOT_hanh_tinh.md` trong thư mục tập 1. Tập sau đọc tệp này, và chép nó sang thư mục mình khi có vai mới được chốt.
- Lời người dùng xác nhận quyền dùng giọng nhân bản nằm trong file giọng series và trong sổ tập 1. Giọng đã có lời xác nhận thì không hỏi lại; giọng nhân bản mới thì hỏi.
- Bàn giao của khâu giọng: `/mnt/project-files/tiktok/ban-giao/`.

## Mã đã chạy ở tập 1

Nằm trong `giong/x1_5/X1_5_tho.zip` của tập 1. Giải nén ra thư mục riêng, đọc trước khi chạy, sửa đường dẫn cho tập mới; mã sửa xong thì Codex soát trước khi dùng.

| Tệp | Việc |
|---|---|
| `vibi_clone.py` | Điều khiển trang giọng nhân bản của Vibi: đặt lại, nhập cấu hình, đọc lại, tạo, tải tệp, ghi nhật ký |
| `kiem_tap.py` | Kiểm từng lần tạo: chép lời so chữ, quãng lặng, đỉnh |
| `ghep_tap.py` | Đọc kế hoạch ghép (`ke_hoach.json`), cắt lặng, nhân hệ số, ghép, xuất, in bảng thời điểm |
| `gem_tap.py`, `gem_luoi.py` | Gọi Gemini chép mù và so cặp |
| `casan_model.py` (trong `giong/v4_nghe_mu/X1_v4_tho.zip`) | Dựng tiếng đám đông nhiều lớp |

Mã so chữ và đếm tiếng: `scripts/kiem_loi.py` của skill `xoi-kich-ban`. Bản lời thu làm theo `references/ban-loi-thu.md` của skill đó (`skills/in-progress/xoi-kich-ban/`).

## Công cụ, và điều không được làm với chúng

- Thu trên máy của người dùng, trong trình duyệt riêng của kênh đã đăng nhập sẵn. Trang đòi đăng nhập thì dừng và nhờ người dùng; không tự đăng nhập, không gõ mật khẩu.
- Gemini: gọi `agy.exe` trực tiếp, kèm tệp âm thanh; kiểm rằng câu trả lời nhắc lại đúng câu hỏi. Mẫu lời hỏi nằm trong `gem_tap.py`.
- ChatGPT: Codex CLI, phiên mới, đưa mã và bảng, hỏi từng câu có số.
- Khoá API đọc từ biến môi trường của máy; không in, không chép vào tệp.

## Trả số liệu cho khâu kịch bản

Ghi tổng số tiếng, tổng số giây, tốc độ cả bài vào dòng sổ của bản lời dẫn đã duyệt và vào bàn giao của khâu giọng. Trần độ dài lời dẫn của tập do khâu kịch bản ghi trong file khoá; chưa có thì hỏi, không tự đặt.
