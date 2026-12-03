# PHIẾU THỰC THI – EP20 (V1): Bẫy Kết Nối Tuổi Trung Niên 48–55 (Tèo Cảnh Giác · Kết Mở Chuyên Gia IT–AI `EP08` ↔ `Ông Tám` & `Chị Hai` Mờ Ảo)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=5`, `mouth_sync=4` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX=29`, `split_screen=1`, `rack_focus=2`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP20` rồi `... gate0 EP20` | ☑ |
| 1 | Duyệt ảnh 9:16 (Cô Mai 52t nhất quán, Anh Quân ảo 55t, đạo cụ mâm cơm 1 người & hộp trà dây gai, Tay IT `EP08` hoodie xám đậm, Ông Tám & Chị Hai mờ ảo qua kính mưa, 0 logo/chữ/app thật) + **2.5D (`s2_bg/fg`, `s8_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP20 4 --preview` | ☑ |
| 2 | Sinh giọng thật 7 voice độc lập (`Zephyr`, `Orus`, `Aoede`, `Charon`, `Achird`, `Algieba`, `Kore`) + **nghe duyệt từng câu** + retime `source/build_draft.py` (`82.25s · 12/12 PASS`) | `python3 factory619/_engine/run.py gate EP20 2` → `... signoff EP20 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley (`bank_ting`, `notification`, `door_knock`, `click`, `glitch`, `marker_draw`, `keyboard`, `rain`, `impact`) + master (`82.25s · peak -1.07 dBFS · rms -19.28 dBFS`) | `python3 factory619/_engine/run.py gate EP20 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`, `47.14s @ 52.4 fps`, `2468 frames`) + overlay + render video | `python3 factory619/_engine/run.py gate EP20 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging (`40 MB`, `82.25s`) + **Bảng CHECK 1–2–3 PASS** + QA 8 điểm (**8/8 PASS**, 0 cảnh báo) + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`) + ký duyệt chủ kênh điểm `2, 4, 5` | `python3 factory619/_engine/run.py gate EP20 5` → `... signoff EP20 --point 2 4 5` → `... gate EP20 5 --skip-render` | ☑ |
| 6 | Đóng gói phát hành Production (`EP20_BayKetNoiTrungNien_82s.mp4` + YouTube Upload Kit + bản sao `06_RENDERED_SHORTS/`) | `python3 factory619/_engine/run.py gate EP20 6` | ☑ |
