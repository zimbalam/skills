# Luật chung cho mọi khâu của một tập

File này nằm giống hệt nhau trong skill `xoi-kich-ban` và skill `xoi-giong`. Sửa ở một bên thì chép sang bên kia trong cùng lượt sửa. Khâu hình và khâu dựng chưa có skill riêng cũng theo file này.

Nguồn: các lần người dùng bắt lỗi ngày 18/12/2026. "khâu nào cũng cần sự chỉn chu chứ không phải mỗi khâu hình ảnh."

## 1. File khoá của tập

Một file cho mỗi tập, tên `CHOT_tap<số>.md`, nằm ở gốc thư mục của tập. Đọc nó trước mọi việc, kể cả việc nhỏ.

- **Mục A, người dùng đã chốt.** Mỗi dòng: điều được chốt, nguyên văn lời người dùng, giờ, mã tệp liên quan. Bắt buộc làm đúng từng dòng. Dòng nào chốt về giọng của một vai thì ghi thêm phạm vi: "giọng" (họ chọn một giọng qua bản thử) hay "cấu hình" (họ chốt cả cách đọc: model, tốc độ, thông số). Chỉ khoá đúng thứ người dùng đã nói; phần còn lại là của người làm và ghi ở mục B.
- **Mục B, người làm tự quyết, người dùng chưa chốt.** Mỗi dòng ghi ai quyết và vì sao. Không được trình bày một dòng của mục B như quyết định của người dùng. Khâu sau thấy dòng mục B chạm vào việc của mình thì nhắc lại nó khi gửi sản phẩm, để người dùng có dịp chốt hoặc đổi.
- Ghi vào file ngay trong lượt người dùng chốt, ở bất kỳ khâu nào (chọn lời giải, duyệt kịch bản, chọn giọng, chọn tranh), không đợi tới cuối.
- Người dùng đổi một điều đã chốt: không xoá dòng cũ; ghi "hết hiệu lực từ <giờ>, thay bằng dòng <...>" và thêm dòng mới.
- Muốn làm khác mục A thì hỏi người dùng trước. Phương án khác chỉ nộp thêm bên cạnh bản làm đúng mục A, mang mã riêng và ghi rõ "phương án, chưa duyệt". Người dùng: "tôi có chốt phương án bạn cũng tự làm một kiểu khác."
- Ý của người dùng là đề xuất để cân nhắc có lý do, và việc cân nhắc làm TRƯỚC khi chốt. Chốt rồi thì làm đúng như đã chốt.

## 2. Sổ tệp duyệt

Một file cho mỗi tập, tên `SO_TEP_DUYET_tap<số>.md`, cạnh file khoá. Mọi khâu ghi chung một sổ, không mở sổ riêng.

Tệp nào tới tay người dùng để nghe, xem hay duyệt đều được cấp mã TRƯỚC khi gửi. Mã có dạng `T<số tập>-<loại>-<số thứ tự>`, loại là L (lời, kịch bản), G (giọng), A (âm thanh, nhạc), H (hình), V (video). Mã nằm trong tên tệp và trong tin nhắn. Tin nhắn liên kết thẳng tới từng tệp.

Mỗi dòng sổ có:

| Trường | Ghi gì |
|---|---|
| Mã | Không dùng lại, không đổi |
| Đường dẫn | Tệp đã gửi thì không sửa đè, không đổi tên. Sửa gì cũng thành tệp mới, mã mới |
| sha256 | Đủ 64 ký tự. Khi nhắc tới thì dùng 12 ký tự đầu |
| Mã nguồn | Tệp này làm ra từ tệp có mã nào (bản lời thu ghi mã kịch bản; lời dẫn ghi mã bản lời thu) |
| Cách làm ra | Đủ để làm lại y hệt. Lời: số tiếng và quy ước đếm. Giọng và âm thanh: công cụ, model, giọng, tốc độ, cao độ, lời gửi cho máy nguyên văn, độ dài, tệp gốc. Hình: công cụ, lời vẽ, ảnh tham chiếu. Video: bản dựng, các mã đầu vào |
| Trạng thái kiểm | Phép kiểm nào đã chạy trên đúng tệp này, kết quả |
| Trạng thái duyệt | Chưa gửi, đã gửi, người dùng duyệt (nguyên văn lời và giờ), người dùng loại (nguyên văn lời và giờ) |

- **Khi người dùng chọn hay duyệt** ("lượt 3", "bản 2", "duyệt bản này"): tra lại đúng liên kết họ đã bấm hoặc tin họ đang trả lời, ghi lời họ vào dòng sổ, trả lời lại bằng mã. Nếu có từ hai tệp khớp với lời họ thì hỏi lại bằng mã trước khi ghi. Không dò theo thư mục và không hỏi lại điều tin cũ đã trả lời.
- **Trước khi dùng lại một tệp đã duyệt**: tính lại sha256 và so với sổ. Lệch thì dừng và báo, không dùng.
- **Thông số chép từ dòng sổ**, không gõ lại theo trí nhớ. Người dùng: "bạn còn chả nhớ file đó bạn lưu là file nào rồi bạn chọn nhầm file ra nhầm thông số khác".
- Kho dự án tự đóng gói lại tệp mp3 rời sau khi ghi, làm sha256 đổi dù âm thanh không đổi. Tệp âm thanh gốc đi trong zip và sổ ghi sha256 của tệp bên trong zip. Tệp mp3 rời để nghe thì nhận diện bằng md5 của luồng âm thanh giải mã (`ffmpeg -i <tệp> -f md5 -`).

## 3. Tự kiểm trước khi gửi

Khâu nào cũng có danh sách phép kiểm của chính nó và chạy hết trên ĐÚNG tệp sẽ gửi. Không gửi bản thô để người dùng lọc lỗi thay.

- Tin gửi người dùng nói rõ ba thứ: cái gì máy đã kiểm, cái gì AI đã xem hoặc nghe, cái gì chưa ai kiểm.
- Mô tả một tệp chỉ sau khi đã kiểm đúng tệp đó. Nó được làm bằng gì thì đọc từ dòng nhật ký có đúng dấu vân tay của nó; trong nó có gì (nghe ra gì, thấy gì) thì chỉ lấy từ phép kiểm trên chính tệp, không suy từ nhật ký.
- Mỗi lần gửi kèm bảng đối chiếu với mục A của file khoá: từng dòng liên quan, làm đúng hay khác, khác thì vì sao.
- Chỉ nói điều đã kiểm. Điều chưa kiểm ghi "chưa kiểm".

## 4. Không đứng chờ

Đang chờ người dùng nghe, xem hay chọn thì làm tiếp mọi việc không phụ thuộc vào câu trả lời đó. Chỉ dừng ở việc cần đúng câu trả lời ấy, và nói rõ đang chờ gì. Người dùng: "tại sao đang làm lại dừng lại?"

Gặp lỗi kỹ thuật thì tìm nguyên nhân và đi tiếp bằng đường khác; nếu phải dừng thì báo nguyên nhân, không im lặng.

## 5. Bàn giao

Mã, lời gửi máy, nhật ký từng lượt, kết quả thô của ChatGPT và Gemini, tệp gốc: đóng zip đưa lên kho dự án, ghi sha256 của zip. Tệp chỉ nằm trên máy làm việc thì chưa tính là đã bàn giao.
