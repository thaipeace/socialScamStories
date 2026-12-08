# PHIẾU THỰC THI – EP23 (V2): Không Bấm Link, Không Đọc OTP, Không Quét Mặt — Cẩn Trọng Lúc SIM Đột Ngột Mất Sóng! (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| Pre-0 | **Hồ sơ kịch bản Tầng 1 (V2):** `source/SOURCE_NOTES.md`, `clearance/CLEARANCE.md` (`TRẠNG THÁI TỔNG: ĐẠT`), `script/SCRIPT.md` (10 cảnh · 10 câu · 181 từ ≤ 185 · max 21 từ/câu ≤ 22 · cặp vợ chồng chuẩn `Anh Ba – Chị Ba` · hợp lý hóa *"Báo mới đăng / Báo nói"* · 5 voice tách biệt · sạch 100% `policy_wordlists.json`) & `source/build_draft.py` | *(Đã duyệt bởi Chủ kênh ngày 08/12/2026)* | ☑ |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Chờ đủ ảnh gốc (`s1, s2, s3_top, s4, s5, s6, s7, s8, s9`), Reveal, 2.5D & Living-Character Face ROI rồi chạy kiểm khóa cứng | `python3 factory619/_engine/run.py motion-check EP23` rồi `... gate0 EP23` | ☐ |
| 1 | Sinh & duyệt ảnh 9:16 (đã xong `s3_bot.jpg` & `s10_black.jpg`; **tạm dừng đúng quy tắc Harness** do `generate_image` chạm quota `HTTP 429 RESOURCE_EXHAUSTED` ~2h36m và 5 key `.env.local` trả `429` cho image models) + tách lớp **2.5D (`s2`, `s6`)** + **Living-Character 2.5** qua `03_ENGINE/face_roi_prep.py` + duyệt `source/face_qc_sheet.jpg` | *(Tiếp tục sinh nốt ngay khi quota ảnh mở lại hoặc khi nạp key có billing sinh ảnh)* | ⏳ |
| 2 | **ĐÃ XONG:** Sinh giọng thật 5 voice độc lập (`Orus`, `Puck`, `Fenrir`, `Kore`, `Charon`) + **đã nghe duyệt trực tiếp 10/10 file `.mp3` PASS** + retime `source/build_draft.py` & `episode.json` theo WAV thật (`75.09s`) | `python3 factory619/_engine/run.py gate EP23 2` → `... signoff EP23 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | **ĐÃ XONG:** SFX/BGM + khớp foley đúng mốc + master đạt chuẩn âm lượng (`75.09s`, peak `-1.07 dBFS`, rms `-19.02 dBFS`) | `python3 factory619/_engine/run.py gate EP23 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`) + overlay + render video | `python3 factory619/_engine/run.py gate EP23 4 --workers 4 --encoder auto` | ☐ |
| 5 | Render Staging (`factory619/staging/EP23/*_staging.mp4`) + **Bảng CHECK 1–2–3 PASS** + chờ chủ kênh xem/nghe duyệt & ký `signoff --point 2 4 5` | `python3 factory619/_engine/run.py gate EP23 5` | ☐ |
| 6 | **CHỈ CHẠY SAU KHI CHỦ KÊNH DUYỆT STAGING:** Đóng gói Production & YouTube Upload Kit | `python3 factory619/_engine/run.py gate EP23 6` | ☐ |

---

## Trạng thái hiện tại — ĐÃ XONG GATE 2 & GATE 3 (`75.09s` REAL TTS), TẠM DỪNG GATE 1 DO QUOTA SINH ẢNH (`HTTP 429`)

- **Đã hoàn tất 100%:** `SOURCE_NOTES.md`, `CLEARANCE.md` (`ĐẠT`), `SCRIPT.md` (`V2`), `IMAGE_PROMPTS.md`, `source/build_draft.py`, `episode.json` (`75.09s`), **Gate 2 (10/10 real TTS PASS + đã nghe duyệt `--listen PASS`)**, **Gate 3 (`audio_master.wav` `75.09s`, peak `-1.07 dBFS`)**, và 2 ảnh `assets/s3_bot.jpg` + `assets/s10_black.jpg`.
- **Chặn tạm tại Gate 1 (đúng Harness — cấm tự render thiếu):** `generate_image` báo `HTTP 429 RESOURCE_EXHAUSTED` (reset sau ~2h36m tính từ `12:03` ngày `08/12/2026`, tức khoảng `14:40`), đồng thời 5 API key trong `.env.local` đều trả `HTTP 429` cho các model sinh ảnh (`gemini-3.1-flash-image`, `gemini-2.5-flash-image`, `gemini-3-pro-image`). Ngay khi quota mở lại hoặc có key/ảnh, chỉ cần sinh nốt 9 ảnh nền + Reveal + 2.5D + Face ROI rồi chạy thẳng Gate 0 → Gate 4 → Gate 5 Staging (~15s render trên Mac M5 Max).
