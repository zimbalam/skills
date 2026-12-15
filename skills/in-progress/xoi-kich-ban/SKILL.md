---
name: xoi-kich-ban
description: Viết, sửa hoặc kiểm kịch bản một tập "Xôi Lèo Nhèo" (series TikTok và YouTube Shorts tiếng Việt về 13 điều nội quy Chung cư Ánh Sáng, người kể Xôi Thịt 15 tuổi, giọng Hà Nội). Dùng khi người dùng nói "viết tập mới", "kịch bản Xôi", "điều số ...", nhờ chọn ý tưởng cho một điều luật, thử twist, soát kịch bản, viết câu hỏi cuối, hoặc lên mạch mùa.
---

# Kịch bản Xôi Lèo Nhèo

Mỗi tập kể một điều nội quy nghe rợn. Lời giải là chuyện người thật, không có ma, không có phép lạ, không có người lạ tới giải giùm. Xôi tự gỡ nút bằng chính tật của mình. Tông: buồn cười trước, căng ở giữa, cảm động ở cuối.

Quy trình này quyết bằng phép thử có căn cứ, không bằng điểm 1 đến 10: cùng một bản, hai lần chấm lệch tới 1 điểm, và 7 trên 7 lần hỏi "sẵn sàng chưa" đều nhận "chưa".

## Phân vai

| Ai | Việc |
|---|---|
| Claude | Chủ biên: chọn hướng, dàn khung, viết, sửa, chốt nhãn lỗi, quyết khi hai AI bất đồng, giữ hồ sơ. |
| ChatGPT (Codex CLI) | Soát logic; một lượt đoán mù; một lượt kiểm mắt xích trên bản đầy đủ. |
| Gemini (agy CLI) | Soát khán giả (hook, hài, nhịp, giọng Hà Nội, đóng tập) kèm kiểm mắt xích; một lượt đoán mù. |
| Người dùng | Duyệt hướng lời giải, nghe và duyệt bản cuối, duyệt dữ kiện ghi vào hồ sơ. |

Hai lượt đoán mù là một phép đo cần hai người đọc độc lập, không phải hai bên làm trùng việc phản biện.

**Gọi AI.** Mỗi lượt một phiên mới, bắt đầu với ngữ cảnh trống, chạy trong một thư mục tạm trống, dán văn bản thẳng vào prompt, không kèm nhận xét của bên kia. Prompt mở bằng câu cấm dùng công cụ. Dùng nguyên các file prompt trong `references/`: mỗi ràng buộc trong đó sinh ra từ một lỗi thật của chính AI ấy, nên không rút gọn khi gọi.

- ChatGPT: `codex exec --skip-git-repo-check -s read-only -m <model đang dùng> -o out.md - < prompt.txt`
- Gemini: `agy -p "$(cat prompt.txt)" --mode plan --sandbox --print-timeout 300s > out.md`. Prompt quá dài cho dòng lệnh thì đặt nội dung vào một file trong thư mục tạm và cho phép đọc đúng file ấy.
- Lỗi kỹ thuật (mã thoát khác 0, kết quả rỗng, thiếu mục): chạy lại một lần, lượt chạy lại không tính thêm phiếu. Vẫn lỗi thì ghi "thiếu dữ liệu", không tự viết thay.
- Không gọi được bên nào thì tự soát theo đúng prompt của bên ấy và ghi rõ là tự soát.

## Chọn việc

- **Viết tập mới:** đi đủ bước 0 đến 9, rồi bước 10 khi người dùng duyệt.
- **Chỉ chọn ý tưởng:** dừng sau bước 2.
- **Sửa kịch bản đã có hướng:** sửa, rồi chạy lại đúng phép thử bị ảnh hưởng (bảng ở bước 8).
- **Soát kịch bản:** bước 5 và bước 7, không viết lại.
- **Chỉ viết câu hỏi cuối:** mục "Câu hỏi cuối".
- **Lên mạch mùa:** theo [mạch mùa](references/mach-mua.md).

Mỗi lần chờ người dùng, ghi rõ đang chờ duyệt gì.

## 0. Đọc trước

- Hồ sơ series người dùng chỉ định (mặc định file khớp `ho-so-series*.md`) và sổ manh mối chung cạnh nó. Thiếu hồ sơ thì làm tiếp với dữ kiện đã có và ghi rõ phần chưa đối chiếu.
- [Thế giới miền Bắc](references/the-gioi-mien-bac.md) và [luật sửa giọng](references/luat-sua-giong.md).
- [Mạch mùa](references/mach-mua.md): kiểu twist đã dùng, mầm tập trước gieo cho tập này.

Số mới (tầng, bậc thang, tuổi, số nhà) phải khớp danh sách đã dùng trong hồ sơ. Mỗi tầng khoảng 22 bậc.

## 1. Kiểm điều luật

Đạt khi "có" cả bốn câu, mỗi câu ghi một chi tiết cụ thể:

1. Nói được trong một câu, đứa trẻ nghe là hiểu.
2. Thấy được trên người hoặc trong chung cư, không cần giải thích.
3. Có cái giá: một con số hoặc mốc giờ, và có người có thể gặp nguy hoặc mất thứ không lấy lại được nếu sai luật.
4. Cảnh đầu của đời sống dưới luật khiến người xem hỏi "lỡ sai thì sao?".

Thiếu câu nào thì chỉnh ý tưởng rồi kiểm lại. Tập cuối mùa (tờ 13 bị xé): người dùng duyệt trước hướng lời giải của tập đó theo [mạch mùa](references/mach-mua.md).

## 2. Chọn lời giải

Theo [chọn lời giải](references/chon-loi-giai.md): 3 hướng, mỗi hướng 3 câu, lọc theo danh sách loại, người dùng chọn. Hướng không được chọn ghi là dự phòng. Đây là bước rẻ nhất để cứu một tập: đổi ý tưởng tốn vài dòng, sửa một bản đã thu giọng tốn cả ngày.

## 3. Dàn khung và khoá đáp án

Dàn theo [khung tập](references/khung-tap.md). Trước khi viết, ghi vào file `dap_an.md` của tập (không gửi AI ở lượt đoán mù):

- **Câu hỏi của tập:** câu hỏi mà phần mở hứa trả lời.
- **Đáp án chính** và các cách diễn đạt tương đương; **bất ngờ phụ** nếu có.
- **Nhịp sớm nhất** người xem được phép nối ra đáp án chính.
- **Nghi phạm giả:** nhân vật hoặc đồ vật trông như lời giải nhưng không phải.
- **Mắt xích thiết yếu** của lời giải và của cách gỡ (tập điều 9: ống sắt có thật; ống thông xuống hầm; tiếng gõ trong ống đủ to ở hầm; Xôi có mặt ở tầng 12).

Lập sổ manh mối nháp của tập theo [sổ manh mối](references/so-manh-moi.md). Chỉ bước 10 mới chép vào sổ chung.

## 4. Viết nháp

**Độ dài** đặt theo giây, không theo số chữ: lời đọc khoảng 2:00 đến 2:30, cả tập (đoạn nhá, thẻ kết) dưới 2:45. Ngân sách chữ = số giây lời đọc × tốc độ đo được của giọng đang khoá × 0,82 đến 0,88 (trừ khoảng lặng và tiếng động). Mốc đo hiện tại (giọng Minh Khôi, tập điều 9 đọc đầy đủ): 3,98 tiếng mỗi giây phần lời, 468 tiếng ra 2:14,6 cả bản có thoại. Ngân sách hiện là khoảng 430 đến 520 tiếng. Đổi giọng hay cài đặt thì đo lại. Đếm theo lời đọc thật, số đổi thành chữ. Không tăng tốc giọng đã khoá để chữa dài, và không viết dày chữ hơn để đuổi theo tốc độ đọc của kênh khác: thứ cần giữ là mật độ sự kiện, cứ khoảng 10 giây có một việc mới, một tiếng cười hoặc một hình mới (người dùng chốt 16/12). Vượt ngân sách thì cắt câu giải thích trước; không cắt manh mối, câu cài hay hai cảnh hài.

**Câu chữ**

- Câu trung bình 7 đến 12 tiếng, mỗi câu một hình. Đoạn căng câu ngắn dồn, đoạn kết câu mềm và dài hơn, để giọng AI không đọc đều đều.
- Phần kể xưng "tôi", thoại xưng theo vai. Mỗi nhân vật phải nhận ra được chỉ qua câu thoại.
- Viết cho giọng AI đọc: mốc giờ viết bằng chữ, không ngoặc đơn hay gạch ngang dài trong lời đọc, tránh hai con số đứng sát nhau. Không để giọng đọc tiếng tượng thanh ("keng", "rầm"): ghi tiếng động thật ở dòng [SFX]. Chữ viết hoa không làm giọng AI nhấn, muốn nhấn thì đổi câu. Chuỗi tin nhắn hay thoại nối liền thì ghi chỗ nghỉ hoặc một tiếng báo.

**Nội dung**

- Trước nhịp rắc rối: ít nhất 2 cảnh hài có thật trong đời sống chung cư, nhìn thấy được trên hình. Không hài kiểu hoạt hình phi lý (nồi lẩu đang sôi lúc hai giờ sáng).
- Chi tiết nào cũng phải có việc: làm cười hoặc dựng không gian ngay tại cảnh, là manh mối được trả trong tập, hoặc là mầm tập sau đã ghi trong bảng mạch mùa. Không có việc thì cắt.
- Phần mở không báo trước nguồn gốc bí ẩn. Câu "Nhờ thế, tôi mới biết tiếng kẻng ấy phát ra từ đâu" đã khiến cả hai AI đoán trúng lời giải chỉ từ nửa đầu.
- Mọi vật dùng ở cao trào hoặc lời giải, và mọi mắt xích thiết yếu, phải xuất hiện trên hình hoặc lời trước lúc dùng.
- Nhân vật viết dòng bút đỏ (mẹ) phải xuất hiện ít nhất một câu trước đó.

**Dòng [HÌNH] và [SFX]** đặt ở ít nhất 4 chỗ: giây 0 đến 3 (hình động và một âm đặc trưng của điều luật); mỗi cảnh hài (một khung hình cụ thể); ít nhất một manh mối chỉ có trên hình ở nửa đầu, lời không đọc; nhịp lật (đổi nhịp âm thanh hoặc góc hình rõ).

**Cuối kịch bản** ghi "Chữ trên màn hình" (giây đầu 5 đến 8 chữ nêu cú phá luật, nhãn "Tập N · Điều số X", "Truyện hư cấu." ở góc, câu hỏi cuối) và "Ghi chú đọc" (số nhà, số dễ đọc sai, từ mượn, chỗ nghỉ ở cao trào).

Mẫu: [tập điều 9 kèm chú thích](references/vi-du-tap-9.md).

## 5. Soát logic (ChatGPT, 1 lượt)

Dùng [prompt soát logic](references/prompt-soat-logic.md). Claude chốt nhãn theo [bảng xếp loại](references/phep-thu.md#4-xếp-loại-lỗi-dùng-chung-cho-mọi-prompt). Sửa mọi lỗi CHẶN; lỗi NÊN SỬA thì sửa hoặc ghi lý do bỏ. Claude tự đối chiếu từng lỗi CHẶN trên bản đã sửa và các nhịp phụ thuộc. Lỗi nào sửa làm đổi manh mối hay phần mở thì ghi lại để bước 7 thử trên bản mới.

## 6. Sửa giọng Hà Nội

Giữ bản đã qua bước 5 làm mốc. Gọi skill "viet-nhu-nguoi" ở chế độ sửa bản nháp nếu gọi được, kèm bối cảnh đọc và [luật sửa giọng](references/luat-sua-giong.md). Chưa gọi được thì soát theo danh sách trong file đó, ghi rõ đã soát thủ công, và nhắc người dùng có thể cài (`npx skills add anhnx000/viet-nhu-nguoi -g -y`).

Sửa xong, đối chiếu từng cảnh với bản mốc: tên, số, mốc giờ, thứ tự sự việc, người nói, ai biết gì khi nào, manh mối, lời hứa mở đầu, điều kiện của luật. Dữ kiện nào bị đổi, mất hay thêm thì khôi phục đoạn ngắn nhất giữ đúng nghĩa gốc.

## 7. Phép thử

Theo [phép thử](references/phep-thu.md). Luồng cơ bản 4 lượt gọi:

1. Đoán mù: ChatGPT và Gemini, mỗi bên một phiên mới, chỉ đọc đoạn trích, cùng [prompt đoán](references/prompt-doan-twist.md).
2. ChatGPT, phiên mới: bản đầy đủ, kiểm từng mắt xích và hỏi lại hai ý chính.
3. Gemini, phiên mới khác phiên đoán: [prompt khán giả](references/prompt-khan-gia.md), có kèm phần kiểm mắt xích.

Kết luận theo ngưỡng trong file phép thử.

## 8. Luật dừng

- Mỗi vòng sửa ghi: tên bản, lỗi cần đóng, các nhịp phụ thuộc đoạn sửa, phép thử nào mất hiệu lực. Chỉ chạy lại phép thử mất hiệu lực:

| Đã đổi | Chạy lại |
|---|---|
| Phần mở, hoặc câu chữ làm đổi cách hiểu một manh mối | Đoán mù, phiên mới |
| Mắt xích hay nhân quả | Kiểm bản đầy đủ |
| Câu chữ thuần giọng | Soát lại đoạn đó và các nhịp phụ thuộc |

- Tối đa 2 vòng sửa sau bước 7. Hết vòng 2, chốt một trong ba trạng thái: **Đủ điều kiện trình duyệt** (0 lỗi CHẶN, phép thử đạt), **Còn lỗi CHẶN**, **Thiếu kết quả kiểm**.
- Còn lỗi CHẶN: không vá tiếp; trình người dùng lỗi còn lại. Có hướng dự phòng còn đạt thì đề nghị dùng nó; không thì đề nghị quay lại bước 2 hoặc sửa điều luật.
- Hai AI bất đồng: Claude đối chiếu câu chữ và thứ tự thông tin người xem nhận, ghi theo bên nào và vì sao.

## 9. Trình người dùng

Kịch bản, file đáp án, kết quả phép thử (ai đoán gì, dựa vào câu nào), lỗi đã sửa, lỗi bỏ qua kèm lý do, trạng thái ở bước 8, AI nào làm phần nào. Người dùng nghe bản đọc thử và có tiếng nói cuối.

## 10. Chốt dữ kiện và học từ khán giả

- Người dùng duyệt: liệt kê dữ kiện mới (nhân vật, số, trò đùa, manh mối treo, kiểu twist), chờ đồng ý rồi chép vào hồ sơ, sổ chung và bảng mạch mùa (trạng thái Nháp, Đã duyệt, Đã đăng).
- Sau khi đăng: [vòng học khán giả](references/vong-hoc-khan-gia.md).

## Câu hỏi cuối

Tập khép lại ở dòng bút đỏ. Câu hỏi hiện bằng chữ ở 2 giây cuối, tối đa 10 chữ, và ở bình luận ghim. Được đọc thành lời sau dòng bút đỏ nếu còn ngân sách, tối đa 15 tiếng.

- Hỏi một ký ức hay trải nghiệm thật, phổ quát (gia đình, ông bà, hàng xóm, hồi nhỏ), nối với chi tiết đắt nhất của tập. Người xem trả lời ngay được bằng 2 đến 5 chữ: gọi tên một người, kể một câu.
- Tránh dạng Có/Không; nếu lỡ là Có/Không thì thêm câu nhắc ("Là ai?"). Tránh câu chọn A hay B mà người xem đã biết đáp án. Không hỏi chuyện mất mát cá nhân.
- Dạng hai phe về một nhân vật ("đáng trách hay đáng thương hơn?") đang là dạng thử: Gemini thấy nó có mùi bài học khi đứng sau dòng bút đỏ. Chỉ dùng khi câu nói rõ hành động nguy hiểm là sai, và ghi vào bảng theo dõi để so số bình luận với dạng ký ức.
- Ví dụ: "Hồi nhỏ, ông bà hay ru bạn bằng câu gì?", "Nhà bạn ai là người hay lo xa nhất?".

## Không bao giờ

- Chép truyện, câu chữ, nhân vật hay giọng của kênh khác. Học cơ chế, viết chuyện của mình.
- Dùng tên thật, trường học, địa chỉ hay đời tư của người thật; nêu tên thật của thành phố; gắn truyện vào một thảm hoạ có thật kèm năm cụ thể.
- Kết bằng bài học, câu triết lý, "và đó là lý do...", xin theo dõi hay "hẹn phần 2". Được phép một câu móc trong truyện nếu tập sau có chỗ trả.
- Thêm câu MC nói thẳng người xem ("Bạn đoán xem.", "Khoan, còn nữa.").
- Hỏi AI "bản này sẵn sàng chưa" hay dùng điểm 1 đến 10 để quyết duyệt.

## Đã chốt với người dùng (16/12/2026)

- **Xôi kể xưng "tôi".** Thoại xưng theo vai ("tao/mày" với Nguyên). Không đổi sang "em" hay "mình".
- **Câu hỏi lớn của mùa:** tờ điều 13 từng có chữ nhưng đã bị xé. Trên bảng nội quy còn mép giấy rách và cái ghim. Ai viết, viết gì, ai xé và vì sao là điều cả mùa hướng tới; xem [mạch mùa](references/mach-mua.md).

## Nhật ký sửa skill

- 15/12/2026: bản đầu. Khung ghép, sổ manh mối, review logic, viet-nhu-nguoi kèm luật cấm, câu hỏi gợi ký ức (thắng 3 trên 3 truyện với cả hai giám khảo ở vòng thử mù 4). Chuyển giọng Bắc; ngân sách chữ theo tốc độ đo của giọng Minh Khôi.
- 16/12/2026: người dùng chốt xưng "tôi" và tờ 13 từng có chữ bị xé.
- 16/12/2026: thay chấm điểm bằng phép thử và luật dừng; thêm bước chọn lời giải, khoá đáp án, mạch mùa, thế giới miền Bắc, vòng học khán giả, ba file prompt cho ChatGPT và Gemini. Nguồn: phép đoán mù trên tập điều 9 (cả hai AI đoán trúng lời giải từ nửa đầu), phản biện của ChatGPT về quy trình và của Gemini về khán giả, hai vòng soát bản nháp.

Nguồn ý tưởng: nhịp đo của [In This Town story skill](https://github.com/viewgum/in-this-town-story-skill) (CC BY 4.0); sổ cài và trả, chốt dữ kiện từ webnovel-writer và graphify-novel (chỉ mượn ý); sửa giọng bằng [viet-nhu-nguoi](https://github.com/anhnx000/viet-nhu-nguoi) (MIT).
