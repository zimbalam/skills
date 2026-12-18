# Thu và ghép lời cả tập

Đọc khi bắt đầu thu từng đoạn, khi lập bảng ghép, khi người dùng xin sửa một câu, hoặc khi công cụ trục trặc. Con số nào là của người làm (chưa phải lời người dùng) thì có ghi.

## Đầu vào, và thiếu thì làm gì

| Đầu vào | Phải có | Nếu thiếu |
|---|---|---|
| Kịch bản đã duyệt | Mã trong sổ (loại L), sha256, lời duyệt | Dừng thu |
| Bản lời thu | Mã đoạn, thứ tự, vai, lời chuẩn, lời gửi máy | Lập theo file "bản lời thu" của skill `xoi-kich-ban`, cho máy so chữ |
| File khoá của tập | Mục A, mục B | Tạo theo luật chung; chép các điều người dùng đã chốt kèm lời và giờ |
| File giọng series | Vai, công cụ, giọng, model, thông số, mã tệp mẫu | Vai chưa có dòng thì thử và xin chốt |
| Sổ tệp duyệt | Theo luật chung | Tạo trước khi gửi tệp đầu tiên |
| Nhật ký quyền dùng giọng | Giọng nào, ai xác nhận, lời, giờ | Dừng phần giọng nhân bản liên quan |
| Bảng đặc tính model | Ngày đọc tài liệu gần nhất | Đọc lại tài liệu trước khi thử |
| Trần độ dài của tập | Theo khâu kịch bản (series hiện tại: dưới 3 phút cả video) | Hỏi khâu kịch bản |

## Nhật ký mỗi lần tạo

Tệp TSV (UTF-8), một dòng cho mỗi lần tạo, chỉ thêm, không sửa. Mã lần tạo có dạng `<mã đoạn>-L<số>`. Trước khi gửi, đếm trên nhật ký: số dòng có cấu hình định thu khác cấu hình đọc lại phải bằng 0; mỗi dòng phương án khác dòng mốc cùng đoạn đúng một ô, đúng ô đã ghi.

`mã lần tạo | giờ | mã đoạn | vai | công cụ | giọng và mã giọng | model | cấu hình định thu | cấu hình đọc lại từ trang | lời gửi máy nguyên văn | là mốc hay phương án (đổi gì) | tên tệp gốc | sha256 | đỉnh tệp gốc | độ dài`

## Bảng ghép

Bảng ghép là thứ duy nhất mã ghép đọc: tệp TSV hoặc JSON, thời gian tính bằng giây, hệ số nhân ghi bằng dB. Thời điểm đặt do mã cộng dồn từ độ dài và khoảng nghỉ; chỉ nhập tay cho các lớp chồng nhau. Mỗi đoạn một dòng:

`mã cảnh | mã đoạn | vai | mã tệp nguồn và sha256 | cắt lặng đầu, cuối | thời điểm đặt | hệ số nhân | nghỉ sau | nhóm lớp | trạng thái duyệt của nguồn`

- Cắt lặng đầu và cuối mỗi đoạn ở ngưỡng -45 dB, trừ tiếng hô của đám đông (không cắt đuôi). Mã ghép tập 1 cắt sát, không đệm, không làm mờ đầu cuối, và bản đó đã được duyệt; nghe thấy cụt phụ âm hay tiếng tách ở mối nối thì thêm đệm ngắn và ghi vào mục B.
- Khoảng nghỉ đã có trong bản người dùng duyệt ở tập "Một Cái Tivi": 0,6 giây giữa hai cảnh, 0,5 giây quanh câu thoại, 0,9 giây sau tiếng hô của đám đông, 0,3 giây giữa lời dẫn "Bố gật gù:" và câu của bố. Đây là số của người làm, nằm trong bản đã được duyệt cả bài. Tập nào cũng chép bảng khoảng nghỉ mình dùng vào mục B của file khoá, kể cả khi dùng lại số này.
- Mối nối đặt ở chỗ nghỉ giữa hai câu, không nối giữa câu.
- Tiếng nhiều lớp (đám đông): mỗi lớp một dòng cùng "nhóm lớp", có độ lệch thời gian và hệ số riêng; mã dựng lớp nằm trong gói bàn giao để tái tạo được. Đổi một lớp thì cả nhóm là tệp mới, mã mới, người dùng nghe lại.
- Thay một dòng nguồn thì chạy lại: máy chép lời của đoạn đó, hai mối nối hai bên, và toàn bộ phép kiểm bản cuối.

## Đầu ra

- Tệp gốc từng đoạn: giữ đúng định dạng công cụ trả về, không chuyển mã.
- Bản ghép: xuất wav trước, rồi mp3 để nghe từ đúng tệp wav đó; ghi tần số lấy mẫu, số kênh và tốc độ bit thật vào sổ (đọc bằng ffprobe, không ghi theo trí nhớ). Bản tập 1 được duyệt là mp3 192 kb/s, 44.100 Hz, một kênh; dùng lại nếu không có lý do đổi.
- Mức âm: trần đỉnh -1,5 dBTP là luật; mức âm cả bài không có đích cứng. Cách tập 1 đã làm: nhân hệ số từng đoạn về cùng -16 LUFS sau khi cắt lặng, ghép, rồi hạ một hệ số chung cho cả bài tới khi đỉnh dưới trần (hạ 1,7 dB, ra -17,8 LUFS, đỉnh -1,6 dBTP). Báo mức âm đạt được.
- Lời dẫn nằm trên rãnh riêng, không trộn sẵn nhạc.
- Bài vượt trần độ dài: xem mục 4.7 của skill.

## Vòng sửa khi người dùng xin thu lại một câu

1. Xác định đúng mã bản ghép và mã đoạn; chép nguyên văn lời người dùng và giờ.
2. Khoá mọi đoạn không bị nhắc tới: bảng ghép mới giữ nguyên dòng và sha của chúng.
3. Tạo đoạn thay thế, mã mới. Nếu lời người dùng là đổi cách diễn thì đó là cấu hình hoặc lời gửi máy mới: ghi vào file khoá trước khi tạo.
4. Ghép lại từ bảng ghép, không vá trên tệp âm thanh cũ.
5. Kiểm đoạn thay, hai mối nối bên cạnh, toàn bộ bản xuất mới. Đoạn không đổi: so trên bảng ghép (sha nguồn, cắt lặng, hệ số riêng phải trùng bản cũ). Nếu hệ số cả bài không đổi thì cắt đúng khoảng của từng đoạn đó ở hai bản wav và so md5; nếu hệ số cả bài đổi thì mức âm từng đoạn đó chỉ được lệch đúng bằng mức đổi ấy.
6. Gửi bản mới, mã mới, kèm danh sách thay đổi. Dòng sổ của bản cũ và lời duyệt cũ giữ nguyên.

## Khi trục trặc

| Chuyện | Làm gì |
|---|---|
| Mã băm kịch bản lệch sổ | Dừng thu, tìm đúng bản |
| Trang không giữ giá trị đã nhập | Không tạo; ghi lý do; thử model khác nếu vai chưa chốt |
| Công cụ lỗi liên tiếp | Thử lại tối đa ba lần cho một lần tạo (số của người làm), rồi dừng đoạn đó và báo |
| Thẻ trình duyệt bị đóng giữa lô | Mở lại, đọc nhật ký, làm tiếp từ lần tạo dở |
| Model đòi mua hoặc nâng cấp | Bỏ lượt, ghi lý do |
| Bộ lọc quyền của máy chặn một bước | Không lách; báo người dùng |
| Gemini chỉ trả bản chép lời hoặc trả rỗng | Ghi "chưa nghe được"; đưa mốc giây cho tai người dùng |
| Máy chép lời và tai người khác nhau | Tai người thắng; ghi vào sổ tai người dùng |
| Gói bàn giao tải lại không khớp | Chưa tính là đã bàn giao |

## Ghi chú công cụ (đúng ngày 18/12/2026, kiểm lại khi dùng)

- Vibi, trang giọng nhân bản: "Use" giữ model và thông số của lần trước; "Reset values" đưa về Speech 2.8 HD, Vietnamese, tốc độ 1, cao độ 0, âm lượng 1.
- Vibi, Speech 02 HD: thanh tốc độ kẹt ở 0,89.
- Vibi: tải tệp bằng địa chỉ âm thanh của chính lần tạo trên trang; lưu qua hộp thoại tải của trình duyệt tự động hay lỗi.
- Đếm số tiếng để tính tốc độ: dùng `scripts/kiem_loi.py dem` của skill `xoi-kich-ban`, không đếm tay.
- Vbee 5.0: không cho tạo lại cùng lời cùng giọng; tải qua thanh phát.
- Khoá API ElevenLabs đang có: thiếu quyền chuyển giọng (speech_to_speech), không xuất được pcm, không gọi được danh sách model. Không sửa khoá; cần thì người dùng làm trên giao diện.
- Gọi Gemini bằng agy.exe trực tiếp; kiểm rằng câu trả lời nhắc lại đúng câu hỏi.
