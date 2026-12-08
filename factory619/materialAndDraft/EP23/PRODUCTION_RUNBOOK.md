# PHIẾU THỰC THI – EP23 (V2): Không Bấm Link, Không Đọc OTP, Không Quét Mặt — Cẩn Trọng Lúc SIM Đột Ngột Mất Sóng! (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| Pre-0 | **Hồ sơ kịch bản Tầng 1 (V2):** `source/SOURCE_NOTES.md`, `clearance/CLEARANCE.md` (`TRẠNG THÁI TỔNG: ĐẠT`), `script/SCRIPT.md` (10 cảnh · 10 câu · 181 từ ≤ 185 · max 21 từ/câu ≤ 22 · cặp vợ chồng chuẩn `Anh Ba – Chị Ba` · hợp lý hóa *"Báo mới đăng / Báo nói"* · 5 voice tách biệt · sạch 100% `policy_wordlists.json`) & `source/build_draft.py` | *(Đã duyệt bởi Chủ kênh ngày 08/12/2026)* | ☑ |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 PASS:** `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS` (`A=2 · B=2 · C=6 · D=0`, `2.5D=2`, `Breathing=2`, `EyeBlink=8`, `MouthSync=7` gồm `4-state=2`, `SplitScreen=1`, `RackFocus=2`, `HeadTilt=2`, `L3_FX=31`, `L3_Trans=5`, Motion↔SFX khớp `12/12`) | `python3 factory619/_engine/run.py motion-check EP23` rồi `... gate0 EP23` | ☑ |
| 1 | **ĐÃ XONG & DUYỆT QC:** Đủ 10/10 ảnh nền (`s1`–`s9` + `s10_black`), 4 Reveal (`s4`, `s5`, `s7`, `s8`), 2 bộ tách lớp **2.5D (`s2_bg/fg`, `s6_bg/fg`, duyệt `source/parallax_fg_qc.jpg`)** + **Living-Character 2.5** (8 hàng nhân vật qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg` 8/8 sạch) | `python3 factory619/_engine/run.py gate EP23 4 --preview` | ☑ |
| 2 | **ĐÃ XONG:** Sinh giọng thật 5 voice độc lập (`Orus`, `Puck`, `Fenrir`, `Kore`, `Charon`) + **đã nghe duyệt trực tiếp 10/10 file `.mp3` PASS** + retime `source/build_draft.py` & `episode.json` theo WAV thật (`75.09s`) | `python3 factory619/_engine/run.py gate EP23 2` → `... signoff EP23 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | **ĐÃ XONG:** SFX/BGM + khớp foley đúng mốc (12/12) + master đạt chuẩn âm lượng (`75.09s`, peak `-1.07 dBFS`, rms `-19.02 dBFS`) | `python3 factory619/_engine/run.py gate EP23 3` | ☑ |
| 4 | **ĐÃ XONG:** Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, `apple_silicon_max`, 10 worker `h264_videotoolbox`, `8.58s @ ~262.6 fps`) + overlay + kiểm trực tiếp `preview_frames/` | `python3 factory619/_engine/run.py gate EP23 4 --encoder auto` | ☑ |
| 5 | **ĐÃ DUYỆT 8/8 PASS:** `factory619/staging/EP23/EP23_MatSongSimBayTien_75s_staging.mp4` (`75.09s`, `CHECK 1–2–3 PASS`, đã ký duyệt mục `2, 4, 5` bởi Chủ kênh) | `python3 factory619/_engine/run.py signoff EP23 --point 2 4 5 --by "Chủ kênh"` → `... gate EP23 5 --skip-render` | ☑ |
| 6 | **ĐÃ ĐÓNG GÓI PRODUCTION & YOUTUBE UPLOAD KIT:** Master MP4 (`production/EP23/` & `06_RENDERED_SHORTS/`), SRT, Thumbnail tùy chỉnh 9:16 & 16:9 chuẩn `youtube-packaging-teo-canh-giac` (`SIM BỖNG MẤT SÓNG! / ĐỪNG TƯỞNG LỖI MẠNG!`), `PUBLISH_PACKAGE_EP23.md`, `youtube_upload/`, `release_manifest_gate6.json` | `python3 factory619/_engine/run.py gate EP23 6` | ☑ |

---

## Trạng thái hiện tại — ĐÃ PHÁT HÀNH PRODUCTION (GATE 6 · 8/8 PASS)

- **Master MP4 (`9:16` · `75.09s` · `37.0 MB`):** `factory619/production/EP23/EP23_MatSongSimBayTien_75s.mp4` & `06_RENDERED_SHORTS/EP23_MatSongSimBayTien_75s.mp4`
- **Phụ đề SRT:** `factory619/production/EP23/EP23_MatSongSimBayTien_75s.srt`
- **Thumbnail tùy chỉnh:** `factory619/production/EP23/EP23_Thumbnail_9x16.jpg` & `EP23_Thumbnail_16x9.jpg`
- **YouTube Upload Kit:** `factory619/production/EP23/youtube_upload/` (`1_TITLE.txt`, `2_DESCRIPTION.txt`, `3_TAGS.txt`, `4_PINNED_COMMENT.txt`, `5_YOUTUBE_STUDIO_SETTINGS.md`)
- **Gói tổng hợp & Manifest:** `factory619/production/EP23/PUBLISH_PACKAGE_EP23.md` · `release_manifest_gate6.json`
