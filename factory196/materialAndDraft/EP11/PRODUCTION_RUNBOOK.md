# PHIẾU THỰC THI (16:9 LONG-FORM 4–5+ PHÚT) – EP11: Người Biết Quá Nhiều

Lệnh chạy từ thư mục gốc dự án (`socialScamStories`).

| Gate | Việc | Lệnh | Xong |
| :-: | :--- | :--- | :-: |
| 0 | **TIẾN TRÌNH CHECK 1 → 2 → 3 bắt buộc (Làm mới · Sửa · Update):** Kịch bản 5 Hồi + Coda (≥ 240s) + Clearance ĐẠT (`CHECK 1`) + **Kế thừa Level 2 (`CHECK 2`: `beat_type`/`motion_level`, `2.5D ≥ 1`, `breathing ≥ 1`, `eye_blink ≥ 3`, `mouth_sync ≥ 3` khớp `.wav` thật)** + **Level 3 (`CHECK 3`)** + đồng bộ `source/build_draft.py` | `python3 factory196/_engine/run.py motion-check EP11` rồi `... gate0 EP11` | ☑ |
| 1 | Duyệt ảnh 16:9 (không letterbox, không chữ/logo/biển số, hình vào trước thoại 0.3s+) + chuẩn bị đủ **2.5D (`s00`, `s02`, `s08`, `s14` `_bg.jpg` + `_fg.png`)** + **Living-Character 2.5** (`eye_blink`, `mouth_sync` 3–4 trạng thái gồm `round_image`, `eye_gaze` ở `s14` khóa pixel qua `03_ENGINE/face_roi_prep.py`, duyệt bảng Face QC cận mặt `face_qc_sheet_v2.jpg`) + xem khung QA | `python3 factory196/_engine/run.py gate EP11 4 --preview` | ☑ |
| 2 | Sinh giọng thật (6 voice độc lập: `Orus`, `Puck`, `Leda`, `Algieba`, `Sulafat`, `Charon`) + căn lại timeline theo WAV thật bằng `source/build_draft.py` + **nghe duyệt `.mp3`** | `python3 factory196/_engine/run.py gate EP11 2` → `python3 factory196/materialAndDraft/EP11/source/build_draft.py` → `... signoff EP11 --listen PASS --by "<tên>"` | ☑ |
| 3 | SFX/BGM + khớp foley với chuyển động Level 2 & 3 (`phone_ring`/`phone_vibrate`/`notification`/`click`/`bank_ting`/`counter_tick`/`marker_draw`/`typing`/`message_send`/`impact`/`low_accent`) + master | `python3 factory196/_engine/run.py gate EP11 3` | ☑ |
| 4 | Timeline 1920x1080 + Visual Motion Level 3 (tự chặn nếu chưa qua CHECK 1–2–3; 4 worker `cv2`) + Chapter cards + Subtitle + Render video | `python3 factory196/_engine/run.py gate EP11 4 --workers 4 --encoder auto` | ☑ |
| 5 | Render staging + **Bảng CHECK 1–2–3** + QA 8 điểm + **Visual Motion QC 11 điểm** (`GATE5_QA_REPORT.md`; chữ ký cũ tự hết hiệu lực khi sửa/render mới) → **DỪNG CHỜ CHỦ KÊNH DUYỆT STAGING** → ký duyệt điểm 2, 4, 5 | `... gate EP11 5` → `... signoff EP11 --point 2 4 5 --by "<tên>"` → `... gate EP11 5 --skip-render` | ☑ *(ĐẠT 8/8)* |
| 6 | Đóng gói phát hành (chỉ chạy sau khi chủ kênh duyệt Staging bản mới nhất) | `python3 factory196/_engine/run.py gate EP11 6` | ☑ |

Ghi chú vòng sửa:
- v1 Staging dựng mới từ `story.txt` & `script/SCRIPT.md` theo chuẩn `HRN-MOTION-L3.0` (`Level 3 ⊃ Level 2 ⊃ Level 1`).
- v2 Staging (`EP11_NguoiBietQuaNhieu_254s_staging.mp4`, `254.1s`) & **Production Release** (`EP11_NguoiBietQuaNhieu_254s.mp4`, `109.91 MB`, `sha256: 9a84e50c77f39b98`): siết kín mạch truyện theo góp ý chủ kênh — rút lễ tân Lan khỏi `s03`, bỏ giải thích lộ ý sớm ở `s04` & `s09`, đổi `s11` sang góc Lan quay lưng khựng nhẹ ở tay nắm cửa kính ("hơi nhột"), bỏ sạch khung chat lộ tên ở `s15`. Chủ kênh đã duyệt Staging V2, ký Gate 5 **ĐẠT 8/8** và đóng gói hoàn tất **Gate 6 Production**.
