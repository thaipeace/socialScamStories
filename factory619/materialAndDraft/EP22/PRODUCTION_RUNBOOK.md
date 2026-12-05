# PHIẾU THỰC THI – EP22 (V5): Thấy Hình Trên Mạng, Đừng Vội Lấy Làm Ăn: Vi Bằng, Dùng AI Sửa Mẫu Vẫn Dính Luật & NĐ 341 / Điều 225 BLHS (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản V5 + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=8`, `mouth_sync=6` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX>=22`, `L3_Trans=5`, `split_screen=1`, `rack_focus=2`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP22` rồi `... gate0 EP22` | ☐ |
| 1 | Sinh & duyệt ảnh 9:16 (Tùng ~24t áo thun xám đậm + tạp dề nâu, Anh Hai 35t polo xanh xám, Bé Na 22t Hệ A2 áo thun ôm kem + quần short jeans + thước dây vàng vắt cổ bên máy may & giao diện AI trừu tượng, Chị Ba 35t Hệ A1 đầm ngắn xanh pastel, Thừa phát lại thường phục sau vai 0 sắc phục, bảng hiệu ngôi sao hư cấu 0 giống MrBeast/người thật, tập hồ sơ vi bằng ước lệ 0 chữ/0 con dấu/0 quốc huy, Zero Camera-Gaze) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP22 4 --preview` | ☐ |
| 2 | Sinh giọng thật 5 voice độc lập (`Puck`, `Orus`, `Leda`, `Kore`, `Charon`) + **nghe duyệt từng câu (10/10 PASS)** + retime `source/build_draft.py` theo độ dài WAV thật | `python3 factory619/_engine/run.py gate EP22 2` → `... signoff EP22 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley đúng mốc + master đạt chuẩn âm lượng (`77.73s`, peak `-1.12 dBFS`, rms `-18.08 dBFS`) | `python3 factory619/_engine/run.py gate EP22 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`) + overlay + render video | `python3 factory619/_engine/run.py gate EP22 4 --workers 4 --encoder auto` | ☐ |
| 5 | Render Staging (`factory619/staging/EP22/EP22_HinhTrenMangDungVoiLamAn_staging.mp4`) + **Bảng CHECK 1–2–3 PASS** + soi khung hình `preview_frames` + chờ chủ kênh duyệt trước Gate 6 | `python3 factory619/_engine/run.py gate EP22 5` | ☐ |
| 6 | **CHỈ CHẠY SAU KHI CHỦ KÊNH DUYỆT STAGING & KÝ SIGNOFF** | `python3 factory619/_engine/run.py gate EP22 6` | ☐ |

---

## Điểm dừng & Hướng dẫn làm tiếp (Checkpoint)

- **Đã xong 100% & lưu trên Git:**
  - Script V5 (`182/185` từ, 0 hit policy), Legal Source Notes 2026, Clearance ĐẠT, đăng ký `VAR-IP-01` trong `VIGILANCE_LIBRARY_MAP.md`.
  - **Gate 2 (TTS 10/10 PASS + signed off)** & **Gate 3 (Master Mix 77.73s PASS)**.
  - **Gate 1 Base/Reveal/2.5D:** Đủ 12 ảnh nền (`s1..s10`), 5 ảnh `*_reveal.jpg`, 2 bộ layer RGBA 2.5D (`s2_bg/fg`, `s6_bg/fg` đã kiểm tra mắt thường sạch 0 lem viền xanh).
  - **Gate 1 Living-Character 2.5 (3/8 bộ đã bake pixel-locked vào `assets/` & `source/face_rois.json`):**
    - `s1` Tùng (`s1_tung_blink.jpg`, `s1_tung_mouth_closed.jpg`, `s1_tung_mouth_open.jpg`)
    - `s2` Anh Hai (`s2_anhhai_blink.jpg`, `s2_anhhai_mouth_closed.jpg`, `s2_anhhai_mouth_open.jpg`)
    - `s2` Tùng (`s2_tung_blink.jpg`, `s2_tung_mouth_closed.jpg`, `s2_tung_mouth_open.jpg`)
- **Còn lại để lên Staging (Gate 5) — KHÔNG chạy Gate 6 trước khi chủ kênh duyệt:**
  1. Tạo **10 lượt edit mặt còn lại** (chạy tuần tự 1 ảnh/lần để tránh HTTP 429) rồi bake qua `03_ENGINE/face_roi_prep.py` + lưu tọa độ vào `source/face_rois.json`:
     - `s3_bot` (1:1): Bé Na `closed` + `open` → `s3_bot_bena_{blink,mouth_closed,mouth_open}.jpg`
     - `s4b` (9:16, 4-state #1): Tùng `blink_mid` + `open` + `round` → `s4b_tung_{blink,mouth_mid,mouth_open,mouth_round}.jpg`
     - `s6` (9:16): Chị Ba + Tùng + Bé Na `closed`, Chị Ba + Bé Na `open` → `s6_chiba_{blink,mouth_closed,mouth_open}.jpg`, `s6_tung_blink.jpg`, `s6_bena_{blink,mouth_closed,mouth_open}.jpg`
     - `s7` (9:16, 4-state #2): Chị Ba `blink_mid` + `open` + `round` → `s7_chiba_{blink,mouth_mid,mouth_open,mouth_round}.jpg`
  2. Đo & cập nhật các ROI overlay thật trên ảnh (`s3_bot_screen_circle`, `s4a_sign_circle`, `s5_phone_circle`, `s7_dossier_highlight`, `s8_lock_circle`, `s8_shield_highlight`) + kiểm tra `pos` của `animated_counter` trên `s1`/`s7`.
  3. Xuất & soi mắt thường `source/face_qc_sheet.jpg` (`make_face_qc_sheet`).
  4. Chạy `python3 factory619/materialAndDraft/EP22/source/build_draft.py` → `motion-check EP22` → `gate0 EP22` (CHECK 1–2–3 PASS) → `gate EP22 4 --preview` (soi safezone) → `gate EP22 4 --workers 4 --encoder auto` → `gate EP22 5`.
