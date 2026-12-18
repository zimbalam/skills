# Bản lời thu: giao kịch bản cho khâu giọng

Bản lời thu là file khâu giọng đọc theo. Nó làm từ kịch bản đã duyệt và chỉ được khác kịch bản ở dấu câu. Mọi điều dưới đây rút từ tập Một Cái Tivi (18/12/2026), nơi người dùng loại nhiều lượt giọng thử rồi mới duyệt được lời dẫn.

## Cách làm

1. Lấy đúng bản kịch bản có mã đã được duyệt trong sổ tệp duyệt. So sha256 trước khi dùng: ở tập Một Cái Tivi, bản trên máy thu cũ hơn bản đã duyệt một câu khép.
2. Mỗi dòng một câu hoặc một cụm đọc liền, theo mẫu: số dòng, vai, lời. Số dòng khớp bảng diễn. Dòng hình và dòng tiếng động không vào file này.
3. Vai lấy từ mục "Vai và giọng" của kịch bản. Câu nào Xôi kể dẫn rồi nhân vật nói ("Bố gật gù:" rồi giọng bố) thì tách thành hai dòng, hai vai.
4. Dấu câu: không đoạn nào quá 12 tiếng mà không có dấu. Được thêm dấu phẩy, đổi phẩy thành chấm, tách câu. Không thêm, bớt hay đổi chữ.
5. Chạy mã so chữ: bỏ hết dấu câu ở cả hai bản thì hai chuỗi chữ phải trùng nhau. Ghi lại từng chỗ dấu câu khác kịch bản.
6. Chỗ bảng diễn ghi nghỉ thì đánh dấu nghỉ theo cú pháp của công cụ giọng đang dùng. Dấu nghỉ không đặt ở đầu hay cuối câu.
7. File này cũng mang mã và vào sổ tệp duyệt như mọi file khác.

## Điều kịch bản cần biết về giọng máy

- Ở lưới thử của tập Một Cái Tivi (mỗi lượt đổi đúng một thứ so với lượt gốc, một câu mẫu cho mỗi vai), đổi dấu câu là thứ đổi rõ nhất chỗ ngắt và nhịp của câu ("Cho ma! Ma nó, cũng xem phim." so với "Cho ma. Ma nó cũng xem phim."); chỉnh tốc độ lệch 0,05 gần như không đổi gì. Đây là một lần đo trên một công cụ, không phải luật chung.
- Không ghi chỉ dẫn diễn kiểu "thì thào", "nói khẽ", "chậm rãi" trong bảng diễn. Một lượt giọng thử có các chỉ dẫn này bị người dùng chê "thều thào như người sắp hết hơi"; chưa tách được bao nhiêu phần là do chỉ dẫn, nên đây là luật phòng. Muốn một câu lắng xuống thì viết câu ngắn và cho nghỉ trước nó.
- Tiếng đệm ghi trong ngoặc (cười khẽ, thở dài) tuỳ công cụ: có công cụ đọc ra tiếng, có công cụ chỉ để lại một quãng lặng. Kịch bản không dựa vào tiếng đệm để gánh miếng hài; miếng hài phải nằm trong chữ.
- Vai người lớn tuổi có thể được thu chậm hơn (bố ở tốc độ 0,8 theo ý người dùng), nên câu của vai đó viết ngắn; câu khép "Vậy là còn ổn. Chưa hỏng lại lần nào." dài 3,3 giây ở tốc độ ấy.
- Máy chép lời có thể chép sai một chữ mà giọng đọc vẫn đúng (ở tập này: "chắn", "cột", "tôi"). Máy chép sai chưa phải là lỗi của câu chữ; chỉ đổi chữ trong kịch bản khi tai người xác nhận là nghe không rõ.

## Điều khâu giọng trả lại cho kịch bản

Sau khi lời dẫn được duyệt, ghi vào hồ sơ tập: tổng số tiếng, tổng số giây, tốc độ tính trên cả bài. Số này là mốc ngân sách chữ cho tập sau, thay cho số ước.
