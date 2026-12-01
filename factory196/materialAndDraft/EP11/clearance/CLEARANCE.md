# HỒ SƠ THẨM ĐỊNH (CLEARANCE 16:9 LONG-FORM) – EP11: Người Biết Quá Nhiều

> Gate 0 chỉ mở khi dòng dưới cùng ghi đúng `TRẠNG THÁI TỔNG: ĐẠT`.
> Đối chiếu [CONTENT_LEGAL_SAFETY_HARNESS.md](../../../../00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md).

| # | Rào cản | Câu hỏi kiểm tra | Kết quả | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Không định danh | Có tên/ảnh/giọng/SĐT/STK/biển số/địa chỉ/tên doanh nghiệp/app có thật nào không? | ☑ ĐẠT | 100% nhân vật hư cấu (Hùng, Minh, Lan, Admin, Chị Trang); nhà hàng, đối tác, bài đăng, trang ẩn danh, số tiền (`20tr`, `60tr`) hoàn toàn hư cấu; không tên ngân hàng/app/mạng xã hội thật, không SĐT/STK/URL/biển số. |
| 2 | Không vu khống | Có ám chỉ một người, công ty, địa phương cụ thể đang lừa đảo không? | ☑ ĐẠT | Mô tả chung mô-típ chiêu trò bôi nhọ truyền thông bẩn ép chi tiền gỡ bài và lỗ hổng nội bộ; không chỉ đích danh nhà hàng, tổ chức hay ngành nghề cụ thể nào. |
| 3 | Không dạy lừa | Chi tiết thủ đoạn trong phim dài có dừng ở mức nhận biết cơ chế tâm lý, không thành hướng dẫn thực hành? | ☑ ĐẠT | Chỉ phản ánh góc nhìn nạn nhân (bài ẩn danh có ảnh nội bộ, cuộc gọi chào "dịch vụ gỡ bài", nâng giá sau lần trả đầu); không hướng dẫn tạo trang ẩn danh, chạy bình luận mồi hay mua chuộc nội bộ. |
| 4 | Không giả mạo | Không logo, giao diện app, sắc phục, con dấu, giấy tờ thật? | ☑ ĐẠT | Mọi prompt ảnh khóa `no text, no letters, no numbers, no logos, no brand names, no real app interface, no real uniforms or insignia, no real official seals`. Bong bóng tin nhắn hoàn toàn trung tính; dấu đỏ trên tập hồ sơ chỉ là biểu tượng minh họa mờ không chữ thật. |
| 5 | Tôn trọng nạn nhân | Không chế giễu, không đổ lỗi “ngu nên bị lừa”? | ☑ ĐẠT | Khắc họa đồng cảm áp lực sát giờ ký hợp đồng 300 khách khiến chủ quán lung lay lần đầu, sau đó tỉnh táo xử lý hoàn toàn đúng luật (lập vi bằng & trình báo cơ quan công an, không tự đối chất hay giữ người trái phép). |
| 6 | Không kỳ thị | Không gắn lừa đảo với vùng miền, dân tộc, quốc tịch, nghề nghiệp, giới tính? | ☑ ĐẠT | Admin là nhân vật giấu mặt trong phòng tối; nội gián là mắt xích cá nhân cụ thể trong tình huống hư cấu, không quy chụp nghề lễ tân hay nhóm xã hội nào. |
| 7 | Khuyến nghị đúng | Lời khuyên ở thẻ dấu hiệu có đúng, an toàn, không gây hại nếu làm theo? | ☑ ĐẠT | Phổ quát & đúng bản chất pháp lý: không tự nhắn tin nhận vơ, không chuyển tiền gỡ bài, lưu nguyên đường dẫn/ID trang/tin nhắn/sao kê, lập vi bằng qua Thừa phát lại giữ hiện trạng trước khi đối phương xóa dấu vết rồi trình báo cơ quan công an; không nêu số điều luật chưa kiểm chứng (`L7`, `L8`). |
| 8 | Thuật toán | Đã quét từ cấm theo policy_wordlists.json (thoại, chữ, tiêu đề)? | ☑ ĐẠT | Sạch 100%: 0 `identity_hard_block`, 0 `identity_soft_warn`, 0 `asr_ocr_hard_block`, 0 `asr_ocr_soft_warn` (dùng "vòi tiền", "ép chi tiền", "mạng xã hội", "cơ quan công an"). |
| 9 | Nguồn cảm hứng (nội bộ) | Đã ghi nguồn cảm hứng vào `source/` (không bắt buộc công bố)? | ☑ ĐẠT | Đã lưu ghi chú biên tập nội bộ tại `source/SOURCE_NOTES.md`. |

**Người thẩm định:** Tổ biên tập VCH (Chờ chủ kênh duyệt bản Staging Gate 5)  **Ngày:** 30/11/2026

**TRẠNG THÁI TỔNG: ĐẠT**
