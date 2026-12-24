# Câu khó, tiếng đám đông, rút quãng nghỉ

Đọc khi một câu phải hô, reo hay gằn mà đọc ra phẳng; khi cần tiếng cả làng, cả ngõ; khi bản ghép vượt trần độ dài; khi nghe thấy tiếng tách hoặc chữ đầu câu bị đổi. Mọi con số ở đây là của người làm, lấy từ mã đã ra bốn bản lời dẫn loạt Tết được duyệt.

## Câu phải có cảm xúc mạnh

Thứ tự thử, dừng ở bước đầu tiên đạt. Bước 1, bước 2 (gói thẻ diễn: một thẻ, giữ giọng và model của mốc, stability hạ xuống 0,3 nếu mốc cao hơn) và việc chỉ đổi mức stability là lượt chỉnh câu: với vai mới chốt giọng, chúng vào bản chính khi đủ ba điều kiện ở mục 4.3 của skill. Bước 3 tới 6 là phương án: phải có lời chọn của người dùng. Với vai chốt cấu hình thì bước nào cũng là phương án.

1. **Đổi dấu câu.** Câu gọi to: tách thành các câu ngắn có dấu chấm than ("Các bà ơi!!! Trên xe! Có đồ chưa đủ một đêm!!!"). Chữ dính nhau ("Thế anh" nghe gần "thênh"): thêm dấu phẩy.
2. **Một thẻ diễn bằng tiếng Anh trong ngoặc vuông, trên eleven_v4 stability 0,3.** Thẻ được hai phiên so mù chọn: `[calling out, sugary sweet]`, `[threatening, playful]`. Thẻ `[annoyed, clipped, overly polite]` được dùng cho câu "ngọt mà gằn" nhưng hai phiên xếp ngược nhau, tức chưa bản nào đạt hẳn; lượt đó (02_P6) vẫn nằm trong bản tập 3 được duyệt, còn theo luật 4.3 hiện nay thì phải giữ lượt mốc. Mốc của vai không phải eleven_v4: đổi sang eleven_v4 để gắn thẻ là phương án thường, cần lời chọn. Thẻ cho giọng cụ già chỉ ra tiếng thều thào: không dùng.
3. **Đổi ô tốc độ lúc tạo của riêng câu đó** (loạt Tết thử 1,1 cho câu trẻ con nhại ở lượt 15_P1 của tập 3; lượt nằm trong bản được duyệt là 15_P2, tốc độ của nó CHƯA ĐỐI CHIẾU được vì kết nối không trả lại thông số). Không đổi tốc độ của âm thanh sau khi tạo.
4. **Mồi ngữ cảnh.** Câu reo của giọng trẻ con (MiniMax) chỉ vui khi đọc liền với câu vui đứng trước và sau, rồi cắt lấy câu giữa. Mất 26 lượt mới biết điều này. Lời gửi máy khác lời của đoạn, nên đây là phương án; ghi khoảng cắt `tệp@giây đầu-giây cuối`.
5. **Thêm một tiếng bật ra trước câu** ("A!"). Việc này đổi lời đã khoá: phải hỏi người dùng. Ở tập 4 họ chọn trên thẻ bản có "A!".
6. **Sửa bằng mã** theo mục 4.9 của skill. Chưa có tiền lệ được chọn: ở tập 4 người dùng chọn bản không qua mã.

Điều đã thử và hỏng: thêm tiếng cười sau câu (nghe giả); chọn theo điểm của câu đứng riêng (câu đứng riêng được điểm cao hơn chính nó khi nằm trong truyện, nên phải nghe so trong mạch truyện).

Mỗi câu khó: so mù hai phiên Gemini, có bản cũ làm đối chứng. Chỉ tính là thắng khi hai phiên hợp lệ CÙNG chọn bản mới. Hai phiên xếp ngược nhau, hoặc một phiên bị bỏ, thì chưa có bản thắng: giữ bản cũ, hoặc để hình và câu kể gánh phần cảm xúc, và ghi vậy trong tin gửi.

Câu quát và câu gọi đặt to hơn lời kể 2 tới 3 dB bằng hệ số nhân.

## Chữ đầu câu bắt đầu bằng B

"Bà" nghe thành "Mà" có hai nguyên nhân khác nhau:

- **Cắt lặng sát quá.** Mã ghép chừa 0,04 giây trước tiếng đầu mỗi đoạn và trừ đúng phần đó vào khoảng nghỉ đứng trước, để tổng thời gian không đổi.
- **Chính giọng đọc ra như vậy.** Chấm từng lượt bằng `bama.py` (so xác suất máy chép lời nghe ra "Bà" hay "Mà"), lấy lượt rõ nhất. Hết lượt (giới hạn ở mục 4.4 của skill) thì ghép chữ đầu từ một đoạn người dùng đã nghe và chọn. Đây là một trong hai trường hợp duy nhất được nối giữa câu; làm bằng mã vá riêng, ra một tệp vá (loạt Tết: `23_G`) có sha và dòng nhật ký ghi tệp gốc, mốc nối; bảng ghép trỏ tới tệp vá, danh sách thay đổi có một dòng, rồi cho máy chép lời và ChatGPT nghe lại mối nối.

## Tiếng thừa

- Tiếng tách, tiếng bụp nằm NGOÀI chữ: tắt đúng cửa sổ đó (loạt Tết: 0,08 tới 0,35 giây) bằng mã vá riêng, ra một tệp vá (loạt Tết: `03_T`); ghi mốc giây vào nhật ký và danh sách thay đổi, cho ChatGPT nghe lại.
- Tiếng hít hơi sau câu: cắt đuôi đoạn tại chỗ hết chữ, ghi mốc vào danh sách thay đổi.
- Tiếng thừa nằm trong chữ: thu lại, không vá.
- Đuôi câu nghe hụt: giữ thêm 0,07 giây sau mỗi đoạn và vuốt nhỏ dần trong 0,05 giây.
- Thanh điệu gãy (tên "Na" nghe thành "Nã"): đo đường cao độ, thu lại trong giới hạn của mục 4.4 (tối đa ba lần thêm). Hết lượt, hoặc mọi lượt đều gãy cùng chỗ: đưa người dùng tệp và mốc giây.

## Tiếng đám đông

- Dựng từ chính các giọng đã chọn của tập, mỗi giọng thu riêng câu hô, rồi trộn bằng mã. Không lấy tiếng đám đông có sẵn.
- Hai kiểu, theo việc. **Tiếng hô có lời** (cả ngõ cùng nói một câu cần nghe rõ chữ): một giọng dẫn ở hệ số 1, tức 0 dB; các giọng khác ở hệ số 0,26 tới 0,45, tức khoảng -11,7 tới -6,9 dB, và vào lệch nhau 0,01 tới 0,05 giây. Bản trộn đều tay của các đoạn hô có lời ở tập 4 và 5 phải trộn lại theo cách này. **Tiếng đếm và tiếng hô nhịp** (không cần nghe ra từng người): trộn gần đều tay, hệ số 0,6 tới 1; ba đoạn như vậy nằm trong bản được duyệt của tập 4 và 5. Bảng ghép ghi hệ số bằng dB: đổi từ hệ số tuyến tính trước khi nhập (dB = 20 x log10 của hệ số).
- Tiếng đếm, tiếng hô nhiều nhịp: tách từng nhịp theo quãng lặng rồi căn từng nhịp vào mốc, không căn cả câu. Việc tách, căn và trộn chạy trong mã trộn riêng, ra một tệp vá (loạt Tết: `16_M2`) có dòng nhật ký ghi từng tệp gốc, độ lệch và hệ số; bảng ghép chỉ có một dòng trỏ tới tệp đó.
- Không cắt đuôi tiếng đám đông. Sau nó nghỉ dài hơn sau câu thường.
- Đổi một lớp là tệp mới, mã mới, người dùng nghe lại (như bảng ghép trong "thu và ghép").
- Mã: `tet-2027/giong/thu-tap4/dam_dong*.py`, `thu-tap5/dam_dong5*.py`.

## Rút quãng nghỉ khi vượt trần

Trần của loạt hiện tại: lời dẫn dưới 3:00, tức bản dài từ 180,00 giây trở lên là vượt. Bốn bản được duyệt (tập 4 theo hai phần) dài 174,6 / 177,5 / 179,0 / 176,8 giây (tập 2 tới 5), từ kịch bản 620 / 615 / 602 / 597 tiếng theo số trong file khoá.

1. Không đổi tốc độ, không cắt lời.
2. Nhân mọi khoảng nghỉ giữa các đoạn với một hệ số (tập 3: 0,72). Không dùng bước này trong vòng sửa một câu của bản người dùng đã nghe (mục 4.7 của skill).
3. Quãng lặng nằm trong một câu mà dài hơn 0,4 giây: bỏ 60% phần dư, nối chéo 0,01 giây. Đây là trường hợp thứ hai được nối giữa câu; kiểm lại chữ hai bên mối nối trên bản xuất.
4. **Trả lại nguyên quãng nghỉ ở chỗ gây cười, ở chỗ chuyển cảnh lớn và trước câu cuối.** Bản rút đều tay bị chê mất nhịp hài; bản trả nghỉ dài hơn 2,6 giây và được duyệt. Danh sách đoạn giữ nguyên ghi trong bảng ghép.
5. Nghe lại trọn bài sau khi rút, như một bản mới.
6. Vẫn vượt thì trả về khâu kịch bản theo mục 4.7 của skill.

Mã: `tet-2027/giong/thu-tap3/ghep2.py` (rút nghỉ), `thu-tap4/ghep3.py` (rút rồi trả nghỉ ở chỗ hài; cùng tệp nằm ở `thu-tap5/`), `thu-tap5/ghep4.py` (bản cuối của tập 4 và 5, có đệm đầu và vuốt đuôi).

## Tiếng cười (ĐANG THỬ, từ tập 3, chưa có bản nào được người dùng duyệt)

Ghi lại để lượt sau không thử lại từ đầu; chưa phải luật.

- Qua kết nối Vibi với mã ngôn ngữ `vi`, chữ "ha ha" bị ĐỌC lên thành chữ. Đổi mã ngôn ngữ sang `en` mới ra tiếng cười thật.
- Tiếng cười đàn ông nghe thật nhất trong các lượt đã thử: ElevenLabs eleven_v3, stability 0, lời gửi máy là chuỗi thẻ `[bursts out laughing] Hahaha! [laughs harder] [wheezing] Hahaha... [laughing]`.
- Trộn tiếng cười cả nhà: lớp giọng nữ chỉ thấp hơn 5 dB thì Gemini không nhận ra có người đàn ông; hạ lớp nữ 8 tới 10 dB thì nhận ra.
- Tiếng cười thêm ngay sau một câu thoại nghe giả (tập 4). Tiếng cười chỉ đặt ở chỗ kịch bản có ghi.
- Nguồn: dòng 25/12 01:35 của nhật ký giọng loạt Tết, bản T3-G-07.

## Máy

Máy đo chỉ chạy được một lượt mỗi lúc (hai tiến trình); hai lượt cùng lúc thì hết bộ nhớ.
