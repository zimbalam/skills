# Prompt ChatGPT (bước 6 soát logic, và bước 8 kiểm bản đầy đủ)

Thay cho mẫu review 4 mục cũ.

Mỗi lượt một phiên mới, thư mục tạm trống.

Vì sao prompt viết thế này (rút từ các lần chạy 13–16/12/2026 và từ chính ChatGPT tự nhận xét ngày 16/12):
- Không hỏi "sẵn sàng chưa": 7/7 lần ChatGPT trả "chưa" và moi thêm lỗi nhỏ.
- Bắt đề xuất nhãn kèm bằng chứng, Claude chốt: để biết lúc dừng.
- Mắt xích thiếu thì chỉ ra hai nhịp ở hai phía, không bắt trích một câu (cái thiếu không có câu để trích).
- Tách điều người xem biết và điều nhân vật biết ở mỗi nhịp: khi đã biết đáp án, ChatGPT dễ hợp thức hoá manh mối.
- Đánh giá quyết định theo điều nhân vật biết: ChatGPT hay coi quyết định liều của đứa 15 tuổi là phi logic, và hay đề xuất thêm lời giải thích; nên ưu tiên một hành động nhìn thấy được.
- Không đề xuất cốt truyện khác: việc chọn hướng xong ở bước 3.
- Đánh dấu chi tiết thực tế chưa chắc để Claude kiểm, không phán chắc từ một từ đứng riêng.

## Bước 6: soát logic (dùng lại nguyên prompt này cho lượt soát chốt bản đem trình)

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Bạn là biên tập viên soát logic cho series video ngắn tiếng Việt "Xôi Lèo Nhèo": người kể Xôi Thịt 15 tuổi, 68 cân, hay hỏi dai, giọng Hà Nội. Mỗi tập cậu tới một "hành tinh ký ức": một thói quen đời thường thời 8x 9x phóng to thành cả hành tinh, nơi có một cái lệ nghe lạ. Lời giải là chuyện người thật, không có ma; Xôi tự gỡ nút bằng tật của mình. Tập mở thẳng ở hành tinh, khép ở nhà Xôi (nhà ở quê gần chợ, có bà nội, mẹ, bố làm thợ sửa máy tính).

SÁU LUẬT CỦA THẾ GIỚI (vi phạm luật nào cũng là lỗi):
1. Chỉ địa lý được phóng đại; người, vật, thời tiết như ngoài đời.
2. Đồ vật chạy đúng như đời thật, không phép lạ.
3. Cái lệ do người đặt: nói được ai, từ bao giờ, vì sao người khác theo.
4. Phá lệ chỉ có hậu quả đời thường.
5. Ít nhất hai manh mối trước lời giải.
6. Điều đã kể về một hành tinh ở tập trước phải còn đúng.

HỒ SƠ SERIES (trích): <...>
GHI CHÚ TRA KÝ ỨC (bảng chi tiết có nguồn và phần hư cấu): <...>
SỔ MANH MỐI NHÁP CỦA TẬP: <...>
ĐÁP ÁN CHÍNH VÀ MẮT XÍCH THIẾT YẾU: <...>
KỊCH BẢN (lời, dòng [HÌNH]/[SFX], chữ trên màn hình): <...>

Trước khi soát, lập bảng ngắn theo nhịp: người xem đã biết gì; Xôi đã biết gì.

Trước tiên nhắc lại ngắn gọn bảy mục bạn được hỏi. Rồi soát 7 mục:
1. Mâu thuẫn trong tập hoặc với hồ sơ (số, tuổi, số năm, giờ, tính cách). Trích cả hai chỗ xung đột.
2. Mắt xích nhân quả: việc xảy ra mà chưa có lý do; nhân vật tới đúng lúc không có lý do đã cài; Xôi dùng điều Xôi chưa thể biết; phần mở hứa một điều mà diễn biến không trả. Với mắt xích thiếu: chỉ ra nhịp trước và nhịp sau, nói điều người xem chưa thể suy ra.
3. Manh mối: cài mà không trả, trả mà chưa cài, chi tiết không có việc.
4. Thực tế và an toàn: đồ vật thời đó có chạy đúng như đời thật không; chi tiết ký ức nào không có trong ghi chú tra ký ức mà được kể như chuyện ai cũng từng sống; chi tiết sai với đời sống quê miền Bắc (ghi "cần Claude kiểm" nếu không chắc); hành vi nguy hiểm được kể như không có hậu quả.
5. Tật của Xôi: giữ nguyên hoàn cảnh, bỏ tật đã cài; mắt xích nào của cách gỡ mất đi? Nếu không mắt xích nào mất, ghi lỗi.
6. Cái lệ và hành tinh: lệ có bám đúng câu chữ ở câu mở suốt tập không; phạm vi của lệ có rõ không (cấm gì, với ai, lúc nào); vì sao cả sân theo lệ suốt bao năm mà không ai hỏi; nếu trong tập có hai sự việc giống nhau thì chúng có dễ bị nhập làm một không; câu đùa được cài có được trả bằng chữ khoá người nghe nhận ra không, vật được cài có được dùng lại không; có ý nào đoạn sau cần mà đoạn trước không còn nói.
7. Vật và trạng thái đổi: lập bảng từng vật, chỗ ngồi, trạng thái được kể hoặc được vẽ ở dòng [HÌNH] (trước, lúc đổi, sau). Cái nào về sau khác đi mà lời và hình đều không cho thấy lúc đổi (vật mới từ đâu ra, vật cũ đi đâu)? Dòng [HÌNH] nào trái với một chữ "hết", "tất cả", "chỉ", "vẫn còn" của lời? Lượt lời nào không rõ ai nói?

Đánh giá quyết định của nhân vật theo điều họ biết và cái giá họ chịu, không theo lý tưởng.
Với mỗi lỗi: vị trí, hậu quả với người xem, nhãn đề xuất (CHẶN: mâu thuẫn, đứt nhân quả, sai thực tế dễ bị bắt lỗi, sai an toàn, từ/tên dễ đọc sai; NÊN SỬA; TUỲ), cách sửa tối đa 2 câu giữ hướng truyện, ưu tiên một hành động nhìn thấy được hơn là thêm lời giải thích. Nếu trong hướng hiện tại không có cách vá, nói thẳng điểm đó.
Không viết lại cả bài, không đề xuất cốt truyện khác, không đánh giá bản đã sẵn sàng hay chưa. Không có lỗi CHẶN thì ghi "Không có lỗi CHẶN."
Cuối cùng: điều cần cập nhật vào hồ sơ series nếu được duyệt.
```

## Bước 8: kiểm bản đầy đủ (hai lượt)

Lượt hiểu truyện, phiên mới. Không kèm danh sách mắt xích: danh sách ấy gần như là lời giải.

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Đây là một truyện ngắn (kịch bản video ngắn, người kể Xôi Thịt 15 tuổi):
<dán bản đầy đủ>

Trước tiên nhắc lại ngắn gọn ba câu hỏi dưới đây. Rồi trả lời:
1. Vì sao có cái lệ trong truyện? (một câu)
2. Xôi đã làm gì khiến kết quả thay đổi? (một câu)
3. Chi tiết nào nêu ra mà không có việc gì trong truyện? Trích câu; không có thì ghi "không có".
```

Lượt mắt xích, phiên mới khác (không dùng lại phiên trên):

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Đây là một truyện ngắn (kịch bản video ngắn, người kể Xôi Thịt 15 tuổi):
<dán bản đầy đủ>

Trước tiên nhắc lại ngắn gọn việc được giao. Rồi với từng mắt xích dưới đây: khán giả thấy nó lần đầu ở câu, hình hay âm thanh nào (trích); Xôi biết nó từ lúc nào; nó có chỉ xuất hiện đúng lúc cần dùng không; không tìm thấy thì ghi "vắng".
<liệt kê mắt xích thiết yếu, không đánh dấu cái nào quan trọng>
```
