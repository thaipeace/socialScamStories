# PHIẾU THỰC THI – EP17 (V3): Một Giấc Mơ Đắt Giá (Tèo Cảnh Giác · Vùng Xám & Điểm Dừng)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D ≥ 1`, `breathing ≥ 1`, `eye_blink ≥ 2`, `mouth_sync ≥ 2`)** + **Level 3 (`CHECK 3`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP17` rồi `... gate0 EP17` | ☑ |
| 1 | Duyệt ảnh 9:16 (thử nghiệm Style A1/A2/B mới + tiến hóa tuổi tác tinh tế Anh Hai & con trai + không logo/chữ/cờ) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync`, `eye_gaze` qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg`) | `python3 factory619/_engine/run.py gate EP17 2 --placeholder` rồi `... gate EP17 4 --preview` | ☑ |
| 2 | Sinh giọng thật 6 voice độc lập (`Orus`, `Sulafat`, `Aoede`, `Leda`, `Kore`, `Charon`) + **nghe duyệt từng câu** | `python3 factory619/_engine/run.py gate EP17 2` → `... signoff EP17 --listen PASS --by "<tên>"` | ☑ |
| 3 | SFX/BGM + khớp foley với `film_burn`, `marker_draw`, `counter_tick`, `heartbeat`, `rain` + master | `python3 factory619/_engine/run.py gate EP17 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`) + overlay + render video | `python3 factory619/_engine/run.py gate EP17 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging + **Bảng CHECK 1–2–3** + QA 8 điểm + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`) → **DỪNG CHỜ DUYỆT STAGING** → ký duyệt điểm 2, 4, 5 | `... gate EP17 5` → `... signoff EP17 --point 2 4 5 --by "<tên>"` → `... gate EP17 5 --skip-render` | ☑ |
| 6 | Đóng gói phát hành (CHỈ chạy sau khi chủ kênh duyệt Staging bản mới nhất) | `python3 factory619/_engine/run.py gate EP17 6` | ☑ |
