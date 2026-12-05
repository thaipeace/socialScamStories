# PHIẾU THỰC THI – EP22 (V6): Thấy Hình Trên Mạng, Đừng Vội Lấy Làm Ăn: Vi Bằng, Dùng AI Sửa Mẫu Vẫn Dính Luật (Tèo Cảnh Giác)

Lệnh chạy từ thư mục gốc dự án (`/Users/thainguyendev/projects/socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc:** Kịch bản V6 (đã bỏ số hiệu nghị định/điều luật và mức phạt cứng cho an toàn pháp lý bền vững) + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `2.5D=2`, `breathing=2`, `eye_blink=9`, `mouth_sync=8` gồm `4-state=2`)** + **Level 3 (`CHECK 3`: `L3_FX=30`, `L3_Trans=5`, `split_screen=1`, `rack_focus=2`)** + đồng bộ `source/build_draft.py` | `python3 factory619/_engine/run.py motion-check EP22` rồi `... gate0 EP22` | ☑ |
| 1 | Sinh & duyệt ảnh 9:16 (Tùng ~24t áo thun xám đậm + tạp dề nâu, Anh Hai 35t polo xanh xám, Bé Na 22t Hệ A2 áo thun ôm kem + quần short jeans + thước dây vàng vắt cổ bên máy may & giao diện AI trừu tượng, Chị Ba 35t Hệ A1 đầm ngắn xanh pastel, Thừa phát lại thường phục sau vai 0 sắc phục, bảng hiệu ngôi sao hư cấu 0 giống MrBeast/người thật, tập hồ sơ vi bằng ước lệ 0 chữ/0 con dấu/0 quốc huy, Zero Camera-Gaze) + **2.5D (`s2_bg/fg`, `s6_bg/fg`)** + **Living-Character 2.5** (`eye_blink=9`, `mouth_sync=8` gồm 2 bộ 4-state qua `03_ENGINE/face_roi_prep.py`, duyệt `source/face_qc_sheet.jpg` 9/9 hàng sạch) | `python3 factory619/_engine/run.py gate EP22 4 --preview` | ☑ |
| 2 | Sinh giọng thật 5 voice độc lập (`Puck`, `Orus`, `Leda`, `Kore`, `Charon`) + **nghe duyệt từng câu (10/10 PASS, gồm 3 câu cập nhật V6 `l1, l6, l8b`)** + retime `source/build_draft.py` theo độ dài WAV thật | `python3 factory619/_engine/run.py gate EP22 2` → `... signoff EP22 --listen PASS --by "Antigravity Audio QA"` | ☑ |
| 3 | SFX/BGM + khớp foley đúng mốc (13/13) + master đạt chuẩn âm lượng (`78.51s`, peak `-1.06 dBFS`, rms `-18.38 dBFS`) | `python3 factory619/_engine/run.py gate EP22 3` | ☑ |
| 4 | Timeline 9:16 + Visual Motion Level 3 (nhãn `TÈO CẢNH GIÁC`, 4 worker `cv2`, 14.49s @ ~162.5 fps) + overlay + render video | `python3 factory619/_engine/run.py gate EP22 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render Staging (`factory619/staging/EP22/EP22_HinhTrenMangDungVoiLamAn_79s_staging.mp4`, `42.45 MB`) + **Bảng CHECK 1–2–3 PASS** + **8/8 PASS** (đã ký duyệt mục `2, 4, 5` bởi Chủ kênh) | `python3 factory619/_engine/run.py gate EP22 5 --skip-render` | ☑ |
| 6 | **Đã đóng gói Production & YouTube Upload Kit** (`factory619/production/EP22/` + `06_RENDERED_SHORTS/EP22_HinhTrenMangDungVoiLamAn_79s.mp4` + custom Thumbnail 9:16/16:9 chuẩn `youtube-packaging-teo-canh-giac`) | `python3 factory619/_engine/run.py gate EP22 6` | ☑ |

---

## Trạng thái hiện tại — ĐÃ PHÁT HÀNH PRODUCTION (GATE 6 · 8/8 PASS)

- **Master MP4 (`9:16`):** `factory619/production/EP22/EP22_HinhTrenMangDungVoiLamAn_79s.mp4` & `06_RENDERED_SHORTS/EP22_HinhTrenMangDungVoiLamAn_79s.mp4` (`78.51s`, `42.45 MB`)
- **Phụ đề SRT:** `factory619/production/EP22/EP22_HinhTrenMangDungVoiLamAn_79s.srt`
- **Thumbnail tùy chỉnh:** `factory619/production/EP22/EP22_Thumbnail_9x16.jpg` & `EP22_Thumbnail_16x9.jpg`
- **YouTube Upload Kit:** `factory619/production/EP22/youtube_upload/` (`1_TITLE.txt`, `2_DESCRIPTION.txt`, `3_TAGS.txt`, `4_PINNED_COMMENT.txt`, `5_YOUTUBE_STUDIO_SETTINGS.md`)
- **Gói tổng hợp & Manifest:** `factory619/production/EP22/PUBLISH_PACKAGE_EP22.md` · `release_manifest_gate6.json`
