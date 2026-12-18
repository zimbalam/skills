---
name: xoi-giong
description: Chọn giọng cho các vai và thu lời dẫn một tập "Xôi Lèo Nhèo" bằng giọng máy (Vibi với giọng nhân bản MiniMax, ElevenLabs, Vbee), từ bản lời thu tới lời dẫn cả tập được người dùng duyệt. Dùng khi người dùng nói "thử giọng", "chọn giọng cho vai", "thu lời dẫn", "thu lại câu này", "giọng nghe khác", "ghép lời cả tập", hoặc khi một kịch bản Xôi vừa được duyệt và cần giọng.
---

# Giọng Xôi Lèo Nhèo

Skill này ghi lại cách làm đã ra lời dẫn tập "Một Cái Tivi" mà người dùng duyệt ngày 18/12/2026 ("quá suất xắc, duyệt luôn"), và những lỗi đã phải trả giá trước đó trong cùng ngày. Mỗi luật dưới đây có một lỗi thật đứng sau. Người dùng: "khâu nào cũng cần sự chỉn chu chứ không phải mỗi khâu hình ảnh."

Tai của người dùng là thước đo cuối. Máy đo và AI nghe chỉ để bắt lỗi kỹ thuật và để không đưa tệp hỏng tới tai người dùng. Chúng không được loại một giọng thay người dùng, và không được đổi lượt người dùng đã chọn.

## Phân vai

| Ai | Việc |
|---|---|
| Claude | Lập bản lời thu, chọn ứng viên, điều khiển công cụ thu, chạy máy đo, giữ sổ tệp và file khoá, ghép lời cả tập. |
| Gemini (agy CLI) | Nghe: chép mù từng câu khó, so cặp có đối chứng, nghe trọn bản ghép tìm chỗ hụt nhịp. |
| ChatGPT (Codex CLI) | Soát mã thu và mã ghép mỗi khi mã viết mới hoặc bị sửa (trước bước 6 và bước 8), soát bảng đối chiếu với file khoá ở bước 9; không nghe. |
| Người dùng | Chọn giọng, chọn lượt, duyệt lời dẫn. |

Mỗi AI một việc khác nhau.

## Từ dùng trong skill

- **Đoạn thu**: một quãng lời liền của MỘT vai trong MỘT cảnh. Hai câu của cùng một vai bị câu của vai khác chen giữa là hai đoạn. Mỗi đoạn có mã đoạn trong bản lời thu.
- **Cấu hình mốc**: bộ thiết lập đầy đủ của một vai (công cụ, giọng, model, ngôn ngữ, tốc độ, cao độ, âm lượng, và mọi ô riêng của model đó). Với vai đã chốt, cấu hình mốc là dòng sổ của tệp người dùng đã chọn.
- **Lần tạo**: một lần bấm tạo với một cấu hình và một lời gửi máy. Nhiều lần tạo cùng cấu hình mốc là được phép, mỗi lần một mã riêng trong nhật ký. Chúng là bốc thăm của cùng một cấu hình, không phải các lượt thử khác nhau.
- **Phương án**: một lần tạo khác cấu hình mốc đúng MỘT thứ, có ghi tên thứ đó. Phương án không bao giờ vào bản chính nếu người dùng chưa chọn nó.
- **Mã**: mọi lần tạo có mã lần tạo trong nhật ký thu (`<mã đoạn>-L<số>`). Mã duyệt `T<tập>-G-<số>` trong sổ tệp duyệt chỉ cấp cho tệp tới tay người dùng và cho từng đoạn nguồn được đưa vào một bản ghép gửi người dùng; lần tạo bị loại chỉ nằm trong nhật ký.

## Khi hai chỉ dẫn khác nhau, theo cái nào

1. Lời mới nhất của người dùng, đúng phạm vi đang làm.
2. File khoá của tập, mục A.
3. Dòng giọng đã chốt của series.
4. Luật của skill này.
5. Gợi ý trong [đặc tính từng model giọng](references/dac-tinh-model.md).
6. Kinh nghiệm của tập trước.

Cấu hình của tập "Một Cái Tivi" là ví dụ đã chạy được, không phải mặc định bắt buộc cho vai mới. Hai lời của người dùng cùng phạm vi mà trái nhau, không rõ cái nào thay cái nào: dừng riêng phần đó và hỏi, phần khác làm tiếp.

## Các bước, từ đầu tới cuối

| Bước | Việc | Phải có khi xong | Chi tiết |
|---|---|---|---|
| 0 | Kiểm đầu vào | Kịch bản đúng mã băm trong sổ; file khoá, sổ tệp, file giọng series đã đọc | mục 0 |
| 1 | Bản lời thu | Mỗi đoạn có mã, vai, thứ tự; máy so chữ với kịch bản đạt | skill `xoi-kich-ban`, file "bản lời thu" |
| 2 | Xếp vai | Mỗi vai một trạng thái: đã chốt (bỏ qua thử) hoặc chưa chốt | mục 1 |
| 3 | Thử giọng cho vai chưa chốt | Tệp gốc có mã, nhật ký cấu hình thật | mục 2 |
| 4 | Người dùng nghe và chọn | Lời chọn gắn với mã tệp trong sổ | mục 3 |
| 5 | Khoá cấu hình | Cấu hình mốc từng vai chép từ dòng sổ | mục 4 |
| 6 | Thu từng đoạn | Tệp gốc từng đoạn, nhật ký | mục 4, [thu và ghép](references/thu-va-ghep.md) |
| 7 | Kiểm từng đoạn | Bảng chép lời, chữ đáng ngờ đã xử lý | [kiểm âm thanh](references/kiem-am-thanh.md) |
| 8 | Bảng ghép, ghép, xuất | Bản chính có mã, đúng bảng ghép | [thu và ghép](references/thu-va-ghep.md) |
| 9 | Kiểm bản cuối | Báo cáo gắn dấu vân tay bản sẽ gửi | mục 5 |
| 10 | Gửi duyệt | Đã ghi sổ trước khi gửi; tin có mã và liên kết | mục 3, mục 5 |
| 11 | Sửa theo lời người dùng | Bản mới mã mới, danh sách thay đổi | [thu và ghép](references/thu-va-ghep.md), phần vòng sửa |
| 12 | Sau khi duyệt | Sổ, file khoá, file giọng series, bảng model, gói bàn giao | mục 6 |

Trong lúc chờ người dùng ở bước 4 hoặc 10, làm tiếp mọi việc không phụ thuộc câu trả lời.

Tệp của một tập nằm ở đâu, mã thu, mã ghép, mã đo lấy ở đâu và gọi Gemini, Codex thế nào: xem [chỗ để tệp và mã](references/cho-de-tep-va-ma.md). Thiếu một đầu vào thì làm theo bảng "Đầu vào, và thiếu thì làm gì" trong [thu và ghép](references/thu-va-ghep.md).

## 0. Đọc trước

- [Luật chung cho mọi khâu](references/luat-chung-moi-khau.md): file khoá `CHOT_tap<số>.md` (mục A người dùng đã chốt, mục B người làm tự quyết) và sổ tệp duyệt `SO_TEP_DUYET_tap<số>.md`, cùng nằm trong thư mục của tập. Tập mới chưa có hai tệp này thì tạo theo mẫu trong luật chung trước khi thu.
- File giọng đã chốt của series, `GIONG_CHOT_<series>.md` trong thư mục `giong/` của tập gần nhất: vai nào đã có dòng thì dùng đúng dòng đó, không thử lại, trừ khi mục A của file khoá tập này chốt khác.
- [Đặc tính từng model giọng](references/dac-tinh-model.md). Chọn model cho vai mới hoặc cho một câu cần cảm xúc thì bắt đầu từ bảng "Chọn nhanh theo việc". Tài liệu cũ hơn một tháng hoặc công cụ có model mới thì đọc lại tài liệu chính thức và sửa file đó trước khi thử. Người dùng: "nghiên cứu kỹ tài liệu về các model nữa".
- Bản lời thu, làm theo `references/ban-loi-thu.md` của skill `xoi-kich-ban` (cùng thư mục `skills/in-progress/`). Tính sha256 của kịch bản và so với sổ. Lệch thì dừng thu, tìm đúng bản đã duyệt.

## 1. Giọng của ai, vai nào đã chốt

- Giọng nhân bản chỉ dùng khi mẫu là giọng của chính người dùng hoặc của người đã đồng ý, do người dùng tự tải lên. Hỏi một lần và ghi câu trả lời kèm giờ vào nhật ký giọng. Không nhân bản giọng của một kênh, một diễn viên hay một tệp lấy trên mạng. Chưa có lời xác nhận thì không tạo gì bằng giọng đó.
- Không mua lẻ, không bấm nâng cấp; chỉ dùng model nằm trong gói đang có. Model đòi nâng cấp thì bỏ lượt đó và ghi lý do. Không in khoá API ra màn hình hay vào tệp.
- Vai đã có dòng trong file giọng series hoặc file khoá: bỏ qua việc chọn giọng ở mục 2, đi thẳng mục 4. Một câu của vai đã chốt mà đọc phẳng hoặc cần cảm xúc mạnh: bản chính vẫn là cấu hình mốc; được làm thêm phương án (đổi dấu câu trước, rồi mới tới model khác) theo luật 2.3 và 2.7, nộp bên cạnh có nhãn, để người dùng chọn. Giọng đã chốt mà công cụ không còn cho dùng: dừng vai đó, báo người dùng, không tự thay.

## 2. Thử giọng cho vai chưa chốt

1. **Làm lại đúng cách của người dùng trước.** Nếu người dùng đã tự thử một giọng, hỏi họ dùng model và thiết lập nào, thu đúng như vậy làm cấu hình mốc, rồi mới đổi. Lỗi thật: thu giọng của người dùng trên một model ép sẵn, chèn thêm tiếng đệm và dấu nghỉ, rồi nén đỉnh; người dùng nghe ra ngay: "khi tôi làm file tay lại ra chất giọng khác".
2. **Mỗi lần tạo: đặt lại, nhập cấu hình đích, đọc lại, so, ghi, rồi mới bấm.** Trang giọng nhân bản của Vibi giữ model và thông số của lần dùng trước. Bấm "Reset values", nhập từng ô theo cấu hình định thu, đọc lại từ trang mọi ô đang hiện, so với cấu hình định thu, ghi cả hai vào nhật ký của chính lần tạo đó. Trang không giữ đúng giá trị đã nhập (ví dụ thanh tốc độ kẹt) thì không tạo, ghi lý do.
3. **Phương án khác cấu hình mốc đúng một thứ, có tên.** Người dùng mở thông tin tệp và thấy: "thông số đều như nhau". Trước khi gửi, mở phần thông tin của từng tệp trên công cụ và đối chiếu với nhật ký. Thứ được đổi tuỳ model, xem cột "nút chỉnh" trong bảng đặc tính: dấu câu hoặc cách ngắt dòng của lời, dấu nghỉ, tốc độ, model, mức Stability, thẻ diễn, tiếng đệm. Không đổi cao độ của một giọng người dùng đã chọn, vì nó đổi chính chất giọng.
4. **Thử cả model, không chỉ mặc định.** Người dùng: "việc bạn làm giọng toàn để mặc định là chính thì tôi loại hết lượt giọng này đến lượt giọng khác là phải." Vai chưa chốt: ít nhất hai model, và với model có Stability thì hai mức. Chỉ thử model có trong gói và có nút chỉnh mà vai cần (vai nói chậm cần model có ô tốc độ). Model mới gặp lần đầu thì thu cấu hình mặc định của nó làm mốc riêng trước. Một model mới hơn không tự động hơn: thử từng giọng.
5. **Thử trên một câu mẫu trước.** Mỗi vai một câu, chạy lưới các nút chỉnh, xem nút nào thật sự đổi cách diễn, rồi chỉ dùng những nút có tác dụng. Kết quả lưới ghi vào bảng đặc tính, đúng phạm vi đã thử (model nào, giọng nào, câu nào).
6. **Lời gửi cho máy ở cấu hình mốc là lời trơn có đủ dấu câu.** Tiếng đệm trong ngoặc, thẻ diễn và dấu nghỉ là phương án, thử riêng. Dấu nghỉ không đặt ở đầu hay cuối lời, tối đa 0,4 giây (số của người làm). Không chen "..." hay thẻ vào giữa một con số hoặc một cụm liền nghĩa: "sáu mươi… tám" bị đọc thành "60, 8". Không dùng chỉ dẫn thì thào, nói khẽ, mệt, chậm rãi: người dùng nghe thành "thều thào như người sắp hết hơi".
7. **Phương án đổi dấu câu phải qua máy so chữ** với cấu hình mốc: chỉ dấu khác, chữ không khác.
8. **Vai người lớn tuổi** thu chậm hơn bằng ô tốc độ của model, theo ý người dùng (bố ở 0,80). Model không có ô tốc độ thì không dùng cho vai này; không kéo giãn âm thanh bằng mã ở bản chính.
9. **Việc chạy lâu**: ghi tiến độ sau từng lần tạo. Thẻ trình duyệt của công cụ bị đóng giữa chừng thì mở lại, đọc nhật ký xem đã tới đâu, làm tiếp từ lần tạo dở; không chạy lại từ đầu và không im lặng bỏ dở.

## 3. Tệp đưa tới tai người dùng

- **Khi chọn giọng cho một vai: tệp gốc, không AI nào lọc trước.** Ở bước thử và chọn giọng (bước 3 và 4), giọng do người dùng tạo phải tới tai họ ở dạng tệp gốc trước khi bất kỳ AI nào chấm. Luật này không cấm máy và Gemini soát từng lần tạo của một giọng ĐÃ chốt khi thu cả tập (mục 4.4). Lỗi thật: ba giọng người dùng tạo bị loại theo nhận xét "hụt hơi" của Gemini trên tệp đã nén; người dùng nghe tệp gốc và chọn chính ba giọng đó. Máy đo chỉ được chặn tệp hỏng kỹ thuật (không mở được, sai lời, vỡ tiếng), và phải báo là đã chặn gì.
- **Chỉ cân âm lượng bằng hệ số nhân.** Không nén, không chặn đỉnh. Trần đỉnh -1,5 dBTP thắng mức âm: đỉnh vượt thì hạ hệ số, rồi báo mức âm đạt được. Nén đỉnh kéo tiếng thở lên và làm đổi chất giọng. Bản đã cân luôn đi kèm tệp gốc. Kiểm đỉnh của chính tệp gốc: tệp công cụ trả về đã vượt 0 dBFS thì hạ hệ số không cứu được chỗ méo; nghe rè thì tạo lại.
- **Không giấu tên với giọng của người dùng.** Nghe mù giấu tên chỉ dùng giữa các giọng thư viện. Tệp có giọng người dùng thì ghi rõ giọng nào.
- **Mỗi tệp một mã duyệt** ngay trong tên tệp và trong tin nhắn, ghi vào sổ trước khi gửi theo [luật chung](references/luat-chung-moi-khau.md): mã, đường dẫn, sha256 của bản gốc, md5 của luồng âm thanh giải mã, độ dài, công cụ, model, giọng, mọi thông số, lời gửi cho máy nguyên văn. Tin gửi liên kết thẳng tới từng tệp. Người dùng: "bạn phải có cách nhận diện file gửi tôi duyệt một cách logic và chính xác".
- **Khi người dùng chọn** ("lượt 3", "bản 2"): tra lại đúng liên kết họ đã bấm trong tin đã gửi, ghi lời họ và giờ vào dòng sổ, trả lời lại bằng mã. Không dò theo thư mục, không hỏi lại điều tin cũ đã trả lời.
- **Mô tả tệp nào thì kiểm đúng tệp đó.** Tệp được tạo bằng gì (giọng, model, cấu hình, lời gửi máy): đọc từ dòng nhật ký có đúng sha của tệp đó. Trong tệp nghe ra gì (độ dài, đỉnh, chữ đọc được, có tiếng cười hay không): chỉ lấy từ phép đo trên chính tệp đó, không suy từ lời gửi máy. Không nói theo trí nhớ, không tả bộ tệp này bằng nhật ký của bộ tệp khác. Lỗi thật: tả nhầm giữa bộ tệp gốc và bộ tệp đã gửi; người dùng: "Bạn làm việc mà nhầm lẫn file vậy".
- **Tệp âm thanh gốc đi trong zip.** Kho dự án tự đóng gói lại mp3 rời sau khi ghi, làm sha đổi dù âm thanh không đổi. Sổ ghi sha của tệp trong zip; mp3 rời để nghe thì nhận diện bằng md5 của luồng âm thanh giải mã (`ffmpeg -i tệp -f md5 -`).

## 4. Thu lời cả tập

1. Cấu hình mốc của từng vai chép từ dòng sổ của tệp người dùng đã chọn, không gõ lại theo trí nhớ. Trước khi dùng lại một tệp đã duyệt, tính lại dấu vân tay và so với sổ; lệch thì dừng và báo.
2. Thu theo đoạn thu. Mỗi đoạn tạo ba lần ở đúng cấu hình mốc (số của người làm; tập 1 tạo hai đến ba lần); mỗi lần tạo một mã trong nhật ký. Lần thử lại vì công cụ lỗi không tính vào số này.
3. **Bản ghép chính chỉ dùng lần tạo ở cấu hình mốc.** Phương án (đổi dấu câu, đổi model) nộp bên cạnh, ghi nhãn, không trộn vào. Người dùng: "tôi có chốt phương án bạn cũng tự làm một kiểu khác."
4. Chọn lần tạo cho mỗi đoạn, chỉ trong các lần ở cấu hình mốc và chỉ khi người dùng chưa tự chọn lượt cho đoạn đó:
   - trước hết loại lần có lỗi lời ĐÃ XÁC MINH (Gemini chép mù hoặc tai người cũng nghe sai; riêng máy chép lời thì chưa đủ);
   - rồi loại lần có quãng lặng ngoài ý trên 1 giây giữa hai câu (ví dụ tập 1: một lượt của bố lặng 1,31 giây bị loại, lượt lặng 0,78 giây được dùng). Quãng nghỉ do dấu nghỉ trong lời gửi máy không tính;
   - còn lại thì lấy lần ít chữ máy chép lệch nhất; hoà thì lấy lần tạo sớm hơn.
   Đoạn nào không còn lần nào đạt vì quãng lặng hoặc vì lỗi lời chỉ có ở vài lần: tạo thêm, tối đa ba lần nữa, rồi báo người dùng kèm tệp. Riêng khi MỌI lần tạo đều bị chép sai cùng một chữ: đó thường là cách giọng ấy đọc chữ ấy hoặc máy chép nhầm; không tạo thêm, đưa người dùng mốc giây và tệp theo phần "chữ đáng ngờ" của [kiểm âm thanh](references/kiem-am-thanh.md).
5. Ghép theo bảng ghép trong [thu và ghép](references/thu-va-ghep.md), chỉ bằng hệ số nhân và khoảng nghỉ.
6. Câu nào kịch bản để ngỏ người nói thì bản chính theo file khoá; chưa có trong file khoá thì làm cả hai kiểu, ghi rõ kiểu nào là do người làm tự quyết, và hỏi người dùng. Phần khác vẫn ghép tiếp.
7. Bài dài hơn trần của tập: không tăng tốc. Trả lại khâu kịch bản số giây thật, số giây vượt, số tiếng và các đoạn dài nhất; không tự sửa lời đã duyệt.

## 5. Kiểm trước khi gửi bản ghép

Chạy trên đúng tệp sẽ gửi, ghi dấu vân tay của nó vào báo cáo. Cách làm từng phép và ngưỡng ở [kiểm âm thanh](references/kiem-am-thanh.md).

- Máy chép lời cả bài, so từng chữ với bản lời thu: không thiếu, thừa, đảo hay lặp câu.
- So bảng ghép với nhật ký thu và sổ: mọi dòng nguồn là lần tạo ở cấu hình mốc, hoặc là phương án có lời chọn của người dùng trong mục A; số dòng vi phạm phải bằng 0.
- Quét mã ghép: chỉ có bộ lọc cắt lặng và nhân hệ số; không có bộ nén, bộ chặn đỉnh, bộ chuẩn hoá động hay bộ đổi tốc độ. Độ dài từng đoạn trong bản ghép bằng độ dài tệp gốc trừ phần cắt lặng.
- Mức âm cả bài, đỉnh thật, các quãng lặng và vị trí; quãng nghỉ so với bảng ghép.
- Chữ máy chép sai chưa phải là giọng đọc sai. Đưa mốc giây cho Gemini chép mù hoặc cho tai người; không thu lại ngay và không báo là lỗi.
- Gemini nghe đúng bản sẽ gửi, kết quả gắn với dấu vân tay của tệp. Phiên Gemini không mô tả được âm thanh theo mốc giây thì bỏ và ghi "chưa nghe được". Gemini chỉ nghe được bản trước khi sửa thì nói rõ như vậy.
- Bảng đối chiếu với file khoá: từng dòng mục A, làm đúng hay khác, khác thì vì sao. Bản cuối khác file khoá ở đâu mà người dùng chưa đồng ý thì chưa gửi như bản chính.

Tin gửi người dùng nói rõ: cái gì máy đã kiểm, cái gì Gemini đã nghe, cái gì chưa ai kiểm. Khi nhờ người dùng để ý một chữ hay một đoạn, ghi luôn mốc giây và mã đoạn.

## 6. Sau khi người dùng trả lời

- **Người dùng xác nhận hay chê một chữ, một đoạn: tra ngược về model rồi ghi lại.** Từ mốc giây tìm ra đoạn thu trong bảng ghép, từ đoạn thu tìm ra dòng sổ (giọng, model, cấu hình, lời gửi máy), rồi thêm một dòng vào "Sổ tai người dùng" trong [đặc tính từng model giọng](references/dac-tinh-model.md): chữ hoặc đoạn, lời người dùng nguyên văn, giờ, mã tệp, giọng, model, cấu hình. Nếu trước đó máy chép lời hay Gemini nói khác tai người dùng thì ghi cả điều đó. Người dùng: "bạn cũng đối chiếu ngược lại là đoạn voice đó model nào làm để đánh giá chất lượng và ghi lại nữa."
- Người dùng duyệt: chép nguyên văn lời duyệt, giờ và mã tệp vào sổ, file khoá và file giọng series (vai, công cụ, model, thông số, mã giọng, mã tệp mẫu). Lời duyệt cả bài là duyệt cả bài; nó không tự chứng minh người dùng đã nghe riêng và chấp nhận từng hiện tượng nhỏ mà ta biết.
- Người dùng xin sửa một câu: làm theo vòng sửa trong [thu và ghép](references/thu-va-ghep.md). Bản ghép mới là tệp mới, mã mới, và phải được duyệt lại như một bản; lời duyệt bản cũ không chuyển sang.
- Trả cho khâu kịch bản: tổng số tiếng, tổng số giây, tốc độ trên cả bài.
- Ghi điều vừa học được về từng model và từng giọng vào bảng đặc tính ngay trong lượt làm việc đó. Người dùng: "lúc có thêm nhân vật, thoại ở hành tinh khác lựa chọn voice cảm xúc sẽ dễ hơn."
- Bàn giao: mã thu, mã ghép, bảng ghép, nhật ký từng lần tạo, kết quả thô của Gemini và lưới thử đóng thành zip đưa lên kho dự án, rồi tải lại và so dấu vân tay. Trước khi nén, quét cả thư mục tìm khoá API hay mã truy cập; phải không có. Tệp trên máy thu không tính là đã bàn giao.

## Xong là khi

Từng dòng trả lời được có hoặc không:

- Kịch bản đúng bản đã duyệt (mã băm khớp sổ).
- Mọi đoạn thu có mã, có vai, có tệp gốc và dòng nhật ký cấu hình thật.
- Mọi giọng có lời xác nhận quyền dùng hoặc là giọng thư viện trong gói.
- Cấu hình từng vai khớp dòng đã chốt.
- Không thiếu, thừa, đảo, lặp câu; không còn chữ lệch chưa xác minh.
- Bản chính không chứa phương án chưa được chọn.
- Quãng nghỉ đúng bảng ghép; đỉnh không vượt trần; mức âm đã báo.
- Báo cáo kiểm gắn đúng dấu vân tay bản cuối; trạng thái nghe của Gemini ghi thật.
- Người dùng duyệt đúng mã bản cuối.
- Sổ tệp, file khoá, file giọng series, sổ tai người dùng đã cập nhật.
- Gói bàn giao tải lại được và đúng dấu vân tay; khâu kịch bản đã nhận số liệu.

## Không bao giờ

- Chờ người dùng nghe xong mới làm việc khác không phụ thuộc vào kết quả nghe. Người dùng: "tại sao đang làm lại dừng lại?"
- Lách bộ lọc quyền của máy, tự đăng nhập, gõ mật khẩu, bấm mua hay nâng cấp.
- Tăng tốc hoặc kéo giãn giọng ở bản chính.
- Trả lời "không nghe được": đưa âm thanh qua máy đo và Gemini rồi mới nói.
- Sửa lại một dòng nhật ký thử nghiệm đã ghi. Nhật ký chỉ thêm; kết luận hiện hành nằm ở bảng đặc tính.
