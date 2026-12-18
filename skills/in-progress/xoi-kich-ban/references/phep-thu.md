# Phép thử (bước 8)

Vì sao bỏ điểm 1–10: cùng một bản, hai lần chấm lệch 0,4–1 điểm; 7/7 lần hỏi "sẵn sàng chưa" đều nhận "chưa". Điểm không cho biết sửa chỗ nào và khi nào dừng. Phép thử dưới đây cho căn cứ cụ thể. Mức chắc chắn tự khai (%) chỉ lưu tham khảo, không dùng để duyệt.

## 1. Đoán mù

**Điểm cắt** (theo file đáp án đã khoá ở bước 4):
- Cắt sớm: khoảng 30% đầu, ngay trước nhịp rắc rối. Kiểm phần mở có làm lộ đáp án chính không.
- Cắt muộn (chỉ khi đoạn giữa đưa thêm manh mối quyết định): ngay trước "nhịp sớm nhất được phép nối ra". Phiên mới, không dùng lại phiên cắt sớm.
- Mốc duy nhất để kết luận lộ là "nhịp sớm nhất được phép nối ra" đã khoá trong `dap_an.md`. Đoán ra sau mốc ấy là đúng chủ ý.

**Chạy**: Gemini, ba phiên mới, cùng [prompt đoán](prompt-doan-twist.md), không phiên nào thấy câu trả lời của phiên khác. Câu hỏi mở ("chuyện gì đang xảy ra, tiếp theo thế nào"), không hỏi trúng vào bí ẩn để khỏi dắt người đọc. Claude tự đối chiếu câu đoán với đáp án đã khoá.

Vì sao ba phiên: trên cùng một tập, năm lượt thử cho 1/3, 3/3, 0/3, 1/3, 0/3. Một phiên đơn lẻ có thể rơi vào bất kỳ ô nào, nên một lần đoán không đủ để kết luận. ChatGPT không chạy đoán mù vì đã đọc bản đầy đủ ở lượt soát logic của cùng vòng; muốn thêm người đọc độc lập thì dùng một phiên ChatGPT mới chưa thấy tập này và ghi riêng, không cộng vào ba phiên.

**Ngưỡng lộ:**

| Kết quả | Làm gì |
|---|---|
| Từ 2/3 phiên nêu đúng đáp án chính, có căn cứ cụ thể | CHẶN, trừ khi điểm cắt nằm sau mốc được phép nối ra (ghi lý do). Sửa phần mở, dòng [HÌNH] hoặc chỗ đặt manh mối, rồi đoán mù lại trên ba phiên mới. |
| 1/3 nêu đúng hoặc gần đúng | Claude ghi chuỗi suy luận từ các câu, hình, âm phiên đó trích. CHẶN nếu chuỗi ấy dẫn chắc tới đáp án chính (từ một câu gần như nói thẳng, hoặc ghép vài chi tiết lại là đủ). Nếu chỉ là đoán theo mô-típ quen với mức chắc thấp: ghi lại, không sửa. |
| 0/3 | Đạt phần lộ. |

Không đổi đáp án sau khi xem kết quả. Muốn dời trọng tâm thì sửa phần mở cho khớp câu hỏi mới, khoá lại đáp án, thử lại trên phiên mới.

AI đọc chữ chăm chú hơn người lướt TikTok, nhưng không thấy hình và không nghe giọng. Với tập ra mắt hoặc khi kết quả không rõ, nhờ một người thật chưa biết truyện nghe bản đọc, dừng ở điểm cắt, hỏi "bạn nghĩ chuyện gì đang xảy ra?". Người dùng đã chọn lời giải nên không làm người thử được; chưa có người thử thì ghi "chưa làm" khi trình.

## 2. Kiểm bản đầy đủ (công bằng và rõ ràng)

ChatGPT (phiên mới, lượt riêng) và Gemini (trong phiên soát khán giả, khác các phiên đoán) đọc bản đầy đủ và trả lời:
- Vì sao có cái lệ (một câu).
- Xôi đã làm gì khiến kết quả thay đổi (một câu).
- Với từng mắt xích thiết yếu Claude liệt kê (không nói mắt xích nào quan trọng nhất): khán giả thấy nó lần đầu ở câu/hình nào; Xôi biết nó từ lúc nào; có mắt xích nào chỉ xuất hiện đúng lúc cần cứu nguy không.
- Chi tiết nào không có việc.

**Ngưỡng:**
- **Không công bằng (CHẶN)**: có mắt xích thiết yếu chỉ xuất hiện lúc cần dùng, hoặc Xôi dùng điều mà Xôi chưa thể biết.
- **Chưa rõ (CHẶN)**: trả lời sai lý do của cái lệ hoặc sai việc Xôi làm, và chỉ ra được câu gây hiểu sai. Thiếu một ý phụ không tính.

Bài học tập Một Cái Tivi (18/12/2026): bản 3 bị cả ba phiên đoán ra "có người ở cổng giữ ăng-ten và nhìn dọc cái lối" chỉ từ 30% đầu. Hai thủ phạm: một câu Xôi hỏi trỏ thẳng vào lời giải, và một dòng [HÌNH] tả màn hình "như có ai đang dò". Bản 4 bỏ hai chỗ đó và dời sợi dây ra sau điểm cắt: 0/3. Vậy thứ làm lộ thường là chữ của người viết, không phải manh mối. Còn lượt soát chốt thì bắt được thứ khác: bản 7 mất câu "chưa xem trọn một tập nào" trong lúc cắt cho gọn, làm yếu nỗi thiệt của người được che chở.

Bài học tập điều 9 của chuyện cũ (16/12/2026), vẫn đúng: đoán sai cách gỡ chưa chứng minh cách gỡ đã được cài đủ; phải kiểm từng mắt xích có xuất hiện trước lúc dùng không.

## 3. So hai bản (chỉ khi có A/B thật sự khó chọn)

Ghi trước tiêu chí phân thắng bại. Mỗi AI đọc cả hai bản, nhãn trung tính, thứ tự khác nhau giữa hai AI, trả lời bản nào đạt tiêu chí hơn và trích đoạn làm căn cứ. Claude quyết từ các đoạn được trích, không đếm phiếu 1–1.

## 4. Xếp loại lỗi (dùng chung cho mọi prompt)

AI đề xuất nhãn kèm bằng chứng; Claude chốt nhãn.

- **CHẶN** (kiểm chứng được): mâu thuẫn dữ kiện; đứt mắt xích nhân quả; twist lộ hoặc không công bằng theo ngưỡng trên; câu trả lời "chưa rõ" theo ngưỡng trên; sai an toàn (hành vi nguy hiểm được kể như không có hậu quả); từ hoặc tên dễ bị giọng AI đọc sai; chi tiết sai giọng Hà Nội hoặc đời sống miền Bắc; chi tiết ký ức không có trong ghi chú tra ký ức mà được kể như chuyện ai cũng từng sống; đồ vật chạy khác đời thật; câu văn dịch hoặc sách vở đủ làm người nghe cụt hứng; 5 giây đầu không có biến cố hay yếu tố lạ; một đoạn trên 15 giây chỉ kể/giải thích, không có hình mới hay bước ngoặt; kết bằng bài học hoặc câu triết lý; câu hỏi màn hình dài quá 10 chữ.
- **NÊN SỬA**: cảnh hài yếu, cảm xúc chưa tới, câu văn dịch không gây cụt hứng, chi tiết thừa nhỏ.
- **TUỲ**: sở thích câu chữ.

Duyệt khi 0 lỗi CHẶN và phép thử đạt. Không chờ AI nói "sẵn sàng".

## 5. Chi phí

Một tập đi đủ luồng: 6 lượt gọi AI (bước 6: 1 ChatGPT soát logic; bước 8: 3 phiên Gemini đoán mù, 1 ChatGPT kiểm bản đầy đủ, 1 Gemini khán giả). Mỗi vòng sửa chỉ gọi lại phép thử mất hiệu lực; đoán mù lại chỉ khi đổi phần mở, dòng [HÌNH] trước điểm cắt hoặc manh mối. Lượt soát chốt trên bản đem trình thêm 2 lượt (ChatGPT logic, Gemini khán giả), cộng 3 phiên đoán mù nếu có chữ trước điểm cắt bị đổi.
