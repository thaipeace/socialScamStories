# PHIẾU THỰC THI – EP18 (V3): Bẫy Lây Mã QR Văn Phòng (Tèo Cảnh Giác · Kết Mở Hai Quân Sư Ông Tám & Bà Cô Mắt Mờ ↔ Chị Hai)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D ≥ 1`, `breathing ≥ 1`, `eye_blink ≥ 2`, `mouth_sync ≥ 2`)** + **Level 3 (`CHECK 3`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP18` rồi `... gate0 EP18` | ☑ |
| 1 | Duyệt ảnh 9:16 (Style A1 văn phòng + 0% sơ hở ở Hạnh + đồng bộ Ông Tám `EP14`, Cô Lành `EP05`, Chị Hai `EP10` + 0 logo/chữ/QR thật) + **2.5D (`s2_bg/fg`, `s8_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP18 4 --preview` | ☑ |
| 2 | Sinh giọng thật 8 voice độc lập (`Zephyr`, `Aoede`, `Puck`, `Leda`, `Charon`, `Algieba`, `Despina`, `Kore`) + **nghe duyệt từng câu** | `python3 factory619/_engine/run.py gate EP18 2` → `... signoff EP18 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley (`bank_ting` ×4, `glitch`, `marker_draw`, `counter_tick`, `impact`, `rain`) + master (`73.87s · peak -1.02 dBFS`) | `python3 factory619/_engine/run.py gate EP18 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`, `42.16s @ 52.6 fps`) + overlay + render video | `python3 factory619/_engine/run.py gate EP18 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging (`37.77 MB`) + **Bảng CHECK 1–2–3 PASS** + QA 8 điểm (**8/8 PASS**, 0 cảnh báo) + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`) + ký duyệt chủ kênh điểm `2, 4, 5` | `python3 factory619/_engine/run.py gate EP18 5` → `... signoff EP18 --point 2 4 5` → `... gate EP18 5 --skip-render` | ☑ |
| 6 | Đóng gói phát hành Production (`EP18_BayLayMaQRVanPhong_74s.mp4` + YouTube Upload Kit + bản sao `06_RENDERED_SHORTS/`) | `python3 factory619/_engine/run.py gate EP18 6` | ☑ |
