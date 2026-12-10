# PHIẾU THỰC THI – EP24 (V2): Bẫy Tệp Cài Bảng Thưởng Tết, Màn Hình Trắng Nửa Đêm & Kết Mở Anh IT! (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| Pre-0 | **Hồ sơ kịch bản Tầng 1 (V2):** `source/SOURCE_NOTES.md`, `clearance/CLEARANCE.md` (`TRẠNG THÁI TỔNG: ĐẠT`), `script/SCRIPT.md` (11 cảnh · 15 câu · 181 từ ≤ 185 · max 16 từ/câu ≤ 22 · Vợ chồng `Anh Ba – Chị Ba` đối thoại tự nhiên & ngủ chung · Kết mở Vũ trụ `Anh IT` áo hoodie xám đậm `EP08`/`EP20` hiện hình nghĩ đến sếp **Bà Cô Mắt Mờ** & bóng ẩn mờ **Chị Hai** · 6 voice tách biệt · sạch 100% `policy_wordlists.json`) & `source/build_draft.py` | *(Đã nâng cấp V2 theo chỉ đạo Chủ kênh ngày 10/12/2026)* | ☑ |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 PASS:** `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS` (`A=2 · B=2 · C=7 · D=0`, `2.5D=2`, `Breathing=2`, `EyeBlink=10`, `MouthSync=10` gồm `4-state=2`, `SplitScreen=1`, `RackFocus=2`, `HeadTilt=2`, `L3_FX=31`, `L3_Trans=4`, Motion↔SFX khớp `13/13`) | `python3 factory619/_engine/run.py motion-check EP24` rồi `... gate0 EP24` | ☑ |
| 1 | **ĐÃ XONG & DUYỆT QC:** Đủ 11/11 ảnh nền (`s1`–`s10_coda` + `s10_black`), 5 Reveal (`s3`, `s5`, `s7`, `s8`, `s10_coda`), 2 bộ tách lớp **2.5D (`s2_bg/fg` couple, `s6_bg/fg`, duyệt `source/parallax_fg_qc.jpg`)** + **Living-Character 2.5** (10 hàng nhân vật qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg` 10/10 sạch) | `python3 factory619/_engine/run.py gate EP24 4 --preview` | ☑ |
| 2 | **ĐÃ XONG:** Sinh giọng thật 6 voice độc lập (`Orus`, `Kore`, `Zephyr`, `Puck`, `Achird`, `Charon`) + **đã nghe duyệt trực tiếp 15/15 file `.mp3` PASS** + retime `source/build_draft.py` & `episode.json` theo WAV thật (`75.32s`) | `python3 factory619/_engine/run.py gate EP24 2` → `... signoff EP24 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | **ĐÃ XONG:** SFX/BGM + khớp foley đúng mốc (13/13) + master đạt chuẩn âm lượng (`75.32s`, peak `-1.03 dBFS`, rms `-18.63 dBFS`) | `python3 factory619/_engine/run.py gate EP24 3` | ☑ |
| 4 | **ĐÃ XONG:** Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, `apple_silicon_max`, 10 worker `h264_videotoolbox`, `9.88s @ ~228.7 fps`, 27 khung QA `preview_frames/` đã kiểm duyệt trực tiếp) | `python3 factory619/_engine/run.py gate EP24 4 --encoder auto` | ☑ |
| 5 | **ĐÃ DUYỆT 8/8 PASS:** Chủ kênh duyệt Staging V2 (`signoff --point 2 4 5 --by "Chủ kênh"`), `factory619/staging/EP24/EP24_BayBangThuongTet_75s_staging.mp4` (`75.32s`, `8/8 PASS`, `CHECK 1–2–3 PASS`) | `python3 factory619/_engine/run.py signoff EP24 --point 2 4 5 --by "Chủ kênh"` → `... gate EP24 5 --skip-render` | ☑ |
| 6 | **ĐÃ PHÁT HÀNH PRODUCTION:** Master MP4 (`37.9 MB`, SHA `486d6a8786ac4435…`), mirror `06_RENDERED_SHORTS/`, phụ đề SRT, Thumbnail tùy chỉnh `9:16` & `16:9`, YouTube Upload Kit & cập nhật `01_SCAM_MAP/VIGILANCE_LIBRARY_MAP.md` | `python3 factory619/_engine/run.py gate EP24 6` | ☑ |

---

## Trạng thái hiện tại — ĐÃ PHÁT HÀNH PRODUCTION (GATE 6 HOÀN TẤT)

- **Video Master Production (`9:16` · `75.32s` · `37.9 MB`):** `factory619/production/EP24/EP24_BayBangThuongTet_75s.mp4` (mirror: `06_RENDERED_SHORTS/EP24_BayBangThuongTet_75s.mp4`)
- **Phụ đề SRT:** `factory619/production/EP24/EP24_BayBangThuongTet_75s.srt`
- **Thumbnail tùy chỉnh (`9:16` & `16:9`):** `factory619/production/EP24/EP24_Thumbnail_9x16.jpg` · `factory619/production/EP24/EP24_Thumbnail_16x9.jpg`
- **Gói xuất bản & Copy–Paste YouTube Studio:** `factory619/production/EP24/PUBLISH_PACKAGE_EP24.md` · `factory619/production/EP24/youtube_upload/`
- **Biên bản QA Gate 5 (`8/8 PASS`):** `factory619/staging/EP24/GATE5_QA_REPORT.md`
- **Khung QA (`27 khung`):** `factory619/staging/EP24/preview_frames/`
- **Bảng Face QC (`10/10 hàng sạch`):** `factory619/materialAndDraft/EP24/source/face_qc_sheet.jpg`
- **Bảng Parallax QC (`2/2 bộ sạch`):** `factory619/materialAndDraft/EP24/source/parallax_fg_qc.jpg`
