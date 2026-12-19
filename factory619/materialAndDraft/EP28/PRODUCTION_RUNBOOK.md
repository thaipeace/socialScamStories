# PRODUCTION RUNBOOK – EP28 (`BayBuaAppTaiXe` · V2 · Tèo Cảnh Giác)

- **Nhà máy:** `factory619` (`9:16` · `1080×1920` · `30fps`) · **Chuẩn Motion:** `HRN-MOTION-L3.0` (`"motion_upgrade": "level3"` · Check 1 → 2 → 3)
- **Nguồn sự thật duy nhất:** [`source/build_draft.py`](source/build_draft.py) → biên dịch [`episode.json`](episode.json) (`75.30s · 11 scenes · 12 lines · 181 words · max 20/line`)
- **Kịch bản:** [`script/SCRIPT.md`](script/SCRIPT.md) (`5 voice độc lập · Tập độc lập 100% · Đồng phục tài xế phản quang + cao trào hất tay + 2 cảnh câm sụp đổ`)
- **Thẩm định pháp lý:** [`clearance/CLEARANCE.md`](clearance/CLEARANCE.md) (`TRẠNG THÁI TỔNG: ĐẠT`)

## Tiến độ 6 Gate (Cập nhật 19/12/2026 — ĐÃ PHÁT HÀNH PRODUCTION GATE 6 · 8/8 PASS)
- [x] **Pre-Gate 0 (V2):** Nâng cấp đồng phục tài xế công nghệ hư cấu sạch logo (áo 2 tông xanh coban – cầu vai vàng ấm – 2 sọc phản quang bạc, nón đồng bộ, giá đỡ điện thoại ghi-đông & thùng giao hàng xám trơn); đẩy cao trào can ngăn & hất tay bỏ đi ở `s1` (`l1b` + `s1_reveal` + `l1c`); tách chuỗi sụp đổ thành 3 nhịp nhấn có **2 cảnh câm điện ảnh** (`s4a` `2.25s` nổ đỏ trên giá đỡ ghi-đông → `zoom_punch` `s4b` + `0.55s` lặng → `s5` ngập ngừng tim đập → `s6a` `2.40s` nổ dấu chặn đỏ & nón đồng phục rơi lăn xuống đường → `s6b`). Tổng `11 cảnh · 12 câu · 181/185 từ`.
- [x] **Gate 1A (Ảnh nền, Reveal & 2.5D V2):** Đã đồng bộ đồng phục toàn bộ `s1–s8` + sinh mới `s1_reveal`, `s4a`/`s4a_reveal`, `s6a`/`s6a_reveal`, cập nhật RGBA `s2_fg.png` & `s6b_fg.png` và khóa tọa độ `source/face_rois.json`.
- [x] **Gate 1B (Living-Character Face ROI V2):** Bake lại toàn bộ 29/29 file Face ROI trên nền đồng phục mới (`shift=[0, 0]`), duyệt trực quan `source/face_qc_sheet.jpg` (`9/9` hàng sạch không viền ghép, đủ `2× 4-state`: `s4b_hung` & `s6b_lan`).
- [x] **Gate 2 (TTS thật V2):** 12/12 câu `gemini-3.8-flash-tts` PASS (`Orus` · `Zephyr` · `Achird` · `Fenrir` · `Charon`), đã nghe kiểm trực tiếp tất cả `.mp3` (đã sửa sạch lỗi đọc `l6b` *"Ứng dụng độ"*), retime `episode.json` đúng `75.30s`.
- [x] **Gate 3 (Âm thanh đa lớp V2):** Hoàn tất `audio/mix/audio_manifest_gate3.json` (`Master 75.30s | peak -1.05 dBFS | rms -18.75 dBFS`; `Motion ↔ SFX Sync: khớp 18 · lệch 0`).
- [x] **Gate 0 (Pre-flight V2):** **ĐẠT** — `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS` (`A=2 · B=2 · C=7 · D=0`, `2.5D=2 · Breathing=2 · Blink=9 · Mouth=9 (4-state=2) · SplitScreen=1 · RackFocus=2 · HeadTilt=2 · L3_FX=30`, `0` lỗi & `0` cảnh báo).
- [x] **Gate 4 & Gate 5 (QA Staging V2 — `ĐẠT 8/8`):** Chủ kênh đã duyệt Staging V2 & ký `signoff` (`--listen PASS`, `--point 2 4 5`, `sha256: 8d2d1a58ccc171fc`) trong `clearance/human_qa_signoff.json`; biên bản [`../../staging/EP28/GATE5_QA_REPORT.md`](../../staging/EP28/GATE5_QA_REPORT.md) đạt **8/8 PASS**, `CHECK 1=PASS | CHECK 2=PASS | CHECK 3=PASS`, `0` cảnh báo motion.
- [x] **Gate 6 (Production — `PRODUCED_READY_FOR_PUBLISH`):**
  - Master MP4 (`75.30s · 50.99 MB · SHA-256 2741802335afb17d…`): [`../../production/EP28/EP28_BayBuaAppTaiXe_75s.mp4`](../../production/EP28/EP28_BayBuaAppTaiXe_75s.mp4) & bản mirror [`../../../06_RENDERED_SHORTS/EP28_BayBuaAppTaiXe_75s.mp4`](../../../06_RENDERED_SHORTS/EP28_BayBuaAppTaiXe_75s.mp4)
  - Phụ đề SRT: [`../../production/EP28/EP28_BayBuaAppTaiXe_75s.srt`](../../production/EP28/EP28_BayBuaAppTaiXe_75s.srt)
  - Thumbnail tùy chỉnh 9:16 & 16:9: [`../../production/EP28/EP28_Thumbnail_9x16.jpg`](../../production/EP28/EP28_Thumbnail_9x16.jpg) · [`../../production/EP28/EP28_Thumbnail_16x9.jpg`](../../production/EP28/EP28_Thumbnail_16x9.jpg)
  - Gói xuất bản YouTube Upload Kit: [`../../production/EP28/PUBLISH_PACKAGE_EP28.md`](../../production/EP28/PUBLISH_PACKAGE_EP28.md) · [`../../production/EP28/release_manifest_gate6.json`](../../production/EP28/release_manifest_gate6.json) · [`../../production/EP28/youtube_upload/`](../../production/EP28/youtube_upload/)
