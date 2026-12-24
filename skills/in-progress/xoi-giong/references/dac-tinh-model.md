# Đặc tính từng model giọng

Đọc file này khi có vai mới, thoại mới ở một hành tinh khác, hoặc một câu cần cảm xúc mà giọng đang dùng không diễn được. Người dùng (18/12/2026): "bạn cũng phải note thêm những đặc tính của model [...] thì lúc có thêm nhân vật, thoại ở hành tinh khác lựa chọn voice cảm xúc sẽ dễ hơn."

## Cách đọc độ tin

Mỗi điều ghi kèm NGUỒN của nó. Một điều có thể có hai nguồn; mỗi nguồn chỉ bảo đảm cho đúng phần nó đứng cạnh.

- **TÀI LIỆU**: đọc từ tài liệu chính thức của hãng (ngày đọc ở cuối file).
- **GIAO DIỆN**: đọc trực tiếp trên trang của công cụ.
- **MÁY ĐO**: số do mã đo ra (độ dài, số tiếng mỗi giây, đỉnh) hoặc chữ do máy chép lời ra.
- **GEMINI NGHE**: Gemini nghe và mô tả. Ghi kèm tệp chỉ cân hệ số hay tệp đã nén đỉnh. Trên tệp đã nén thì chỉ là gợi ý nên thử gì trước.
- **TAI NGƯỜI DÙNG**: người dùng đã nghe và nói; có lời nguyên văn trong sổ ở cuối file.
- **CHƯA KIỂM**: chưa ai thử.

Kèm PHẠM VI khi phép thử hẹp: "một câu", "một giọng". Kết luận không được rộng hơn phép thử. Không chép một dòng TÀI LIỆU thành lời khẳng định khi nói với người dùng. Nhận xét nghe của Gemini không trở thành MÁY ĐO chỉ vì đo lại độ dài; muốn chắc thì phải là tai người dùng.

## Chọn nhanh theo việc

| Cần gì | Thử trước | Vì sao, và nguồn |
|---|---|---|
| Vai đã có giọng nhân bản của người dùng, lời kể bình thường | MiniMax Speech 2.8 HD trên Vibi, thiết lập "Reset values" | Cách đã ra lời dẫn tập 1 được duyệt. TAI NGƯỜI DÙNG |
| Một câu giọng nhân bản đọc phẳng hoặc đọc dính chữ | Đổi dấu câu và cách ngắt của câu đó trên cùng model, nộp làm phương án | Dấu câu làm đổi cách đọc ở các câu đã thử. MÁY ĐO, GEMINI NGHE (vài câu) |
| Một câu cần cảm xúc mạnh mà đổi dấu câu chưa đủ | eleven_v4 với thẻ diễn, làm phương án cho người dùng nghe cạnh bản mốc | Hãng nói v4 giàu cảm xúc nhất và có thẻ diễn. TÀI LIỆU. Thẻ có ra tiếng trên tiếng Việt. GEMINI NGHE (tệp đã nén, một mẫu) |
| Vai mới chưa có giọng, cần diễn nhiều | eleven_v4, giọng thư viện hoặc Voice Design, hai mức Stability | Loạt Tết: người dùng nhận đề xuất eleven_v4 cho 11 vai người lớn (bà Nhàn, bà cuối ngõ, cô Mận, chú Bách, mẹ, bà Vượng, chú Dũng, ông Bỉnh, bà Tựu, chú Lộc, bà của Thóc) và duyệt bốn bản lời dẫn có các vai đó. TAI NGƯỜI DÙNG (nhận trọn đề xuất, không khen riêng từng giọng). Mã giọng: `CHOT_tap2.md` tới `CHOT_tap5.md` |
| Vai rất già, hoặc thư viện không có giọng hợp | Voice Design của ElevenLabs, rồi thử lại model đọc cho chính giọng đó | Mẫu giọng bà nội A2 và cụ Thọ C1: TAI NGƯỜI DÙNG (nhận đề xuất 24/12 02:08; họ chọn MẪU giọng). Model đọc là người làm chọn sau: bà nội đọc bằng eleven_v4 stability 0,3, vì bằng eleven_v3 thì nhanh và khô; cụ Thọ 90 tuổi đọc bằng eleven_v3. NGƯỜI LÀM, GEMINI NGHE; ghi ở mục B, nằm trong bản lời dẫn được duyệt. Không giọng thư viện nào ra 90 tuổi; thẻ diễn chỉ ra tiếng thều thào. GEMINI NGHE |
| Vai người lớn tuổi, nói chậm | Giọng nhân bản trên MiniMax 2.8 HD, hạ ô tốc độ | Bố ở 0,80. TAI NGƯỜI DÙNG. v4 theo tài liệu không có ô tốc độ. Qua kết nối Vibi, ElevenLabs có nhận tham số tốc độ: đã dùng 0,80 và 0,9 trên eleven_v3 (MÁY ĐO, kênh khác và một bản thử); trên eleven_v4 CHƯA KIỂM |
| Tiếng nhiều người hô cùng lúc | Chồng nhiều lớp eleven_v4, thêm một lớp giọng Vbee | Bản người dùng chọn ở tập 1. TAI NGƯỜI DÙNG. Mã dựng lớp: `casan_model.py` trong gói bàn giao khâu giọng tập 1. Loạt Tết: dựng từ chính các giọng đã chọn của tập, một giọng dẫn rõ, các giọng khác nhỏ hơn khoảng 10 dB; nằm trong bản lời dẫn tập 4 và 5 đã duyệt. Xem "câu khó, đám đông, rút nghỉ" |
| Giọng trẻ con | Giọng nhân bản của người dùng trước | Cu Tí tập 1 là nhân bản chiendo trên 2.8 HD. TAI NGƯỜI DÙNG. Loạt Tết thêm ba giọng thư viện MiniMax trên speech-2.8-hd: Smart Young Girl (bé gái 6 tuổi), Lovely Girl (bé gái 9 tuổi, hay lộ tiếng hít), Cute Girl Boyish (bé trai 7 tuổi, tốc độ 0,95). TAI NGƯỜI DÙNG (nhận đề xuất). Câu reo vui: speech-02-hd đọc tươi hơn 2.8 HD ở giọng Boyish (một câu, 26 lượt). GEMINI NGHE, rồi người dùng chọn |
| Tiếng cười, thở dài, tiếng đệm | Thử riêng từng tiếng trên một câu mẫu, không cho vào cấu hình mốc | Trên nhân bản 2.8 HD qua Vibi, "(chuckle)" không ra tiếng cười. MÁY ĐO (một lần thử) |

Một model mới hơn không tự động hơn. Thử từng giọng trên từng model.

## ElevenLabs

Nút chỉnh theo model: v4 có Stability, Similarity, thẻ diễn trong ngoặc vuông; v3 có thêm tốc độ trên Vibi.

### eleven_v4
- Hãng mô tả là bản giàu cảm xúc nhất, chất lượng cao nhất; có tiếng Việt; một lần tạo tới 100.000 ký tự; có hội thoại nhiều người. TÀI LIỆU
- Nhận thẻ diễn trong ngoặc vuông ngay trong lời, ví dụ [annoyed], [laughing]; hãng tự nhận máy bám thẻ chưa hoàn hảo. TÀI LIỆU
- Không có ô tốc độ, không có ô Style, không nhận SSML. TÀI LIỆU. Qua API, gửi kèm tham số tốc độ thì không bị báo lỗi; nó có tác dụng hay không: CHƯA KIỂM. Trên Vibi v4 có ô chỉnh nào: CHƯA KIỂM (khâu giọng tập 1 chỉ dùng v4 qua API).
- Stability thấp thì diễn đa dạng hơn, cao thì đều hơn. TÀI LIỆU. Giọng bố thư viện ở Stability 0,3 lặp chữ "vậy", ở 0,6 thì không. MÁY ĐO và GEMINI NGHE (một giọng, một câu, tệp đã nén)
- Giọng nhân bản trên v4 có thể nghe khác bản v3 của chính nó. TÀI LIỆU
- Tiếng Việt: máy chép lời ra đúng chữ ở các tệp Xôi, Lâm, bố thư viện đã thử. MÁY ĐO (ba giọng)
- Thẻ trên tiếng Việt: mười thẻ đã thử không thẻ nào bị đọc thành chữ. MÁY ĐO. Thẻ "[calm, nodding, with a slight smile]" ra tiếng cười khẽ thật ở đầu câu; thẻ "[a bit tired, straightforward]" ra tiếng thở phì, hổn hển. GEMINI NGHE (một mẫu mỗi thẻ, tệp đã nén). Từng thẻ riêng lẻ có bám hay không: CHƯA KIỂM, vì mỗi lượt dùng nhiều thẻ cùng lúc.
- Một giọng thư viện trên v4 nghe tốt hơn bản v3 của nó, một giọng khác lại bị nhận xét hụt hơi. GEMINI NGHE (một mẫu, tệp đã nén)
- Tiếng cả sân hô của tập 1 là 11 lớp v4 (10 giọng thư viện và giọng Voice Design của bà Thơm) cộng một lớp Vbee. TAI NGƯỜI DÙNG (xem sổ)

### eleven_v4_turbo
- Bản thời gian thực, có thẻ. TÀI LIỆU. Tiếng Việt: CHƯA KIỂM. Ta không cần thời gian thực.

### eleven_v3
- Diễn kịch tính, nhận thẻ ngoặc vuông, một lần tạo 5.000 ký tự. TÀI LIỆU. Đọc được tiếng Việt. MÁY ĐO
- Trên Vibi, bảng của v3 có Speed và Stability ba nấc (Creative, Natural, Robust). GIAO DIỆN
- Stability 0 kèm thẻ năng lượng thắng Stability 0,5 ở giọng Xôi thư viện. GEMINI NGHE (một giọng, tệp đã nén)
- Chen "…" vào giữa con số thì số bị đọc tách: "sáu mươi… tám" thành "60, 8" trên năm giọng thư viện. MÁY ĐO. Trên v4: CHƯA KIỂM.
- Giọng bà Thơm của tập 1 đọc bằng model này: Stability 0,5, Similarity 0,75, Style 0, tốc độ 1. TAI NGƯỜI DÙNG (xem sổ)
- Các vòng thử giọng thư viện đầu của tập 1 thu bằng v3 và người dùng loại gần hết; các lượt đó có thẻ nói khẽ và thông số mặc định, nên không tách được lỗi của model với lỗi cách dùng. TAI NGƯỜI DÙNG (xem sổ)

### Không dùng cho lời diễn tiếng Việt
- eleven_multilingual_v2: tài liệu không liệt kê tiếng Việt. TÀI LIỆU. Thử thì đọc hỏng, có câu chép ra tiếng Anh. MÁY ĐO
- eleven_flash_v2_5, eleven_turbo_v2_5: đọc được tiếng Việt nhưng sai vài chữ. MÁY ĐO

### Trên Vibi
- Vibi mở các model ElevenLabs: Eleven v4, v4 Turbo, v3, v3 Conversational, Multilingual v2, Flash v2.5, Turbo v2.5, Turbo v2, Flash v2, Storytel v2. GIAO DIỆN (18/12/2026)

## MiniMax (qua Vibi; các giọng nhân bản của người dùng nằm ở đây)

Nút chỉnh trên trang giọng nhân bản của Vibi: model, ngôn ngữ, tốc độ, cao độ, âm lượng. Không có ô cảm xúc ở model MiniMax nào trong 10 model Vibi mở. GIAO DIỆN. API gốc của MiniMax có tham số cảm xúc (mỗi lần tạo một cảm xúc). TÀI LIỆU. Ta không gọi được tham số đó qua Vibi.

### Speech 2.8 HD (model của dàn giọng tập 1)
- Bốn giọng nhân bản của người dùng trên model này, thiết lập "Reset values" (bố tốc độ 0,80), làm nên lời dẫn tập 1 được duyệt. TAI NGƯỜI DÙNG (xem sổ)
- "Reset values" đưa về: Speech 2.8 HD, Vietnamese, tốc độ 1, cao độ 0, âm lượng 1. Trước khi bấm, trang giữ model của lần dùng trước. GIAO DIỆN
- Ô tốc độ 0,5 đến 2. TÀI LIỆU. Tác dụng tuỳ câu: câu Xôi 5 giây ở 0,95, 1,00, 1,05 dài 5,36, 4,99, 4,55 giây, Gemini nghe bản 0,95 chậm và kéo dài rõ; câu bố 4 giây ở 0,78, 0,80, 0,85 dài 3,87, 3,89, 3,84 giây, gần như không đổi. MÁY ĐO, GEMINI NGHE (hai câu, tệp chỉ cân hệ số)
- Ô cao độ là số nguyên từ -12 đến 12. TÀI LIỆU. Không đổi cao độ của giọng người dùng đã chọn (ngoại lệ duy nhất: phương án hậu kỳ cho giọng thư viện, mục 4.9 của skill).
- Tài liệu nói 2.8 nhận tiếng đệm trong ngoặc tròn: (laughs), (chuckle), (sighs), (gasps), (breath) và các tiếng khác. TÀI LIỆU. Trên giọng nhân bản qua Vibi, ở lời "<#0.4#> (chuckle)" tệp chỉ có một quãng lặng 0,69 giây gộp cả dấu chấm và dấu nghỉ; không có tiếng cười và chữ cũng không bị đọc ra. MÁY ĐO (một lần thử). Các tiếng đệm khác: CHƯA KIỂM.
- Dấu nghỉ `<#x#>`, x là số giây, đặt giữa hai đoạn chữ; không đặt ở đầu, ở cuối, hay hai cái liền nhau. TÀI LIỆU
- Dấu nghỉ được CỘNG THÊM vào quãng nghỉ tự nhiên sau dấu câu, không thay nó: `<#0.45#>` cho quãng lặng 0,68 đến 0,83 giây, `<#0.8#>` cho 1,13 đến 1,15 giây. MÁY ĐO (23/12/2026, giọng xieuqua qua kết nối Vibi, một đoạn). Mỗi dấu nghỉ tính như chữ khi trừ credit.
- Dấu "..." giữa câu thêm 1,18 giây và làm kéo dài chữ đứng trước ở câu bố. MÁY ĐO, GEMINI NGHE (một câu). Chen "…" vào giữa con số trên MiniMax: CHƯA KIỂM (lỗi đã thấy trên eleven_v3 và Vbee, xem hai mục đó).
- Dấu câu làm tăng khả năng đọc đúng, nhưng không phải điều kiện bắt buộc: trong lưới thử, câu cu Tí chỉ được máy chép đúng "Cho ma" ở bản viết "Cho ma! Ma nó, cũng xem phim."; ở lô cả tập, lượt trơn cũng được máy và Gemini chép đúng. MÁY ĐO, GEMINI NGHE (một câu)
- Âm lượng nhảy lên xuống bên trong một lượt. GEMINI NGHE (bản ghép cả tập, tệp chỉ cân hệ số). Ta giữ nguyên vì không nén. Người dùng duyệt cả bài; họ chưa được hỏi riêng về hiện tượng này.
- Whisper chép sai giọng Xôi (xieuqua) ở ba chữ: "chắn" thành "chẳng", "cột" thành "cụt", "tôi" thành "tui". MÁY ĐO. Cả ba tròn chữ. TAI NGƯỜI DÙNG (xem sổ)
- Tệp gốc Vibi trả về có khi đã vượt đỉnh: một tệp xieuqua có đỉnh +0,9 dBFS. MÁY ĐO. Kiểm đỉnh tệp gốc.
- Giọng nhân bản có chép thói quen nói chậm hay nhanh của mẫu không: CHƯA KIỂM.

### Speech 2.8 Turbo
- 4,02 tiếng mỗi giây, nằm trong khoảng 3,86 đến 4,12 của 2.8 HD trên cùng đoạn 54 tiếng: không thấy Turbo nói nhanh hơn. MÁY ĐO (một đoạn, một giọng). Thời gian máy trả tệp: CHƯA ĐO. Chất giọng: chưa ai nghe trên tệp chỉ cân hệ số.

### Speech 2.6 HD
- Không nhận tiếng đệm ngoặc tròn; API có thêm cảm xúc whisper. TÀI LIỆU
- Trên giọng nhân bản, so với mốc 2.8 HD: Xôi "gần ngang mốc, gọn hơn ở vế đầu"; cu Tí "chậm, đều hơn, chữ 'ma' kéo dài"; Lâm "'Em ơi' tách và ngân rõ hơn"; bố nhanh gọn hơn. GEMINI NGHE (một câu mỗi giọng, tệp chỉ cân hệ số)
- Câu cu Tí bị máy chép thành "Chồng ma". MÁY ĐO (một câu)

### Speech 02 HD
- Không nhận tiếng đệm. TÀI LIỆU
- Trên Vibi, thanh tốc độ kẹt ở 0,89, không hạ được xuống 0,80: không thu được vai bố trên model này. GIAO DIỆN
- Trên giọng nhân bản: Xôi "nhịp và chỗ ngắt rất sát mốc"; cu Tí "chậm rãi, 'ma' ngân dài và sáng hơn". GEMINI NGHE (một câu mỗi giọng, tệp chỉ cân hệ số)
- Câu cu Tí: máy chép sai một lần ("Sao ma"), đúng một lần. MÁY ĐO (hai lần). Mười ba đoạn cả tập thu trên 02 HD: số chữ máy chép lệch ngang với 2.8 HD. MÁY ĐO

### Speech 2.5 HD Preview, 01 HD
- Đã thu thử, chưa ai nghe: CHƯA KIỂM.

## Vbee
- Tài liệu model của Vbee chưa được đọc (trạng thái ngày 18/12/2026). Đọc trước khi chọn Vbee cho một vai có lời diễn.
- Giọng Ngân Hà là một lớp trong tiếng cả sân hô của tập 1. MÁY ĐO (mã dựng lớp)
- Giọng Việt Bách (Vbee 5.0): gần giống trẻ con nhất nhưng đọc ngọng. TAI NGƯỜI DÙNG (xem sổ)
- Vbee 5.0 không cho tạo lại cùng lời cùng giọng. GIAO DIỆN
- Giọng Minh Quân Pro cũng đọc tách con số khi có "…" chen giữa. MÁY ĐO (một giọng)

## Sổ tai người dùng

Mỗi lần người dùng xác nhận hay chê một chữ, một đoạn, một giọng: tra ngược về đoạn thu và model rồi thêm một dòng ở đây. Người dùng (18/12/2026 20:23): "các bản voice bạn nhờ tôi chú ý các từ hay các đoạn xem tròn chữ, rõ chữ chưa mà tôi xác nhận lại thì bạn cũng đối chiếu ngược lại là đoạn voice đó model nào làm để đánh giá chất lượng và ghi lại nữa." Giờ là giờ Việt Nam ngày 18/12/2026. Mã T1 là mã trong sổ tệp duyệt tập 1.

### Được xác nhận

| Điều người dùng nghe | Lời người dùng | Tệp, mốc giây | Giọng | Công cụ, model, cấu hình | Máy hoặc Gemini trước đó nói gì |
|---|---|---|---|---|---|
| Chữ "chắn" (2 lần) | 18:34 "chữ rất tròn, và không sai." | T1-G-09, cả tệp 5 giây | Xôi, nhân bản xieuqua | Vibi, MiniMax Speech 2.8 HD, Vietnamese, tốc độ 1,00, cao độ 0, âm lượng 1 | Whisper chép "chẳng" |
| Chữ "cột" (giây 62, 65, 88, 110, 135) | 20:02 "Hai chữ bạn nhờ tôi để ý đều tròn chữ và rõ hết." | T1-G-10; đoạn nguồn T1-G-18, 20, 22, 24 | Xôi, nhân bản xieuqua | như trên | Whisper chép "cụt"; Gemini không nghe được |
| Chữ "cột" (giây 81, "gió vặn cột") | cùng lời 20:02 | T1-G-10; đoạn nguồn T1-G-19 | Anh Lâm, nhân bản subin | như trên | không có ghi nhận riêng |
| Chữ "tôi" (giây 111 đến 150, mười chỗ) | cùng lời 20:02 | T1-G-10; đoạn nguồn T1-G-22, 24, 25 | Xôi, nhân bản xieuqua | như trên | Whisper chép "tui"; Gemini không nghe được |
| Lời dẫn cả tập 1 | 20:02 "bản T1-G-10 quá suất xắc, duyệt luôn." | T1-G-10 (155,8 giây) | Xôi xieuqua, Lâm subin, cu Tí chiendo, bố chulam, bà Thơm, cả sân | Bốn giọng nhân bản: Vibi, MiniMax Speech 2.8 HD, tốc độ 1,00 (bố 0,80), lời trơn đủ dấu câu, chỉ cân hệ số. Bà Thơm và cả sân: hai dòng dưới | Máy chép lời đủ câu |
| Giọng cu Tí, Xôi, Lâm, bố (tệp gốc) | 18:13 "cu Tí lượt 3, Xôi lượt 1, anh Lâm lượt 1, bố tốc độ 0,8" | T1-G-03, 01, 02, 04 | chiendo, xieuqua, subin, chulam | Vibi, MiniMax Speech 2.8 HD, tốc độ 1,00; bố 0,80 | Gemini từng chê ba giọng "hụt hơi" trên tệp đã nén: sai so với tai người dùng |
| Giọng bà Nhàn, anh Thắng, cu Bi (tập 2) | 24/12 01:41 "Bà Nhàn: 01 … anh Thắng: 06, cu Bi: 09" | T2-G-01, 06, 09 | Ningsih; Minh Khoi; nhân bản chiendo | eleven_v4; eleven_v3; MiniMax Speech 2.8 HD tốc độ 1,00; đều qua Vibi, chỉ cân gain | Gemini: Ningsih 8 rồi 4 ở hai lượt, Minh Khoi 9, chiendo 9 |
| Giọng bà nội, cụ Thọ tự thiết kế; các vai tập 3, 4, 5; chữ "đấy" của cụ Thọ | 24/12 02:08 "chọn theo phương án của bạn nhé, từ đấy có nghe rõ" (nhận trọn đề xuất, không khen riêng từng giọng) | T2-G-12, T5-G-05 A; T3-G, T4-G, T5-G | Voice Design A2, C1; các giọng khác ở tệp khoá tập 3, 4, 5 | eleven_ttv_v4; eleven_v4 và MiniMax 2.8 HD qua Vibi | ChatGPT nghe chữ "đấy" gần thành "đế": sai so với tai người dùng |
| (Bị loại) Giọng bà nội Ms Quin, Jahanara | 24/12 01:41 "Bà nội: làm lại, hoặc tự tạo kiểu như tự tạo với bà Thơm ở tập 1" | T2-G-04, 05 | Ms Quin; Jahanara | eleven_v4; eleven_v3, qua Vibi | Gemini cho 8,5 và 8: sai so với tai người dùng |
| Lời dẫn cả tập 3, tập 5; giọng mẹ, giọng bà của Thóc | 24/12 10:07 "đồng ý theo ý của bạn, lượt của Cò reo cố gắng làm tươi hơn." (nhận trọn đề xuất, không khen riêng từng giọng) | T3-G-06, T5-G-07 | mẹ Lan Phuong, bà của Thóc Bianca, các vai khác xem CHOT_tap3, CHOT_tap5 | eleven_v4 hoặc MiniMax qua Vibi, chỉ cân hệ số | Gemini và Codex: không lỗi nặng |
| Câu cu Cò reo có tiếng "A!" bật trước câu | 24/12 12:19 chọn thẻ "Bản 1: A! Bố xông đất nhà mình rồi!" | T4-G-06, T4-G-08 giây 165,9 | Boyish 273587280617673 | Vibi, MiniMax speech-02-hd, có câu mừng đọc mồi trước rồi cắt bỏ; lượt D4, KHÔNG qua mã sửa giọng (so sóng âm 25/12: trùng D4, không trùng bản đã nâng giọng D4n) | Gemini: vỡ oà 6,5/10, "A!" hơi giống máy. Bản đúng lời đã nâng giọng bằng mã (T4-G-07, lượt L1n) gửi cùng lúc và KHÔNG được chọn |
| Tiếng cả sân hô "Được rồi!" | 18:14 "bản 2 hợp lý đó, rõ ràng và dứt khoát."; 18:36 "ok dùng T1-G-08" | T1-G-06 rồi T1-G-08 | 11 lớp eleven_v4 (10 giọng thư viện và Voice Design bà Thơm) cộng 1 lớp Vbee Ngân Hà | ElevenLabs eleven_v4 qua API, chồng lớp bằng mã; bản T1-G-08 chỉ cân hệ số | Gemini chọn bản chồng v4 |
| Giọng bà Thơm | 10:48 "duyệt được dòng bà Thơm là số 1." | T1-G-05 | Voice Design C của ElevenLabs (model thiết kế giọng ghi là eleven_ttv_v4, chưa kiểm được nhật ký) | Đọc bằng ElevenLabs eleven_v3, Stability 0,5, Similarity 0,75, Style 0, tốc độ 1 | không có |
| Giọng bố thư viện Nguyen Sang | 15:02 "giọng 2 thì hợp nhưng hơi cứng làm mất cái ý của câu chơi chữ" | tệp vòng 2 `giong_x1_bo_2` | Nguyen Sang | ElevenLabs eleven_v3, Stability 0,5 | không có |
| Kiểu nghỉ A: không chèn dấu nghỉ nào (nghe mù, 23/12/2026) | 11:26 "bản A truyền cảm" | VB-G-01A, cả đoạn 16 đến 21 giây (gốc M2) | Xôi, nhân bản xieuqua | Vibi qua kết nối (API), MiniMax Speech 2.8 HD, Vietnamese, tốc độ 1,00; tệp nghe chỉ cân hệ số; lời trơn đủ dấu câu | Máy đo: lời trơn đã tự nghỉ khoảng 0,2 đến 0,4 giây giữa hai câu |
| Kiểu nghỉ C: chỉ chèn hai chỗ, `<#0.8#>` sau câu cảm xúc và `<#0.6#>` trước nhịp kết (nghe mù, 23/12/2026) | 11:26 "bản C ngắt nghỉ tốt" | VB-G-01C (gốc M4) | Xôi, nhân bản xieuqua | Vibi qua kết nối (API), MiniMax Speech 2.8 HD, Vietnamese, tốc độ 1,00; tệp nghe chỉ cân hệ số | Máy đo: dấu 0,8 cho quãng lặng thật 1,13 đến 1,15 giây |

### Bị chê

| Điều người dùng nghe | Lời người dùng | Giọng | Công cụ, model, cấu hình | Ghi chú |
|---|---|---|---|---|
| Cả loạt giọng vòng 2 | 14:53 "cứ thều thào như người sắp hết hơi vậy" | Giọng thư viện ElevenLabs và Vbee | Phần lớn eleven_v3, thông số mặc định, có thẻ nói khẽ | Tệp vòng đó có qua nén đỉnh, nên không quy được cho model |
| Xôi giọng 3 vòng 2 | 14:58 "nhấn nhá, luyến láy gần với chất Xôi nhất nhưng kiểu chất giọng nó cứ ngang ngang" | Kai | ElevenLabs eleven_v3, Stability 0, có thẻ [softly], [slowly] | Đo độ đục 24 dB |
| Xôi giọng 2 vòng 2 | 14:58 "chưa truyền được cảm xúc, nhấn nhá cứ phẳng lì" | Anh Duy | ElevenLabs eleven_v3, Stability 0, tốc độ 1,00 | |
| Anh Lâm giọng 1 và 3 vòng 2 | 15:02 "cứ kéo dài chữ ra như điệu chảy nước" | Chinh (giọng 1), Khang (giọng 3) | ElevenLabs eleven_v3, Stability 0,5, tốc độ 1,00 | |
| (ghi chú cho ba giọng Lâm) | | | Các lượt này có thẻ diễn "gọi vọng, hiền, hơi ngượng"; có liên quan tới lời chê kéo dài chữ hay không: CHƯA KIỂM | |
| Anh Lâm giọng 2 vòng 2 | 15:02 "như nín thở để nói vậy" | Manh Thang | ElevenLabs eleven_v3, Stability 0,5, tốc độ 1,00 | |
| Bố giọng 1 vòng 2 | 15:02 "như thanh niên mới lớn bén lẽn vậy" | Viet Dung | ElevenLabs eleven_v3, Stability 0,5, tốc độ 1,00 | |
| Cu Tí giọng 1 vòng 2 | 15:02 "gần giống trẻ con nhất mà nói như bị bệnh ngắn lưỡi" | Việt Bách | Vbee 5.0 | |
| Tiếng hô vòng 2 (ba bản) | 15:02 "chưa đồng nhất và bè dài toàn giọng nữ" | Một bản hiệu ứng âm thanh ElevenLabs; hai bản ghép 8 và 16 lớp từ 12 giọng, trong đó 6 giọng nữ hoặc trẻ con | Mỗi lớp eleven_v3, Stability 0, thẻ "[shouting happily together]" | Người dùng không nói riêng bản nào |
| Tệp giọng nhân bản vòng 4 nghe khác tệp người dùng tự làm | 18:03 "khi tôi làm file tay lại ra chất giọng khác" | Các giọng nhân bản | Vibi, MiniMax 2.8 HD, rồi nén đỉnh. Riêng lời của Xôi có chèn "(chuckle)" và dấu nghỉ; lời của cu Tí và anh Lâm là lời trơn | Lỗi cách dùng (nén đỉnh), không phải lỗi model |
| Kiểu nghỉ B: chèn đều sau mọi dấu câu như bảng "Cài đặt ngắt nghỉ" của Vibi (chấm 0,45, phẩy 0,25) (nghe mù, 23/12/2026) | 11:26 "bản B mệt nhất" | Xôi, nhân bản xieuqua | Vibi qua kết nối (API), MiniMax Speech 2.8 HD, Vietnamese, tốc độ 1,00; tệp nghe chỉ cân hệ số | Tệp VB-G-01B (gốc M3). Máy đo: dấu 0,45 cho quãng lặng thật 0,68 đến 0,83 giây. Một đoạn, một giọng, mỗi kiểu nghe một lượt |
| Câu cu Cò reo (tập 4), bản T4-G-05 | 24/12 10:42 "Đúng, cần vui vỡ òa hơn" | Boyish 273587280617673 | Vibi, MiniMax Speech 2.8 HD, cắt từ lượt đọc lặp ba lần | Gemini nghe mù trước đó cũng ghi "vui vừa phải" |

### Đọc sổ này ra điều gì (tới 23/12/2026)

- Mọi lời khen của người dùng về lời diễn một vai đều rơi vào giọng nhân bản của chính họ trên MiniMax Speech 2.8 HD, lời trơn đủ dấu câu, không thẻ, không nén.
- eleven_v4 chỉ có một lời khen, cho tiếng hô nhiều lớp. Chưa có lời nào của người dùng về v4 đọc lời diễn một vai.
- eleven_v3 trên giọng thư viện (Stability 0 hoặc 0,5) bị chê ở bảy giọng vòng 2 và được khen một nửa ở một giọng (Nguyen Sang: "hợp nhưng hơi cứng"). Tệp vòng đó qua nén đỉnh và có lượt dùng thẻ nói khẽ, nên đây là dữ kiện về cách dùng lúc đó, chưa phải kết luận về v3.
- Whisper không đáng tin ở ba chữ "chắn", "cột", "tôi" với giọng xieuqua trên 2.8 HD. Giọng subin: chữ "cột" một lần, được xác nhận.
- Dấu nghỉ trên MiniMax 2.8 HD (23/12/2026, một đoạn của Xôi, giọng xieuqua): lời trơn không chèn được khen truyền cảm, chèn chọn lọc hai chỗ được khen ngắt nghỉ tốt, chèn đều sau mọi dấu câu bị chê mệt nhất. Mặc định: không chèn; chỉ thêm dấu nghỉ ở một hai nhịp chính của đoạn; không bao giờ chèn đều. Thu trên trang Vibi thì đặt cả bốn ô "Cài đặt ngắt nghỉ" về 0 trước khi bấm. Giọng khác, đoạn khác: nghe lại. Số đo và khoá: `/mnt/project-files/quy-trinh/thu-giong-vibi-api/`.

### Thêm từ loạt Tết (24/12/2026)

- eleven_v4 nay có lời của người dùng trên lời diễn một vai, nhưng là lời nhận trọn đề xuất và lời duyệt cả bài, chưa có lời khen riêng giọng nào. Giọng thư viện bị chính họ loại: Ms Quin (eleven_v4) và Jahanara (eleven_v3) cho vai bà nội.
- Giọng thư viện ElevenLabs gắn nhãn tiếng Việt vẫn có giọng Nam Bộ và giọng nghe trẻ hơn tuổi vai nhiều. Không giọng "bà" nào trong thư viện nghe ra 65 tuổi theo cả hai máy nghe.
- Một giọng đọc hay câu ngắn có thể hỏng ở đoạn dài có đổi cảm xúc (An: 9 xuống 5). Thử trên đoạn dài nhất của vai.
- eleven_v3 trên Minh Khoi được chọn cho anh Thắng; bản eleven_v4 của cùng giọng có tạp âm đầu tệp. Model mới hơn không tự động hơn.
- Giọng trẻ con MiniMax đọc sai chữ theo kiểu khó đoán ("cất" thành chữ tục, đuôi "đủi" thành "đuổi"). Mọi bản thử giọng trẻ con phải qua ChatGPT nghe chữ.
- Whisper chép "xông" thành "sông" hoặc "sống" ở cả ba giọng cụ già: chưa rõ lỗi đọc hay lỗi máy chép; người dùng nghe bản được chọn và không chê.
- Câu cu Cò reo ở bản tập 4 đang dùng (T4-G-08): nguồn `39_T3` là lượt D4, có "A!" trước câu, KHÔNG qua mã. ĐÃ ĐỐI CHIẾU 25/12 bằng so sóng âm (tương quan 0,98 tới 1,00 với D4; 0,11 với D4n) và khớp sổ tệp tập 4 ("không nâng giọng"). Bản thắng vòng so mù thứ tư của Gemini là D4n (đã qua `nay.py`: cao độ +1,5 nửa cung, độ nảy 1,2), chỉ nằm ở nháp 5a và 6_2; theo sổ tệp tập 4, hai nháp đó không được gửi người dùng. Bản đã nâng giọng duy nhất người dùng được nghe để chọn là L1n (T4-G-07, +2 nửa cung, độ nảy 1,3): không được chọn. Vậy chưa có lần nào người dùng chọn một giọng đã sửa bằng mã.
- Mười bản thử đầu của tập 2 không ghi chắc được mức stability vì Vibi không trả lại thông số: ghi tham số ngay lúc gọi.

## Cập nhật file này

- Thử xong một vai hoặc một lưới: thêm dòng ngay trong lượt làm việc đó, có model, giọng, cấu hình, phạm vi, nguồn, ngày.
- Người dùng khen hay chê: thêm một dòng vào sổ tai người dùng, lời nguyên văn, tra đủ tới model. Ô nào chưa tra được thì ghi "chưa tra", không đoán.
- Nhật ký thử nghiệm thô (từng lần tạo) nằm trong gói bàn giao của tập và chỉ thêm, không sửa. File này giữ kết luận hiện hành: lần đo mới bác dòng cũ thì sửa dòng đó và ghi ngày.
- Tài liệu cũ hơn một tháng, hoặc công cụ hiện model mới: đọc lại tài liệu chính thức rồi sửa file này trước khi thử.

## Nguồn tài liệu (đọc 18/12/2026)

- https://elevenlabs.io/docs/overview/capabilities/text-to-speech
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4
- https://elevenlabs.io/docs/help-center/technical/what-models-do-you-offer-and-what-is-the-difference-between-them
- https://platform.minimax.io/docs/api-reference/speech-t2a-http.md
