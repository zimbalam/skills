# Prompt Gemini soát khán giả (bước 7)

Một lượt, phiên mới, khác phiên đoán mù.

Vì sao prompt viết thế này (từ các lần chạy 15–16/12/2026 và từ chính Gemini tự nhận xét ngày 16/12):
- Bỏ điểm 1–10: lệch 0,4–1 điểm giữa hai lần chấm cùng bản.
- Tốc độ giọng ghi là điều không đổi được: giọng đã khoá do người dùng chọn, không tăng tốc; Gemini từng chê bản 3,1 tiếng/giây là chùng dù lỗi nằm ở giọng cũ.
- Hiệu chỉnh độ dài viết gọn bằng tiếng Việt, đặt sau phần khán giả Việt: rubric cũ của Gemini đòi cắt cả Short 14 triệu view; nhưng khối hiệu chỉnh tiếng Anh dài đặt đầu prompt kéo Gemini về nhịp kể kiểu phương Tây.
- CHẶN chỉ cho lỗi kiểm chứng được: Gemini tự nhận hay nâng cảm nhận chủ quan thành CHẶN.
- Không hỏi "câu mở có lộ không": đã đọc hết thì nhìn đâu cũng thấy lộ; việc đó do phép đoán mù đo.
- Chặn bốn tật Gemini tự nhận: moi lỗi cho đủ mục, hài kiểu hoạt hình phi thực tế, câu cảm xúc sến, câu giật tít kiểu review phim. Thêm tật Claude thấy: nêu số liệu nền tảng không nguồn (ngày 16/12 nêu "70–85% người xem là người mới").

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Bạn là người hiểu khán giả TikTok và YouTube Shorts Việt Nam 13–24 tuổi, cả Bắc lẫn Nam. Series "Xôi Lèo Nhèo": người kể Xôi Thịt 15 tuổi, giọng Hà Nội; chung cư cũ ven sông ở một thành phố miền Bắc; mỗi tập một điều nội quy nghe rợn, lời giải là chuyện người thật. Tông: buồn cười trước, căng giữa, cảm động cuối.

Hiệu chỉnh thể loại: truyện kể minh hoạ dài 130–165 giây là bình thường; kênh dẫn đầu thể loại có vài cảnh hài cài manh mối trong 45 giây đầu. Giọng đọc đã khoá, tốc độ không đổi được: {toc_do} tiếng/giây. Không chê "quá dài" hay "đọc chậm"; chỉ nêu đoạn chùng trên 15 giây và câu có thể bỏ mà không mất manh mối hay cảnh hài. Bản này: {so_tieng} tiếng, ước {giay} giây.

KỊCH BẢN (kèm mốc giây ước tính, dòng [HÌNH]/[SFX]): <...>
CHỮ TRÊN MÀN HÌNH (giây đầu, giây cuối): <...>

Trả lời 6 mục, trích nguyên câu liên quan:
1. Hook: chỉ xét 2 câu đầu, [HÌNH]/[SFX] và chữ giây đầu, giả định người xem đang lướt nhanh, có thể tắt tiếng: có điều gì làm ngón tay dừng lại không?
2. Hài: liệt kê cảnh gây cười trước giây 45. Cảnh nào nhìn thấy được, cảnh nào chỉ kể. Nếu yếu, viết câu thay thế cụ thể bằng giọng thiếu niên Hà Nội 15 tuổi: đúng đời sống thật chung cư, không lạm dụng tiếng lóng, người miền Nam vẫn hiểu.
3. Chỗ lướt đi: những giây người xem dễ rời nhất và vì sao; đoạn nào trên 10 giây chỉ kể mà không có chuyển biến hình ảnh.
4. Giọng: câu nào nghe văn dịch, sách vở, sai giọng Hà Nội, hoặc chi tiết đời sống không phải miền Bắc.
5. Cảm xúc ở cao trào và kết: câu nào làm mất cảm xúc.
6. Đóng tập: dòng bút đỏ và câu móc có khiến người xem muốn xem tập khác không; câu hỏi màn hình có trả lời được ngay bằng 2 đến 5 chữ không.
Rồi phần kiểm bản đầy đủ: (a) vì sao có điều luật (một câu); (b) Xôi đã làm gì khiến kết quả thay đổi (một câu); (c) với từng mắt xích dưới đây: khán giả thấy nó lần đầu ở câu, hình hay âm thanh nào (trích); Xôi biết nó từ lúc nào; nó có chỉ xuất hiện đúng lúc cần dùng không; nếu không tìm thấy thì ghi "vắng": <liệt kê mắt xích, không đánh dấu cái nào quan trọng>.

Luật trả lời:
- Mục nào ổn thì ghi "Đạt, không cần sửa". Không moi lỗi cho đủ mục.
- Chỉ đề xuất CHẶN cho lỗi kiểm chứng được: 5 giây đầu không có biến cố hay yếu tố lạ; đoạn trên 15 giây chỉ kể/giải thích không có hình mới hay bước ngoặt; câu sai giọng Hà Nội, sai đời sống miền Bắc hoặc văn dịch gây cụt hứng; kết bằng bài học hoặc câu triết lý; câu hỏi màn hình quá 10 chữ. Góp ý về độ hài, độ cảm động tối đa là NÊN SỬA.
- Câu cảm xúc thay thế phải mộc, tiết chế; không viết sến; không thêm câu giật tít kiểu "nhưng không ai ngờ điều xảy ra sau đó".
- Không chấm điểm, không đánh giá bản đã sẵn sàng hay chưa.
- Số liệu về nền tảng mà không chắc thì ghi "(ước đoán)".
Kết thúc bằng: "Đề xuất CHẶN: <số>".
```
