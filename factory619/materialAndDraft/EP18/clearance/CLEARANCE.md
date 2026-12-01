# HỒ SƠ THẨM ĐỊNH (CLEARANCE) – EP18: Bẫy Lây Mã QR Văn Phòng (V3 · Tèo Cảnh Giác)

> Gate 0 chỉ mở khi dòng dưới cùng ghi đúng `TRẠNG THÁI TỔNG: ĐẠT`.
> Đối chiếu [CONTENT_LEGAL_SAFETY_HARNESS.md](../../../../00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md).

| # | Rào cản | Câu hỏi kiểm tra | Kết quả | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Không định danh | Có tên/ảnh/giọng/SĐT/STK/biển số/địa chỉ/tên doanh nghiệp/app có thật nào không? | ☑ ĐẠT | Hư cấu hóa 100% bằng dàn Cast cố định (`Hạnh`, `Tùng`, `Bé Na`, `Chị Tư`, `Người Bóc Trần`, `Ông Tám`, `Cô Lành`, `Chị Hai`). Không nêu tên ngân hàng, app thuế, cổng cơ quan cụ thể, SĐT/STK/QR thật. |
| 2 | Không vu khống | Có ám chỉ một cá nhân, công ty hay địa phương cụ thể đang lừa đảo không? | ☑ ĐẠT | Mô tả cơ chế chiêu trò hư cấu hóa (`VAR-DEV-01` / `VAR-CHAIN-01`), nhấn mạnh cả trường hợp người nhờ vô tình bị lợi dụng hay cố ý trong tuyến kịch hư cấu; kèm Disclaimer cuối video. |
| 3 | Không dạy lừa | Chi tiết có dừng ở dấu hiệu & tâm lý, không thành hướng dẫn thực hiện? | ☑ ĐẠT | Chỉ mô tả đúng bề mặt nạn nhân thấy (*quét QR cài ứng dụng ngoài kho → máy đơ tối màn hình nhưng chưa rút tiền ngay → mượn lòng tin đồng nghiệp*), tuyệt đối không nêu cách tạo mã độc hay vượt OTP. |
| 4 | Không giả mạo | Không logo, giao diện app thật, sắc phục hay con dấu cơ quan? | ☑ ĐẠT | Mọi prompt ảnh đều khóa `no text, no letters, no numbers, no logos, no brand names, no real app interface, no real uniforms or insignia, no readable QR code`. |
| 5 | Tôn trọng nạn nhân | Không chế giễu, không đổ lỗi, không gọi nạn nhân là ngu/tham? | ☑ ĐẠT | Khắc họa 3 đồng nghiệp đều là người bình thường, tỉnh táo (thậm chí có phản biện trước), nhưng bị đánh gãy phòng vệ bởi lòng tin và ảo giác "chưa mất tiền". |
| 6 | Không kỳ thị | Không gắn với vùng miền, dân tộc, quốc tịch, giới tính, nghề nghiệp? | ☑ ĐẠT | Hoàn toàn trung tính; mọi văn phòng, gia đình, nhóm bạn đều có thể gặp tình huống nhờ quét mã tương tự. |
| 7 | Khuyến nghị đúng (`L8`) | Lời khuyên ở thẻ `NHỚ KỸ` có phổ quát và an toàn? | ☑ ĐẠT | Tự làm thủ tục qua kênh chính thống; không lấy máy mình quét lại mã vừa làm đơ máy người khác; ngắt mạng máy bị đơ ngay, khóa thẻ và báo cả nhóm. Không chèn hotline/web chưa xác thực. |
| 8 | Thuật toán | Đã quét từ cấm theo `policy_wordlists.json` (thoại, chữ, tiêu đề, mô tả)? | ☑ ĐẠT | Sạch 100%: `0` từ `identity_hard_block`, `0` từ `identity_soft_warn`, `0` từ `asr_ocr_hard_block`, `0` từ `asr_ocr_soft_warn`. |
| 9 | Nguồn cảm hứng (nội bộ) | Đã ghi nguồn cảm hứng & quy tắc hư cấu hóa vào `source/`? | ☑ ĐẠT | Xem `source/SOURCE_NOTES.md`. |

**Người thẩm định:** Ban Biên Tập VCH / Agent MaterialAndDraft  **Ngày:** 01/12/2026

**TRẠNG THÁI TỔNG: ĐẠT**
