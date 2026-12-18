# Đặc tính từng model giọng

Đọc file này khi có vai mới, thoại mới ở một hành tinh khác, hoặc một câu cần cảm xúc mà giọng đang dùng không diễn được. Người dùng (18/12/2026): "bạn cũng phải note thêm những đặc tính của model [...] thì lúc có thêm nhân vật, thoại ở hành tinh khác lựa chọn voice cảm xúc sẽ dễ hơn."

Mỗi dòng mang một nhãn cho biết nó đáng tin tới đâu:

- **TÀI LIỆU**: đọc từ tài liệu chính thức của hãng ngày 18/12/2026, ta chưa tự thử.
- **ĐÃ ĐO**: ta đã thử và máy đo được (độ dài, số tiếng mỗi giây, máy chép lời).
- **TAI NGƯỜI DÙNG**: người dùng đã nghe và nói.
- **MỘT MẪU, TỆP ĐÃ NÉN**: Gemini nghe mù một mẫu, trên tệp đã qua nén đỉnh. Chỉ là gợi ý nên thử gì trước, không phải kết luận.
- **CHƯA KIỂM**: chưa ai thử.

Không chép một dòng TÀI LIỆU thành lời khẳng định khi nói với người dùng. Tài liệu cũ hơn một tháng, hoặc công cụ hiện model mới, thì đọc lại tài liệu chính thức rồi sửa file này trước khi thử.

## Chọn nhanh theo việc

| Cần gì | Thử trước | Vì sao | Nhãn |
|---|---|---|---|
| Vai đã có giọng nhân bản của người dùng, lời kể bình thường | MiniMax Speech 2.8 HD trên Vibi, thiết lập "Reset values" | Đây là cách đã ra lời dẫn tập 1 được duyệt | TAI NGƯỜI DÙNG |
| Một câu cần cảm xúc mạnh (giận, sợ, mừng, ngạc nhiên, mỉa) mà giọng nhân bản đọc phẳng | Trước hết đổi dấu câu và cách ngắt của câu đó trên cùng model. Chưa được thì thử eleven_v4 với thẻ diễn, làm phương án cho người dùng nghe cạnh bản mốc | Dấu câu là thứ đổi cách diễn rõ nhất trên MiniMax; v4 là model có thẻ diễn | ĐÃ ĐO (dấu câu); TÀI LIỆU (v4) |
| Vai mới chưa có giọng, cần diễn nhiều | eleven_v4, giọng thư viện hoặc Voice Design, hai mức Stability | Giàu cảm xúc nhất, có thẻ diễn, có tiếng Việt | TÀI LIỆU; MỘT MẪU, TỆP ĐÃ NÉN |
| Vai người lớn tuổi, nói chậm | Giọng nhân bản trên MiniMax, hạ tốc độ | MiniMax có ô tốc độ; v4 không có | TAI NGƯỜI DÙNG (bố ở 0,80) |
| Tiếng nhiều người hô cùng lúc | Chồng nhiều lớp eleven_v4, thêm một lớp giọng Vbee | Bản người dùng chọn ở tập 1: 12 lớp v4 cộng Vbee Ngân Hà | TAI NGƯỜI DÙNG |
| Giọng trẻ con | Giọng nhân bản của người dùng trước; Vbee có giọng trẻ con sẵn (Việt Bách) | Cu Tí tập 1 là giọng nhân bản chiendo. Việt Bách: người dùng nói gần giống trẻ con nhất nhưng "nói như bị bệnh ngắn lưỡi" | TAI NGƯỜI DÙNG |
| Tiếng cười, thở dài, tiếng đệm | Thử riêng từng tiếng trên một câu mẫu, không cho vào lượt mốc | Trên giọng nhân bản MiniMax 2.8 HD qua Vibi, "(chuckle)" không phát ra tiếng nào | ĐÃ ĐO |

Một model mới hơn không tự động hơn. Ở tập 1, cùng là eleven_v4, một giọng thư viện nghe tốt hơn bản v3 của nó, một giọng khác lại bị chê hụt hơi (MỘT MẪU, TỆP ĐÃ NÉN). Thử từng giọng trên từng model.

## ElevenLabs (qua API hoặc qua Vibi)

### eleven_v4
- Hãng mô tả là bản giàu cảm xúc nhất, chất lượng cao nhất. TÀI LIỆU
- Có tiếng Việt. TÀI LIỆU. Máy chép lời ra tròn chữ trên tiếng Việt. ĐÃ ĐO
- Nhận thẻ diễn trong ngoặc vuông ngay trong lời, ví dụ [annoyed], [laughing]. Hãng tự nhận máy bám thẻ chưa hoàn hảo. TÀI LIỆU
- KHÔNG có ô tốc độ, KHÔNG có ô Style, không nhận SSML. Muốn chậm: dùng dấu câu, thẻ, hoặc kéo giãn bằng mã sau khi thu. TÀI LIỆU
- Stability thấp thì diễn đa dạng hơn, cao thì đều hơn. Similarity cao bám giọng mẫu hơn nhưng có thể kém tự nhiên. TÀI LIỆU. Một giọng ở Stability 0,3 bị lặp chữ, ở 0,6 thì không. MỘT MẪU, TỆP ĐÃ NÉN
- Giọng nhân bản trên v4 có thể nghe khác bản v3 của chính nó. TÀI LIỆU
- Một lần tạo nhận tới 100.000 ký tự, có hội thoại nhiều người. TÀI LIỆU
- Không dùng thẻ thì thào, nói khẽ, nói chậm: người dùng đã chê cả loạt giọng "thều thào như người sắp hết hơi". TAI NGƯỜI DÙNG

### eleven_v4_turbo
- Bản thời gian thực, trễ khoảng 100 ms, có thẻ. TÀI LIỆU. Tiếng Việt: CHƯA KIỂM. Ta không cần thời gian thực; chỉ thử khi v4 không có trong gói.

### eleven_v3
- Diễn kịch tính, nhận thẻ ngoặc vuông, đọc được tiếng Việt, một lần tạo 5.000 ký tự. TÀI LIỆU; ĐÃ ĐO (đọc được tiếng Việt)
- Các vòng thử giọng thư viện đầu tiên của tập 1 thu bằng model này và người dùng loại hết ("thều thào", "phẳng", "kéo dài chữ"); các lượt đó có dùng thẻ nói khẽ và để thông số mặc định, nên lời chê không tách được là do model hay do cách dùng. TAI NGƯỜI DÙNG
- Stability 0 kèm thẻ năng lượng nghe tốt hơn Stability 0,5. MỘT MẪU, TỆP ĐÃ NÉN
- Giọng bà Thơm của tập 1 làm bằng Voice Design của ElevenLabs. TAI NGƯỜI DÙNG

### Không dùng cho lời diễn tiếng Việt
- eleven_multilingual_v2: tài liệu không liệt kê tiếng Việt, thử thì đọc hỏng. TÀI LIỆU; ĐÃ ĐO
- eleven_flash_v2_5, eleven_turbo_v2_5: đọc được tiếng Việt nhưng sai vài chữ; nhanh và rẻ, không dành cho câu cần diễn. ĐÃ ĐO

## MiniMax (qua Vibi; các giọng nhân bản của người dùng nằm ở đây)

### Speech 2.8 HD (model của dàn giọng tập 1)
- "Reset values" trên trang giọng nhân bản của Vibi đưa về: Speech 2.8 HD, Vietnamese, tốc độ 1, cao độ 0, âm lượng 1. ĐÃ ĐO
- Có ô tốc độ (0,5 đến 2). TÀI LIỆU. Tốc độ lệch 0,05 gần như không đổi gì nghe được (ba mức 0,78, 0,80, 0,85 dài gần bằng nhau). ĐÃ ĐO. Giọng bố ở 0,80 được người dùng chọn; ở 0,75 Gemini nghe là lè nhè (MỘT MẪU, TỆP ĐÃ NÉN).
- Có ô cao độ (số nguyên từ -12 đến 12). TÀI LIỆU. Không đổi cao độ của giọng người dùng đã chọn.
- Trang giọng nhân bản của Vibi KHÔNG có ô cảm xúc ở bất kỳ model MiniMax nào trong 10 model nó mở. ĐÃ ĐO. API gốc của MiniMax có tham số cảm xúc (happy, sad, angry, fearful, disgusted, surprised, calm, fluent), mỗi lần tạo một cảm xúc. TÀI LIỆU. Ta không gọi được tham số đó qua Vibi.
- Tài liệu nói 2.8 nhận tiếng đệm trong ngoặc tròn: (laughs), (chuckle), (sighs), (gasps), (breath) và các tiếng khác. TÀI LIỆU. Trên giọng nhân bản qua Vibi, "(chuckle)" không bị đọc thành chữ và cũng không phát ra tiếng cười: ở lời "<#0.4#> (chuckle)" tệp chỉ có một quãng lặng 0,69 giây, gộp cả dấu chấm và dấu nghỉ 0,4 giây. ĐÃ ĐO. Các tiếng đệm khác: CHƯA KIỂM.
- Dấu nghỉ `<#x#>`, x là số giây, đặt giữa hai đoạn chữ; không đặt ở đầu, ở cuối, hay hai cái liền nhau. TÀI LIỆU. Dấu "..." thêm khoảng 1,2 giây nghỉ. ĐÃ ĐO
- **Dấu câu và cách ngắt dòng là thứ đổi cách diễn rõ nhất.** Ví dụ đã đo: câu của cu Tí chỉ được máy chép đúng "Cho ma" ở bản viết "Cho ma! Ma nó, cũng xem phim." ĐÃ ĐO
- Giọng nhân bản chép cả thói quen nói của mẫu: mẫu nói chậm thì bản nhân bản nói chậm. MỘT MẪU, TỆP ĐÃ NÉN
- Âm lượng nhảy lên xuống bên trong một lượt; ta chỉ cân bằng hệ số nhân nên giữ nguyên, và người dùng đã duyệt bản như vậy. ĐÃ ĐO; TAI NGƯỜI DÙNG
- Máy chép lời Whisper chép sai giọng Xôi (xieuqua) ở ba chữ: "chắn" thành "chẳng", "cột" thành "cụt", "tôi" thành "tui". Người dùng nghe và xác nhận cả ba đều tròn chữ. ĐÃ ĐO; TAI NGƯỜI DÙNG

### Speech 2.8 Turbo
- Nói 4,02 tiếng mỗi giây, so với 3,86 đến 4,12 của 2.8 HD trên cùng đoạn: Turbo KHÔNG nói nhanh hơn, chỉ là máy trả tệp nhanh hơn. ĐÃ ĐO

### Speech 2.6 HD, 2.6 Turbo
- Không nhận tiếng đệm ngoặc tròn; API có thêm cảm xúc whisper. TÀI LIỆU. Một câu của cu Tí bị máy chép sai chữ trên 2.6 HD. ĐÃ ĐO (một câu)

### Speech 02 HD, 01 HD (đời cũ)
- Không nhận tiếng đệm. TÀI LIỆU. Trên Vibi, thanh tốc độ của Speech 02 HD kẹt ở 0,89, không hạ được xuống 0,80. ĐÃ ĐO. Một câu của cu Tí bị máy chép sai chữ trên 02 HD. ĐÃ ĐO (một câu)

## Vbee
- Không thẻ, không ô cảm xúc: chỉnh bằng dấu câu, tốc độ, cách ngắt. Giọng Ngân Hà là một lớp trong tiếng cả sân hô của tập 1. Giọng trẻ con Việt Bách (Vbee 5.0) bị người dùng chê đọc ngọng. TAI NGƯỜI DÙNG
- Tài liệu model của Vbee: CHƯA ĐỌC LẠI. Đọc trước khi chọn Vbee cho một vai có lời diễn.

## Cập nhật file này

- Mỗi lần thử xong một vai, thêm dòng mới ngay trong lượt làm việc đó: model, giọng, thiết lập, điều nghe được, nhãn, ngày.
- Lời người dùng khen hay chê một model hoặc một giọng: chép nguyên văn, nhãn TAI NGƯỜI DÙNG.
- Một dòng MỘT MẪU, TỆP ĐÃ NÉN chỉ được nâng nhãn sau khi đo lại trên tệp chỉ cân bằng hệ số nhân.
- Dòng nào bị một lần đo mới bác thì sửa dòng đó, không viết thêm dòng trái ngược bên dưới.

## Nguồn tài liệu (đọc 18/12/2026)

- https://elevenlabs.io/docs/overview/capabilities/text-to-speech
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4
- https://elevenlabs.io/docs/help-center/technical/what-models-do-you-offer-and-what-is-the-difference-between-them
- https://platform.minimax.io/docs/api-reference/speech-t2a-http.md
