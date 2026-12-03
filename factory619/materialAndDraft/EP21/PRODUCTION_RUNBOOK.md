# PHIẾU THỰC THI – EP21 (V1): Đưa Mặt Là Có Tiền? Bẫy Cho Thuê Tài Khoản & Quét Sinh Trắc Học (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=7`, `mouth_sync=5` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX=20`, `L3_Trans=4`, `split_screen=1`, `rack_focus=2`, `typing_indicator=1`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP21` rồi `... gate0 EP21` | ☐ |
| 1 | Sinh & duyệt ảnh 9:16 (Tùng 20t áo thun xám đậm nhất quán, Tuấn ~28t sơ mi xanh đen xắn tay, Chị Ba 35t Hệ A1 đầm xanh pastel, đạo cụ xấp tiền buộc thun & khung quét mặt sinh trắc, 0 logo/chữ/app thật, Zero Camera-Gaze) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP21 4 --preview` | ☐ |
| 2 | Sinh giọng thật 5 voice độc lập (`Puck`, `Achird`, `Kore`, `Charon`, `Fenrir`) + **nghe duyệt từng câu** + retime `source/build_draft.py` | `python3 factory619/_engine/run.py gate EP21 2` → `... signoff EP21 --listen PASS --by "Antigravity Audio QA"` | ☐ |
| 3 | SFX/BGM + khớp foley (`phone_vibrate`, `bank_ting`, `click`, `notification`, `marker_draw`, `call_end`, `footsteps`, `door_knock`, `light_switch`, `glitch`, `impact`) + master | `python3 factory619/_engine/run.py gate EP21 3` | ☐ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`) + overlay + render video | `python3 factory619/_engine/run.py gate EP21 4 --workers 4 --encoder auto` | ☐ |
| 5 | Render staging + **Bảng CHECK 1–2–3 PASS** + QA 8 điểm + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`) + chờ chủ kênh xem duyệt bản Staging ký điểm `2, 4, 5` | `python3 factory619/_engine/run.py gate EP21 5` → `... signoff EP21 --point 2 4 5` → `... gate EP21 5 --skip-render` | ☐ |
| 6 | Đóng gói phát hành Production (**chỉ chạy sau khi chủ kênh xác nhận duyệt Staging**) | `python3 factory619/_engine/run.py gate EP21 6` | ☐ |
