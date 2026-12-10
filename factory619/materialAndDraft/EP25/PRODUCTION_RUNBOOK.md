# PRODUCTION RUNBOOK – EP25 (`BayQuangCaoMaHiem` · Tèo Cảnh Giác)

- **Nhà máy:** `factory619` (`9:16` · `1080×1920` · `30fps`) · **Chuẩn Motion:** `HRN-MOTION-L3.0` (`"motion_upgrade": "level3"` · Check 1 → 2 → 3)
- **Nguồn sự thật duy nhất:** [`source/build_draft.py`](source/build_draft.py) → biên dịch [`episode.json`](episode.json) (`80.06s · 11 scenes · 15 lines · 183 words · max 17/line`)
- **Kịch bản:** [`script/SCRIPT.md`](script/SCRIPT.md) (`7 voice độc lập`)
- **Thẩm định pháp lý:** [`clearance/CLEARANCE.md`](clearance/CLEARANCE.md) (`TRẠNG THÁI TỔNG: ĐẠT`)

## Tiến độ 6 Gate (Cập nhật 10/12/2026 14:49 — Đã phát hành Production)
- [x] **Pre-Gate 0:** Hoàn thiện kịch bản V1 (`11 cảnh · 15 câu · 183/185 từ · 7 voice độc lập`), `CLEARANCE.md` (`ĐẠT`), `SOURCE_NOTES.md`, `IMAGE_PROMPTS.md`, khóa phân mảng canon Ông Tám ↔ Cô Lành trong `CAST_AND_VISUAL_STYLE.md`, đăng ký `VIGILANCE_LIBRARY_MAP.md`.
- [x] **Gate 1A (Toàn bộ ảnh nền, Reveal & 2.5D):** Đã sinh & duyệt đủ 20 file ảnh nền/reveal (`s1..s10_black`) + tách sạch 2/2 lớp tiền cảnh RGBA 2.5D (`s2_fg.png`, `s4a_fg.png`) + khóa tọa độ `source/face_rois.json`.
- [x] **Gate 1B (Living-Character Face ROI):** Đã hoàn tất sinh & bake 30/30 file Face ROI pixel-locked (`shift=[0,0]` / `[0,1]`, `ring_L1` 1.80–5.39): `11 eye_blink` + `10 mouth_sync` (đủ `2× 4-state round`: `s4a_na_mouth_round.jpg`, `s6_anhba_mouth_round.jpg`), xuất & duyệt trực quan `source/face_qc_sheet.jpg` (`11/11` hàng sạch không viền ghép).
- [x] **Gate 2 (TTS thật):** 15/15 câu `gemini-3.8-flash-tts` PASS, đã nghe kiểm tra trực tiếp tất cả `.mp3`, sửa & thu lại 5 câu lệch dấu thanh (`l1a`, `l1b`, `l4b`, `l6a`, `l7`), đã retime `episode.json` đúng `80.06s`.
- [x] **Gate 3 (Âm thanh đa lớp):** Hoàn tất `audio_manifest_gate3.json` (`Master 80.06s | peak -1.02 dBFS | rms -17.93 dBFS`).
- [x] **Gate 0 (Pre-flight):** **ĐẠT** — `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS` (`A=2 · B=2 · C=7 · D=0`, `2.5D=2 · Breathing=2 · Blink=11 · Mouth=10 (4-state=2) · SplitScreen=1 · RackFocus=2 · HeadTilt=2 · L3_FX=22 · L3_Trans=4`, khớp foley `16/16`).
- [x] **Gate 4 (Render Staging):** Render pass 2 sau tinh chỉnh vị trí overlay (`s9_coda` `+420.000.000đ` tránh mặt Cô Lành, gọn box `s4a/s5_bot/s6/s7`): `2402 frames (80.06s @ 30fps)` trong `22.38s` (`107.3 fps`, `h264_videotoolbox`, `10w`, `apple_silicon_max`).
- [x] **Gate 5 (QA 8/8 PASS):** Chủ kênh đã ký duyệt nghe thoại (`--listen PASS`) & các điểm `2, 4, 5` trong `clearance/human_qa_signoff.json`; biên bản [`../../staging/EP25/GATE5_QA_REPORT.md`](../../staging/EP25/GATE5_QA_REPORT.md) đạt **8/8 PASS**, `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS`, `0` cảnh báo motion.
- [x] **Gate 6 (Production — `PRODUCED_READY_FOR_PUBLISH`):**
  - Master MP4 (`80.06s · 40.55 MB · SHA-256 292c7c34622c474d…`): [`../../production/EP25/EP25_BayQuangCaoMaHiem_80s.mp4`](../../production/EP25/EP25_BayQuangCaoMaHiem_80s.mp4) & bản mirror [`../../../06_RENDERED_SHORTS/EP25_BayQuangCaoMaHiem_80s.mp4`](../../../06_RENDERED_SHORTS/EP25_BayQuangCaoMaHiem_80s.mp4)
  - Phụ đề SRT: [`../../production/EP25/EP25_BayQuangCaoMaHiem_80s.srt`](../../production/EP25/EP25_BayQuangCaoMaHiem_80s.srt)
  - Thumbnail tùy chỉnh 9:16 & 16:9: [`../../production/EP25/EP25_Thumbnail_9x16.jpg`](../../production/EP25/EP25_Thumbnail_9x16.jpg) · [`../../production/EP25/EP25_Thumbnail_16x9.jpg`](../../production/EP25/EP25_Thumbnail_16x9.jpg)
  - Gói xuất bản YouTube Upload Kit: [`../../production/EP25/PUBLISH_PACKAGE_EP25.md`](../../production/EP25/PUBLISH_PACKAGE_EP25.md) · [`../../production/EP25/release_manifest_gate6.json`](../../production/EP25/release_manifest_gate6.json)
