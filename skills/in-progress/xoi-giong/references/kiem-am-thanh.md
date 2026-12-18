# Kiểm âm thanh: máy đo và Gemini nghe

Đọc khi kiểm một đoạn thu hoặc một bản ghép. Mọi phép chạy trên đúng tệp sẽ gửi; báo cáo ghi sha256 hoặc md5 luồng âm thanh của tệp đó. Ngưỡng dưới đây là số của người làm, trừ khi ghi khác.

## Máy đo

| Phép | Cách | Đạt khi |
|---|---|---|
| Đúng lời | Máy chép lời (tập 1 dùng Whisper cỡ medium, tiếng Việt; ghi tên model vào báo cáo), so từng chữ với bản lời thu | Không thiếu, thừa, đảo, lặp câu. Chữ lệch lẻ: sang bước "chữ đáng ngờ" |
| Đỉnh | Đỉnh thật (dBTP) của tệp gốc và của bản đã cân; đếm chuỗi từ 3 mẫu liền nhau chạm -0,1 dBFS trở lên trên tệp gốc | Tệp gốc không vượt 0 dBFS và không có chuỗi mẫu chạm đỉnh (có thì nghe kiểm tiếng rè); bản đã cân không vượt -1,5 dBTP |
| Mức âm | LUFS cả bài, từng vai, từng đoạn | Báo số. Các vai lệch nhau quá 3 LU, hoặc hai đoạn liền nhau lệch quá 4 LU (trừ tiếng hét và tiếng đám đông), thì chỉnh hệ số của đoạn. Một đoạn có đỉnh nhọn không kéo lên được: hạ các đoạn khác xuống theo nó, chấp nhận cả bài nhỏ hơn; không nén, không tạo lại chỉ vì chuyện này |
| Không nén, không đổi tốc độ | Đọc chuỗi bộ lọc trong mã ghép; so độ dài đoạn trong bản ghép với tệp gốc trừ phần cắt lặng | Chỉ có cắt lặng và nhân hệ số; độ dài lệch không quá 0,02 giây |
| Quãng lặng | Dò lặng, liệt kê vị trí và độ dài (tập 1: ngưỡng -40 dB, từ 0,6 giây, trên từng lần tạo) | Quãng nghỉ ở mối nối đúng bảng ghép; trong một đoạn không có quãng lặng ngoài ý trên 1 giây |
| Tốc độ | Số tiếng chia số giây, cắt lặng hai đầu | Báo số cho khâu kịch bản |
| Độ đục | Mức dải dưới 1 kHz trừ mức dải 4 đến 9 kHz | Chỉ để gắn cờ: chênh trên 20 dB thì ghi "có thể đục" (một giọng bị người dùng chê "ngang ngang" đo được 24 dB, giọng khác 14 đến 16 dB). Không dùng số này để loại giọng thay người dùng |

Bẫy đã dính: bộ chặn đỉnh `alimiter` của ffmpeg mặc định tự nâng mức, tức là nén. Không dùng nó. Cân âm lượng bằng bộ lọc nhân hệ số.

## Chữ đáng ngờ

Máy chép lời sai một chữ chưa phải là giọng đọc sai. Whisper chép giọng Xôi (nhân bản xieuqua) "chắn" thành "chẳng", "cột" thành "cụt", "tôi" thành "tui"; người dùng nghe cả ba và xác nhận tròn chữ.

1. Tra sổ tai người dùng trong bảng đặc tính. Chỉ bỏ qua khi khớp đủ bốn thứ: chữ, chữ máy chép nhầm thành, giọng, model. Khớp thì thôi.
2. Chưa thì cắt câu chứa chữ đó, đệm 1 giây lặng hai đầu nếu ngắn hơn 3 giây, cho Gemini chép mù (không đưa lời).
3. Gemini cũng chép sai, hoặc không nghe được: nếu đoạn đó còn một lần tạo khác ở cấu hình mốc không dính chữ này thì dùng lần đó. Nếu mọi lần tạo đều dính cùng chữ: đưa người dùng mốc giây, mã đoạn và liên kết tệp, không tạo thêm trước khi họ nghe.
4. Người dùng trả lời: ghi vào sổ tai người dùng theo mục 6 của skill.

## Gemini nghe

- Việc của Gemini: chép mù câu khó; so cặp; nghe trọn bản ghép tìm chỗ hụt nhịp, mối nối lộ, âm lượng nhảy.
- Mỗi phiên so cặp có một cặp A-A (hai bản giống hệt) và một tệp bẫy khác hẳn chất giọng. Phiên chỉ tính khi Gemini chỉ đúng cả cặp A-A lẫn tệp bẫy; trượt một trong hai thì bỏ cả phiên.
- Phiên nào không mô tả âm thanh theo mốc giây, chỉ trả bản chép lời, hoặc trả rỗng: bỏ, ghi "chưa nghe được". Gemini hay như vậy với mp3 dài và với tệp rất ngắn.
- Tệp cho Gemini chỉ được cân bằng hệ số nhân. Nhận xét của Gemini trên tệp đã nén chỉ là gợi ý nên thử gì trước.
- Kết quả thô lưu kèm sha của tệp đã nghe. Bản ghép đổi thì kết quả cũ không còn tính.
- Gemini không được loại giọng thay người dùng, và không được dùng để đổi lượt người dùng đã chọn.

## Báo cáo kèm tin gửi

Ba cột: máy đã đo gì và ra số nào; Gemini đã nghe gì (hoặc "chưa nghe được"); điều gì chưa ai kiểm. Kèm các mốc giây nhờ người dùng để ý, mỗi mốc có mã đoạn.
