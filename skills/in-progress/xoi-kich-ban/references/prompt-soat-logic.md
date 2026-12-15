# Prompt ChatGPT (bước 5 soát logic, và bước 7 kiểm bản đầy đủ)

Thay cho mẫu review 4 mục cũ.

Mỗi lượt một phiên mới, thư mục tạm trống.

Vì sao prompt viết thế này (rút từ các lần chạy 13–16/12/2026 và từ chính ChatGPT tự nhận xét ngày 16/12):
- Không hỏi "sẵn sàng chưa": 7/7 lần ChatGPT trả "chưa" và moi thêm lỗi nhỏ.
- Bắt đề xuất nhãn kèm bằng chứng, Claude chốt: để biết lúc dừng.
- Mắt xích thiếu thì chỉ ra hai nhịp ở hai phía, không bắt trích một câu (cái thiếu không có câu để trích).
- Tách điều người xem biết và điều nhân vật biết ở mỗi nhịp: khi đã biết đáp án, ChatGPT dễ hợp thức hoá manh mối.
- Đánh giá quyết định theo điều nhân vật biết: ChatGPT hay coi quyết định liều của đứa 15 tuổi là phi logic, và hay đề xuất thêm lời giải thích; nên ưu tiên một hành động nhìn thấy được.
- Không đề xuất cốt truyện khác: việc chọn hướng xong ở bước 2.
- Đánh dấu chi tiết thực tế chưa chắc để Claude kiểm, không phán chắc từ một từ đứng riêng.

## Bước 5: soát logic

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Bạn là biên tập viên soát logic cho series TikTok tiếng Việt "Xôi Lèo Nhèo": người kể Xôi Thịt 15 tuổi, 68 cân, giọng Hà Nội; Chung cư Ánh Sáng 13 tầng cũ ven sông ở một thành phố miền Bắc (không nêu tên); mỗi tập một điều nội quy nghe rợn, lời giải là chuyện người thật, không có ma; Xôi tự gỡ nút bằng tật của mình.

HỒ SƠ SERIES (trích): <...>
SỔ MANH MỐI NHÁP CỦA TẬP: <...>
ĐÁP ÁN CHÍNH VÀ MẮT XÍCH THIẾT YẾU: <...>
KỊCH BẢN (lời, dòng [HÌNH]/[SFX], chữ trên màn hình): <...>

Trước khi soát, lập bảng ngắn theo nhịp: người xem đã biết gì; Xôi đã biết gì.

Soát 5 mục:
1. Mâu thuẫn trong tập hoặc với hồ sơ (số, tuổi, tầng, giờ, tính cách). Trích cả hai chỗ xung đột.
2. Mắt xích nhân quả: việc xảy ra mà chưa có lý do; nhân vật tới đúng lúc không có lý do đã cài; Xôi dùng điều Xôi chưa thể biết; phần mở hứa một điều mà diễn biến không trả. Với mắt xích thiếu: chỉ ra nhịp trước và nhịp sau, nói điều người xem chưa thể suy ra.
3. Manh mối: cài mà không trả, trả mà chưa cài, chi tiết không có việc.
4. Thực tế và an toàn: chi tiết có thể sai với đời sống chung cư miền Bắc (ghi "cần Claude kiểm" nếu không chắc); hành vi nguy hiểm được kể như không có hậu quả.
5. Tật của Xôi: giữ nguyên hoàn cảnh, bỏ tật đã cài; mắt xích nào của cách gỡ mất đi? Nếu không mắt xích nào mất, ghi lỗi.

Đánh giá quyết định của nhân vật theo điều họ biết và cái giá họ chịu, không theo lý tưởng.
Với mỗi lỗi: vị trí, hậu quả với người xem, nhãn đề xuất (CHẶN: mâu thuẫn, đứt nhân quả, sai thực tế dễ bị bắt lỗi, sai an toàn, từ/tên dễ đọc sai; NÊN SỬA; TUỲ), cách sửa tối đa 2 câu giữ hướng truyện, ưu tiên một hành động nhìn thấy được hơn là thêm lời giải thích. Nếu trong hướng hiện tại không có cách vá, nói thẳng điểm đó.
Không viết lại cả bài, không đề xuất cốt truyện khác, không đánh giá bản đã sẵn sàng hay chưa. Không có lỗi CHẶN thì ghi "Không có lỗi CHẶN."
Cuối cùng: điều cần cập nhật vào hồ sơ series nếu được duyệt.
```

## Bước 7: kiểm bản đầy đủ

```text
Không dùng bất kỳ công cụ nào, không đọc hay ghi file, không chạy lệnh. Trả lời bằng tiếng Việt.

Đây là một truyện ngắn (kịch bản TikTok, người kể Xôi Thịt 15 tuổi):
<dán bản đầy đủ>

1. Vì sao có điều luật trong truyện? (một câu)
2. Xôi đã làm gì khiến kết quả thay đổi? (một câu)
3. Với từng mắt xích dưới đây: khán giả thấy nó lần đầu ở câu nào (trích); Xôi biết nó từ lúc nào; nó có chỉ xuất hiện đúng lúc cần dùng không.
<liệt kê mắt xích thiết yếu, không đánh dấu cái nào quan trọng>
4. Chi tiết nào nêu ra mà không có việc gì trong truyện? Trích câu.
```
