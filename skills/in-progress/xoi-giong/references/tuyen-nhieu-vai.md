# Tuyển giọng cho nhiều vai mới trong một lượt

Đọc khi một tập hoặc một loạt tập có từ ba vai mới trở lên. Cách này ra 19 vai của loạt Tết trong một ngày (đếm theo bốn file khoá: 5, 4, 4, 6): người dùng chọn 3 vai lúc 01:41, 14 vai lúc 02:08, và 2 vai phụ còn lại (mẹ, bà của Thóc) lúc 10:07 ngày 24/12/2026. Con số nào là của người làm thì có ghi.

## Người dùng đã chốt gì

- Thẻ 24/12/2026 00:06: "Claude lọc trước, bạn nghe rồi chọn", nói về giọng cho các tập loạt Tết. Thẻ không nói số ứng viên, không nói ngưỡng ba vai, không nói áp dụng cho loạt sau: ba thứ đó là của người làm (mục B), sang loạt khác thì hỏi lại một lần.
- Xôi và bố giữ giọng tập 1.
- 24/12 00:30: thu qua Vibi không cần giữ hạn mức credit. Lời này chỉ nói về Vibi; ElevenLabs trên máy vẫn báo số credit đã tốn.
- 18/12 10:48: đưa ứng viên từ cả các nguồn giọng đang có ngay từ vòng đầu, không để người dùng phải nhắc.

## Luật của người làm (mục B)

- Mỗi vai đưa hai tới ba ứng viên thư viện, kèm một đề xuất. Mọi giọng người dùng tự tạo hợp lệ cho vai đó được gửi kèm, không tính vào số này và không bị cắt bớt cho vừa số.
- Thu nháp và gửi bản chính là hai việc khác nhau. Được thu từng đoạn và ghép NHÁP cả tập khi còn vai chưa được chọn, dùng giọng tạm có ghi nhãn "tạm, chưa chọn" trong bảng ghép (tập 3 đã ghép nháp khi vai mẹ còn dùng giọng tạm). Bản gửi người dùng DUYỆT thì mọi vai phải có lời chọn; riêng vai phụ một, hai câu được gửi chọn ngay trong cùng tin với bản lời dẫn, và tin phải nói rõ vai nào trong bản đó đang là giọng tạm. Bản như vậy là bản CHỜ CHỌN GIỌNG, chưa phải bản chính: các dòng của vai đó trong bảng ghép ghi trạng thái "giọng tạm, chờ chọn" (trạng thái này chỉ được có trong bản loại này). Người dùng chọn đúng giọng tạm đó thì đổi trạng thái, kiểm lại bảng nguồn theo mục 5 của skill, và khi ấy bản mới thành bản chính; họ chọn giọng khác thì thu lại các câu của vai và ghép bản mới, mã mới.

## Trước khi thu bản thử

1. Lập bảng vai từ file khoá: tên vai, tuổi, quan hệ, số câu, câu khó nhất của vai (câu hô, câu reo, câu chốt). Vai chỉ có một câu vẫn là một vai.
2. Câu thử là câu thật của vai trong kịch bản đã khoá, ưu tiên đoạn dài có đổi cảm xúc. Một giọng được 9 điểm trên câu ngắn tụt còn 5 khi đọc đoạn dài. Được thêm một câu ngoài kịch bản chỉ để nghe thử, và ghi rõ câu đó không có trong kịch bản.
3. Loại ngay từ danh sách: giọng thư viện trùng tên một người kể chuyện có thật; giọng của công cụ người dùng chưa xác nhận quyền dùng; giọng nhân bản chưa có lời xác nhận trong file giọng series.
4. Giọng nhân bản của người dùng đã có lời xác nhận (ví dụ giọng cu Tí tập 1) là ứng viên hợp lệ cho vai trẻ con khác, nhưng KHÔNG đi qua vòng 1 và vòng 2 dưới đây. Nó chỉ qua máy kiểm hỏng kỹ thuật rồi tới thẳng tai người dùng ở dạng tệp gốc, ghi rõ tên giọng, đặt cạnh các ứng viên thư viện (mục 3 của skill). Gemini không chấm, không xếp hạng nó trước khi người dùng nghe. Loạt Tết đã để một giọng nhân bản lọt vào vòng nghe mù: đó là lỗi, không phải cách làm.

## Vòng 1: quét rộng

- Thu mỗi giọng một bản ở cấu hình mặc định của model, ghi mã tác vụ.
- Máy đo từng bản: chép lời so chữ, đỉnh, mức âm, quãng lặng. Bản sai chữ thật thì thu lại trước khi cho AI nghe.
- Gemini nghe mù các giọng THƯ VIỆN, thứ tự đã xáo, kèm bẫy: hai giọng lệch vùng (Nam Bộ) và ba cặp trùng. Lượt nào không bắt đủ bẫy thì bỏ cả lượt.
- Giữ lại ba tới bốn giọng mỗi vai cho vòng 2.

## Vòng 2: đào sâu

- Mỗi giọng còn lại thu đủ theo mục 2.4 của skill: ít nhất hai model, và với model có stability thì hai mức. Làm ít hơn (model thứ hai không có trong gói, hoặc giọng chỉ chạy trên một model) thì ghi lý do vào nhật ký và nói trong tin gửi.
- Gemini nghe mù lần nữa, vẫn có bẫy và cặp trùng.
- ChatGPT nghe tìm chữ sai và tiếng thừa ở mọi bản định gửi. Bản dính chữ sai nặng không gửi; thu lại và nghe lại.
- Chọn hai tới ba bản mỗi vai để gửi.

## Điều không được kết luận từ một lượt nghe

- **Thứ hạng.** Cùng một bản bà cụ, Gemini chấm 9 ở lượt trước và 4 ở lượt sau. Dùng điểm của một lượt để mời vào vòng sau thì được; dùng để loại hẳn hay để chốt thì không.
- **Tuổi của giọng.** Gemini nghe ra 60 tới 70 tuổi, ChatGPT nghe ra 35 tới 50, trên cùng một bản. Hai giọng bà nội được chấm 8 và 8,5 đều bị người dùng loại.
- **Vùng miền.** Một giọng hai vòng nghe là Bắc, vòng ba bị gọi là Nam. Một máy nói thì kiểm lại bằng lượt khác trước khi loại.
- **Hai bản giống nhau.** Gemini tưởng hai lần thu của cùng giọng là một tệp; so sóng thì khác. Muốn biết trùng hay không thì so bằng mã.

Tin gửi người dùng ghi điểm như một gợi ý, và nói thẳng chỗ nào các máy nói trái nhau.

## Khi thư viện không có giọng hợp

Vai bà nội: hai giọng thư viện bị loại, người dùng bảo "tự tạo kiểu như tự tạo với bà Thơm ở tập 1 (ý tôi là về cách tạo voice)". Vai cụ 90 tuổi: không giọng thư viện nào ra tuổi đó, thẻ diễn thêm vào chỉ ra tiếng thều thào.

1. Tạo giọng bằng Voice Design của ElevenLabs. Chỉ làm được qua phần bổ trợ ElevenLabs trên máy của người dùng: khoá API đang có thiếu quyền tạo giọng, và giọng thiết kế không gọi được qua Vibi.
2. Mỗi vai viết một tới hai bản mô tả khác nhau, mỗi bản lấy ba giọng (bà nội: hai bản mô tả, sáu giọng; cụ Thọ: một bản, ba giọng). Chép nguyên mô tả vào thư mục của đợt (loạt Tết: `giong/thiet-ke-giong_24-12/mo-ta.md`).
3. Nghe như vòng 2, chỉ với mẫu do người làm tạo. Mẫu do chính người dùng tạo thì không qua bước nghe này: chỉ qua máy kiểm hỏng kỹ thuật rồi tới thẳng tai họ. Gửi hai tới ba bản mỗi vai.
4. Giọng được chọn phải lưu vào thư viện bằng mã giọng vừa tạo thì mới đọc được lời khác. Ghi mã giọng vào file khoá và file giọng series.
5. Báo số credit ElevenLabs đã tốn và còn lại (9 giọng tốn 173).
6. Cấu hình đọc của giọng thiết kế phải thử lại: giọng bà nội đọc bằng eleven_v3 thì nhanh và khô, bằng eleven_v4 stability 0,3 thì được (nhận xét của người làm và Gemini). Người dùng chọn MẪU giọng (bà nội A2, cụ Thọ C1): mục A chỉ ghi mẫu, phạm vi "giọng". Model đọc và mức stability là người làm chọn sau đó từ lượt thử đọc có mã trong nhật ký, ghi ở mục B; cấu hình mốc của vai chép từ dòng nhật ký của lượt thử đọc đó, không chép từ mẫu. Cấu hình ấy nằm trong bản lời dẫn được duyệt.

## Gửi người dùng

- Mỗi bản một mã duyệt, ghi sổ trước khi gửi, theo mục 3 của skill. Gộp theo tập, không gửi rải.
- Mỗi vai: các ứng viên, một đề xuất, một dòng lý do. Nói rõ điều chưa đạt ("chưa ai ra 90 tuổi", "chưa bản nào cười ngọt mà gằn").
- Vai phụ chỉ có một, hai câu (mẹ, bà của một đứa trẻ, một người trong ngõ) và tiếng đám đông thì gửi sau, cùng bản lời dẫn, không chặn việc thu nháp (xem "Luật của người làm").
- Người dùng chọn xong: ghi lời họ và giờ vào sổ, file khoá từng tập và file giọng series, kèm phạm vi của dòng: "giọng" khi họ chọn một giọng qua bản thử, "cấu hình" khi họ chốt cả cách đọc (xem "Từ dùng trong skill"). Vai nào họ không nhắc thì hỏi lại đúng vai đó, một lần.

## Sổ và mã của loạt Tết

`tet-2027/giong/`: `loc-vong1`, `loc-vong2`, `loc-tap345` (bảng mã tác vụ `s*.tsv`, số đo `do*.json`, thứ tự nghe mù `khoa*.json`), `thiet-ke-giong_24-12`, `vai-phu`, `goi.py` (đóng gói đợt gửi). Kết quả nghe nguyên văn nằm trên trang riêng ghi ở cuối nhật ký.
