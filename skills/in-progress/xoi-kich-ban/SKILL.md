---
name: xoi-kich-ban
description: Viết, sửa hoặc kiểm kịch bản một tập "Xôi Lèo Nhèo" (series TikTok và YouTube Shorts tiếng Việt về các hành tinh ký ức thế hệ 8x 9x, mỗi hành tinh một cái lệ lạ, người kể Xôi Thịt 15 tuổi, giọng Hà Nội). Dùng khi người dùng nói "viết tập mới", "kịch bản Xôi", "hành tinh ...", nhờ tra ký ức cho một đề tài, chọn lời giải cho một cái lệ, thử twist, soát kịch bản, viết câu hỏi cuối, hoặc lên mạch mùa.
---

# Kịch bản Xôi Lèo Nhèo

Mỗi tập, Xôi tới một hành tinh ký ức: một thói quen đời thường của thế hệ 8x 9x được phóng to thành cả một hành tinh, và ở đó có một cái lệ nghe lạ. Lời giải là chuyện người thật, không có ma, không có phép lạ, không có người lạ tới giải giùm. Xôi tự gỡ nút bằng chính tật của mình. Tông: buồn cười trước, căng ở giữa, ấm ở cuối.

Ký ức trong truyện phải là ký ức thật của số đông, đã tra có nguồn. Phần hư cấu (hành tinh, cái lệ, nhân vật) xây trên nền đó. Người dùng (18/12/2026): "nếu không đúng với ký ức đa số thế hệ mà tự bịa ra thì thành ra chúng ta đang lừa dối người xem."

Quy trình này quyết bằng phép thử có căn cứ, không bằng điểm 1 đến 10: cùng một bản, hai lần chấm lệch tới 1 điểm, và 7 trên 7 lần hỏi "sẵn sàng chưa" đều nhận "chưa".

## Phân vai

| Ai | Việc |
|---|---|
| Claude | Chủ biên: tra ký ức, chọn hướng, dàn khung, viết, sửa, chốt nhãn lỗi, quyết khi hai AI bất đồng, giữ hồ sơ. |
| ChatGPT (Codex CLI) | Soát logic ở mỗi vòng; kiểm bản đầy đủ (hai lượt: hiểu truyện, rồi mắt xích); soát chốt bản đem trình; một phiên đoán mù đối chứng ghi riêng. |
| Gemini (agy CLI) | Đoán mù (ba phiên mới mỗi lượt); soát bằng mắt khán giả (hook, hài, nhịp, giọng Hà Nội, cài cắm, đóng tập); nghe khi cần so âm thanh. |
| Người dùng | Chọn hành tinh, chọn hướng lời giải, quyết ký ức nào "giống", duyệt bản cuối, duyệt dữ kiện ghi vào hồ sơ. |

Mỗi AI một việc khác nhau. Các phiên đoán mù là một phép đo lặp lại, không phải nhiều bên làm trùng việc phản biện.

**Gọi AI.** Mỗi lượt một phiên mới, bắt đầu với ngữ cảnh trống, chạy trong một thư mục tạm trống, không kèm nhận xét của bên kia. Prompt mở bằng câu cấm dùng công cụ. Dùng nguyên các file prompt trong `references/`: mỗi ràng buộc trong đó sinh ra từ một lỗi thật của chính AI ấy, nên không rút gọn khi gọi.

- ChatGPT, việc suy luận (soát logic, kiểm mắt xích, soát chốt): `codex exec --ephemeral --skip-git-repo-check -s read-only -m gpt-6.3-astra -c model_reasoning_effort="high" -o out.md - < prompt.txt`. Cờ `--ephemeral` là bắt buộc cho mọi lượt Codex không nghe (người dùng, 28/12/2026): phiên không lưu lên ổ C. Lưu prompt, câu lệnh và `out.md` ở ổ D ngay lúc chạy, vì lượt kiểu này không mở lại được.
- Gemini, đoán mù và mắt khán giả: gọi thẳng `agy.exe` với `--model gemini-4-neon-high --mode plan --sandbox --print-timeout 300s`. Đặt prompt vào một file trong thư mục tạm; câu lệnh gọi chỉ nói "đọc đúng file prompt này rồi làm theo, ngoài ra không dùng công cụ nào". Không đưa prompt nhiều dòng qua một lớp shell trung gian: ngày 18/12/2026 cách đó chỉ chuyển đi dòng đầu, Gemini trả lời mà chưa hề thấy câu hỏi.
- Trước khi tin một câu trả lời, kiểm phần đầu của nó có nhắc lại đúng các câu hỏi đã đánh số không. Cả ba file prompt đều có sẵn câu yêu cầu nhắc lại. Không nhắc lại thì coi như chưa nhận đủ prompt, chạy lại một lần.
- Luôn ghi tên model trong lệnh và đọc tên model ở dòng đầu phiên, không tin lời model tự nhận. Bảng chia model của dự án đổi thì theo bảng mới.
- Lỗi kỹ thuật (mã thoát khác 0, kết quả rỗng, thiếu mục): chạy lại một lần, lượt chạy lại không tính thêm phiếu. Vẫn lỗi thì ghi "thiếu dữ liệu", không tự viết thay.
- Không gọi được bên nào thì Claude được tự soát logic, giọng và hình thức theo đúng prompt của bên ấy, ghi rõ là tự soát. Tự soát không thay được phiếu đoán mù (Claude đã biết đáp án) và không tính là "hai bên đã soát chốt": thiếu các kết quả đó thì trạng thái là Thiếu kết quả kiểm.
- Việc của kênh Xôi chỉ chạy ở phiên làm việc của kênh Xôi, không mượn phiên của kênh khác dù đang rảnh.

## Chọn việc

- **Viết tập mới:** đi đủ bước 0 đến 10, rồi bước 11 khi người dùng duyệt.
- **Chỉ tra ký ức cho một đề tài:** bước 1.
- **Chỉ chọn ý tưởng:** dừng sau bước 3.
- **Sửa kịch bản đã có hướng:** sửa, rồi chạy lại đúng phép thử bị ảnh hưởng (bảng ở bước 9).
- **Soát kịch bản:** bước 6 và bước 8, không viết lại.
- **Chỉ viết câu hỏi cuối:** mục "Câu hỏi cuối".
- **Lên mạch mùa:** theo [mạch mùa](references/mach-mua.md).

Mỗi lần chờ người dùng, ghi rõ đang chờ duyệt gì, và làm tiếp mọi việc không phụ thuộc vào câu trả lời đó.

## 0. Đọc trước

- [Luật chung cho mọi khâu](references/luat-chung-moi-khau.md): file khoá của tập, sổ tệp duyệt, tự kiểm trước khi gửi, không đứng chờ. Tập đã có file khoá và sổ tệp duyệt thì đọc hai file đó trước.
- Hồ sơ series người dùng chỉ định (mặc định file khớp `ho-so-series*.md`) và sổ manh mối chung cạnh nó. Thiếu hồ sơ thì làm tiếp với dữ kiện đã có và ghi rõ phần chưa đối chiếu.
- [Thế giới truyện](references/the-gioi-mien-bac.md) (nhà của Xôi, sáu luật của thế giới hành tinh, xưng hô) và [luật sửa giọng](references/luat-sua-giong.md).
- [Mạch mùa](references/mach-mua.md): bản đồ hành tinh đã tới, kiểu lời giải đã dùng, kho mầm truyện.

Số và tên mới (tuổi, số năm, tên người, tên hành tinh) phải khớp danh sách đã dùng trong hồ sơ. Quay lại một hành tinh cũ thì mọi thứ đã kể về nó phải còn đúng.

## 1. Tra ký ức

Theo [tra ký ức](references/tra-ky-uc.md). Làm trước khi nghĩ lời giải, cho mọi hành tinh. Kết quả là file `ky-uc-tra-cuu.md` trong thư mục của hành tinh: chi tiết nào nhiều nguồn cùng kể, chi tiết nào chỉ một hai nguồn, âm thanh của ký ức, phần nào là hư cấu của mình, và các mầm truyện nhặt được. Chi tiết không có nguồn thì không dùng làm ký ức.

Người dùng (18/12/2026): "bạn tra càng nhiều bạn càng có nhiều cốt truyện." Mầm truyện nhặt được chép vào kho mầm ở [mạch mùa](references/mach-mua.md).

## 2. Kiểm cái lệ của hành tinh

Đạt khi "có" cả bảy câu, mỗi câu ghi một chi tiết cụ thể:

1. Nói được trong một câu, đứa trẻ nghe là hiểu.
2. Thấy được trên người hoặc trên sân, không cần giải thích.
3. Có cái giá: một con số hoặc mốc giờ, và có người mất thứ không lấy lại được nếu sai lệ (lỡ đoạn kết bộ phim cả năm mới chiếu). Cái giá là chuyện đời thường, không phải phép lạ hay tai hoạ bịa ra. Hình phạt gỡ lại được (bị ra ngồi riêng, bị mắng) là màu sắc, chưa phải cái giá.
4. Cảnh đầu của đời sống dưới lệ đặt ra câu hỏi "lỡ sai thì sao?": chỉ ra được câu hoặc hình nào làm việc đó.
5. Lệ do một người hoặc một nhà đặt, nói được ai đặt, từ bao giờ, và vì sao người khác chịu theo.
6. Cả hành tinh sống bình thường; phần đông hàng xóm theo lệ vì quen mà không rõ lý do, mỗi người đoán một kiểu, và có lý do hợp lý cho việc họ không hỏi (lệ có từ lâu, người đặt lệ đáng nể, hỏi thì bị gạt đi). Người đặt lệ và người được lệ che chở thì biết. Trong tập phải có một câu hoặc hình cho thấy chính người ở đó cũng thấy cái lệ là lạ; thiếu nó người xem sẽ nghĩ "hành tinh nó thế" và hết tò mò.
7. Tên hành tinh gọi tên ký ức ("Một Cái Tivi"), không lộ bí mật.

Thêm một phép đối chứng: nếu không ai theo lệ thì đúng chuyện gì xảy ra, với ai? Trả lời được bằng một câu có nhân quả vật lý thì lệ có lý do thật.

Thiếu câu nào thì chỉnh ý tưởng rồi kiểm lại, tối đa hai lần. Vẫn thiếu thì trình người dùng câu còn thiếu và đề nghị đổi lệ hoặc đổi hành tinh.

## 3. Chọn lời giải

Theo [chọn lời giải](references/chon-loi-giai.md): 3 hướng, mỗi hướng 3 câu, lọc theo danh sách loại, người dùng chọn. Hướng không được chọn ghi là dự phòng. Đây là bước rẻ nhất để cứu một tập: đổi ý tưởng tốn vài dòng, sửa một bản đã thu giọng tốn cả ngày.

## 4. Dàn khung và khoá đáp án

Dàn theo [khung tập](references/khung-tap.md). Trước khi viết, ghi vào file `dap_an.md` của tập (không gửi AI ở lượt đoán mù):

- **Câu hỏi của tập:** câu hỏi mà phần mở hứa trả lời.
- **Đáp án chính** và các cách diễn đạt tương đương; **bất ngờ phụ** nếu có.
- **Ai đặt lệ, từ bao giờ, vì sao mọi người theo.**
- **Nhịp sớm nhất** người xem được phép nối ra đáp án chính.
- **Điểm cắt đoán mù:** ghi đúng câu hoặc dòng hình cuối cùng của đoạn trích, luôn nằm trước nhịp sớm nhất ở trên.
- **Nghi phạm giả:** lời đoán sai của hàng xóm hoặc của chính Xôi, trông như lời giải nhưng không phải.
- **Mắt xích thiết yếu** của lời giải và của cách gỡ, mỗi mắt xích ghi nó thuộc loại nào: ký ức có nguồn, cơ chế ngoài đời đã kiểm, hay hư cấu của tập (tập Một Cái Tivi: cột ăng-ten dựng ở cổng; gió làm cột lệch nên phải có người giữ; từ cổng nhìn dọc lối thấy được màn hình; ngồi vào lối là che mắt người giữ cột; Xôi 68 cân ghì được cột).
- **Phép bỏ tật** và **cái giá Xôi trả.**

Lập sổ manh mối nháp của tập theo [sổ manh mối](references/so-manh-moi.md). Chỉ bước 11 mới chép vào sổ chung.

## 5. Viết nháp

**Độ dài** đặt theo giây, không theo số chữ: cả tập (kể cả thẻ kết) phải dưới 3:00, là giới hạn của YouTube Shorts; vượt là rơi khỏi luồng Shorts. Nhắm 2:20 đến 2:50 và coi 2:55 đo trên bản dựng thật là trần cứng, để còn chỗ cho khoảng lặng, tiếng động và thẻ kết. Người dùng (18/12/2026): "2:50 chả sao cả", và số đo các kênh cùng thể loại cũng dài 132 đến 175 giây. Tính lại tổng giây sau bước 7, sau lượt chỉnh nhỏ, và sau khi có giọng thật. Ngân sách chữ tính bằng một trong hai cách, và ghi rõ đang dùng cách nào. Cách 1, khi đã có số đo cả bài của đúng dàn giọng sẽ dùng: số tiếng = số giây dành cho lời dẫn đã ghép × tốc độ cả bài. Tốc độ cả bài đã gồm khoảng nghỉ giữa các lượt lời, nên không nhân thêm hệ số nào; chỉ trừ riêng số giây của những thứ chưa nằm trong phép đo (nhạc hiệu, thẻ kết, quãng chỉ có hình). Cách 2, khi chỉ có tốc độ đọc thuần của một giọng: số tiếng = số giây lời đọc × tốc độ đọc thuần × 0,82 đến 0,88. Số đo cả bài của tập Một Cái Tivi với dàn giọng người dùng chọn (18/12/2026): 575 tiếng ra 155,8 giây lời dẫn đã ghép, tức 3,69 tiếng mỗi giây. Đây là một tập; đổi giọng hoặc đổi tỉ lệ thoại thì đo lại. Số tiếng đếm bằng `python3 scripts/kiem_loi.py dem <file>` và ghi kèm quy ước đếm mà mã in ra; không đếm tay (kịch bản tập 1 từng được ghi 573 tiếng theo một cách đếm tay không dựng lại được, mã đếm ra 575). Không tăng tốc giọng để chữa dài, và không viết dày chữ hơn để đuổi theo tốc độ đọc của kênh khác: thứ cần giữ là mật độ sự kiện, cứ khoảng 10 giây có một việc mới, một tiếng cười hoặc một hình mới. Vượt ngân sách thì cắt câu giải thích trước; không cắt manh mối, câu cài hay miếng hài.

**Câu chữ**

- Câu trung bình 7 đến 12 tiếng, mỗi câu một hình. Đoạn căng câu ngắn dồn, đoạn kết câu mềm và dài hơn, để giọng AI không đọc đều đều.
- Dấu câu là chỉ dẫn cho giọng máy: máy nhìn dấu câu để biết chỗ ngừng, câu dài không dấu thì máy đọc một hơi (người dùng, 18/12/2026: "nếu câu dài thì AI sẽ đọc một hơi dài như đọc rap"; "câu ngắn thì AI nhấn nhá dễ hơn"). Luật đặt ra từ lời đó (con số 12 là của bên kiểm duyệt, không phải của người dùng): trong một lượt lời, giữa hai dấu ngắt không quá 12 tiếng. Dấu ngắt là `. , ? ! ; …` và chỗ hết lượt lời; dấu hai chấm không tính. Kiểm bằng `python3 scripts/kiem_loi.py dem <kịch bản>`, chạy sau bước 5, chạy lại sau bước 7 (sửa giọng có thể nối câu lại thành dài) và trên đúng bản đem trình. Luật này giới hạn một cụm đọc liền; nó không mâu thuẫn với độ dài câu trung bình ở dòng trên.
- Phần kể xưng "tôi", thoại xưng theo vai. Mỗi nhân vật phải nhận ra được chỉ qua câu thoại.
- Mỗi lượt lời có đúng một người nói, và kịch bản ghi rõ là ai. Lời kể không cần nhãn: dòng không có nhãn là Xôi kể. Lời một nhân vật nói bằng giọng riêng thì mở đầu bằng nhãn vai ("Bà Thơm: ..."). Câu dạng "Bố gật gù: vậy là còn ổn." phải quyết ngay trong kịch bản: Xôi kể trọn câu, hay Xôi kể "Bố gật gù:" rồi một dòng mới có nhãn "Bố:". Một câu đứng ngay sau đoạn thoại mà là Xôi kể tiếp ("Ba năm anh xem phim từ cổng.") thì xuống đoạn mới, để không ai gán nhầm cho nhân vật vừa nói. Tập Một Cái Tivi bỏ sót việc này ở câu khép, tới lúc thu mới quyết; người dùng duyệt bản giọng bố nói câu khép.
- Xôi kể bằng giọng hoạt bát, tinh nghịch, và lèo nhèo: hỏi tới cùng, bị gạt đi vẫn hỏi tiếp. Cậu là đứa đi hết hành tinh này tới hành tinh khác vì tò mò, không phải người dẫn chuyện hiền lành.
- Tên nhân vật dễ đọc, quen tai với làng quê miền Bắc (bà Thơm, anh Lâm, cu Tí). Tên nào giọng máy dễ đọc trệch hoặc người nghe phải hỏi lại thì đổi.
- Câu nào người đọc phải hỏi lại "ý là sao" thì viết lại cho rõ, không để người xem tự đoán nghĩa.
- Viết cho giọng AI đọc: mốc giờ viết bằng chữ, không ngoặc đơn hay gạch ngang dài trong lời đọc, tránh hai con số đứng sát nhau. Không để giọng đọc tiếng tượng thanh ("keng", "rầm"): ghi tiếng động thật ở dòng [SFX]. Chữ viết hoa không làm giọng AI nhấn, muốn nhấn thì đổi câu.

**Nội dung**

- Trước nhịp rắc rối: ít nhất 2 cảnh hài có thật trong ký ức đã tra, nhìn thấy được trên hình. Không hài kiểu hoạt hình phi lý.
- Chi tiết nào cũng phải có việc: làm cười hoặc dựng không gian ngay tại cảnh, là manh mối được trả trong tập, hoặc là mầm tập sau đã ghi trong bảng mạch mùa. Không có việc thì cắt.
- Phần mở không báo trước nguồn gốc bí ẩn và không hỏi trỏ thẳng vào lời giải.
- Mọi vật dùng ở cao trào hoặc lời giải, và mọi mắt xích thiết yếu, phải xuất hiện trên hình hoặc lời trước lúc dùng.
- Mọi người ở nhà được nhắc tên hoặc xuất hiện để khép tập phải có lý do đã cài trước đó; nếu tập khép bằng một câu nói thì người nói câu ấy cũng vậy (cái ổn áp bố sửa là lý do Xôi tới hành tinh, nên bố nói câu khép). Tập vẫn được khép bằng một hình ảnh lặng. Kiểm: ghi dòng cài và dòng dùng của từng người.
- **Vật và trạng thái đổi thì phải thấy lúc đổi.** Khi một vật, một chỗ ngồi hay một trạng thái đã kể ra về sau khác đi, và người xem không tự suy ra được vì sao, thì phải có lời hoặc một dòng [HÌNH] cho thấy lúc đổi: vật mới từ đâu ra, vật cũ đi đâu. Tập Một Cái Tivi kể trẻ con đặt gạch xí chỗ từ chiều, rồi tối cả sân ngồi ghế; người dùng hỏi ngay "đặt gạch để xí chỗ, xong đoạn mọi người sẽ ngồi ghế à?". Lời chỉ có "Rồi người lớn đến, gạt hết gạch đi." và hình chỉ có một bàn chân gạt gạch: không ai thấy ghế từ đâu ra. Cách bù giữ nguyên lời đã duyệt: dòng [HÌNH] cho thấy người lớn xách ghế đẩu vào sân, gạt hàng gạch ra mép rồi đặt ghế xuống. Hình bù phải khớp từng chữ của lời: lời nói "gạt hết gạch" thì hình không được còn đứa trẻ nào ngồi trên gạch. Kiểm: lập bảng "trước, lúc đổi, sau" cho từng vật và chỗ ngồi được kể, soát kỹ các chữ "hết", "tất cả", "chỉ", "vẫn còn".
- Được nhắc tên nhân vật truyện cổ hay bộ phim cả thế hệ cùng xem để gợi ký ức ("thầy trò Đường Tăng"), với giới hạn: chỉ nhắc tên trong lời; hình trên màn chỉ là bóng dáng chung, không vẽ giống diễn viên, không dùng hình hay nhạc của bộ phim. Không nêu tên đài, tên hãng, tên người dẫn chương trình thật.

**Cài cắm** (người dùng, 18/12/2026: "kịch bản nên cài cắm những miếng hài vào cho đỡ chán và những phép ẩn dụ, nhiều nghĩa nhưng dễ hiểu người nghe có thể đoán được")

Mỗi tập tìm chỗ cho kiểu 1 và kiểu 2, và thử một chỗ cho kiểu 3. Đây là thứ phải đi tìm, không phải chỉ tiêu phải đủ: kiểu nào không có chỗ tự nhiên thì ghi "chưa có" khi trình, không cài gượng cho đủ số.

1. **Câu đùa cài rồi trả.** Một câu buồn cười ở nửa đầu được trả lại ở nửa sau bằng một nghĩa mới. "Chắc người tôi chắn sóng" được trả ở cổng: "Hoá ra tôi không chắn sóng. Tôi chắn mắt anh Lâm." Câu trả gọi lại chữ khoá của câu cài ("chắn", "im") để người nghe nhận ra, không cần lặp nguyên câu.
2. **Câu hai nghĩa dễ đoán.** Người nghe tự nối được, lời không giải thích. "Chả biết thầy trò Đường Tăng đã lấy được kinh chưa", rồi cả sân quay ra cổng hô "Được rồi!" (vừa trả lời câu hỏi "được chưa" của người xoay ăng-ten, vừa như trả lời Xôi).
3. **Chơi chữ trả bằng hình.** Khi một chữ trong lời có hai nghĩa, để hình diễn nghĩa thứ hai và lời im lặng. Ghi ở dòng [HÌNH] kèm chú "chơi chữ bằng hình, lời không nhắc". Miếng này chỉ có trên hình nên người xem lần đầu có thể lỡ; vì vậy nó không được gánh manh mối hay cảm xúc chính.

Một miếng cài gượng thì bỏ: nếu câu trả phải bẻ văn mới chèn được ("Củ khoai mua tôi im vẫn nằm trong túi" bị cả hai AI chê là văn dịch), cắt câu đó và giữ chỗ trả tự nhiên hơn. Cơ chế cài cắm học từ các kênh khác được, câu chữ thì không chép.

**Dòng [HÌNH] và [SFX]** đặt ở ít nhất 4 chỗ: giây 0 đến 3 (hình động và một âm đặc trưng của ký ức); mỗi cảnh hài (một khung hình cụ thể); ít nhất một manh mối chỉ có trên hình ở nửa đầu, lời không đọc; nhịp lật (đổi nhịp âm thanh hoặc góc hình rõ). Ngoài bốn chỗ bắt buộc đó, mỗi đoạn lời nên có một dòng [HÌNH], viết theo đúng thứ tự lời đọc. Dòng [HÌNH] chỉ tả điều người xem sẽ thấy; không thêm lời diễn giải mà hình không cho thấy: bản 3 của tập Một Cái Tivi bị đoán trúng ở cả ba phiên vì một dòng tả màn hình nhiễu "như có ai đang dò". Ghi chú cho người dựng thì để trong ngoặc và đánh dấu là hậu trường.

**Cuối kịch bản** ghi "Chữ trên màn hình" (giây đầu 5 đến 8 chữ nêu cú phá lệ, nhãn "Tập N · Hành tinh ...", "Truyện hư cấu." ở góc, câu hỏi cuối), "Ghi chú đọc" (số dễ đọc sai, từ mượn, chỗ nghỉ ở cao trào), "Vai và giọng" (mọi vai có lượt lời: Xôi kể, từng nhân vật nói bằng giọng riêng kể cả vai chỉ có một câu, và tiếng đám đông có chữ; ghi luôn câu hỏi cuối có được đọc thành lời hay không) và "Đạo cụ" (đồ vật thời xưa chạy thế nào ngoài đời, để khâu vẽ không vẽ sai).

Sau khi kịch bản được duyệt, thứ tự là: ghi lời duyệt vào file khoá và sổ tệp duyệt, lập bảng diễn, rồi làm **bản lời thu** theo [bản lời thu](references/ban-loi-thu.md). Bản lời thu giữ nguyên chữ, thứ tự và người nói; chỉ dấu câu được khác, và chỉ khi không đổi nghĩa.

Mẫu: [tập Một Cái Tivi kèm chú thích](references/vi-du-mot-cai-tivi.md). Kịch bản trong mẫu là bản người dùng đã duyệt, viết trước các luật dấu câu, nhãn vai và vật đổi; phần "Bổ sung theo luật sau ngày duyệt" ở cuối mẫu cho thấy nó phải thêm gì để đạt luật hiện giờ.

## 6. Soát logic (ChatGPT, 1 lượt)

Dùng [prompt soát logic](references/prompt-soat-logic.md). Claude chốt nhãn theo [bảng xếp loại](references/phep-thu.md#4-xếp-loại-lỗi-dùng-chung-cho-mọi-prompt). Sửa mọi lỗi CHẶN; lỗi NÊN SỬA thì sửa hoặc ghi lý do bỏ. Claude tự đối chiếu từng lỗi CHẶN trên bản đã sửa và các nhịp phụ thuộc. Lỗi nào sửa làm đổi manh mối hay phần mở thì ghi lại để bước 8 thử trên bản mới.

## 7. Sửa giọng Hà Nội

Giữ bản đã qua bước 6 làm mốc. Gọi skill "viet-nhu-nguoi" ở chế độ sửa bản nháp nếu gọi được, kèm bối cảnh đọc và [luật sửa giọng](references/luat-sua-giong.md). Chưa gọi được thì soát theo danh sách trong file đó và ghi rõ đã soát thủ công khi trình người dùng (tập Một Cái Tivi được soát thủ công).

Sửa xong, đối chiếu từng cảnh với bản mốc: tên, số, mốc giờ, thứ tự sự việc, người nói, ai biết gì khi nào, manh mối, lời hứa mở đầu, điều kiện của lệ. Dữ kiện nào bị đổi, mất hay thêm thì khôi phục đoạn ngắn nhất giữ đúng nghĩa gốc.

## 8. Phép thử

Theo [phép thử](references/phep-thu.md). Luồng cơ bản:

1. Đoán mù: Gemini, ba phiên mới, chỉ đọc đoạn trích, cùng [prompt đoán](references/prompt-doan-twist.md). Thêm một phiên ChatGPT mới chưa từng thấy tập, cùng prompt, ghi riêng làm đối chứng.
2. ChatGPT, kiểm bản đầy đủ, hai lượt ở hai phiên mới: lượt hiểu truyện (chỉ kịch bản, hai câu hỏi), rồi lượt mắt xích (kịch bản kèm danh sách mắt xích).
3. Gemini, phiên mới khác các phiên đoán: [prompt khán giả](references/prompt-khan-gia.md).

Kết luận theo ngưỡng trong file phép thử.

## 9. Luật dừng

- Mỗi vòng sửa ghi: tên bản, lỗi cần đóng, các nhịp phụ thuộc đoạn sửa, phép thử nào mất hiệu lực. Chỉ chạy lại phép thử mất hiệu lực:

| Đã đổi | Chạy lại |
|---|---|
| Bất cứ thứ gì người xem nhận được trước một điểm cắt: lời, hình, âm thanh, chữ trên màn hình, thứ tự cảnh, hoặc chính điểm cắt | Đoán mù lại ở đúng điểm cắt có đầu vào thay đổi, phiên mới |
| Mắt xích hay nhân quả | Kiểm bản đầy đủ |
| Câu chữ thuần giọng | Soát lại đoạn đó và các nhịp phụ thuộc |

- Ngân sách cho một hướng truyện, tính cho toàn bộ quá trình sau bước 8 kể cả lỗi lộ ra ở lượt soát chốt: tối đa 2 vòng sửa lỗi CHẶN và đúng một lượt chỉnh nhỏ. Lượt chỉnh nhỏ là lượt chỉ sửa lỗi NÊN SỬA và ý của người dùng, không đổi đáp án, mắt xích hay thứ tự manh mối; đổi các thứ đó thì tính là một vòng sửa CHẶN. Chỉ mở ngân sách mới khi người dùng đồng ý đổi hướng hoặc đổi lệ, hoặc khi chính người dùng yêu cầu sửa thêm.
- Bản nào đem trình cũng qua một lượt **soát chốt** trên đúng bản đó, dù có lượt chỉnh nhỏ hay không: ChatGPT soát logic, Gemini mắt khán giả, và đoán mù lại theo bảng trên.
- Trạng thái chỉ chốt sau lượt soát chốt, là một trong ba: **Đủ điều kiện trình duyệt** (0 lỗi CHẶN, mọi phép thử còn hiệu lực trên đúng bản đem trình), **Còn lỗi CHẶN**, **Thiếu kết quả kiểm** (bản đã đổi sau lượt soát cuối, thiếu một phép thử, hoặc `kiem_loi.py dem` chưa chạy hay chưa đạt trên đúng bản đó). Bản mang trạng thái Thiếu kết quả kiểm vẫn được gửi để xin ý người dùng, nhưng phải gọi đúng tên trạng thái. Mỗi lần cắt cho gọn là một lần dễ cắt nhầm mắt xích: ở tập Một Cái Tivi, lượt cắt cho gọn đã làm mất câu "chưa xem trọn một tập nào" và soát chốt bắt được.
- Bản đem trình mà chưa qua soát chốt thì nói rõ là chưa, và chỗ nào đổi sau lượt soát cuối (bản 8 của tập Một Cái Tivi được duyệt ở đúng trạng thái này).
- Còn lỗi CHẶN: không vá tiếp; trình người dùng lỗi còn lại. Có hướng dự phòng còn đạt thì đề nghị dùng nó; không thì đề nghị quay lại bước 3 hoặc sửa cái lệ.
- Hai AI bất đồng: Claude đối chiếu câu chữ và thứ tự thông tin người xem nhận, ghi theo bên nào và vì sao.

## 10. Trình người dùng

Kịch bản, file đáp án, ghi chú tra ký ức (phần nào có nguồn, phần nào hư cấu), kết quả phép thử (phiên nào đoán gì, dựa vào câu nào), kết quả `kiem_loi.py dem` trên đúng bản đem trình (tổng số tiếng, các cụm quá 12 tiếng nếu còn), bảng "trước, lúc đổi, sau" của các vật được kể, lỗi đã sửa, lỗi bỏ qua kèm lý do, trạng thái ở bước 9, AI nào làm phần nào. Kèm một dòng trả lời thẳng: bản này đã được hai bên soát chốt hay chưa. Những việc skill yêu cầu mà chưa làm (soát giọng bằng công cụ, người thật nghe thử) ghi "chưa làm", không bỏ qua trong im lặng. Người dùng có tiếng nói cuối.

**Nhận diện bản gửi duyệt.** Mỗi bản kịch bản gửi người dùng mang một mã riêng (loại L) ngay trong tên file và trong tin nhắn, và được ghi vào sổ tệp duyệt của tập trước khi gửi, theo [luật chung](references/luat-chung-moi-khau.md) mục 2. Với kịch bản, cột "cách làm ra" ghi số tiếng kèm quy ước đếm, cột "trạng thái kiểm" ghi trạng thái ở bước 9. File đã gửi thì không sửa đè và không đổi tên; sửa một dấu phẩy cũng thành bản mới, mã mới. Khi người dùng nói "duyệt bản này", xác định đúng một bản từ mã, từ liên kết họ bấm hoặc từ tin họ đang trả lời, rồi trả lời lại bằng mã; có hai bản cùng khớp thì hỏi lại bằng mã trước khi ghi. Người dùng (18/12/2026): "bạn phải có cách nhận diện file gửi tôi duyệt một cách logic và chính xác".

Ý của người dùng về kịch bản là đề xuất để cân nhắc có lý do: đồng ý thì nói vì sao, không đồng ý thì nói bằng chứng. Việc cân nhắc làm trước khi chốt. Chốt rồi thì làm đúng như đã chốt; người dùng đổi ý thì ghi dòng cũ hết hiệu lực và thêm dòng mới trong file khoá. Khi ý đó sửa đúng một chỗ yếu, ghi lại thành luật ở "Nhật ký sửa skill".

## 11. Chốt dữ kiện và học từ khán giả

- Người dùng duyệt: chép nguyên văn lời duyệt, kèm giờ và mã bản, vào mục A của file khoá của tập và vào cột trạng thái duyệt của sổ, theo [luật chung](references/luat-chung-moi-khau.md) mục 1 và 2. Những chỗ người viết tự quyết mà người dùng chưa chốt (như ai nói câu khép khi kịch bản để ngỏ) ghi vào mục B, không ghi lẫn vào mục A. Các khâu sau làm đúng từng dòng mục A; dòng mục B thì nhắc lại cho người dùng khi gửi sản phẩm. Người dùng (18/12/2026): "tôi có chốt phương án bạn cũng tự làm một kiểu khác". Trong quá trình viết, người dùng chốt gì (âm thanh ở bước 1, hướng lời giải ở bước 3) thì cũng ghi vào file khoá ngay lúc đó.
- Sau đó liệt kê dữ kiện mới (hành tinh, nhân vật, số, trò đùa, manh mối treo, kiểu lời giải), chờ đồng ý rồi chép vào hồ sơ, sổ chung và bảng mạch mùa (trạng thái Nháp, Đã duyệt, Đã đăng).
- Sau khi đăng: [vòng học khán giả](references/vong-hoc-khan-gia.md).

## Câu hỏi cuối

Tập khép lại ở nhà, nhưng không có nghi thức khép cố định: mỗi tập khép bằng thứ trả đúng sợi dây đã cài của riêng tập đó (một câu đùa được trả, một món đồ mang về, một câu của người nhà, một hình ảnh lặng). Hai tập liền nhau không khép cùng một kiểu. Người dùng quyết 18/12/2026: "không phải cần đồng nhất tập nào cũng khép như nhau", và bỏ dòng bút đỏ của mẹ. Câu hỏi hiện bằng chữ ở 2 giây cuối, tối đa 10 chữ, và ở bình luận ghim. Được đọc thành lời sau câu khép nếu còn ngân sách, tối đa 15 tiếng.

- Hỏi một ký ức thật, phổ quát, nối với chi tiết đắt nhất của tập, để người xem kể chuyện nhà mình. Người xem trả lời ngay được bằng 2 đến 5 chữ: gọi tên một người, kể một câu.
- Tránh dạng Có/Không; nếu lỡ là Có/Không thì thêm câu nhắc ("Là ai?"). Tránh câu chọn A hay B mà người xem đã biết đáp án. Không hỏi chuyện mất mát cá nhân.
- Dạng hai phe về một nhân vật ("đáng trách hay đáng thương hơn?") đang là dạng thử: Gemini thấy nó có mùi bài học khi đứng cuối tập. Chỉ dùng khi câu nói rõ hành động nguy hiểm là sai, và ghi vào bảng theo dõi để so số bình luận với dạng ký ức.
- Ví dụ: "Nhà bạn ai là người xoay ăng-ten?", "Hồi nhỏ, ông bà hay ru bạn bằng câu gì?".

## Không bao giờ

- Chép truyện, câu chữ, nhân vật, kiểu hình hay giọng của kênh khác. Học cơ chế, viết chuyện của mình.
- Dùng "làng tôi" hay "thị trấn này" làm câu định vị của series (đã là dấu hiệu nhận diện của kênh khác). Câu mở đi từ hành tinh.
- Mượn tên, hình ảnh hay cách gọi của vũ trụ phim nước ngoài cho thế giới hành tinh.
- Dùng tên thật, trường học, địa chỉ hay đời tư của người thật; nêu tên thật của thành phố, đài, hãng; gắn truyện vào một thảm hoạ có thật kèm năm cụ thể.
- Dùng tiếng, hình hay chuỗi nốt của nhạc hiệu thật của một đài. Âm thanh gợi nhớ thì làm mới, cùng chất, khác giai điệu.
- Bịa một "ký ức" không có nguồn rồi kể như chuyện ai cũng từng sống.
- Kết bằng bài học, câu triết lý, "và đó là lý do...", xin theo dõi hay "hẹn phần 2". Được phép một câu móc trong truyện nếu tập sau có chỗ trả.
- Thêm câu MC nói thẳng người xem ("Bạn đoán xem.", "Khoan, còn nữa.").
- Hỏi AI "bản này sẵn sàng chưa" hay dùng điểm 1 đến 10 để quyết duyệt.

## Đã chốt với người dùng

- **Xôi kể xưng "tôi"** (16/12/2026). Thoại xưng theo vai. Không đổi sang "em" hay "mình".
- **Thế giới hành tinh ký ức** (18/12/2026): bỏ chuyện Chung cư Ánh Sáng và 13 điều nội quy; giữ Xôi và kiểu "một cái lệ lạ, lời giải là chuyện người thật". Nhà của Xôi ở quê, gần cái chợ, có bà nội, mẹ, bố (dáng người bình thường, thợ sửa máy tính) và một em trai sẽ xuất hiện sau.
- **Câu mở đi thẳng từ hành tinh, nhà là nơi khép tập** (18/12/2026): "hợp lý, như vậy chúng ta đang có cái chất riêng rồi."
- **Tra ký ức kỹ trước khi viết, không bịa** (18/12/2026).
- **Cài cắm miếng hài và câu nhiều nghĩa dễ đoán; trần độ dài dưới 3 phút** (18/12/2026).
- **Chỉ chuyện cũ bị bỏ, luật làm việc và kiểm duyệt thì giữ** (18/12/2026): muốn đổi một luật thì trao đổi với người dùng trước.
- **Dấu câu đầy đủ, câu ngắn, để giọng máy ngắt đúng** (18/12/2026, mẹo của người dùng; ngưỡng 12 tiếng là số bên kiểm duyệt đặt).
- **Mỗi file gửi duyệt có mã nhận diện; điều đã chốt thì làm đúng, ghi trong file khoá của tập** (18/12/2026).
- **Khâu nào cũng phải chỉn chu như khâu hình** (18/12/2026): "khâu nào cũng cần sự chỉn chu chứ không phải mỗi khâu hình ảnh."
- **Lời dẫn tập Một Cái Tivi đã duyệt** (18/12/2026, tệp mã T1-G-10: "bản T1-G-10 quá suất xắc, duyệt luôn"), câu khép do giọng bố nói.
- **Skill riêng cho khâu giọng** (18/12/2026, "tôi đồng ý"): cách thử giọng, thu và ghép nằm ở skill `xoi-giong`; skill này chỉ giữ phần viết chữ và bàn giao bản lời thu.

Thay đổi quy trình ở bản 18/12 do bên kiểm duyệt đề xuất sau phản biện của ChatGPT và Gemini, đã báo người dùng, chưa được người dùng duyệt riêng từng điểm: đoán mù ba phiên Gemini cộng một phiên ChatGPT đối chứng; lượt chỉnh nhỏ và soát chốt; bảy câu kiểm cái lệ; ngưỡng nguồn của bảng A; ngưỡng 12 tiếng giữa hai dấu ngắt; cách chia mục A và mục B của file khoá; các trường của sổ tệp duyệt. Người dùng phản đối điểm nào thì sửa điểm đó. (Đề xuất khép mọi tập bằng cuốn vở đã bị thay bằng quyết định của người dùng: mỗi tập khép một kiểu.)

Lịch sử (không còn dùng, giữ để khỏi lặp lại câu hỏi): tờ điều 13 bị xé, dòng "Đã kiểm chứng", màu đỏ chỉ dành cho bút của mẹ, chữ in trên tờ nội quy, nhãn "Điều số X". Tất cả thuộc chuyện chung cư.

## Nhật ký sửa skill

- 15/12/2026: bản đầu. Khung ghép, sổ manh mối, review logic, viet-nhu-nguoi kèm luật cấm, câu hỏi gợi ký ức (thắng 3 trên 3 truyện với cả hai giám khảo ở vòng thử mù 4). Chuyển giọng Bắc; ngân sách chữ theo tốc độ đo của giọng Minh Khôi.
- 16/12/2026: người dùng chốt xưng "tôi". Thay chấm điểm bằng phép thử và luật dừng; thêm bước chọn lời giải, khoá đáp án, mạch mùa, thế giới miền Bắc, vòng học khán giả, ba file prompt cho ChatGPT và Gemini. Nguồn: phép đoán mù trên tập điều 9 (cả hai AI đoán trúng lời giải từ nửa đầu), phản biện của ChatGPT về quy trình và của Gemini về khán giả.
- 18/12/2026: đổi sang thế giới hành tinh ký ức sau khi người dùng duyệt kịch bản tập Một Cái Tivi. Thêm bước tra ký ức (cả âm thanh), bảy câu kiểm cái lệ, sáu luật thế giới, tiêu chí "nhà tôi cũng thế", ba kiểu cài cắm, nét hoạt bát của Xôi, luật đặt tên. Đoán mù thành ba phiên Gemini với ngưỡng 2 trên 3 và một phiên ChatGPT đối chứng; thêm lượt chỉnh nhỏ và soát chốt bản đem trình; trần độ dài dưới 3:00; gọi thẳng agy.exe và kiểm câu trả lời có nhắc lại câu hỏi. Mẫu đổi sang tập Một Cái Tivi. Nguồn: năm lượt thử trên tập ấy (đoán mù 1/3, 3/3, 0/3, 1/3, 0/3), các lời người dùng ngày 18/12, bóc tách cơ chế của hai kênh cùng thể loại. Bản này đã qua một lượt phản biện của ChatGPT (11 lỗi chặn về quy trình) và Gemini (6 lỗi chặn về người viết và prompt); các lỗi chặn đã sửa, trừ hai chỗ không theo Gemini có ghi lý do ở phep-thu.md. Phần hình (cột chữ kích, góc máy, cỡ cảnh) sẽ ghi ở đợt sau, khi cách dựng được chốt.
- 18/12/2026, buổi tối, sau khi thu xong lời dẫn tập Một Cái Tivi: thêm luật dấu câu cho giọng máy (không quá 12 tiếng liền không dấu), ghi người nói cho từng câu và mục "Vai và giọng", luật vật thay vật phải thấy lúc đổi, mã nhận diện cho bản gửi duyệt, file khoá của tập, số đo độ dài thật của dàn giọng mới, file bản lời thu. Sửa một dòng còn sót từ kiểu khép bằng bút đỏ của mẹ. Nguồn: các lần người dùng bắt lỗi trong ngày ở khâu giọng và khâu gửi duyệt.

Nguồn ý tưởng: nhịp đo của [In This Town story skill](https://github.com/viewgum/in-this-town-story-skill) (CC BY 4.0); sổ cài và trả, chốt dữ kiện từ webnovel-writer và graphify-novel (chỉ mượn ý); sửa giọng bằng [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) (MIT).
- 18/12/2026, sau phản biện bản nháp buổi tối (ChatGPT soát logic, kết luận "chưa nên đưa bản nháp này vào dùng chính thức"; Gemini soát độ đủ theo mười lần người dùng bắt lỗi): sửa công thức ngân sách chữ trừ khoảng nghỉ hai lần; thêm mã `scripts/kiem_loi.py` để đếm tiếng, tìm cụm quá 12 tiếng và so chữ với bản lời thu (thử trên tập 1: đếm ra 575 tiếng, bắt đúng bốn cụm mà khâu giọng đã phải thêm dấu phẩy); định nghĩa lượt lời, bảng diễn và ba lớp chữ; sửa ví dụ gạch và ghế cho khớp chữ "hết"; đưa file khoá, sổ tệp duyệt, tự kiểm và luật không đứng chờ ra file luật chung dùng cho mọi khâu; thêm phép kiểm vật đổi vào prompt soát logic và danh sách kiểm; chuyển phần kỹ thuật giọng sang skill `xoi-giong`.
