# HỒ SƠ THẨM ĐỊNH (CLEARANCE) – EP23: Không Bấm Link, Không Đọc OTP, Không Quét Mặt — Cẩn Trọng Lúc SIM Đột Ngột Mất Sóng! (V2 · Tèo Cảnh Giác)

> Gate 0 chỉ mở khi dòng dưới cùng ghi đúng `TRẠNG THÁI TỔNG: ĐẠT`.
> Đối chiếu [CONTENT_LEGAL_SAFETY_HARNESS.md](../../../../00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md).

| # | Rào cản | Câu hỏi kiểm tra | Kết quả | Ghi chú |
| :-: | :--- | :--- | :---: | :--- |
| 1 | Không định danh | Có tên/ảnh/giọng/SĐT/STK/biển số/địa chỉ/tên doanh nghiệp/nhà mạng/ngân hàng/tờ báo/app thật nào không? | ☑ ĐẠT | Hư cấu hóa 100% bằng dàn Cast cố định (`Anh Ba`, `Chị Ba` vợ chồng, `Tùng`, `Kẻ giấu mặt`, `Người Bóc Trần`). Xóa sạch toàn bộ tên nhà mạng, ngân hàng, tờ báo cụ thể, mạng xã hội cụ thể, tên bị can, địa danh và số liệu vụ án thật. |
| 2 | Không vu khống | Có ám chỉ hay quy chụp một cá nhân, nhà mạng, ngân hàng hay tập thể nhân viên cụ thể nào không? | ☑ ĐẠT | Chỉ mô tả thủ đoạn chung ở mức cơ chế (*"chiêu đổi SIM trắng hứng OTP"*, *"gom ảnh chân dung trên mạng, dùng AI giả chuyển động"*), tuyệt đối không quy chụp đích danh nhà mạng, ngân hàng hay nhóm nghề nghiệp cụ thể; có bảng `LƯU Ý` hư cấu cuối video. |
| 3 | Không dạy lừa | Nội dung có dừng ở bề mặt nạn nhân gặp phải + dấu hiệu mất sóng + cách phòng tránh, không hướng dẫn kỹ thuật? | ☑ ĐẠT | Tuyệt đối không mô tả cách móc nối đổi SIM, không nêu tên công cụ camera ảo/AI/deepfake, không mô tả các bước kỹ thuật vượt sinh trắc học hay rửa tiền. Cảnh phòng tối `s3_bot` chỉ là hình ảnh ẩn dụ tối giản (bàn tay gắn SIM trắng + biểu tượng khung mặt trừu tượng mờ). |
| 4 | Không giả mạo | Không logo nhà mạng/ngân hàng/tờ báo, không giao diện app thật, không sắc phục hay con dấu cơ quan? | ☑ ĐẠT | Khóa cứng prompt ảnh `no text, no letters, no numbers, no logos, no brand names, no real bank logo, no real telco logo, no real newspaper logo, no real app interface, no real SIM carrier branding, no official stamp, no red seal, no government emblem, no real uniforms or insignia`. Thẻ ngân hàng ở `s5`/`s6`, SIM trắng ở `s3_bot` và màn hình bài báo ở `s7` thiết kế hoàn toàn trơn trung tính/ước lệ. |
| 5 | Tôn trọng nạn nhân | Không chế giễu, không đổ lỗi cho nạn nhân? | ☑ ĐẠT | Chọn chính `Anh Ba` — người chồng kỹ tính, cẩn trọng — gặp phải bẫy này để khẳng định *"người kỹ tính vẫn có thể bị nhắm tới"*, đồng thời trao quyền xử lý thực tế (vợ kịp nhớ tin báo mới đăng, gọi số mặt sau thẻ khóa kịp phần tiền còn lại). |
| 6 | Không kỳ thị | Không gắn hành vi phạm tội với vùng miền, dân tộc, quốc tịch, giới tính hay nghề nghiệp cụ thể? | ☑ ĐẠT | Kẻ gian là nhân vật giấu mặt trong phòng tối (`s3_bot`), hoàn toàn không mang đặc điểm nhận dạng cá nhân hay cộng đồng. |
| 7 | Khuyến nghị đúng & an toàn (`L7`/`L8`) | Khuyến nghị phút vàng & phòng ngừa ở kịch bản và thẻ `NHỚ KỸ` có chính xác, phổ quát? | ☑ ĐẠT | Khớp khuyến cáo chính thức của cơ quan Công an & ngân hàng: gặp SIM mất sóng bất thường lúc máy khác đầy sóng → dùng máy khác kiểm tra ngân hàng, gọi số chính thức in mặt sau thẻ khóa khẩn cấp tài khoản, báo nhà mạng khóa SIM, trình báo cơ quan công an gần nhất; chủ động hạ hạn mức chuyển khoản, bật thông báo qua ứng dụng/email, hạn chế đăng ảnh chân dung rõ mặt kèm thông tin định danh. Không chèn hotline/link chưa xác thực. |
| 8 | Thuật toán | Đã quét từ cấm theo `policy_wordlists.json` (thoại, chữ trên hình, thẻ, tiêu đề, mô tả, bình luận ghim)? | ☑ ĐẠT | Sạch 100%: `0` từ `identity_hard_block`, `0` từ `identity_soft_warn`, `0` từ `asr_ocr_hard_block`, `0` từ `asr_ocr_soft_warn`. |
| 9 | Nguồn cảm hứng (nội bộ) | Đã lưu nguồn cảm hứng, kiểm chứng thực tế & chỉ đạo đạo diễn V2 vào `source/SOURCE_NOTES.md`? | ☑ ĐẠT | Xem `source/SOURCE_NOTES.md`. |

**Người thẩm định:** Ban Biên Tập VCH / Agent MaterialAndDraft  **Ngày:** 08/12/2026

**TRẠNG THÁI TỔNG: ĐẠT**
