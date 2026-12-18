# Bản lời thu: giao kịch bản cho khâu giọng

Bản lời thu là file khâu giọng đọc theo. Nó làm từ kịch bản đã duyệt. File này gom những điều quan sát được ở tập Một Cái Tivi (18/12/2026) và những luật đặt ra để không lặp lại lỗi của ngày hôm đó; chỗ nào chỉ là một lần đo thì ghi rõ.

## Ba lớp chữ, không lẫn với nhau

1. **Lời đã duyệt**: phần lời đọc trong kịch bản có mã mà người dùng đã duyệt.
2. **Bản lời thu**: cùng những chữ đó, chia thành lượt lời có mã và vai. Chỉ dấu câu được khác lớp 1.
3. **Lời gửi cho máy**: bản lời thu cộng ký hiệu điều khiển của công cụ giọng (dấu nghỉ). Lớp này do khâu giọng làm và ghi nguyên văn vào sổ tệp duyệt.

## Bảng diễn

Bảng diễn là bảng lập sau khi kịch bản được duyệt, mỗi dòng một lượt lời. Nó là nguồn của bản lời thu, và cũng là bảng khâu hình dùng để vẽ nét mặt và dáng. Cột tối thiểu:

| Mã lượt | Dòng nguồn trong kịch bản | Vai | Lời (nguyên chữ) | Nghỉ sau lượt | Diễn (nét mặt, dáng, giọng) |
|---|---|---|---|---|---|

- **Một lượt lời** là một đoạn do đúng một vai nói liền. Lời kể của Xôi cũng là một vai. Đổi người nói giữa câu thì tách lượt: "Bố gật gù:" là lượt của Xôi, "Vậy là còn ổn. Chưa hỏng lại lần nào." là lượt của bố.
- Lời thuật lại mà không đổi sang giọng nhân vật ("Ông bảo lối thoát hiểm.") vẫn là lượt của Xôi.
- Mã lượt đi theo thứ tự lời đọc. Chèn thêm thì dùng chữ cái (17, 17a), không đánh số lại.
- Cột diễn không ghi "thì thào", "nói khẽ", "chậm rãi". Một lượt giọng thử có các chỉ dẫn này bị người dùng chê "thều thào như người sắp hết hơi". Chưa tách được bao nhiêu phần là do chỉ dẫn, nên đây là luật phòng, áp dụng cho giọng máy.

## Cách làm

1. Xác nhận mã kịch bản đã duyệt trong sổ tệp duyệt và trong mục A của file khoá. Tính lại sha256 của file sẽ dùng và so với sổ. Lệch thì dừng. Ở tập Một Cái Tivi, bản trên máy thu cũ hơn bản đã duyệt đúng một câu khép.
2. Đọc mục A và mục B của file khoá về lời, vai, giọng, câu khép và câu hỏi cuối.
3. Trích lời thật sự được đọc. Không vào bản lời thu: tiêu đề, dòng [HÌNH], dòng [SFX], ghi chú hậu trường, chữ chỉ hiện trên màn hình, nhãn vai. Câu hỏi cuối chỉ vào nếu kịch bản đã duyệt ghi là có đọc. Tiếng đám đông có chữ ("Được rồi!") là một lượt lời; tiếng đám đông không có chữ là tiếng động.
4. Lập bảng diễn. Lượt nào chưa chắc ai nói thì ghi "chưa xác định" và hỏi; không tự gán.
5. Đối chiếu danh sách vai của bảng diễn với mục "Vai và giọng" của kịch bản: hai tập hợp phải bằng nhau.
6. Viết bản lời thu từ bảng diễn, mỗi dòng: mã lượt, một dấu tab, vai, một dấu tab, lời. Lượt dùng tệp có sẵn (tiếng hô đã duyệt) vẫn ghi đủ lời của nó.
7. Sửa dấu câu cho giọng máy. Được: thêm dấu phẩy, đổi phẩy thành chấm, tách câu. Không được: thêm, bớt, đổi chữ, đổi thứ tự, đổi vai.
8. Chạy `python3 scripts/kiem_loi.py so <kịch bản> <bản lời thu>` (chữ và thứ tự phải trùng) và `python3 scripts/kiem_loi.py dem <bản lời thu>` (không cụm nào quá 12 tiếng giữa hai dấu ngắt). Mã không kiểm được vai và nghĩa, nên làm thêm hai việc bằng mắt: soát cột vai từng dòng với bảng diễn; lập bảng mọi chỗ đổi dấu (câu trước, câu sau) và xác nhận từng chỗ không đổi nghĩa, không đổi phạm vi phủ định, không biến câu kể thành câu hỏi. "Không được đi." và "Không, được đi." qua được phép so chữ nhưng khác nghĩa.
9. Chỗ đổi dấu nào làm đổi điều người xem nghe được trước một điểm cắt của phép đoán mù thì chạy lại phép thử theo bảng ở bước 9 của SKILL.md và xin người dùng duyệt chỗ đó.
10. Cấp mã, ghi sổ tệp duyệt (mã nguồn là mã kịch bản), kèm bảng chỗ đổi dấu.

## Khoảng nghỉ

- Nghỉ giữa hai lượt lời ghi ở cột "Nghỉ sau lượt" bằng giây, và được làm bằng khoảng lặng lúc ghép, không bằng ký hiệu trong lời.
- Nghỉ bên trong một lượt lời: trước hết dùng dấu câu. Ký hiệu nghỉ của công cụ chỉ thêm ở lớp 3, đặt giữa hai đoạn chữ, không đặt ở đầu hay cuối lời gửi máy.
- "Nghỉ nửa nhịp trước 'Là tôi.'" nghĩa là: tách "Là tôi." thành câu riêng sau dấu chấm; chưa đủ thì khâu giọng thử thêm ký hiệu nghỉ ở lớp 3 và cho nghe đối chiếu.

## Khi phải đổi chữ sau lúc duyệt

Một chữ nghe không rõ: kiểm lại tệp âm thanh, thu lại, đổi dấu câu trong phạm vi được phép. Máy chép lời chép sai một chữ chưa phải là giọng đọc sai (ở tập này máy chép sai "chắn", "cột", "tôi" của giọng Xôi; người dùng nghe và xác nhận cả ba đều tròn chữ). Nếu tai người xác nhận vẫn không rõ và phải đổi chữ: lập đề nghị sửa thành một bản kịch bản mới có mã mới, nêu lý do, chạy lại phép thử bị ảnh hưởng, xin người dùng duyệt. Không sửa chữ thẳng trong bản lời thu.

## Điều người viết kịch bản nên biết về giọng máy

Mỗi dòng ghi rõ căn cứ. Đặc tính từng model nằm ở skill `xoi-giong`.

- Dấu câu là thứ đổi cách ngắt rõ nhất. Một lần đo: trên giọng cu Tí, chỉ bản viết "Cho ma! Ma nó, cũng xem phim." được máy chép lời chép đúng chữ "Cho ma". Đổi tốc độ 0,05 thì độ dài câu gần như không đổi (một câu của bố, ba mức). Đây là một công cụ, một lần đo.
- Tiếng đệm ghi trong ngoặc (cười khẽ, thở dài) có công cụ không phát ra tiếng nào. Vì vậy không để một miếng hài hay một manh mối phụ thuộc hoàn toàn vào tiếng đệm của giọng máy. Miếng hài vẫn được nằm ở lời, ở hình, hoặc ở cả hai; miếng đã duyệt là chỉ có trên hình thì không đưa vào lời.
- Một vai được người dùng chọn tốc độ chậm (bố ở 0,8) thì đo độ dài câu của vai đó trên câu mẫu trước khi chốt độ dài: câu khép "Vậy là còn ổn. Chưa hỏng lại lần nào." dài 3,3 giây ở tốc độ ấy.

## Điều khâu giọng trả lại cho kịch bản

Sau khi lời dẫn được duyệt, ghi vào hồ sơ tập: mã lời dẫn, tổng số tiếng (kèm quy ước đếm), tổng số giây, và phép đo gồm những gì. Tập Một Cái Tivi: 575 tiếng, 155,8 giây lời dẫn đã ghép, tính cả khoảng nghỉ giữa các lượt, chưa có nhạc hiệu và thẻ kết. Số này là mốc khởi đầu cho tập sau khi dàn giọng và tỉ lệ thoại tương tự; đổi giọng hoặc đổi tỉ lệ thoại thì đo lại.
