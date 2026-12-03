# PHIẾU THỰC THI – EP19 (V3): Cha Mẹ Trên 60 Mua Hàng Mạng — Đơn 107 Ngàn & Bẫy Chia Sẻ Màn Hình (`BayShipper107Ngan`)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản V3 + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=4`, `eye_blink=9`, `mouth_sync=6` gồm 2 bộ 4-state)** + **Level 3 (`CHECK 3`: `split_screen=1`, `L3_FX=30`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP19` rồi `... gate0 EP19` | ☑ |
| 1 | Duyệt ảnh 9:16 (`Ông Tư` 64t đeo kính lão + `Chị Ba` Hệ A1 váy xanh pastel + 0 logo/chữ/QR thật) + **2.5D (`s2_bg/fg`, `s7_bg/fg`)** + **Living-Character 2.5** (`23` ảnh ROI qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP19 4 --preview` | ☑ |
| 2 | Sinh giọng thật 6 voice độc lập (`Kore`, `Algenib`, `Achird`, `Aoede`, `Fenrir`, `Charon`) · `12/12 PASS` + **nghe duyệt từng câu** | `python3 factory619/_engine/run.py gate EP19 2` → `... signoff EP19 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley (`bank_ting`, `phone_vibrate`, `marker_draw`, `counter_tick`, `call_end`, `light_switch`, `glitch`, `impact`) + master (`80.04s · peak -1.03 dBFS`) | `python3 factory619/_engine/run.py gate EP19 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`, `59.31s @ 40.5 fps`) + overlay + render video | `python3 factory619/_engine/run.py gate EP19 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging (`40.81 MB`, `80.04s`) + **Bảng CHECK 1–2–3 PASS** + **QA 8/8 PASS** + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`) + ký duyệt chủ kênh điểm `2, 4, 5` | `python3 factory619/_engine/run.py gate EP19 5` → `... signoff EP19 --point 2 4 5` → `... gate EP19 5 --skip-render` | ☑ |
| 6 | Đóng gói phát hành Production (`EP19_BayShipper107Ngan_80s.mp4` + YouTube Upload Kit + bản sao `06_RENDERED_SHORTS/`) | `python3 factory619/_engine/run.py gate EP19 6` | ☑ |
