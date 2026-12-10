# HỒ SƠ THẨM ĐỊNH (CLEARANCE) – EP24: Bẫy Tệp Cài Bảng Thưởng Tết & Màn Hình Trắng Lúc Nửa Đêm (V1 · Tèo Cảnh Giác)

> Gate 0 chỉ mở khi dòng dưới cùng ghi đúng `TRẠNG THÁI TỔNG: ĐẠT`.
> Đối chiếu [CONTENT_LEGAL_SAFETY_HARNESS.md](../../../../00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md).

| # | Rào cản | Câu hỏi kiểm tra | Kết quả | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Không định danh | Có tên/ảnh/giọng/SĐT/STK/biển số/địa chỉ/tên doanh nghiệp/nhà mạng/ngân hàng/tờ báo/app thật nào không? | ☑ ĐẠT | Hư cấu hóa 100% bằng dàn Cast cố định (`Anh Ba`, `Chị Tư`, `Tùng`, `Kẻ giấu mặt`, `Người Bóc Trần`). Không nêu tên Zalo, Facebook, Messenger, tên công ty thật, ngân hàng, tờ báo, địa phương hay vụ án thật nào. |
| 2 | Không vu khống | Có ám chỉ hay quy chụp một cá nhân, công ty, ngân hàng hay tập thể cụ thể nào không? | ☑ ĐẠT | Chỉ mô tả thủ đoạn chung ở mức cơ chế (*"tệp cài giả thưởng Tết chiếm máy ban đêm"*), tuyệt đối không ám chỉ hay cáo buộc doanh nghiệp/tổ chức cụ thể; có bảng `LƯU Ý` hư cấu cuối video. |
| 3 | Không dạy lừa | Nội dung có dừng ở bề mặt nạn nhân gặp phải + dấu hiệu màn hình trắng + cách phòng tránh, không hướng dẫn kỹ thuật? | ☑ ĐẠT | Tuyệt đối không mô tả cách tạo tệp mã độc, cách lạm dụng quyền hệ thống hay cách che giấu dấu vết tin nhắn. Cảnh phòng tối `s4_bot` chỉ là ẩn dụ tối giản (đôi bàn tay, thanh số dư cạn, khung ảnh mờ & bong bóng tin nhắn trừu tượng). |
| 4 | Không giả mạo | Không logo công ty/ngân hàng/ứng dụng nhắn tin/tờ báo thật, không giao diện app thật, không sắc phục hay con dấu cơ quan? | ☑ ĐẠT | Khóa cứng prompt ảnh `no text, no letters, no numbers, no logos, no brand names, no real bank logo, no real company logo, no real newspaper logo, no real app interface, no real social media logo, no official stamp, no red seal, no government emblem, no real uniforms or insignia`. Giao diện cổng thông tin, nút tải tệp, hộp thoại cho phép và bài báo cảnh báo vẽ ước lệ 0 chữ/0 số. |
| 5 | Tôn trọng nạn nhân | Không chế giễu, không đổ lỗi cho nạn nhân? | ☑ ĐẠT | Khắc họa tâm lý cuối năm rất đời thường (ngóng thưởng Tết, tin đồng nghiệp thân, buồn ngủ bấm đại, tự hẹn Không làm phiền) để người xem thấy ai cũng có thể dính, đồng thời trao quyền xử lý bình tĩnh qua đồng nghiệp máy sạch (`Chị Tư`). |
| 6 | Không kỳ thị | Không gắn hành vi phạm tội với vùng miền, dân tộc, quốc tịch, giới tính hay nghề nghiệp cụ thể? | ☑ ĐẠT | Kẻ gian là nhân vật giấu mặt trong phòng tối (`s4_bot`), không mang đặc điểm nhận dạng cá nhân hay cộng đồng. |
| 7 | Khuyến nghị đúng & an toàn (`L7`/`L8`) | Khuyến nghị phút vàng & phòng ngừa ở kịch bản và thẻ `NHỚ KỸ` có chính xác, phổ quát? | ☑ ĐẠT | Khớp khuyến cáo chính thức của Bộ Công an & cơ quan chức năng: không cài tệp ngoài kho ứng dụng; lỡ cài thấy trắng màn hình/nghi bị chiếm thì ngắt Wi-Fi, tháo SIM ngay, mượn máy sạch báo cả phòng ngừng chuyển tiền, gọi số in mặt sau thẻ kiểm tra/khóa ngân hàng, khôi phục cài đặt gốc máy rồi trình báo cơ quan công an gần nhất; gặp người quen mượn tiền gấp luôn gọi số điện thoại thường xác minh. |
| 8 | Thuật toán | Đã quét từ cấm theo `policy_wordlists.json` (thoại, chữ trên hình, thẻ, tiêu đề, mô tả, bình luận ghim)? | ☑ ĐẠT | Sạch 100%: `0` từ `identity_hard_block`, `0` từ `identity_soft_warn`, `0` từ `asr_ocr_hard_block`, `0` từ `asr_ocr_soft_warn`. |
| 9 | Nguồn cảm hứng (nội bộ) | Đã lưu nguồn cảm hứng, kiểm chứng thực tế & các chốt logic vào `source/SOURCE_NOTES.md`? | ☑ ĐẠT | Xem `source/SOURCE_NOTES.md`. |

**Người thẩm định:** Ban Biên Tập VCH / Agent MaterialAndDraft  **Ngày:** 10/12/2026

**TRẠNG THÁI TỔNG: ĐẠT**
