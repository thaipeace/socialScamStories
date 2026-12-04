# PHIẾU THỰC THI – EP21 (V3): Đưa Mặt Là Có Tiền? Ping Quét Mặt Trong Đêm, Giấy Mời Rửa Tiền & Kết Mở Chị Hai (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản V3 + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=6`, `mouth_sync=5` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX=22`, `L3_Trans=4` gồm `film_burn`, `split_screen=1`, `rack_focus=2`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP21` rồi `... gate0 EP21` | ☑ |
| 1 | Sinh & duyệt ảnh 9:16 (Tùng 20t áo thun xám đậm nhất quán + mệt thâm quầng ở `s3`, Tuấn ~28t sơ mi xanh đen lịch sự ở `s2`/`s4_bot` và cúi đầu cung kính ở `s9`, Chị Ba 35t Hệ A1 đầm xanh pastel ở `s6`, Chị Hai bóng lưng mờ ảo ánh xanh ngọc `#18C48E` ở `s9`, tờ giấy mời khổ lớn ước lệ tối giản 0 chữ/0 con dấu/0 quốc huy ở `s1`/`s5`/`s6`, Zero Camera-Gaze) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP21 4 --preview` | ☑ |
| 2 | Sinh giọng thật 5 voice độc lập (`Puck`, `Achird`, `Sulafat`, `Charon`, `Kore`) + **nghe duyệt từng câu (11/11 PASS)** + retime `source/build_draft.py` (`80.5s`) | `python3 factory619/_engine/run.py gate EP21 2` → `... signoff EP21 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley (`10/10` khớp, `0` lệch mốc) + master (`80.5s`, peak `-1.01 dBFS`, RMS `-18.93 dBFS`) | `python3 factory619/_engine/run.py gate EP21 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`, `2415` frames, `A=2·B=2·C=6·D=0`) + overlay + render video | `python3 factory619/_engine/run.py gate EP21 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging (`42.21 MB`, `80.5s`, `sha256: 9b64331d9f7fd83f`) + **Bảng CHECK 1–2–3 PASS** + QA **ĐẠT 8/8** (chủ kênh `Chu Kenh` ký duyệt điểm `2, 4, 5`) + soi khung hình QA (`s3/s5/s7` sạch) | `python3 factory619/_engine/run.py gate EP21 5` → `... signoff EP21 --point 2 4 5 --by "Chu Kenh"` → `... gate EP21 5 --skip-render` | ☑ |
| 6 | Đóng gói phát hành Production (`factory619/production/EP21/EP21_DuaMatLaCoTien_80s.mp4`, `42.21 MB`, SHA-256 `49431b0cba8d9906…`, kèm `SRT`, `Thumbnail 9:16 & 16:9`, `PUBLISH_PACKAGE_EP21.md`, `youtube_upload/`) | `python3 factory619/_engine/run.py gate EP21 6` | ☑ |
