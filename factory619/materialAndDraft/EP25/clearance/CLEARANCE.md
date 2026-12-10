# HỒ SƠ THẨM ĐỊNH (CLEARANCE) – EP25: Bay 20 Triệu Dù Thấy Mùi Dừng Liền! Bẫy Mã Hiếm & Quảng Cáo Theo Lịch Sử Tìm Kiếm (V1 · Tèo Cảnh Giác)

> Gate 0 chỉ mở khi dòng dưới cùng ghi đúng `TRẠNG THÁI TỔNG: ĐẠT`.
> Đối chiếu [CONTENT_LEGAL_SAFETY_HARNESS.md](../../../../00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md).

| # | Rào cản | Câu hỏi kiểm tra | Kết quả | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Không định danh | Có tên/ảnh/giọng/SĐT/STK/biển số/địa chỉ/tên doanh nghiệp/nhà mạng/ngân hàng/tờ báo/app thật nào không? | ☑ ĐẠT | Hư cấu hóa 100% bằng dàn Cast cố định (`Na`, `Chị Tư`, `Anh Ba`, `Khách/Kho ẩn mặt`, `Người Bóc Trần`, `Anh IT` & `Cô Lành` tuyến ngầm). Tuyệt đối không nêu tên Google, Facebook, Zalo, TikTok, Shopee, tên công ty/thương hiệu máy lọc, ngân hàng, địa phương hay vụ án thật nào. |
| 2 | Không vu khống | Có ám chỉ hay quy chụp một cá nhân, công ty, nền tảng quảng cáo hay ngân hàng cụ thể nào không? | ☑ ĐẠT | Chuyển hóa hoàn toàn chất liệu hư cấu (`100 máy lọc không khí`, business girl cung ứng B2B, `200tr / cọc 10% = 20tr / lời 40tr`) — 0% trùng dấu vân tay bài báo gốc; chỉ mô tả cơ chế thủ đoạn chung ở mức cảnh báo; có bảng `LƯU Ý` hư cấu cuối video. |
| 3 | Không dạy lừa | Nội dung có dừng ở bề mặt nạn nhân trải qua + dấu hiệu nhận biết + cách phòng tránh, không hướng dẫn kỹ thuật? | ☑ ĐẠT | Tuyệt đối không hướng dẫn cách chạy chiến dịch quảng cáo lừa đảo, cách gắn mã theo dõi hay cách chỉnh sửa ảnh lệnh chuyển tiền. Cảnh phòng tối `s5_bot` & `s9_coda` chỉ dùng đồ họa lưới thuật toán trừu tượng ánh xanh ngọc (0 chữ, 0 giao diện trình quản lý quảng cáo thật). |
| 4 | Không giả mạo | Không logo công ty/hãng sản phẩm/ngân hàng/MXH thật, không giao diện app thật, không sắc phục hay con dấu cơ quan? | ☑ ĐẠT | Khóa cứng prompt ảnh `no text, no letters, no numbers, no logos, no brand names, no real bank logo, no real company logo, no real app interface, no real social media logo, no real ads manager UI, no official stamp, no red seal, no government emblem, no real uniforms or insignia`. Mọi phiếu thông số, bài quảng cáo, ảnh lệnh công ty và hồ sơ kho vẽ ước lệ 0 chữ/0 số. |
| 5 | Tôn trọng nạn nhân | Không chế giễu, không đổ lỗi cho nạn nhân? | ☑ ĐẠT | Khắc họa rõ một **business girl có kinh nghiệm cung ứng nhiều năm** cân nhắc rất hợp lý (kho tự tìm, vỏ bọc chỉn chu, tiền lệ đơn doanh nghiệp ứng cọc trước chiều tiền nổi, biên lời hợp lý) và đủ bản lĩnh dừng ngay trước bài cũ "sai nội dung" — chứng minh thủ đoạn nhắm tới chính người làm ăn chuyên nghiệp, không chê bai nạn nhân. |
| 6 | Không kỳ thị | Không gắn hành vi phạm tội với vùng miền, dân tộc, quốc tịch, giới tính hay nghề nghiệp cụ thể? | ☑ ĐẠT | Kẻ gian là các nhân vật ẩn mặt (`s5_bot`, `s9_coda`) không gắn cộng đồng thật; nhân vật nữ hiện đại tuân chặt ranh giới Zero NSFW trong `CAST_AND_VISUAL_STYLE.md`. |
| 7 | Khuyến nghị đúng & an toàn (`L7`/`L8`) | Khuyến nghị phòng ngừa & xử lý ở kịch bản và thẻ `NHỚ KỸ` có chính xác, phổ quát? | ☑ ĐẠT | Không nêu số hiệu điều luật chưa kiểm chứng. Khuyến nghị phổ quát an toàn: không ứng cọc khi tiền chưa nổi số dư thực tế trong tài khoản ngân hàng của mình; xác minh độc lập nhà cung cấp mới (gọi video quay kho trực tiếp, kiểm tra kênh chính thức và tài khoản doanh nghiệp) trước khi chuyển đồng đầu tiên; lưu toàn bộ tin nhắn, biên lai, số tài khoản trình báo cơ quan công an gần nhất; cảnh giác dịch vụ "lấy lại tiền". |
| 8 | Thuật toán | Đã quét từ cấm theo `policy_wordlists.json` (thoại, chữ trên hình, thẻ, tiêu đề, mô tả, bình luận ghim)? | ☑ ĐẠT | Sạch 100%: `0` `identity_hard_block`, `0` `identity_soft_warn`, `0` `asr_ocr_hard_block`, `0` `asr_ocr_soft_warn`. |
| 9 | Nguồn cảm hứng (nội bộ) | Đã lưu hồ sơ chuyển hóa chất liệu, kiểm chứng thực tế & canon phân mảng vào `source/SOURCE_NOTES.md`? | ☑ ĐẠT | Xem `source/SOURCE_NOTES.md`. |

**Người thẩm định:** Ban Biên Tập VCH / Agent MaterialAndDraft  **Ngày:** 10/12/2026

**TRẠNG THÁI TỔNG: ĐẠT**
