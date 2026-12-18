---
name: xoi-giong
description: Chọn giọng cho các vai và thu lời dẫn một tập "Xôi Lèo Nhèo" bằng giọng máy (Vibi với giọng nhân bản MiniMax, ElevenLabs, Vbee), từ bản lời thu tới lời dẫn cả tập được người dùng duyệt. Dùng khi người dùng nói "thử giọng", "chọn giọng cho vai", "thu lời dẫn", "thu lại câu này", "giọng nghe khác", "ghép lời cả tập", hoặc khi một kịch bản Xôi vừa được duyệt và cần giọng.
---

# Giọng Xôi Lèo Nhèo

Skill này ghi lại cách làm đã ra lời dẫn tập "Một Cái Tivi" mà người dùng duyệt ngày 18/12/2026 ("quá suất xắc, duyệt luôn"), và những lỗi đã phải trả giá trước đó trong cùng ngày. Mỗi luật dưới đây có một lỗi thật đứng sau. Người dùng: "khâu nào cũng cần sự chỉn chu chứ không phải mỗi khâu hình ảnh."

Tai của người dùng là thước đo cuối. Máy đo và AI nghe chỉ để bắt lỗi kỹ thuật và để không đưa tệp hỏng tới tai người dùng; chúng không được loại một giọng thay người dùng.

## Phân vai

| Ai | Việc |
|---|---|
| Claude | Lập bản lời thu, chọn ứng viên, điều khiển công cụ thu, chạy máy đo, giữ sổ tệp và file khoá, ghép lời cả tập. |
| Gemini (agy CLI) | Nghe: chép mù từng câu khó, so cặp có đối chứng, nghe trọn bản ghép tìm chỗ hụt nhịp. |
| ChatGPT (Codex CLI) | Soát mã thu, mã ghép và bảng đối chiếu; không nghe. |
| Người dùng | Chọn giọng, chọn lượt, duyệt lời dẫn. |

Mỗi AI một việc khác nhau. Phiên Gemini nào không tự mô tả được âm thanh (chỉ trả về bản chép lời, hoặc trả rỗng) thì bỏ và ghi "chưa nghe được", không tính là đã nghe.

## 0. Đọc trước

- [Luật chung cho mọi khâu](references/luat-chung-moi-khau.md), rồi file khoá của tập (mục A người dùng đã chốt, mục B người làm tự quyết) và sổ tệp duyệt của tập.
- File giọng đã chốt của series, nếu có: vai nào đã có giọng thì dùng đúng dòng đó, không thử lại.
- [Đặc tính từng model giọng](references/dac-tinh-model.md): model nào giàu cảm xúc, nhận thẻ gì, có ô tốc độ không, đọc tiếng Việt ra sao, và mỗi điều đó đã đo hay mới đọc tài liệu. Chọn model cho vai mới hoặc cho một câu cần cảm xúc thì bắt đầu từ bảng "Chọn nhanh theo việc" trong đó. Tài liệu cũ hơn một tháng hoặc công cụ có model mới thì đọc lại tài liệu chính thức và sửa file đó trước khi thử. Người dùng: "nghiên cứu kỹ tài liệu về các model nữa".
- Bản lời thu, làm theo file "bản lời thu" của skill `xoi-kich-ban`. So sha256 của kịch bản với sổ trước khi dùng.

## 1. Giọng của ai

- Giọng nhân bản chỉ dùng khi mẫu là giọng của chính người dùng hoặc của người đã đồng ý, do người dùng tự tải lên. Hỏi một lần và ghi câu trả lời kèm giờ vào nhật ký giọng. Không nhân bản giọng của một kênh, một diễn viên hay một tệp lấy trên mạng.
- Không mua lẻ, không bấm nâng cấp; chỉ dùng model nằm trong gói đang có. Không in khoá API ra màn hình hay vào tệp.

## 2. Thử giọng cho một vai

1. **Làm lại đúng cách của người dùng trước.** Nếu người dùng đã tự thử một giọng, hỏi họ dùng model và thiết lập nào, thu đúng như vậy làm lượt mốc, rồi mới đổi. Lỗi thật: thu giọng của người dùng trên một model ép sẵn, chèn thêm tiếng đệm và dấu nghỉ, rồi nén đỉnh; người dùng nghe ra ngay: "khi tôi làm file tay lại ra chất giọng khác".
2. **Đặt lại thiết lập trước mỗi lượt và đọc lại từ trang.** Trang giọng nhân bản của Vibi giữ model và thông số của lần dùng trước; bấm "Reset values" rồi đọc model, ngôn ngữ, tốc độ, cao độ, âm lượng đang hiện và ghi vào nhật ký của chính lượt đó.
3. **Mỗi lượt thu khác lượt mốc đúng một thứ, và ghi tên thứ đó.** Ba lần bấm cùng một thiết lập không phải ba lượt. Người dùng: "thông số đều như nhau". Trước khi gửi, mở phần thông tin của từng tệp trên công cụ và đối chiếu với nhật ký: thông số phải khác nhau đúng ở thứ đã ghi là đổi. Thứ được đổi: dấu câu hoặc cách ngắt dòng của lời, dấu nghỉ, tốc độ, model. Không đổi cao độ của một giọng người dùng đã chọn, vì nó đổi chính chất giọng.
4. **Thử cả model, không chỉ mặc định.** Người dùng: "việc bạn làm giọng toàn để mặc định là chính thì tôi loại hết lượt giọng này đến lượt giọng khác là phải." Một model mới hơn không tự động hơn: thử từng giọng.
5. **Thử trên một câu mẫu trước.** Mỗi vai một câu, chạy đủ lưới các thứ có thể đổi, xem thứ nào thật sự đổi cách diễn, rồi chỉ dùng những thứ có tác dụng. Lần đo ở tập Một Cái Tivi: dấu câu đổi rõ nhất; tốc độ lệch 0,05 gần như không đổi gì.
6. **Lời gửi cho máy là lời trơn có đủ dấu câu.** Tiếng đệm trong ngoặc và dấu nghỉ là thứ để thử riêng, không nằm trong lượt mốc. Trên giọng nhân bản MiniMax qua Vibi, tiếng cười khẽ ghi trong ngoặc không phát ra tiếng nào. Dấu nghỉ không đặt ở đầu hay cuối lời. Không dùng chỉ dẫn thì thào, nói khẽ, chậm rãi.
7. **Vai người lớn tuổi** thu chậm hơn bằng tốc độ, theo ý người dùng (bố ở 0,8), không bằng chỉ dẫn.

## 3. Tệp đưa tới tai người dùng

- **Tệp gốc trước, không lọc thay người dùng.** Giọng do người dùng tạo hoặc chọn phải tới tai họ ở dạng tệp gốc trước khi bất kỳ AI nào chấm. Lỗi thật: ba giọng người dùng tạo bị loại theo nhận xét "hụt hơi" của Gemini trên tệp đã nén; người dùng nghe tệp gốc và chọn chính ba giọng đó.
- **Chỉ cân âm lượng bằng hệ số nhân.** Không nén, không chặn đỉnh; đỉnh vượt -1,5 dBTP thì hạ hệ số. Nén đỉnh kéo tiếng thở lên và làm đổi chất giọng. Bản đã cân luôn đi kèm tệp gốc.
- **Không giấu tên với giọng của người dùng.** Nghe mù giấu tên chỉ dùng giữa các giọng thư viện. Tệp có giọng người dùng thì ghi rõ giọng nào.
- **Mỗi tệp một mã duyệt** ngay trong tên tệp và trong tin nhắn, ghi vào sổ tệp duyệt trước khi gửi: mã, đường dẫn, sha256, độ dài, công cụ, model, giọng, tốc độ, cao độ, lời gửi cho máy nguyên văn, tệp gốc. Tin gửi liên kết thẳng tới từng tệp. Người dùng: "bạn phải có cách nhận diện file gửi tôi duyệt một cách logic và chính xác".
- **Khi người dùng chọn** ("lượt 3", "bản 2"): tra lại đúng liên kết họ đã bấm trong tin đã gửi, ghi lời họ và giờ vào dòng sổ, trả lời lại bằng mã. Không dò theo thư mục, không hỏi lại điều tin cũ đã trả lời.
- **Mô tả một tệp chỉ sau khi máy đã kiểm đúng tệp đó.** Không mô tả theo nhật ký thu. Lỗi thật: nói tệp "có chèn tiếng cười" theo lời gửi máy, trong khi tệp chỉ có quãng lặng.
- **Tệp âm thanh gốc đi trong zip.** Kho dự án tự đóng gói lại mp3 rời sau khi ghi, làm sha đổi dù âm thanh không đổi. Sổ ghi sha của tệp trong zip; mp3 rời để nghe thì nhận diện bằng md5 của luồng âm thanh giải mã (`ffmpeg -i tệp -f md5 -`).

## 4. Thu lời cả tập

1. Thiết lập chép từ dòng sổ của tệp người dùng đã chọn, không gõ lại theo trí nhớ. Trước khi dùng một tệp đã duyệt, tính lại dấu vân tay và so với sổ; lệch thì dừng và báo.
2. Thu theo cảnh, mỗi cảnh một lượt mốc đúng thiết lập đã chốt. Lượt khác (đổi dấu câu, đổi model) là phương án, để riêng.
3. **Bản ghép chính chỉ dùng lượt mốc.** Phương án nộp bên cạnh, ghi nhãn, không trộn vào. Người dùng: "tôi có chốt phương án bạn cũng tự làm một kiểu khác."
4. Chọn lượt cho mỗi cảnh: ít sai chữ nhất theo máy chép lời, rồi ít quãng lặng trên 0,6 giây nhất.
5. Ghép chỉ bằng hệ số nhân và khoảng nghỉ. Mốc đã được duyệt ở tập Một Cái Tivi: 0,6 giây giữa hai cảnh, 0,5 giây quanh câu thoại, 0,9 giây sau tiếng hô của đám đông, không cắt đuôi tiếng hô. Mối nối đặt ở chỗ nghỉ giữa hai câu.
6. Câu nào kịch bản để ngỏ người nói thì bản chính theo file khoá; chưa có trong file khoá thì làm cả hai kiểu, ghi rõ kiểu nào là do người làm tự quyết, và hỏi người dùng.

## 5. Kiểm trước khi gửi

Chạy trên đúng tệp sẽ gửi, ghi dấu vân tay của nó vào báo cáo:

- Máy chép lời cả bài, so từng chữ với bản lời thu: không thiếu, không thừa câu.
- Mức âm cả bài, đỉnh thật, các quãng lặng dài và nó nằm ở đâu.
- Máy chép lời sai một chữ chưa phải là giọng đọc sai. Với giọng nhân bản của Xôi, máy chép "chắn" thành "chẳng", "cột" thành "cụt", "tôi" thành "tui"; người dùng nghe và xác nhận cả ba đều tròn chữ. Gặp chữ máy chép sai: đưa mốc giây cho tai người hoặc cho Gemini chép mù, không thu lại ngay và không báo là lỗi.
- Gemini nghe đúng bản sẽ gửi. Nếu Gemini chỉ nghe được bản trước khi sửa thì nói rõ như vậy.
- Bảng đối chiếu với file khoá: từng dòng đã chốt, làm đúng hay khác, khác thì vì sao.

Tin gửi người dùng nói rõ: cái gì máy đã kiểm, cái gì AI đã nghe, cái gì chưa ai kiểm.

## 6. Sau khi người dùng duyệt

- Chép nguyên văn lời duyệt, giờ và mã tệp vào sổ, file khoá và file giọng đã chốt của series (vai, công cụ, model, thông số, mã giọng, mã tệp mẫu).
- Trả cho khâu kịch bản: tổng số tiếng, tổng số giây, tốc độ trên cả bài.
- Ghi điều vừa học được về từng model và từng giọng vào [đặc tính từng model giọng](references/dac-tinh-model.md), kèm nhãn độ tin, ngay trong lượt làm việc đó. Người dùng: "lúc có thêm nhân vật, thoại ở hành tinh khác lựa chọn voice cảm xúc sẽ dễ hơn."
- Bàn giao: mã thu, mã ghép, nhật ký từng lượt, kết quả thô của Gemini và lưới thử đóng thành zip đưa lên kho dự án; tệp trên máy thu không tính là đã bàn giao.

## Không bao giờ

- Chờ người dùng nghe xong mới làm việc khác không phụ thuộc vào kết quả nghe. Người dùng: "tại sao đang làm lại dừng lại?"
- Lách bộ lọc quyền của máy, tự đăng nhập, gõ mật khẩu, bấm mua hay nâng cấp.
- Tăng tốc giọng để chữa một kịch bản dài.
- Trả lời "không nghe được": đưa âm thanh qua máy đo và Gemini rồi mới nói.
