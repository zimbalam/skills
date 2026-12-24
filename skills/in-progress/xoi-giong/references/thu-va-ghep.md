# Thu và ghép lời cả tập

Đọc khi bắt đầu thu từng đoạn, khi lập bảng ghép, khi người dùng xin sửa một câu, hoặc khi công cụ trục trặc. Con số nào là của người làm (chưa phải lời người dùng) thì có ghi.

## Đầu vào, và thiếu thì làm gì

| Đầu vào | Phải có | Nếu thiếu |
|---|---|---|
| Kịch bản đã duyệt | Mã trong sổ (loại L), sha256, lời duyệt | Dừng thu |
| Bản lời thu | Mã đoạn, thứ tự, vai, lời chuẩn, lời gửi máy | Lập theo file "bản lời thu" của skill `xoi-kich-ban`, cho máy so chữ |
| File khoá của tập | Mục A, mục B | Tạo theo luật chung; chép các điều người dùng đã chốt kèm lời và giờ |
| File giọng series | Vai, công cụ, giọng, model, thông số, mã tệp mẫu | Vai chưa có dòng thì thử và xin chốt |
| Sổ tệp duyệt | Theo luật chung | Tạo trước khi gửi tệp đầu tiên |
| Nhật ký quyền dùng giọng | Giọng nào, ai xác nhận, lời, giờ | Dừng phần giọng nhân bản liên quan |
| Bảng đặc tính model | Ngày đọc tài liệu gần nhất | Đọc lại tài liệu trước khi thử |
| Trần độ dài của tập | Theo khâu kịch bản (series hiện tại: dưới 3 phút cả video) | Hỏi khâu kịch bản |

## Nhật ký mỗi lần tạo

Tệp TSV (UTF-8), một dòng cho mỗi lần tạo, chỉ thêm, không sửa. Mã lần tạo có dạng `<mã đoạn>-L<số>`. Trước khi gửi, đếm trên nhật ký: số dòng có cấu hình định thu khác cấu hình đối chiếu phải bằng 0; mỗi dòng phương án khác dòng mốc cùng đoạn đúng một ô, đúng ô đã ghi. Cấu hình đối chiếu: thu trên trang web thì là cấu hình đọc lại từ trang; thu qua kết nối Vibi thì là tham số thực gửi trong lời gọi, ghi cùng mã tác vụ ngay lúc gọi (kết nối không trả lại thông số). Phương án hậu kỳ (mục 4.9 của skill) ghi thêm một dòng riêng: tệp nguồn, mã xử lý, từng tham số đã đổi.

`mã lần tạo | giờ | mã đoạn | vai | công cụ | giọng và mã giọng | model | cấu hình định thu | cấu hình đối chiếu (đọc lại từ trang, hoặc tham số đã gửi) | mã tác vụ | lời gửi máy nguyên văn | là mốc, phương án, lượt chỉnh câu hay phương án hậu kỳ (đổi gì) | tên tệp gốc | sha256 | đỉnh tệp gốc | độ dài`

## Bảng ghép

Bảng ghép là thứ duy nhất mã ghép đọc: tệp TSV hoặc JSON, thời gian tính bằng giây, hệ số nhân ghi bằng dB (hệ số tuyến tính 1 là 0 dB; 0,45 là khoảng -6,9 dB; 0,26 là khoảng -11,7 dB). Thời điểm đặt do mã cộng dồn từ độ dài và khoảng nghỉ; chỉ nhập tay cho các lớp chồng nhau. Mỗi đoạn một dòng:

`mã cảnh | mã đoạn | vai | mã tệp nguồn và sha256 | cắt lặng đầu, cuối | thời điểm đặt | hệ số nhân | nghỉ sau | nhóm lớp | trạng thái duyệt của nguồn`

- Cắt lặng đầu và cuối mỗi đoạn ở ngưỡng -45 dB, trừ tiếng hô của đám đông (không cắt đuôi). Mã ghép tập 1 cắt sát, không đệm, không làm mờ đầu cuối, và bản đó đã được duyệt. Mã ghép của loạt Tết khác nhau theo tập: tập 2 `ghep_t2.py`, tập 3 `ghep3.py`, tập 4 và 5 `ghep4.py`. Chỉ `ghep4.py` (bản tập 4 và tập 5) chừa 0,04 giây trước tiếng đầu, giữ thêm 0,07 giây sau tiếng cuối, vuốt đuôi 0,05 giây: dùng bản này làm mặc định, vì cắt sát làm chữ đầu câu bắt đầu bằng B nghe thành M. Ghi các số này vào mục B.
- Khoảng nghỉ đã có trong bản người dùng duyệt ở tập "Một Cái Tivi": 0,6 giây giữa hai cảnh, 0,5 giây quanh câu thoại, 0,9 giây sau tiếng hô của đám đông, 0,3 giây giữa lời dẫn "Bố gật gù:" và câu của bố. Đây là số của người làm, nằm trong bản đã được duyệt cả bài. Tập nào cũng chép bảng khoảng nghỉ mình dùng vào mục B của file khoá, kể cả khi dùng lại số này.
- Mối nối đặt ở chỗ nghỉ giữa hai câu. Chỉ hai trường hợp được nối giữa câu, đều ghi ở [câu khó, đám đông, rút nghỉ](cau-kho-dam-dong-rut-nghi.md): ghép chữ đầu từ một đoạn người dùng đã chọn (làm thành tệp vá), và rút một quãng lặng trong câu dài hơn 0,4 giây. Cả hai phải ghi nguồn và mốc nối, rồi kiểm lại chữ hai bên mối nối trên bản xuất. Căn từng nhịp của tiếng đám đông không tính là nối giữa câu: nó nằm trong mã trộn và ra một tệp vá.
- Tiếng nhiều lớp (đám đông): mỗi lớp một dòng cùng "nhóm lớp", có độ lệch thời gian và hệ số riêng; mã dựng lớp nằm trong gói bàn giao để tái tạo được. Đổi một lớp thì cả nhóm là tệp mới, mã mới, người dùng nghe lại.
- Thay một dòng nguồn thì chạy lại: máy chép lời của đoạn đó, hai mối nối hai bên, và toàn bộ phép kiểm bản cuối.

## Phép ghép được phép

Đây là danh sách duy nhất. Mục 4.5 và mục 5 của skill, và bảng máy đo trong [kiểm âm thanh](kiem-am-thanh.md), đều kiểm theo nó. Phép nào không có ở đây thì không được có trong mã ghép của bản chính.

| Phép | Điều kiện |
|---|---|
| Lấy cả tệp nguồn, hoặc một khoảng `tệp@giây đầu-giây cuối` | Khoảng nguồn ghi trong bảng ghép; độ dài kiểm theo khoảng đó |
| Cắt lặng đầu và cuối đoạn | Ngưỡng -45 dB; không cắt đuôi tiếng đám đông |
| Đệm trước tiếng đầu, giữ thêm sau tiếng cuối, vuốt đuôi | 0,04 / 0,07 / 0,05 giây (mục B); phần đệm đầu trừ vào khoảng nghỉ đứng trước, tổng thời gian không đổi |
| Nhân hệ số âm lượng | Từng đoạn và cả bài; không nén, không chặn đỉnh |
| Đặt khoảng nghỉ giữa các đoạn, kể cả nhân mọi khoảng nghỉ với một hệ số khi rút | Danh sách chỗ giữ nguyên nghỉ ghi trong bảng ghép; trong vòng sửa một câu thì không nhân hệ số chung |
| Rút quãng lặng trong một câu | Chỉ quãng dài hơn 0,4 giây; bỏ 60% phần dư; nối chéo 0,01 giây |
| Tắt một tiếng tách hoặc tiếng bụp nằm ngoài chữ | Làm bằng mã vá riêng, ra TỆP VÁ; ghi tệp gốc và mốc giây vào nhật ký và danh sách thay đổi; ChatGPT nghe lại |
| Cắt tiếng hít hơi sau câu | Ghi bằng khoảng nguồn kết ở chỗ hết chữ (ví dụ `27_L1@0-1.234`); một dòng trong danh sách thay đổi |
| Ghép chữ đầu câu từ một đoạn người dùng đã chọn | Chỉ khi hết lượt thu theo mục 4.4; làm bằng mã vá riêng, ra TỆP VÁ; ghi hai tệp gốc và mốc nối |
| Trộn nhiều lớp (đám đông, tiếng cười), kể cả tách và căn từng nhịp | Làm bằng mã trộn riêng, ra TỆP VÁ; nhật ký ghi từng tệp gốc, độ lệch và hệ số của từng lớp, từng nhịp. Lớp chỉ cần một độ lệch chung thì được ghi thẳng trong bảng ghép, mỗi lớp một dòng cùng nhóm lớp |

Tệp vá: tệp nguồn mới có mã, sha256 và dòng nhật ký riêng (tệp gốc, mốc giây, mã vá). Bảng ghép trỏ tới tệp vá như một tệp nguồn thường, nên mẫu bảng ghép không cần thêm cột và độ dài đoạn kiểm theo chính tệp vá. Mã vá chỉ được làm ba việc có chữ TỆP VÁ ở bảng trên. Loạt Tết: `03_T` (tắt tiếng tách), `23_G` (ghép chữ đầu), `16_M2` (trộn đám đông), theo đối chiếu của thread công cụ với mã và bảng ghép ngày 25/12/2026.

Không bao giờ có: bộ nén, bộ chặn đỉnh, bộ chuẩn hoá động, bộ đổi tốc độ, bộ đổi cao độ (trừ tệp phương án hậu kỳ đã được người dùng chọn theo mục 4.9, và khi đó phép đổi nằm ở mã xử lý riêng, không nằm trong mã ghép).

## Đầu ra

- Tệp gốc từng đoạn: giữ đúng định dạng công cụ trả về, không chuyển mã.
- Bản ghép: xuất wav trước, rồi mp3 để nghe từ đúng tệp wav đó; ghi tần số lấy mẫu, số kênh và tốc độ bit thật vào sổ (đọc bằng ffprobe, không ghi theo trí nhớ). Bản tập 1 được duyệt là mp3 192 kb/s, 44.100 Hz, một kênh; dùng lại nếu không có lý do đổi.
- Mức âm: trần đỉnh -1,5 dBTP là luật; mức âm cả bài không có đích cứng. Cách tập 1 đã làm: nhân hệ số từng đoạn về cùng -16 LUFS sau khi cắt lặng, ghép, rồi hạ một hệ số chung cho cả bài tới khi đỉnh dưới trần (hạ 1,7 dB, ra -17,8 LUFS, đỉnh -1,6 dBTP). Báo mức âm đạt được.
- Lời dẫn nằm trên rãnh riêng, không trộn sẵn nhạc.
- Bài vượt trần độ dài: xem mục 4.7 của skill.

## Vòng sửa khi người dùng xin thu lại một câu

1. Xác định đúng mã bản ghép và mã đoạn; chép nguyên văn lời người dùng và giờ.
2. Khoá mọi đoạn không bị nhắc tới: bảng ghép mới giữ nguyên dòng và sha của chúng. Ngoại lệ duy nhất: ô "nghỉ sau" của đoạn liền trước đoạn thay được đổi khi cần rút nghỉ quanh đoạn thay (mục 4.7 của skill), và có dòng trong danh sách thay đổi.
3. Tạo đoạn thay thế, mã mới. Nếu lời người dùng là đổi cách diễn thì đó là cấu hình hoặc lời gửi máy mới: ghi vào file khoá trước khi tạo.
4. Ghép lại từ bảng ghép, không vá trên tệp âm thanh cũ.
5. Kiểm đoạn thay, hai mối nối bên cạnh, toàn bộ bản xuất mới. Đoạn không đổi: so trên bảng ghép (sha nguồn, cắt lặng, hệ số riêng phải trùng bản cũ). Nếu hệ số cả bài không đổi thì cắt đúng khoảng của từng đoạn đó ở hai bản wav và so md5; nếu hệ số cả bài đổi thì mức âm từng đoạn đó chỉ được lệch đúng bằng mức đổi ấy.
6. Gửi bản mới, mã mới, kèm danh sách thay đổi. Dòng sổ của bản cũ và lời duyệt cũ giữ nguyên.

## Khi trục trặc

| Chuyện | Làm gì |
|---|---|
| Mã băm kịch bản lệch sổ | Dừng thu, tìm đúng bản |
| Trang không giữ giá trị đã nhập | Không tạo; ghi lý do; thử model khác nếu vai chưa chốt |
| Công cụ lỗi liên tiếp | Thử lại tối đa ba lần cho một lần tạo (số của người làm), rồi dừng đoạn đó và báo |
| Thẻ trình duyệt bị đóng giữa lô | Mở lại, đọc nhật ký, làm tiếp từ lần tạo dở |
| Phiên trên máy của người dùng không thấy kết nối Vibi | Nhờ điều phối thu giúp, gửi mã giọng, model, tốc độ, lời đọc; nhận lại mã tác vụ đã hoàn tất |
| ChatGPT không nghe được vì máy chủ quá tải | Thử lại cách quãng; hết lượt thì ghi rõ ChatGPT chưa nghe đoạn nào của bản mã nào, và giao khâu soát video |
| Model đòi mua hoặc nâng cấp | Bỏ lượt, ghi lý do |
| Bộ lọc quyền của máy chặn một bước | Không lách; báo người dùng |
| Gemini chỉ trả bản chép lời hoặc trả rỗng | Ghi "chưa nghe được"; đưa mốc giây cho tai người dùng |
| Máy chép lời và tai người khác nhau | Tai người thắng; ghi vào sổ tai người dùng |
| Gói bàn giao tải lại không khớp | Chưa tính là đã bàn giao |

## Ghi chú công cụ (18/12/2026 và 24/12/2026, kiểm lại khi dùng)

- Kết nối Vibi Voice (từ 23/12/2026): `text_to_speech` với mã giọng, nhà cung cấp, model, ngôn ngữ, tốc độ, stability; đặt chờ rồi hỏi lại tác vụ. Tải tệp tại địa chỉ âm thanh của mã tác vụ, chỉ sau khi tác vụ `completed`; tệp tải lúc còn `processing` là tệp tạm và địa chỉ đó giữ tệp cũ tới 48 giờ, nên tải lại thì thêm đuôi mới vào địa chỉ. Không gọi xoá giọng, xoá tác vụ, nhân bản giọng khi người dùng chưa bảo. Lịch sử tác vụ có cả việc của kênh khác: không đụng.
- Tệp hoàn tất qua kết nối ở tốc độ 1 là mono 128 kb/s. Bản ghép loạt Tết xuất mono 44.100 Hz.
- Dấu nghỉ `<#x#>` của MiniMax cộng thêm vào nghỉ tự nhiên (0,45 thành 0,68 tới 0,83 giây).
- Giọng thiết kế của ElevenLabs không gọi được qua Vibi; tạo và lưu qua phần bổ trợ ElevenLabs trên máy của người dùng.

- Vibi, trang giọng nhân bản: "Use" giữ model và thông số của lần trước; "Reset values" đưa về Speech 2.8 HD, Vietnamese, tốc độ 1, cao độ 0, âm lượng 1.
- Vibi, Speech 02 HD: thanh tốc độ kẹt ở 0,89.
- Vibi: tải tệp bằng địa chỉ âm thanh của chính lần tạo trên trang; lưu qua hộp thoại tải của trình duyệt tự động hay lỗi.
- Đếm số tiếng để tính tốc độ: dùng `scripts/kiem_loi.py dem` của skill `xoi-kich-ban`, không đếm tay.
- Vbee 5.0: không cho tạo lại cùng lời cùng giọng; tải qua thanh phát. Vì vậy luật "ba lần cho câu khó" ở mục 4.2 không làm được trên Vbee: ghi "thiếu lượt" và báo, không đổi lời cho đủ số.
- Khoá API ElevenLabs đang có: thiếu quyền chuyển giọng (speech_to_speech), không xuất được pcm, không gọi được danh sách model. Không sửa khoá; cần thì người dùng làm trên giao diện.
- Gọi Gemini bằng agy.exe trực tiếp; kiểm rằng câu trả lời nhắc lại đúng câu hỏi.
