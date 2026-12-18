# Phép thử (bước 8)

Vì sao bỏ điểm 1–10: cùng một bản, hai lần chấm lệch 0,4–1 điểm; 7/7 lần hỏi "sẵn sàng chưa" đều nhận "chưa". Điểm không cho biết sửa chỗ nào và khi nào dừng. Phép thử dưới đây cho căn cứ cụ thể. Mức chắc chắn tự khai (%) chỉ lưu tham khảo, không dùng để duyệt.

## 1. Đoán mù

**Điểm cắt** (ghi trong file đáp án đã khoá ở bước 4, bằng đúng câu hoặc dòng hình cuối cùng của đoạn trích):
- Cắt sớm: luôn nằm trước "nhịp sớm nhất được phép nối ra". Khoảng 30% đầu là mốc tham khảo, không phải luật: ở tập Một Cái Tivi điểm cắt là câu "Ông dúi cho tôi một củ để tôi im.", trước lúc Xôi thấy cái cột.
- Cắt muộn (chỉ khi đoạn giữa đưa thêm manh mối quyết định): ngay trước "nhịp sớm nhất được phép nối ra". Phiên mới, không dùng lại phiên cắt sớm.
- Đoán ra sau mốc được phép nối ra là đúng chủ ý.

**Đoạn trích** là đúng những gì người xem nhận được tới điểm cắt: lời đọc, hành động và vật trên hình, âm thanh, chữ trên màn hình, theo đúng thứ tự. Chỉ bỏ ghi chú hậu trường mà người xem không thể thấy hay nghe (tên tệp, ghi chú cho người dựng, chú "chơi chữ bằng hình"). Không được gọt đoạn trích cho kín hơn bản đem trình: nếu một dòng [HÌNH] diễn giải quá tay, sửa ngay ở kịch bản rồi tạo lại đoạn trích từ bản đã sửa.

**Chạy**: Gemini, ba phiên mới, cùng [prompt đoán](prompt-doan-twist.md), không phiên nào thấy câu trả lời của phiên khác. Thêm một phiên ChatGPT mới, chưa từng thấy tập này, cùng prompt và cùng đoạn trích, ghi riêng làm đối chứng: ba phiên Gemini dùng chung một model và một prompt nên có thể cùng lệch một kiểu. Claude tự đối chiếu câu đoán với đáp án đã khoá, không hỏi AI "trúng hay trượt". Claude không tự làm một phiếu đoán mù vì đã biết đáp án.

Mỗi phiên cho đúng một phiếu, lấy từ khả năng duy nhất nó nêu, xếp vào một trong bốn loại: đúng có căn cứ (trích được câu, hình, âm dẫn tới đáp án), đúng thiếu căn cứ, gần đúng, sai hoặc "chưa đủ dữ kiện".

**Ngưỡng:**

| Kết quả | Làm gì |
|---|---|
| Từ 2/3 phiên Gemini đúng có căn cứ | CHẶN, trừ khi điểm cắt nằm sau mốc được phép nối ra (ghi lý do). Sửa kịch bản rồi đoán mù lại trên phiên mới. |
| Một phiên bất kỳ, kể cả phiên ChatGPT đối chứng, có chuỗi suy luận dẫn chắc tới đáp án (một câu gần như nói thẳng, hoặc ghép vài chi tiết là đủ) | CHẶN, ghi rõ từng mắt xích của chuỗi. Mức chắc chắn tự khai thấp không cứu được. |
| Có dấu hiệu trúng nhưng chưa tới hai dòng trên: đúng thiếu căn cứ, gần đúng, trúng theo mô-típ quen | Claude ghi chuỗi suy luận và kết luận kèm lý do. Không tự động tính là đạt. |
| Không phiên nào có căn cứ đủ mạnh | Chưa phát hiện lộ qua các phiên đã chạy. |
| Thiếu một phiên bắt buộc sau lượt chạy lại | Thiếu kết quả kiểm. |

Giới hạn của phép đo, phải nhớ khi đọc kết quả: 2/3 là ngưỡng vận hành tạm, chưa được hiệu chỉnh. Nếu mỗi phiên có 50% khả năng đoán ra thì vẫn có 12,5% khả năng nhận 0/3, nên "0/3" nghĩa là "chưa phát hiện lộ", không phải "chắc chắn kín". Dãy 1/3, 3/3, 0/3, 1/3, 0/3 của tập Một Cái Tivi đo trên năm bản khác nhau, nên nó cho thấy sửa kịch bản có tác dụng chứ chưa đo được độ ổn định của phép thử. Mỗi lượt lưu nguyên đoạn trích, điểm cắt, prompt, tên model và câu trả lời từng phiên, để về sau hiệu chỉnh bằng cách chạy lặp trên cùng một đầu vào.

Không đổi đáp án sau khi xem kết quả. Muốn dời trọng tâm thì sửa phần mở cho khớp câu hỏi mới, khoá lại đáp án, thử lại trên phiên mới.

AI đọc chữ chăm chú hơn người lướt TikTok, nhưng không thấy hình và không nghe giọng. Với tập ra mắt hoặc khi kết quả không rõ, nhờ một người thật chưa biết truyện nghe bản đọc, dừng ở điểm cắt, hỏi "bạn nghĩ chuyện gì đang xảy ra?". Người dùng đã chọn lời giải nên không làm người thử được; chưa có người thử thì ghi "chưa làm" khi trình.

## 2. Kiểm bản đầy đủ (công bằng và rõ ràng)

ChatGPT, hai lượt ở hai phiên mới, theo [prompt soát logic](prompt-soat-logic.md):

- **Lượt hiểu truyện:** chỉ đưa kịch bản. Hỏi: vì sao có cái lệ (một câu); Xôi đã làm gì khiến kết quả thay đổi (một câu); chi tiết nào không có việc. Không đưa danh sách mắt xích ở lượt này: danh sách ấy gần như là lời giải, đưa kèm thì không còn đo được người đọc có tự hiểu truyện không.
- **Lượt mắt xích:** kịch bản kèm danh sách mắt xích thiết yếu (không nói mắt xích nào quan trọng nhất). Với từng mắt xích: khán giả thấy nó lần đầu ở câu, hình hay âm nào; Xôi biết nó từ lúc nào; nó có chỉ xuất hiện đúng lúc cần dùng không.

Gemini trả lời hai câu của lượt hiểu truyện trong phiên soát khán giả, cũng không kèm danh sách mắt xích.

**Ngưỡng kiểm bản đầy đủ:**
- **Không công bằng (CHẶN)**: có mắt xích thiết yếu chỉ xuất hiện lúc cần dùng, hoặc Xôi dùng điều mà Xôi chưa thể biết.
- **Chưa rõ (CHẶN)**: trả lời sai lý do của cái lệ hoặc sai việc Xôi làm, và chỉ ra được câu gây hiểu sai. Thiếu một ý phụ không tính.

Bài học tập Một Cái Tivi (18/12/2026): bản 3 bị cả ba phiên đoán ra "có người ở cổng giữ ăng-ten và nhìn dọc cái lối" chỉ từ 30% đầu. Hai thủ phạm: một câu Xôi hỏi trỏ thẳng vào lời giải, và một dòng [HÌNH] tả màn hình "như có ai đang dò". Bản 4 bỏ hai chỗ đó và dời sợi dây ra sau điểm cắt: 0/3. Vậy thứ làm lộ thường là chữ của người viết, không phải manh mối. Còn lượt soát chốt thì bắt được thứ khác: bản 7 mất câu "chưa xem trọn một tập nào" trong lúc cắt cho gọn, làm yếu nỗi thiệt của người được che chở.

Bài học tập điều 9 của chuyện cũ (16/12/2026), vẫn đúng: đoán sai cách gỡ chưa chứng minh cách gỡ đã được cài đủ; phải kiểm từng mắt xích có xuất hiện trước lúc dùng không.

## 3. So hai bản (chỉ khi có A/B thật sự khó chọn)

Ghi trước tiêu chí phân thắng bại. Mỗi AI đọc cả hai bản, nhãn trung tính, thứ tự khác nhau giữa hai AI, trả lời bản nào đạt tiêu chí hơn và trích đoạn làm căn cứ. Claude quyết từ các đoạn được trích, không đếm phiếu 1–1.

## 4. Xếp loại lỗi (dùng chung cho mọi prompt)

AI đề xuất nhãn kèm bằng chứng; Claude chốt nhãn.

- **CHẶN** (kiểm chứng được): mâu thuẫn dữ kiện; đứt mắt xích nhân quả; twist lộ hoặc không công bằng theo ngưỡng trên; câu trả lời "chưa rõ" theo ngưỡng trên; sai an toàn (hành vi nguy hiểm được kể như không có hậu quả); từ hoặc tên dễ bị giọng AI đọc sai; chi tiết sai giọng Hà Nội hoặc đời sống miền Bắc; chi tiết ký ức không có trong ghi chú tra ký ức mà được kể như chuyện ai cũng từng sống; đồ vật chạy khác đời thật; câu văn dịch hoặc sách vở đủ làm người nghe cụt hứng; 5 giây đầu không có biến cố hay yếu tố lạ; một đoạn trên 15 giây chỉ kể/giải thích, không có hình mới hay bước ngoặt (đoạn 10 đến 15 giây thì tối đa là NÊN SỬA); kết bằng bài học hoặc câu triết lý; câu hỏi màn hình dài quá 10 chữ; một vật hay chỗ ngồi đổi mà không thấy lúc đổi, hoặc hình trái với chữ của lời; lượt lời không rõ ai nói; mục "Vai và giọng" thiếu một vai có lượt lời; cụm quá 12 tiếng giữa hai dấu ngắt theo `kiem_loi.py dem`.
- **NÊN SỬA**: cảnh hài yếu, cảm xúc chưa tới, câu văn dịch không gây cụt hứng, chi tiết thừa nhỏ.
- **TUỲ**: sở thích câu chữ.

Duyệt khi 0 lỗi CHẶN và phép thử đạt. Không chờ AI nói "sẵn sàng".

## 5. Chi phí

Tới hết bước 8 với một điểm cắt: 8 lượt gọi AI (bước 6: 1 ChatGPT soát logic; bước 8: 3 phiên Gemini và 1 phiên ChatGPT đoán mù, 2 lượt ChatGPT kiểm bản đầy đủ, 1 Gemini khán giả). Có điểm cắt muộn thì thêm 4. Mỗi vòng sửa chỉ gọi lại phép thử mất hiệu lực. Lượt soát chốt trên bản đem trình thêm 2 lượt (ChatGPT logic, Gemini khán giả), cộng các phiên đoán mù nếu thứ gì trước điểm cắt bị đổi.

## 6. Chỗ không theo góp ý của AI, kèm lý do

- Gemini đề nghị đổi prompt đoán mù thành "đọc lướt như khán giả xem video ngắn". Không theo: phép thử này cố ý nghiêm hơn người xem thật, vì bỏ lọt một chỗ lộ đắt hơn bắt nhầm. Đã theo phần còn lại của góp ý: mỗi phiên một khả năng duy nhất, được trả lời "chưa đủ dữ kiện" ngay câu đầu, bỏ câu hỏi về chi tiết thừa.
- Gemini đề nghị hạ mục tiêu độ dài xuống 2:15 đến 2:45. Theo một nửa: người dùng đã nói 2:50 không sao, nên nhắm 2:20 đến 2:50, trần cứng 2:55 đo trên bản dựng thật.
