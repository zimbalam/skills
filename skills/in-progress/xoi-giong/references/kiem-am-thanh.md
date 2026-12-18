# Kiểm âm thanh: máy đo và Gemini nghe

Đọc khi kiểm một đoạn thu hoặc một bản ghép. Mọi phép chạy trên đúng tệp sẽ gửi; báo cáo ghi sha256 hoặc md5 luồng âm thanh của tệp đó. Ngưỡng dưới đây là số của người làm, trừ khi ghi khác.

## Máy đo

| Phép | Cách | Đạt khi |
|---|---|---|
| Đúng lời | Máy chép lời (Whisper), so từng chữ với bản lời thu | Không thiếu, thừa, đảo, lặp câu. Chữ lệch lẻ: sang bước "chữ đáng ngờ" |
| Đỉnh | Đỉnh thật (dBTP) của tệp gốc và của bản đã cân | Tệp gốc không vượt 0 dBFS; bản đã cân không vượt -1,5 dBTP |
| Mức âm | LUFS cả bài và từng vai | Báo số; các vai lệch nhau quá 3 LU thì chỉnh hệ số |
| Quãng lặng | Dò lặng ở -45 dB, liệt kê vị trí và độ dài | Quãng nghỉ ở mối nối đúng bảng ghép; trong một đoạn không có quãng lặng ngoài ý trên 1 giây |
| Tốc độ | Số tiếng chia số giây, cắt lặng hai đầu | Báo số cho khâu kịch bản |
| Độ đục | Mức dải dưới 1 kHz trừ mức dải 4 đến 9 kHz | Chỉ để gắn cờ: chênh trên 20 dB thì ghi "có thể đục" (một giọng bị người dùng chê "ngang ngang" đo được 24 dB, giọng khác 14 đến 16 dB). Không dùng số này để loại giọng thay người dùng |

Bẫy đã dính: bộ chặn đỉnh `alimiter` của ffmpeg mặc định tự nâng mức, tức là nén. Không dùng nó. Cân âm lượng bằng bộ lọc nhân hệ số.

## Chữ đáng ngờ

Máy chép lời sai một chữ chưa phải là giọng đọc sai. Whisper chép giọng Xôi (nhân bản xieuqua) "chắn" thành "chẳng", "cột" thành "cụt", "tôi" thành "tui"; người dùng nghe cả ba và xác nhận tròn chữ.

1. Tra sổ tai người dùng trong bảng đặc tính: chữ đó với giọng đó đã được xác nhận chưa. Rồi thì thôi.
2. Chưa thì cắt câu chứa chữ đó, đệm 1 giây lặng hai đầu nếu ngắn hơn 3 giây, cho Gemini chép mù (không đưa lời).
3. Gemini cũng chép sai, hoặc không nghe được: đưa người dùng mốc giây, mã đoạn và liên kết tệp. Không thu lại trước khi họ nghe.
4. Người dùng trả lời: ghi vào sổ tai người dùng theo mục 6 của skill.

## Gemini nghe

- Việc của Gemini: chép mù câu khó; so cặp; nghe trọn bản ghép tìm chỗ hụt nhịp, mối nối lộ, âm lượng nhảy.
- Mỗi phiên so cặp có một cặp A-A (hai bản giống hệt) và một tệp bẫy khác hẳn chất giọng. Gemini không bắt được cặp A-A thì bỏ cả phiên.
- Phiên nào không mô tả âm thanh theo mốc giây, chỉ trả bản chép lời, hoặc trả rỗng: bỏ, ghi "chưa nghe được". Gemini hay như vậy với mp3 dài và với tệp rất ngắn.
- Tệp cho Gemini chỉ được cân bằng hệ số nhân. Nhận xét của Gemini trên tệp đã nén chỉ là gợi ý nên thử gì trước.
- Kết quả thô lưu kèm sha của tệp đã nghe. Bản ghép đổi thì kết quả cũ không còn tính.
- Gemini không được loại giọng thay người dùng, và không được dùng để đổi lượt người dùng đã chọn.

## Báo cáo kèm tin gửi

Ba cột: máy đã đo gì và ra số nào; Gemini đã nghe gì (hoặc "chưa nghe được"); điều gì chưa ai kiểm. Kèm các mốc giây nhờ người dùng để ý, mỗi mốc có mã đoạn.
