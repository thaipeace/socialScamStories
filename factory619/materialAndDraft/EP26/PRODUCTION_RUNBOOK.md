# PRODUCTION RUNBOOK – EP26 (`BayAoTrangSapCa` · Tèo Cảnh Giác)

- **Nhà máy:** `factory619` (`9:16` · `1080×1920` · `30fps`) · **Chuẩn Motion:** `HRN-MOTION-L3.0` (`"motion_upgrade": "level3"` · Check 1 → 2 → 3)
- **Nguồn sự thật duy nhất:** [`source/build_draft.py`](source/build_draft.py) → biên dịch [`episode.json`](episode.json) (`73.19s · 10 scenes · 11 lines · 177 words · max 18/line`)
- **Kịch bản:** [`script/SCRIPT.md`](script/SCRIPT.md) (`6 voice độc lập · Tập độc lập 100% không kết mở`)
- **Thẩm định pháp lý:** [`clearance/CLEARANCE.md`](clearance/CLEARANCE.md) (`TRẠNG THÁI TỔNG: ĐẠT`)

## Tiến độ 6 Gate (Cập nhật 11/12/2026 — Đã phát hành Production)
- [x] **Pre-Gate 0:** Hoàn thiện kịch bản V1 (`10 cảnh · 11 câu · 177/185 từ · 6 voice độc lập`), `CLEARANCE.md` (`ĐẠT`), `SOURCE_NOTES.md`, `IMAGE_PROMPTS.md`, đăng ký `VIGILANCE_LIBRARY_MAP.md`.
- [x] **Gate 1A (Toàn bộ ảnh nền, Reveal & 2.5D):** Đã sinh & kiểm duyệt đủ 17 file ảnh nền/reveal/BG (`s1..s10_black`, `s3/s5/s7/s8_reveal`, `s2/s6_bg`) + tách sạch 2/2 lớp tiền cảnh RGBA 2.5D (`s2_fg.png`, `s6_fg.png`) + khóa tọa độ `source/face_rois.json`.
- [x] **Gate 1B (Living-Character Face ROI):** Đã hoàn tất sinh & bake 29/29 file Face ROI pixel-locked (`shift=[0,0]`, `ring_L1` 2.05–7.13): `9 eye_blink` + `9 mouth_sync` (đủ `2× 4-state round`: `s4_top_me_mouth_round.jpg`, `s6_anhba_mouth_round.jpg`), xuất & duyệt trực quan `source/face_qc_sheet.jpg` (`9/9` hàng sạch không viền ghép).
- [x] **Gate 2 (TTS thật):** 11/11 câu `gemini-3.8-flash-tts` PASS (`Gacrux` · `Algenib` · `Orus` · `Aoede` · `Achird` · `Charon`), đã nghe kiểm tra trực tiếp tất cả `.mp3` (rõ chữ, chuẩn miền Nam, không lỗi dấu thanh), đã retime `episode.json` đúng `73.19s`.
- [x] **Gate 3 (Âm thanh đa lớp):** Hoàn tất `audio_manifest_gate3.json` (`Master 73.19s | peak -2.36 dBFS | rms -19.08 dBFS`).
- [x] **Gate 0 (Pre-flight):** **ĐẠT** — `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS` (`A=2 · B=2 · C=6 · D=0`, `2.5D=2 · Breathing=2 · Blink=9 · Mouth=9 (4-state=2) · SplitScreen=1 · RackFocus=2 · HeadTilt=2 · L3_FX=17 · L3_Trans=3`, khớp foley `14/14`).
- [x] **Gate 4 (Render Staging):** Hoàn tất Pass 2 sau khi căn chuẩn tọa độ khoanh đỏ (`s1`, `s4_bot`, `s5_reveal`), vùng highlight (`s7_reveal`) & nén gọn hộp Thẻ `NHỚ KỸ`: `2196 frames (73.19s @ 30fps)` trong `9.38s` (`234.1 fps`, `h264_videotoolbox`, `10w`, `apple_silicon_max`).
- [x] **Gate 5 (QA 8/8 PASS):** Chủ kênh đã duyệt Staging & ký `signoff` (`--listen PASS`, `--point 2 4 5`) trong `clearance/human_qa_signoff.json`; biên bản [`../../staging/EP26/GATE5_QA_REPORT.md`](../../staging/EP26/GATE5_QA_REPORT.md) đạt **8/8 PASS**, `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS`, `0` cảnh báo motion.
- [x] **Gate 6 (Production — `PRODUCED_READY_FOR_PUBLISH`):**
  - Master MP4 (`73.19s · 44.19 MB · SHA-256 4b5fcb574c0a1ee0…`): [`../../production/EP26/EP26_BayAoTrangSapCa_73s.mp4`](../../production/EP26/EP26_BayAoTrangSapCa_73s.mp4) & bản mirror [`../../../06_RENDERED_SHORTS/EP26_BayAoTrangSapCa_73s.mp4`](../../../06_RENDERED_SHORTS/EP26_BayAoTrangSapCa_73s.mp4)
  - Phụ đề SRT: [`../../production/EP26/EP26_BayAoTrangSapCa_73s.srt`](../../production/EP26/EP26_BayAoTrangSapCa_73s.srt)
  - Thumbnail tùy chỉnh 9:16 & 16:9: [`../../production/EP26/EP26_Thumbnail_9x16.jpg`](../../production/EP26/EP26_Thumbnail_9x16.jpg) · [`../../production/EP26/EP26_Thumbnail_16x9.jpg`](../../production/EP26/EP26_Thumbnail_16x9.jpg)
  - Gói xuất bản YouTube Upload Kit: [`../../production/EP26/PUBLISH_PACKAGE_EP26.md`](../../production/EP26/PUBLISH_PACKAGE_EP26.md) · [`../../production/EP26/release_manifest_gate6.json`](../../production/EP26/release_manifest_gate6.json)
