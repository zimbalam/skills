---
name: xoi-giong
description: Chọn giọng cho các vai và thu lời dẫn một tập "Xôi Lèo Nhèo" bằng giọng máy (Vibi với giọng nhân bản MiniMax, ElevenLabs, Vbee), từ bản lời thu tới lời dẫn cả tập được người dùng duyệt. Dùng khi người dùng nói "thử giọng", "chọn giọng cho vai", "tuyển giọng", "thu lời dẫn", "thu lại câu này", "giọng nghe khác", "câu này chưa đủ vui", "tiếng cả làng", "ghép lời cả tập", "rút cho dưới ba phút", hoặc khi một kịch bản Xôi vừa được duyệt và cần giọng.
---

# Giọng Xôi Lèo Nhèo

Skill này ghi lại cách làm đã ra lời dẫn tập "Một Cái Tivi" mà người dùng duyệt ngày 18/12/2026 ("quá suất xắc, duyệt luôn"), và những lỗi đã phải trả giá trước đó trong cùng ngày. Mỗi luật dưới đây có một lỗi thật đứng sau. Người dùng: "khâu nào cũng cần sự chỉn chu chứ không phải mỗi khâu hình ảnh."

Bản này (25/12/2026) thêm những gì loạt Tết dạy: bốn tập, 19 vai mới (đếm theo bốn file khoá: 5, 4, 4 và 6), bốn bản lời dẫn người dùng duyệt ngày 24/12/2026. Riêng tập 4, lời duyệt gồm hai phần: duyệt cả bài trừ câu reo của cu Cò (10:07, trên bản T4-G-04), rồi chọn câu reo trên thẻ (12:19, trên bản T4-G-06); bản đang dùng T4-G-08 ghép từ đúng hai thứ đó và chưa có lời duyệt riêng. Chỗ nào loạt Tết làm khác tập 1 thì có ghi "từ loạt Tết" và ghi ai đã chốt. Nguồn: `tet-2027/giong/NHAT-KY_giong-tet.md` trong kho dự án.

Tai của người dùng là thước đo cuối. Máy đo và AI nghe chỉ để bắt lỗi kỹ thuật và để không đưa tệp hỏng tới tai người dùng. Chúng không được loại một giọng thay người dùng, và không được đổi lượt người dùng đã chọn.

## Phân vai

| Ai | Việc |
|---|---|
| Claude | Lập bản lời thu, chọn ứng viên, điều khiển công cụ thu, chạy máy đo, giữ sổ tệp và file khoá, ghép lời cả tập. |
| Gemini (agy CLI, neon-high) | Nghe cách diễn: hợp vai, so mù các lượt có đối chứng, chép mù câu khó, nghe trọn bản ghép tìm chỗ hụt nhịp. |
| ChatGPT (Codex CLI, astra xhigh) | Soát mã thu và mã ghép mỗi khi mã viết mới hoặc bị sửa (trước bước 6 và bước 8), soát bảng đối chiếu với file khoá ở bước 9. Từ loạt Tết (luật nghe tiếng 23/12): nghe tìm chữ đọc sai và tiếng thừa trong từng bản thử và từng nửa bản ghép; không chấm cách diễn. |
| Người dùng | Chọn giọng, chọn lượt, duyệt lời dẫn. |

Mỗi AI một việc khác nhau: Gemini chấm cách diễn, ChatGPT bắt chữ sai và tiếng thừa, máy đo ra con số. Ở loạt Tết ChatGPT bắt được "cất ghế" đọc thành chữ tục mà Gemini và máy chép lời bỏ sót; "Bà đòi" nghe thành "Mà đòi" thì ChatGPT và máy chép lời cùng bắt.

Ba việc khác nhau, đừng gộp: **kiểm hỏng kỹ thuật** (tệp không mở được, vỡ tiếng, chữ lệch theo máy chép: máy làm, với mọi giọng; chữ lệch mới chỉ là cờ để ghi chú, chỉ lỗi lời ĐÃ XÁC MINH mới được chặn tệp); **nghe bắt chữ sai và tiếng thừa** (ChatGPT, với mọi giọng, kết quả chỉ để thu lại hoặc báo, không để loại giọng); **chấm cách diễn, xếp hạng, lọc ứng viên** (Gemini, chỉ với giọng thư viện ở khâu chọn giọng; với giọng người dùng tự tạo thì chỉ sau khi người dùng đã nghe tệp gốc, xem mục 3).

## Từ dùng trong skill

- **Đoạn thu**: một quãng lời liền của MỘT vai trong MỘT cảnh. Hai câu của cùng một vai bị câu của vai khác chen giữa là hai đoạn. Mỗi đoạn có mã đoạn trong bản lời thu.
- **Cấu hình mốc**: bộ thiết lập đầy đủ của một vai (công cụ, giọng, model, ngôn ngữ, tốc độ, cao độ, âm lượng, và mọi ô riêng của model đó). Với vai đã chốt, cấu hình mốc là dòng sổ của tệp người dùng đã chọn.
- **Lần tạo**: một lần bấm tạo với một cấu hình và một lời gửi máy. Nhiều lần tạo cùng cấu hình mốc là được phép, mỗi lần một mã riêng trong nhật ký. Chúng là bốc thăm của cùng một cấu hình, không phải các lượt thử khác nhau.
- **Chốt cấu hình** và **chốt giọng**: hai trạng thái khác nhau của một vai. Chốt cấu hình: người dùng đã chọn một tệp và dòng sổ của tệp đó là cấu hình mốc phải giữ nguyên (Xôi, bố, và mọi vai mà dòng mục A ghi phạm vi "cấu hình"). Chốt giọng: người dùng mới chọn GIỌNG qua một bản thử (các vai phụ từ loạt Tết); dòng mục A của vai đó ghi phạm vi "giọng", giọng và model giữ đúng bản thử, còn cách đọc từng câu theo mục 4.3. Mỗi dòng mục A về giọng phải ghi rõ phạm vi là "giọng" hay "cấu hình"; dòng cũ chưa ghi thì coi là "giọng", trừ Xôi và bố.
- **Phương án**: một lần tạo khác cấu hình mốc đúng MỘT thứ, có ghi tên thứ đó. Phương án chỉ vào bản chính khi người dùng đã chọn nó, trừ lượt chỉnh câu đủ điều kiện ở mục 4.3.
- **Lượt chỉnh câu**: phương án của MỘT câu khó (câu bị máy chép lời, Gemini hoặc ChatGPT nêu, hoặc thuộc các loại trong tệp câu khó) thuộc vai mới chốt giọng, đổi đúng một trong ba thứ: dấu câu; mức stability; hoặc một GÓI THẺ DIỄN. Gói thẻ diễn là một thẻ trong ngoặc vuông, giữ nguyên giọng và model của mốc, cộng với việc hạ stability xuống 0,3 nếu mốc đang cao hơn (thẻ chỉ ăn ở mức thấp; loạt Tết làm đúng gói này trên eleven_v4). Gói này được tính là một thứ; đây là luật của người làm. Model của mốc không nhận thẻ thì thêm thẻ bằng cách đổi model là phương án thường, phải có lời chọn. Đây là loại phương án duy nhất được vào bản chính mà chưa có lời chọn riêng, và chỉ khi đủ ba điều kiện ở mục 4.3.
- **Tệp vá**: tệp nguồn mới do một mã vá riêng làm ra từ một hay nhiều lần tạo, cho ba việc: tắt một tiếng tách hoặc tiếng bụp, ghép chữ đầu câu, trộn và căn nhịp tiếng đám đông hoặc tiếng cười. Tệp vá có mã, sha256 và dòng nhật ký riêng (tệp gốc, mốc giây, mã vá); bảng ghép chỉ trỏ tới tệp vá. Nó mang loại nguồn của các tệp gốc. Luật ở danh sách "Phép ghép được phép".
- **Phương án hậu kỳ**: tệp đã qua mã sau khi tạo (nâng cao độ, tăng độ nảy). Ghi riêng: tệp nguồn, mã xử lý, từng tham số đã đổi, mã duyệt riêng. Luật ở mục 4.9.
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
| 2 | Xếp vai | Mỗi vai một trạng thái: chốt cấu hình, chốt giọng (cả hai bỏ qua thử) hoặc chưa chốt | mục 1 |
| 3 | Thử giọng cho vai chưa chốt | Tệp gốc có mã, nhật ký cấu hình thật | mục 2; từ ba vai mới trở lên: [tuyển nhiều vai](references/tuyen-nhieu-vai.md) |
| 4 | Người dùng nghe và chọn | Lời chọn gắn với mã tệp trong sổ | mục 3 |
| 5 | Khoá cấu hình | Cấu hình mốc từng vai chép từ dòng sổ | mục 4 |
| 6 | Thu từng đoạn | Tệp gốc từng đoạn, nhật ký | mục 4, [thu và ghép](references/thu-va-ghep.md) |
| 7 | Kiểm từng đoạn | Bảng chép lời, chữ đáng ngờ đã xử lý | [kiểm âm thanh](references/kiem-am-thanh.md) |
| 8 | Bảng ghép, ghép, xuất | Bản chính có mã, đúng bảng ghép, dưới trần độ dài | [thu và ghép](references/thu-va-ghep.md), [câu khó, đám đông, rút nghỉ](references/cau-kho-dam-dong-rut-nghi.md) |
| 9 | Kiểm bản cuối | Báo cáo gắn dấu vân tay bản sẽ gửi | mục 5 |
| 10 | Gửi duyệt | Đã ghi sổ trước khi gửi; tin có mã và liên kết | mục 3, mục 5 |
| 11 | Sửa theo lời người dùng | Bản mới mã mới, danh sách thay đổi | [thu và ghép](references/thu-va-ghep.md), phần vòng sửa |
| 12 | Sau khi duyệt | Sổ, file khoá, file giọng series, bảng model, gói bàn giao | mục 6 |

Trong lúc chờ người dùng ở bước 4 hoặc 10, làm tiếp mọi việc không phụ thuộc câu trả lời.

Tệp của một tập nằm ở đâu, mã thu, mã ghép, mã đo lấy ở đâu và gọi Gemini, Codex thế nào: xem [chỗ để tệp và mã](references/cho-de-tep-va-ma.md). Thiếu một đầu vào thì làm theo bảng "Đầu vào, và thiếu thì làm gì" trong [thu và ghép](references/thu-va-ghep.md).

## 0. Đọc trước

- [Luật chung cho mọi khâu](references/luat-chung-moi-khau.md): file khoá `CHOT_tap<số>.md` (mục A người dùng đã chốt, mục B người làm tự quyết) và sổ tệp duyệt `SO_TEP_DUYET_tap<số>.md`, cùng nằm trong thư mục của tập. Tập mới chưa có hai tệp này thì tạo theo mẫu trong luật chung trước khi thu.
- File giọng đã chốt của series: chỉ có MỘT tệp, `/mnt/project-files/tiktok/hanh-tinh/mot-cai-tivi/giong/GIONG_CHOT_hanh_tinh.md` (thư mục tập 1; nó đã có các vai tập 2 và dẫn sang file khoá tập 3 tới 5). Không chép thành bản riêng cho từng tập: vai mới được chốt thì thêm dòng vào chính tệp này. Vai nào đã có dòng thì dùng đúng dòng đó, không thử lại, trừ khi mục A của file khoá tập này chốt khác.
- [Đặc tính từng model giọng](references/dac-tinh-model.md). Chọn model cho vai mới hoặc cho một câu cần cảm xúc thì bắt đầu từ bảng "Chọn nhanh theo việc". Tài liệu cũ hơn một tháng hoặc công cụ có model mới thì đọc lại tài liệu chính thức và sửa file đó trước khi thử. Người dùng: "nghiên cứu kỹ tài liệu về các model nữa".
- Thu qua kết nối Vibi Voice, không qua trang web và không cần ai đăng nhập (người dùng 23/12/2026): đọc `/mnt/project-files/quy-trinh/HUONG-DAN_vibi-qua-ket-noi_23-12.md` trước lần thu đầu. Phiên chạy trên máy của người dùng không thấy kết nối này: nhờ điều phối thu giúp.
- Luật chung của dự án cho mọi việc có tiếng, đọc trước và làm theo; skill này không chép lại chúng, chỗ nào khác nhau thì theo lời mới nhất của người dùng: `/mnt/project-files/quy-trinh/LUAT_nghe-tieng_23-12.md` (đủ ba lớp nghe là máy đo, Gemini, ChatGPT; không bao giờ trả lời "không nghe được"; bản có tiếng chưa qua bước nghe thì chưa mời người dùng duyệt), `/mnt/project-files/quy-trinh/LUAT_dung-Gemini_21-12.md` (lượt Gemini nghe trọn đi kèm một đoạn thử riêng có lỗi cài sẵn; mỗi lượt gọi ghi vào sổ Gemini của dự án; sửa sau lượt nghe thì nghe lại), `/mnt/project-files/quy-trinh/chia-model-chatgpt-gemini.md` (model và mức suy nghĩ cho từng việc), `/mnt/project-files/quy-trinh/LUAT_mo-rong_22-12.md` (với giọng: A7 mã băm và zip, A8 đọc lại cài đặt, A9 so sánh công bằng, A10 làm lại cách của người dùng trước, A11 một máy báo lỗi thì kiểm bằng cách độc lập, A14 sổ giấy phép, B4 công cụ hết lượt thì ghi "đang chờ", B5 sắp vượt mức chi thì hỏi trước).
- Bản lời thu, làm theo `references/ban-loi-thu.md` của skill `xoi-kich-ban` (cùng thư mục `skills/in-progress/`). Tính sha256 của kịch bản và so với sổ. Lệch thì dừng thu, tìm đúng bản đã duyệt.

## 1. Giọng của ai, vai nào đã chốt

- Giọng nhân bản chỉ dùng khi mẫu là giọng của chính người dùng hoặc của người đã đồng ý, do người dùng tự tải lên. Hỏi một lần và ghi câu trả lời kèm giờ vào nhật ký giọng. Không nhân bản giọng của một kênh, một diễn viên hay một tệp lấy trên mạng. Chưa có lời xác nhận thì không tạo gì bằng giọng đó.
- Không mua lẻ, không bấm nâng cấp; chỉ dùng model nằm trong gói đang có. Model đòi nâng cấp thì bỏ lượt đó và ghi lý do. Không in khoá API ra màn hình hay vào tệp.
- Vai đã có dòng trong file giọng series hoặc file khoá: bỏ qua việc chọn giọng ở mục 2, đi thẳng mục 4, và đọc phạm vi của dòng đó (xem "Từ dùng trong skill"). Vai **chốt cấu hình** mà một câu đọc phẳng hoặc cần cảm xúc mạnh: bản chính vẫn là cấu hình mốc, cho tới khi người dùng chọn một phương án cho đúng câu đó; được làm thêm phương án (đổi dấu câu trước, rồi mới tới model khác) theo luật 2.3 và 2.7, nộp bên cạnh có nhãn, để người dùng chọn. Vai mới **chốt giọng**: câu khó theo mục 4.3, đoạn thứ hai. Giọng đã chốt mà công cụ không còn cho dùng: dừng vai đó, báo người dùng, không tự thay.

## 2. Thử giọng cho vai chưa chốt

1. **Làm lại đúng cách của người dùng trước.** Nếu người dùng đã tự thử một giọng, hỏi họ dùng model và thiết lập nào, thu đúng như vậy làm cấu hình mốc, rồi mới đổi. Lỗi thật: thu giọng của người dùng trên một model ép sẵn, chèn thêm tiếng đệm và dấu nghỉ, rồi nén đỉnh; người dùng nghe ra ngay: "khi tôi làm file tay lại ra chất giọng khác".
2. **Mỗi lần tạo: cấu hình gửi đi là cấu hình ghi sổ.** Qua kết nối Vibi (đường mặc định từ 23/12): ghi nguyên các tham số của lời gọi (mã giọng, nhà cung cấp, model, ngôn ngữ, tốc độ, stability, lời gửi máy) và mã tác vụ vào nhật ký của chính lần tạo đó, ngay lúc gọi. Vibi không trả lại thông số về sau: mười bản thử đầu của tập 2 không còn chắc mức stability, phải thu lại một câu để đối chiếu. Chỉ tải tệp khi tác vụ báo `completed`: địa chỉ tệp mở được từ lúc còn `processing` nhưng đó là tệp tạm, chưa áp tốc độ và nhỏ tiếng hơn. Kết nối không có ô cao độ và âm lượng; eleven_v3 chỉ nhận stability 0, 0,5 hoặc 1. Khi buộc phải dùng trang web: đặt lại, nhập cấu hình đích, đọc lại, so, ghi, rồi mới bấm. Trang giọng nhân bản của Vibi giữ model và thông số của lần dùng trước. Bấm "Reset values", nhập từng ô theo cấu hình định thu, đọc lại từ trang mọi ô đang hiện, so với cấu hình định thu, ghi cả hai vào nhật ký của chính lần tạo đó. Trang không giữ đúng giá trị đã nhập (ví dụ thanh tốc độ kẹt) thì không tạo, ghi lý do.
3. **Phương án khác cấu hình mốc đúng một thứ, có tên.** Người dùng mở thông tin tệp và thấy: "thông số đều như nhau". Trước khi gửi, đối chiếu từng tệp với nhật ký: thu qua kết nối Vibi thì so tham số đã gửi và mã tác vụ ghi lúc gọi (kết nối không trả lại thông số, xem 2.2); thu trên trang web thì mở phần thông tin của từng tệp trên công cụ. Thứ được đổi tuỳ model, xem cột "nút chỉnh" trong bảng đặc tính: dấu câu hoặc cách ngắt dòng của lời, dấu nghỉ, tốc độ, model, mức Stability, thẻ diễn, tiếng đệm. Không đổi cao độ của một giọng người dùng đã chọn, vì nó đổi chính chất giọng; ngoại lệ duy nhất là phương án hậu kỳ cho giọng thư viện theo mục 4.9.
4. **Thử cả model, không chỉ mặc định.** Người dùng: "việc bạn làm giọng toàn để mặc định là chính thì tôi loại hết lượt giọng này đến lượt giọng khác là phải." Vai chưa chốt: ít nhất hai model, và với model có Stability thì hai mức. Chỉ thử model có trong gói và có nút chỉnh mà vai cần (vai nói chậm cần model có ô tốc độ). Model mới gặp lần đầu thì thu cấu hình mặc định của nó làm mốc riêng trước. Một model mới hơn không tự động hơn: thử từng giọng.
5. **Thử trên một câu mẫu trước.** Mỗi vai một câu, chạy lưới các nút chỉnh, xem nút nào thật sự đổi cách diễn, rồi chỉ dùng những nút có tác dụng. Kết quả lưới ghi vào bảng đặc tính, đúng phạm vi đã thử (model nào, giọng nào, câu nào).
6. **Lời gửi cho máy ở cấu hình mốc là lời trơn có đủ dấu câu.** Tiếng đệm trong ngoặc, thẻ diễn và dấu nghỉ là phương án, thử riêng. Dấu nghỉ không đặt ở đầu hay cuối lời. Với MiniMax, mặc định KHÔNG chèn dấu nghỉ nào; chỉ thêm ở một, hai nhịp chính của đoạn, và không bao giờ chèn đều sau mọi dấu câu. Người dùng (23/12/2026 11:06): "cái này cũng phải kỹ nó cũng có thể tạo ra sự truyền cảm hoặc thấy mệt mỏi khi nghe được"; rồi nghe mù ba bản (11:26): bản không chèn "truyền cảm", bản chèn đều "mệt nhất", bản chèn chọn lọc hai chỗ "ngắt nghỉ tốt" (một đoạn của Xôi, một giọng; giọng khác phải nghe lại). Dấu nghỉ cộng thêm vào quãng nghỉ tự nhiên chứ không thay nó, nên độ dài phải đo lại trên tệp; lượt được khen dùng 0,6 và 0,8 giây. Thu trên trang Vibi thì đặt cả bốn ô "Cài đặt ngắt nghỉ" về 0 trước khi bấm. Chi tiết ở [đặc tính model](references/dac-tinh-model.md). Không chen "..." hay thẻ vào giữa một con số hoặc một cụm liền nghĩa: "sáu mươi… tám" bị đọc thành "60, 8". Không dùng chỉ dẫn thì thào, nói khẽ, mệt, chậm rãi: người dùng nghe thành "thều thào như người sắp hết hơi".
7. **Phương án đổi dấu câu phải qua máy so chữ** với cấu hình mốc: chỉ dấu khác, chữ không khác.
8. **Vai cần nói chậm** thì chậm bằng ô tốc độ của model, theo ý người dùng (bố ở 0,80); không kéo giãn âm thanh bằng mã ở bản chính. Model không có ô tốc độ thì không dùng cho vai mà người dùng đã đòi chậm. Đổi ô tốc độ lúc tạo cho riêng một câu là phương án thường: người dùng chọn thì mới vào bản chính, kể cả với vai mới chốt giọng (nó không nằm trong ba thứ của lượt chỉnh câu). Đổi tốc độ của âm thanh SAU khi tạo thì cấm ở bản chính. Từ loạt Tết: vai người già không bắt buộc phải chậm. Phần lớn các ông bà của bốn tập đọc bằng eleven_v4 ở tốc độ mặc định (riêng cụ Thọ đọc bằng eleven_v3), tuổi nằm ở chất giọng được chọn, và bốn bản lời dẫn đó được duyệt (tập 4 duyệt theo hai phần, xem phần mở đầu).
9. **Việc chạy lâu**: ghi tiến độ sau từng lần tạo. Thẻ trình duyệt của công cụ bị đóng giữa chừng thì mở lại, đọc nhật ký xem đã tới đâu, làm tiếp từ lần tạo dở; không chạy lại từ đầu và không im lặng bỏ dở.
10. **Nhiều vai mới trong một lượt: Claude lọc giọng thư viện trước, người dùng nghe rồi chọn.** Lời người dùng: thẻ ngày 24/12/2026 00:06, "Claude lọc trước, bạn nghe rồi chọn", nói về việc chọn giọng cho các tập của loạt Tết. Phần còn lại là số và cách hiểu của người làm, ghi vào mục B: một lượt tuyển là mọi vai mới của một tập hoặc một loạt tập gửi cùng đợt; từ ba vai mới trở lên thì làm theo [tuyển nhiều vai](references/tuyen-nhieu-vai.md), mỗi vai đưa hai tới ba ứng viên kèm một đề xuất có lý do; lượt chỉ có một, hai vai mới thì làm theo 2.1 tới 2.9 và vẫn được bỏ bớt giọng thư viện hỏng kỹ thuật hoặc lệch vùng, có báo. Sang loạt khác thì hỏi lại người dùng một lần xem còn giữ cách này không. Luật này chỉ cho giọng thư viện; giọng người dùng tự tạo không qua vòng lọc nào, theo mục 3.

## 3. Tệp đưa tới tai người dùng

- **Giọng do người dùng tạo: tệp gốc, không AI nào lọc trước.** Ở bước thử và chọn giọng (bước 3 và 4), giọng do người dùng tạo phải tới tai họ ở dạng tệp gốc trước khi bất kỳ AI nào chấm. Thứ tự với giọng người dùng tạo: máy kiểm hỏng kỹ thuật (mở được, đỉnh, chép lời so chữ), gửi người dùng tệp gốc, và chỉ sau khi họ đã nghe mới cho Gemini chấm cách diễn. Kết quả kiểm chữ (của máy chép lời hay của ChatGPT) chỉ dùng để thu lại một bản sai chữ hoặc ghi chú bên cạnh tệp, không bao giờ để rút giọng đó khỏi danh sách gửi. Loạt Tết đã làm sai chỗ này một lần (một giọng nhân bản bị Gemini và ChatGPT nghe chấm trước khi tới người dùng, theo nhật ký vòng 1 và 2): không lặp lại. Giọng thư viện cho vai mới thì được lọc trước theo mục 2.10, và tin gửi phải nói đã bỏ giọng nào, vì sao (lệch vùng, đọc sai chữ, nghe khác tuổi), để người dùng đòi nghe lại được. Luật này không cấm máy và Gemini soát từng lần tạo của một giọng ĐÃ chốt khi thu cả tập (mục 4.4). Lỗi thật: ba giọng người dùng tạo bị loại theo nhận xét "hụt hơi" của Gemini trên tệp đã nén; người dùng nghe tệp gốc và chọn chính ba giọng đó. Máy đo chỉ được chặn tệp hỏng kỹ thuật (không mở được, vỡ tiếng, sai lời đã xác minh theo mục 4.4), và phải báo là đã chặn gì. Mới chỉ có máy chép lời lệch thì tệp vẫn được gửi, kèm ghi chú chữ đáng ngờ và mốc giây.
- **Chỉ cân âm lượng bằng hệ số nhân.** Không nén, không chặn đỉnh. Trần đỉnh -1,5 dBTP thắng mức âm: đỉnh vượt thì hạ hệ số, rồi báo mức âm đạt được. Nén đỉnh kéo tiếng thở lên và làm đổi chất giọng. Bản đã cân luôn đi kèm tệp gốc. Kiểm đỉnh của chính tệp gốc: tệp công cụ trả về đã vượt 0 dBFS thì hạ hệ số không cứu được chỗ méo; nghe rè thì tạo lại.
- **Không giấu tên với giọng của người dùng.** Nghe mù giấu tên chỉ dùng giữa các giọng thư viện. Tệp có giọng người dùng thì ghi rõ giọng nào.
- **Mỗi tệp một mã duyệt** ngay trong tên tệp và trong tin nhắn, ghi vào sổ trước khi gửi theo [luật chung](references/luat-chung-moi-khau.md): mã, đường dẫn, sha256 của bản gốc, md5 của luồng âm thanh giải mã, độ dài, công cụ, model, giọng, mọi thông số, lời gửi cho máy nguyên văn. Tin gửi liên kết thẳng tới từng tệp. Người dùng: "bạn phải có cách nhận diện file gửi tôi duyệt một cách logic và chính xác".
- **Khi người dùng chọn** ("lượt 3", "bản 2"): tra lại đúng liên kết họ đã bấm trong tin đã gửi, ghi lời họ và giờ vào dòng sổ, trả lời lại bằng mã. Không dò theo thư mục, không hỏi lại điều tin cũ đã trả lời.
- **Mô tả tệp nào thì kiểm đúng tệp đó.** Tệp được tạo bằng gì (giọng, model, cấu hình, lời gửi máy): đọc từ dòng nhật ký có đúng sha của tệp đó. Trong tệp nghe ra gì (độ dài, đỉnh, chữ đọc được, có tiếng cười hay không): chỉ lấy từ phép đo trên chính tệp đó, không suy từ lời gửi máy. Không nói theo trí nhớ, không tả bộ tệp này bằng nhật ký của bộ tệp khác. Lỗi thật: tả nhầm giữa bộ tệp gốc và bộ tệp đã gửi; người dùng: "Bạn làm việc mà nhầm lẫn file vậy".
- **Tệp âm thanh gốc đi trong zip.** Kho dự án tự đóng gói lại mp3 rời sau khi ghi, làm sha đổi dù âm thanh không đổi. Sổ ghi sha của tệp trong zip; mp3 rời để nghe thì nhận diện bằng md5 của luồng âm thanh giải mã (`ffmpeg -i tệp -f md5 -`).

## 4. Thu lời cả tập

1. Cấu hình mốc của từng vai chép từ dòng sổ của tệp người dùng đã chọn, không gõ lại theo trí nhớ. Trước khi dùng lại một tệp đã duyệt, tính lại dấu vân tay và so với sổ; lệch thì dừng và báo.
2. Thu theo đoạn thu, mỗi lần tạo một mã trong nhật ký. Số lần tạo là số của người làm: tập 1 tạo hai đến ba lần mỗi đoạn; loạt Tết tạo một lần, và chỉ tạo thêm cho đoạn bị máy chép lời, Gemini hoặc ChatGPT nêu. Cả hai cách đều ra bản được duyệt. Mặc định: đoạn thường tạo một lần ở cấu hình mốc. Đoạn có tiếng hô, tiếng reo, câu chốt cảm xúc và câu cuối tập thì tạo ba lần ở cấu hình mốc (phương án và lượt chỉnh câu không tính vào ba lần này). Đoạn dùng lại theo 4.8 không phải tạo thêm. Lần thử lại vì công cụ lỗi không tính vào số này. Công cụ không cho tạo lại cùng lời cùng giọng (Vbee 5.0): ghi "thiếu lượt" vào nhật ký và báo, không đổi lời hay đổi cấu hình cho đủ số.
3. **Vai chốt cấu hình (Xôi, bố, mọi dòng mục A ghi phạm vi "cấu hình"): bản ghép chính chỉ dùng lần tạo ở cấu hình mốc, hoặc phương án người dùng đã chọn.** Phương án chưa được chọn (đổi dấu câu, đổi model) nộp bên cạnh, ghi nhãn, không trộn vào. Người dùng: "tôi có chốt phương án bạn cũng tự làm một kiểu khác."
   **Vai mới chốt giọng (dòng mục A ghi phạm vi "giọng"; các vai phụ từ loạt Tết):** giọng giữ đúng bản thử họ chọn; model giữ đúng bản thử đó, riêng giọng thiết kế thì người dùng mới chốt MẪU, còn model đọc và mức stability lấy từ lượt thử đọc có mã trong nhật ký và ghi ở mục B (xem [tuyển nhiều vai](references/tuyen-nhieu-vai.md)). Riêng từng câu khó được làm lượt chỉnh câu (đổi dấu câu, đổi mức stability, hoặc một gói thẻ diễn, theo định nghĩa ở "Từ dùng trong skill"), và lượt đó được vào bản chính khi đủ cả ba điều: máy so chữ thấy chữ không đổi; hai phiên Gemini so mù hợp lệ, có lượt mốc làm đối chứng, CÙNG chọn nó (hai phiên xếp ngược nhau, hoặc một phiên không hợp lệ, thì chưa có bản thắng: giữ lượt mốc và nói vậy trong tin gửi); nó nằm trong danh sách thay đổi gửi kèm bản ghép, ghi rõ câu nào, đổi gì. Đây là luật của người làm, ghi ở mục B; người dùng chưa nói riêng về nó. Loạt Tết làm gần như vậy nhưng KHÔNG chứng minh luật này: bốn bản lời dẫn được duyệt (tập 4 theo hai phần), trong đó lượt 02_P6 của cô Mận (tập 3) vào bản được duyệt dù hai phiên Gemini xếp ngược nhau; theo luật này lượt đó phải ở ngoài và lượt mốc được giữ.

   Khi nào vai đó phải theo luật chặt hơn (cũng là luật của người làm, mục B): ngay khi người dùng bảo giữ nguyên một lượt thu của vai, hoặc chê một lượt chỉnh câu của vai, thì mọi đoạn THU MỚI của vai từ lúc đó theo luật chốt cấu hình. Đoạn đã nằm trong bản họ nghe và không bị nhắc tới thì giữ nguyên, theo luật khoá đoạn của vòng sửa. Mục A chỉ chép đúng lời họ và đúng phạm vi họ nói; chỉ khi họ chốt cấu hình của vai bằng lời thì mới đổi phạm vi của dòng mục A thành "cấu hình".
4. Chọn lần tạo cho mỗi đoạn, chỉ khi người dùng chưa tự chọn lượt cho đoạn đó. Ứng viên là các lần ở cấu hình mốc; với vai mới chốt giọng, câu nào có lượt chỉnh câu đã đủ ba điều kiện ở 4.3 thì lượt đó THAY các lượt mốc của câu ấy và là ứng viên duy nhất; nó bị loại ở các bước dưới đây thì quay về các lượt mốc. Trong các ứng viên:
   - trước hết loại lần có lỗi lời ĐÃ XÁC MINH (Gemini chép mù hoặc tai người cũng nghe sai; riêng máy chép lời thì chưa đủ);
   - rồi loại lần có quãng lặng ngoài ý trên 1 giây giữa hai câu (ví dụ tập 1: một lượt của bố lặng 1,31 giây bị loại, lượt lặng 0,78 giây được dùng). Quãng nghỉ do dấu nghỉ trong lời gửi máy không tính;
   - rồi loại lần gãy thanh điệu ĐÃ XÁC MINH (đường cao độ lệch, và Gemini hoặc tai người cũng nghe ra chữ khác);
   - còn lại thì lấy lần ít chữ máy chép lệch nhất; hoà thì lấy lần tạo sớm hơn.
   Đoạn nào không còn lần nào đạt vì quãng lặng, vì thanh điệu gãy, hoặc vì lỗi lời chỉ có ở vài lần: tạo thêm, tối đa ba lần nữa, rồi báo người dùng kèm tệp. Mọi lần tạo đều gãy thanh điệu ở cùng một chỗ: không tạo thêm, đưa người dùng tệp và mốc giây ngay. Riêng khi MỌI lần tạo đều bị chép sai cùng một chữ: đó thường là cách giọng ấy đọc chữ ấy hoặc máy chép nhầm; không tạo thêm, đưa người dùng mốc giây và tệp theo phần "chữ đáng ngờ" của [kiểm âm thanh](references/kiem-am-thanh.md).
5. Ghép theo bảng ghép trong [thu và ghép](references/thu-va-ghep.md), chỉ bằng các phép trong danh sách "Phép ghép được phép" của tệp đó. Danh sách ấy là danh sách duy nhất; mục 5 và [kiểm âm thanh](references/kiem-am-thanh.md) kiểm theo nó.
6. Câu nào kịch bản để ngỏ người nói thì bản chính theo file khoá; chưa có trong file khoá thì làm cả hai kiểu, ghi rõ kiểu nào là do người làm tự quyết, và hỏi người dùng. Phần khác vẫn ghép tiếp.
7. Bài chạm hoặc vượt trần của tập (loạt hiện tại: lời dẫn dưới 3:00 vì video phải dưới 3 phút, tức mọi bản dài từ 180,00 giây trở lên đều phải xử lý): không tăng tốc, không cắt lời. Trước hết rút quãng nghỉ có chọn lọc theo [câu khó, đám đông, rút nghỉ](references/cau-kho-dam-dong-rut-nghi.md): tập 3 và tập 4 của loạt Tết về dưới 3:00 bằng cách này. Vẫn vượt thì trả lại khâu kịch bản số giây thật, số giây vượt, số tiếng và các đoạn dài nhất; không tự sửa lời đã duyệt. Trong vòng sửa một câu của bản người dùng đã nghe: chỉ rút nghỉ quanh đoạn thay, tức chỉ đổi ô "nghỉ sau" của đoạn thay và của đoạn liền trước nó (ngoại lệ duy nhất của luật khoá dòng trong vòng sửa), không nhân hệ số cho mọi khoảng nghỉ; nếu chưa đủ đưa bài xuống dưới trần thì hỏi người dùng trước khi đụng tới khoảng nghỉ của các đoạn đã khoá.
8. **Dùng lại đoạn người dùng đã nghe và chọn.** Câu nào của một vai đã có trong bản thử mà người dùng chọn thì được cắt chính đoạn đó vào bản ghép (ghi `tệp@giây đầu-giây cuối` trong bảng ghép). Loạt Tết làm vậy cho bà Nhàn, bà cuối ngõ và anh Thắng, khi bản thu riêng đọc khô hơn bản thử. Câu của bà nội cũng cắt từ bản thử ở hai nháp đầu của tập 2, rồi từ nháp 3 đổi sang một lượt thu riêng (N9); bản được duyệt dùng N9.
9. **Sửa giọng bằng mã là phương án hậu kỳ, không bao giờ là mốc.** Nâng cao độ, tăng độ nảy của ngữ điệu (mã `nay.py`) đổi chính chất giọng, nên luật 2.3 cấm; ngoại lệ này chỉ mở cho giọng thư viện, cho đúng một câu mà mọi cách ở [câu khó](references/cau-kho-dam-dong-rut-nghi.md) đã thử hết, và tệp đó chỉ vào bản chính khi chính người dùng nghe đúng tệp đã xử lý và chọn nó. Tin gửi ghi rõ tệp nào đã qua mã, đổi gì, bao nhiêu, và luôn kèm một bản không qua mã để so. Không dùng cho giọng nhân bản của người dùng. Chưa có tiền lệ được chọn: ở tập 4, câu reo của cu Cò được gửi hai bản, người dùng chọn bản KHÔNG qua mã (lượt D4, có "A!"), bản qua mã (L1n) không được chọn.

## 5. Kiểm trước khi gửi bản ghép

Chạy trên đúng tệp sẽ gửi, ghi dấu vân tay của nó vào báo cáo. Cách làm từng phép và ngưỡng ở [kiểm âm thanh](references/kiem-am-thanh.md).

- Máy chép lời cả bài, so từng chữ với bản lời thu: không thiếu, thừa, đảo hay lặp câu.
- So bảng ghép với nhật ký thu và sổ: mọi dòng nguồn thuộc một trong bốn loại, ghi loại vào cột "trạng thái duyệt của nguồn": lần tạo ở cấu hình mốc; phương án có lời chọn của người dùng trong mục A (kể cả phương án hậu kỳ được chọn đúng tệp theo 4.9); lượt chỉnh câu của vai mới chốt giọng, đủ ba điều kiện ở 4.3 và có dòng trong danh sách thay đổi; đoạn dùng lại theo 4.8. Tệp vá mang loại của các tệp gốc nó dùng, và mọi tệp gốc đó phải thuộc bốn loại. Số dòng ngoài bốn loại phải bằng 0. Ngoại lệ duy nhất: dòng ghi "giọng tạm, chờ chọn" trong bản gửi chọn giọng cùng tin theo [tuyển nhiều vai](references/tuyen-nhieu-vai.md); bản như vậy chưa phải bản chính.
- Quét mã ghép: chỉ có các phép trong danh sách "Phép ghép được phép" của [thu và ghép](references/thu-va-ghep.md). Không có bộ nén, bộ chặn đỉnh, bộ chuẩn hoá động hay bộ đổi tốc độ. Độ dài từng đoạn trong bản ghép bằng độ dài KHOẢNG NGUỒN đã lấy (cả tệp, hoặc khoảng `tệp@giây đầu-giây cuối`; với tệp vá thì tính theo chính tệp vá) trừ phần cắt lặng và phần lặng đã rút, cộng đệm đầu và đuôi giữ thêm. Tiếng hít hơi bị cắt nằm ngoài khoảng nguồn nên không cần trừ thêm. Mỗi tệp vá và mỗi chỗ cắt tiếng hít hơi có một dòng trong danh sách thay đổi.
- Mức âm cả bài, đỉnh thật, các quãng lặng và vị trí; quãng nghỉ so với bảng ghép.
- Chữ máy chép sai chưa phải là giọng đọc sai. Đưa mốc giây cho Gemini chép mù hoặc cho tai người; không thu lại ngay và không báo là lỗi.
- ChatGPT nghe đúng bản sẽ gửi, chia hai nửa, tìm chữ sai, tiếng tách, tiếng bụp, đuôi câu hụt. Nửa nào nó chưa nghe được (máy chủ quá tải, đứt kết nối): thử lại cách quãng; hết lượt thì vẫn được gửi duyệt nếu máy chép lời và Gemini đã nghe trọn đúng bản đó, và tin gửi ghi đúng sự thật: "ChatGPT chưa nghe từ giây X tới giây Y của bản mã Z", rồi giao đoạn đó cho khâu soát video. Không viết "chưa ai nghe" khi Gemini đã nghe. Riêng mối nối giữa câu và tệp vá (tắt tiếng, ghép chữ đầu): ChatGPT chưa nghe lại được thì cho Gemini nghe riêng đúng cửa sổ đó, và tin gửi ghi mốc giây từng chỗ để người dùng nghe được ngay.
- Gemini nghe đúng bản sẽ gửi, kết quả gắn với dấu vân tay của tệp. Kèm một đoạn cài hai lỗi (một chữ sai, một chỗ nhảy âm lượng) để biết lượt nghe đó bắt được gì: ở tập 2 nó bắt một trên hai. Phiên Gemini không mô tả được âm thanh theo mốc giây thì bỏ và ghi "chưa nghe được". Gemini chỉ nghe được bản trước khi sửa thì nói rõ như vậy.
- Bảng đối chiếu với file khoá: từng dòng mục A, làm đúng hay khác, khác thì vì sao. Bản cuối khác file khoá ở đâu mà người dùng chưa đồng ý thì chưa gửi như bản chính.

Tin gửi người dùng nói rõ: cái gì máy đã kiểm, cái gì Gemini đã nghe, cái gì ChatGPT đã nghe, mỗi bên nghe bản nào (mã và dấu vân tay), cái gì chưa ai kiểm. Khi nhờ người dùng để ý một chữ hay một đoạn, ghi luôn mốc giây và mã đoạn.

## 6. Sau khi người dùng trả lời

- **Người dùng xác nhận hay chê một chữ, một đoạn: tra ngược về model rồi ghi lại.** Từ mốc giây tìm ra đoạn thu trong bảng ghép, từ đoạn thu tìm ra dòng sổ (giọng, model, cấu hình, lời gửi máy), rồi thêm một dòng vào "Sổ tai người dùng" trong [đặc tính từng model giọng](references/dac-tinh-model.md): chữ hoặc đoạn, lời người dùng nguyên văn, giờ, mã tệp, giọng, model, cấu hình. Nếu trước đó máy chép lời hay Gemini nói khác tai người dùng thì ghi cả điều đó. Người dùng: "bạn cũng đối chiếu ngược lại là đoạn voice đó model nào làm để đánh giá chất lượng và ghi lại nữa."
- Người dùng duyệt: chép nguyên văn lời duyệt, giờ và mã tệp vào sổ, file khoá và file giọng series (vai, công cụ, model, thông số, mã giọng, mã tệp mẫu). Lời duyệt cả bài là duyệt cả bài; nó không tự chứng minh người dùng đã nghe riêng và chấp nhận từng hiện tượng nhỏ mà ta biết.
- Người dùng xin sửa một câu: làm theo vòng sửa trong [thu và ghép](references/thu-va-ghep.md). Bản ghép mới là tệp mới, mã mới, và phải được duyệt lại như một bản; lời duyệt bản cũ không chuyển sang.
- Trả cho khâu kịch bản: tổng số tiếng, tổng số giây, tốc độ trên cả bài.
- Trả cho khâu hình một tệp bàn giao: bản lời dẫn đã duyệt, mốc giây từng câu, và mọi câu mà AI nghe nhận nhầm người nói. Ở tập 2, Gemini cả ba lượt gọi người nói câu cuối là "mẹ" trong khi đó là bà nội: hình phải cho thấy ai đang nói.
- Ghi điều vừa học được về từng model và từng giọng vào bảng đặc tính ngay trong lượt làm việc đó. Người dùng: "lúc có thêm nhân vật, thoại ở hành tinh khác lựa chọn voice cảm xúc sẽ dễ hơn."
- Bàn giao: mã thu, mã ghép, bảng ghép, nhật ký từng lần tạo, kết quả thô của Gemini và lưới thử đóng thành zip đưa lên kho dự án, rồi tải lại và so dấu vân tay. Trước khi nén, quét cả thư mục tìm khoá API hay mã truy cập; phải không có. Tệp trên máy thu không tính là đã bàn giao.

## Xong là khi

Từng dòng trả lời được có hoặc không:

- Kịch bản đúng bản đã duyệt (mã băm khớp sổ).
- Mọi đoạn thu có mã, có vai, có tệp gốc và dòng nhật ký cấu hình thật.
- Mọi giọng có lời xác nhận quyền dùng hoặc là giọng thư viện trong gói.
- Giọng và model từng vai khớp dòng đã chốt; vai chốt cấu hình thì từng câu khớp cả cấu hình mốc, hoặc đúng phương án người dùng đã chọn riêng cho câu đó.
- Không thiếu, thừa, đảo, lặp câu; không còn chữ lệch chưa xác minh.
- Bản chính không chứa phương án chưa được chọn, trừ lượt chỉnh câu của vai mới chốt giọng đã đủ ba điều kiện ở 4.3 và có trong danh sách thay đổi.
- Quãng nghỉ đúng bảng ghép; đỉnh không vượt trần; mức âm đã báo.
- Báo cáo kiểm gắn đúng dấu vân tay bản cuối; trạng thái nghe của Gemini và của ChatGPT ghi thật, kèm mã bản mỗi bên đã nghe.
- Người dùng duyệt đúng mã bản cuối.
- Sổ tệp, file khoá, file giọng series, sổ tai người dùng đã cập nhật.
- Gói bàn giao tải lại được và đúng dấu vân tay; khâu kịch bản đã nhận số liệu.

## Không bao giờ

- Chờ người dùng nghe xong mới làm việc khác không phụ thuộc vào kết quả nghe. Người dùng: "tại sao đang làm lại dừng lại?"
- Lách bộ lọc quyền của máy, tự đăng nhập, gõ mật khẩu, bấm mua hay nâng cấp.
- Tăng tốc hoặc kéo giãn ÂM THANH sau khi tạo ở bản chính. (Đổi ô tốc độ lúc tạo là phương án, xem 2.8.)
- Trả lời "không nghe được": đưa âm thanh qua máy đo, Gemini và ChatGPT rồi mới nói ai đã nghe gì.
- Dùng MỘT lượt Gemini để xếp hạng, loại giọng hay nói tuổi của giọng. Cùng một đoạn, hai lượt lệch nhau 4 tới 5 điểm và 20 tuổi; hai giọng bà nội nó chấm 8 và 8,5 đều bị người dùng loại.
- Nói với người dùng rằng một chữ là lỗi khi họ đã nghe và bảo rõ.
- Sửa lại một dòng nhật ký thử nghiệm đã ghi. Nhật ký chỉ thêm; kết luận hiện hành nằm ở bảng đặc tính.
