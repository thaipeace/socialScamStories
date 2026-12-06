# BIÊN BẢN KIỂM DUYỆT GATE 5 [factory196 · 16:9] – EP14: Từ Lá Điều Khô, Bưởi Non Tới Ốc Sên 90 Triệu: Cơn Xoáy Nào Đang Bào Mòn Mảnh Vườn?

- Video staging: [EP14_BaMuaGioLa_254s_staging.mp4](file:////Users/thainguyendev/projects/socialScamStories/factory196/staging/EP14/EP14_BaMuaGioLa_254s_staging.mp4) (176.35 MB)
- Phiên bản dựng: `v1-m5max-level3-real-tts-staging` · `motion_upgrade: level3` · `sha256: 4e9dc08507b477d9`
- Trạng thái: ✅ **ĐẠT 8/8 – được chuyển Gate 6**

## TIẾN TRÌNH CHECK 1 → 2 → 3 (LUẬT KẾ THỪA CỘNG DỒN: `Level 3 ⊃ Level 2 ⊃ Level 1`)

| Tầng Check | Trạng thái | Thông số thực đo |
| :--- | :---: | :--- |
| **CHECK 1 — Nền Level 1** *(Cốt truyện · TTS · Safe Zone · Pháp lý)* | ✅ PASS | Điểm tự động 1, 3, 7, 8 + master âm thanh Gate 3 |
| **CHECK 2 — Kế thừa Level 2** *(2.5D + Breathing + Chớp mắt + Chép miệng)* | ✅ PASS | `2.5D`: **5** *(≥1)* · `Breathing`: **5** *(≥1)* · `eye_blink`: **31** *(≥3)* · `mouth_sync`: **28** *(≥3; 4-state: 4)* |
| **CHECK 3 — Nâng cấp Level 3** *(Đạo diễn · Không khí · Living-Char 2.5)* | ✅ PASS | `split_screen`: **2** · `RackFocus`: **5** · `HeadTilt`: **4** · `Gaze/Expr`: **0** · `L3_FX`: **48** · `L3_Trans`: **9** |

## BẢNG KIỂM DUYỆT 8 ĐIỂM GATE 5

| Tiêu chí | Trạng thái | Bằng chứng |
| :--- | :---: | :--- |
| 1. Không định danh người / tổ chức / số thật | ✅ PASS | Cấm cứng: 0; cảnh báo: 0; SĐT: 0; URL: 0; dãy số TK: 0 |
| 2. Không hướng dẫn thủ đoạn chi tiết (chỉ bóc trần cơ chế tâm lý & dấu hiệu) | ✅ PASS | Người duyệt: Chủ kênh (Thai Nguyen). Đã duyệt bản Staging EP14 mới nhất (đủ 31 blink / 28 mouth_sync, sạch 4 mốc chép miệng + Cô Hạnh s07_right), lệnh Lên production |
| 3. Sạch từ khóa thuật toán (ASR/OCR/metadata) | ✅ PASS | Cấm cứng: 0; cảnh báo: 0 |
| 4. Hình ảnh & chuyển động an toàn: không logo/giao diện/sắc phục thật, không máu me, motion mượt đúng nhịp & giữ continuity (QC 11 điểm) | ✅ PASS | Người duyệt: Chủ kênh (Thai Nguyen). Đã duyệt bản Staging EP14 mới nhất (đủ 31 blink / 28 mouth_sync, sạch 4 mốc chép miệng + Cô Hạnh s07_right), lệnh Lên production |
| 5. Tôn trọng nạn nhân, không kỳ thị vùng miền / dân tộc / nghề nghiệp / tuổi tác | ✅ PASS | Người duyệt: Chủ kênh (Thai Nguyen). Đã duyệt bản Staging EP14 mới nhất (đủ 31 blink / 28 mouth_sync, sạch 4 mốc chép miệng + Cô Hạnh s07_right), lệnh Lên production |
| 6. Âm thanh: thoại rõ, master đúng chuẩn, đã nghe duyệt | ✅ PASS | Master peak -1.12 dBFS / 253.58s; thoại vừa cửa sổ: True; đã nghe duyệt: True |
| 7. Safe Zone (16:9) + Disclaimer + Thẻ Dấu hiệu nhận biết | ✅ PASS | Overlay trong Safe Zone: True; disclaimer: 1; thẻ dấu hiệu: 5 ý |
| 8. Nhịp & Hook | ✅ PASS | Hook bắt đầu 0.45s; thời lượng 253.58s (file 253.57s) |

## KIỂM DUYỆT CHUYỂN ĐỘNG HÌNH ẢNH — VISUAL MOTION QC (LEVEL3)
*Phân bổ thực thi: **Level A = 2 · Level B = 5 · Level C = 13 · Level D = 0** · Profile: `apple_silicon_max` · Render: `h264_videotoolbox` · `10w` · `248.4 fps` (30.63s) · Chuẩn đối chiếu: [VISUAL_MOTION_HARNESS.md](../../../00_HARNESS_GUIDELINES/VISUAL_MOTION_HARNESS.md)*

- [x] Motion có phục vụ câu chuyện không?
- [x] Có cảnh nào bị zoom/pan lặp lại quá máy móc không? *(Tự động: Không có chuỗi ≥ 3 cảnh zoom-in liên tiếp)*
- [x] Có ít nhất một vài visual highlight đáng nhớ nếu nguồn hình phù hợp không? *(Tự động: Level B=5, Level C=13, Level D=0)*
- [x] 2.5D có tạo chiều sâu tự nhiên, không méo hình không? *(Level B: 5 cảnh · Breathing: 5 lớp)*
- [x] Object motion & Living-Character (`eye_blink`=31, `mouth_sync`=28) có đúng nội dung, đúng giọng nhân vật nói và không lộ viền màu da không? *(Level C: 13 cảnh · không đổi text/UI/số tiền)*
- [x] Có chi tiết AI bị biến dạng không? *(Level D: 0 cảnh)*
- [x] Motion có gây distraction khỏi voice-over không? *(Số cảnh shake: 2)*
- [x] Có giữ được continuity giữa các cảnh không?
- [x] Có sound effect nào không cần thiết không? *(Tự động: Khớp foley: 22 · Chưa có foley gần mốc: 0)*
- [x] Render có smooth, không flicker, không jump frame, không lỗi layer hoặc mask không?
- [x] Các cảnh không phù hợp motion nâng cao có được giữ xử lý đơn giản không? *(Tự động: Không có cảnh fallback lỗi)*

**Ghi nhận tự động từ Engine:**
- Không có cảnh báo motion tự động.

> **Nguyên tắc kế thừa & hạ cấp:** Level 3 bắt buộc kế thừa đủ Level 1 + Level 2 (không nhảy cóc bỏ chép miệng / chớp mắt / 2.5D). Nếu bất kỳ hiệu ứng nào không đạt chất lượng, hãy sửa tài nguyên hoặc hạ cấp có lý do rõ ràng — tuyệt đối không lờ đi.
>
> Mục ⏳ cần bạn xem video rồi ký duyệt trong `clearance/human_qa_signoff.json`
> (`python factory196/_engine/run.py signoff EP14 --point 2 4 5 --by "<tên>"`), sau đó chạy lại Gate 5 với `--skip-render`.
