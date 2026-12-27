# Chỗ để tệp và mã

Đọc khi bắt đầu một tập mới hoặc khi không biết một tệp, một đoạn mã nằm ở đâu. Skill này không tự chứa kịch bản, sổ hay mã của từng tập: chúng nằm trong kho dự án. Đường dẫn dưới đây đúng ngày 18/12/2026; kiểm lại trước khi dùng.

## Kho dự án và thư mục của tập

- Kho dự án là thư mục dùng chung `/mnt/project-files/`. Tệp gửi người dùng và gói bàn giao đều đặt ở đó; liên kết trong tin nhắn trỏ thẳng vào tệp.
- Thư mục của một tập: `/mnt/project-files/tiktok/hanh-tinh/<tên-tập>/`. Tập 1: `.../hanh-tinh/mot-cai-tivi/`.
- Trong thư mục tập: `CHOT_tap<số>.md`, `SO_TEP_DUYET_tap<số>.md`, kịch bản đã duyệt, và `giong/` cho mọi thứ của khâu giọng.
- Trong `giong/`: mỗi đợt gửi một thư mục con; tệp có mã duyệt ở đầu tên, hai chữ số (`T2-G-01_...`); tệp gốc của đợt đó nằm chung trong MỘT zip, sổ ghi sha của từng tệp bên trong.
- File giọng đã chốt của series: `giong/GIONG_CHOT_hanh_tinh.md` trong thư mục tập 1, và chỉ có một tệp đó (ngày 25/12/2026 nó đã có các vai tập 2 và dẫn sang file khoá tập 3 tới 5; `tet-2027/giong/` không có bản sao). Tập sau đọc tệp này và thêm dòng vào chính nó khi có vai mới được chốt; không chép thành bản riêng.
- Lời người dùng xác nhận quyền dùng giọng nhân bản nằm trong file giọng series và trong sổ tập 1. Giọng đã có lời xác nhận thì không hỏi lại; giọng nhân bản mới thì hỏi. Giọng thu qua Vibi (MiniMax và ElevenLabs) được dùng cho video đăng công khai theo lời người dùng 22/12/2026 10:56; khi tập đi tới gói đăng, mỗi giọng và mỗi công cụ có một dòng trong sổ giấy phép của gói (luật A14), nên bàn giao của khâu giọng phải liệt kê đủ: vai, công cụ, model, giọng thư viện hay nhân bản hay thiết kế.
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

## Mã đã chạy ở loạt Tết (24/12/2026)

Nằm trong `/mnt/project-files/tiktok/hanh-tinh/tet-2027/giong/`. Bản thu từng tập ở `thu-tap2` tới `thu-tap5`, mỗi thư mục có bản lời thu (`ban-loi-thu_tap<số>.tsv`), bảng mã tác vụ từng lượt (`L1.tsv`, `L2.tsv`...), bảng ghép từng bản nháp và `tep-goc_tung-doan.zip`.

| Tệp | Việc |
|---|---|
| `thu-tap5/ghep4.py` (cùng tệp ở `thu-tap4/`) | Mã ghép bản cuối của tập 4 và 5: đọc bảng ghép, cắt lặng, đệm đầu, vuốt đuôi, nhân hệ số, rút nghỉ, xuất; nhận nguồn dạng `tệp@giây-giây`. Mặc định cho tập mới |
| `thu-tap3/ghep2.py` | Rút quãng nghỉ |
| `thu-tap4/ghep3.py` (cùng tệp ở `thu-tap5/`; KHÔNG có ở `thu-tap3/`) | Rút rồi trả nghỉ ở chỗ hài; theo sổ, bản tập 3 được duyệt ghép bằng mã này. Không có đệm đầu, vuốt đuôi |
| `thu-tap2/ghep_t2.py`, `tat_tach.py`, `tat_bup.py` | Mã ghép của tập 2; tắt tiếng tách, tiếng bụp |
| `thu-tap5/bama.py` | Chấm chữ đầu câu "Bà" hay "Mà" |
| `thu-tap4/dam_dong2.py`, `thu-tap5/dam_dong5b.py` | Trộn tiếng đám đông có một giọng dẫn |
| `thu-tap4/tat.py` | Tắt một tiếng tách theo mốc giây |
| `thu-tap4/nay.py` | Nâng cao độ và độ nảy của một câu (phương án hậu kỳ, mục 4.9 của skill; chưa lần nào được người dùng chọn) |
| `goi.py` | Đóng gói đợt gửi và ghi sổ |

Tệp khoá và sổ tệp của loạt Tết nằm trong `tet-2027/kich-ban/<tập>/`, không nằm trong `giong/`. Nhật ký cả loạt: `giong/NHAT-KY_giong-tet.md`.

## Công cụ, và điều không được làm với chúng

- Thu qua kết nối Vibi Voice (người dùng 23/12/2026: "sau không cần phải đăng nhập ở profile nữa"). Chỉ khi kết nối không làm được việc (ví dụ model không có trong kết nối) mới thu trên máy của người dùng, trong trình duyệt riêng của kênh đã đăng nhập sẵn. Trang đòi đăng nhập thì dừng và nhờ người dùng; không tự đăng nhập, không gõ mật khẩu.
- Gemini: gọi `agy.exe` trực tiếp, kèm tệp âm thanh; kiểm rằng câu trả lời nhắc lại đúng câu hỏi. Mẫu lời hỏi nằm trong `gem_tap.py`.
- ChatGPT: Codex CLI, phiên mới, luôn ghi model và mức suy nghĩ (astra xhigh, không dùng ultra). Soát mã thì đưa mã và bảng, hỏi từng câu có số. Nghe thì đưa tệp âm thanh và bản lời, hỏi chữ sai và tiếng thừa theo mốc giây. Cờ của `codex exec` (người dùng, 28/12/2026): lượt soát mã, soát chữ, soát ảnh bắt buộc có `--ephemeral`, viết ngay trong mã chạy, để phiên không lưu lên ổ C. Lượt NGHE thì không dùng cờ này: lưu phiên, chạy xong nén tệp phiên và bản đọc nhật ký sang ổ D, không tự xoá bản ở ổ C. Bằng chứng đã nghe là phần tử `input_audio` trong tệp phiên (đọc JSON, cộng số giây cho từng tệp); luồng lỗi của lệnh có lượt không ghi giây tiếng nào dù model nghe thật.
- Khoá API đọc từ biến môi trường của máy; không in, không chép vào tệp.

## Trả số liệu cho khâu kịch bản

Ghi tổng số tiếng, tổng số giây, tốc độ cả bài vào dòng sổ của bản lời dẫn đã duyệt và vào bàn giao của khâu giọng. Trần độ dài lời dẫn của tập do khâu kịch bản ghi trong file khoá; chưa có thì hỏi, không tự đặt.
