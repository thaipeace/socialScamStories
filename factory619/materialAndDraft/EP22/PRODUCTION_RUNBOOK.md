# PHIẾU THỰC THI – EP22 (V5): Thấy Hình Trên Mạng, Đừng Vội Lấy Làm Ăn: Vi Bằng, Dùng AI Sửa Mẫu Vẫn Dính Luật & NĐ 341 / Điều 225 BLHS (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản V5 + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=8`, `mouth_sync=6` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX>=22`, `L3_Trans=5`, `split_screen=1`, `rack_focus=2`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP22` rồi `... gate0 EP22` | ☐ |
| 1 | Sinh & duyệt ảnh 9:16 (Tùng ~24t áo thun xám đậm + tạp dề nâu, Anh Hai 35t polo xanh xám, Bé Na 22t Hệ A2 áo thun ôm kem + quần short jeans + thước dây vàng vắt cổ bên máy may & giao diện AI trừu tượng, Chị Ba 35t Hệ A1 đầm ngắn xanh pastel, Thừa phát lại thường phục sau vai 0 sắc phục, bảng hiệu ngôi sao hư cấu 0 giống MrBeast/người thật, tập hồ sơ vi bằng ước lệ 0 chữ/0 con dấu/0 quốc huy, Zero Camera-Gaze) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP22 4 --preview` | ☐ |
| 2 | Sinh giọng thật 5 voice độc lập (`Puck`, `Orus`, `Leda`, `Kore`, `Charon`) + **nghe duyệt từng câu (10/10 PASS)** + retime `source/build_draft.py` theo độ dài WAV thật | `python3 factory619/_engine/run.py gate EP22 2` → `... signoff EP22 --listen PASS --by "Antigravity Audio QA"` | ☐ |
| 3 | SFX/BGM + khớp foley đúng mốc + master đạt chuẩn âm lượng | `python3 factory619/_engine/run.py gate EP22 3` | ☐ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`) + overlay + render video | `python3 factory619/_engine/run.py gate EP22 4 --workers 4 --encoder auto` | ☐ |
| 5 | Render Staging (`factory619/staging/EP22/EP22_HinhTrenMangDungVoiLamAn_staging.mp4`) + **Bảng CHECK 1–2–3 PASS** + soi khung hình `preview_frames` + chờ chủ kênh duyệt trước Gate 6 | `python3 factory619/_engine/run.py gate EP22 5` | ☐ |
| 6 | **CHỈ CHẠY SAU KHI CHỦ KÊNH DUYỆT STAGING & KÝ SIGNOFF** | `python3 factory619/_engine/run.py gate EP22 6` | ☐ |
