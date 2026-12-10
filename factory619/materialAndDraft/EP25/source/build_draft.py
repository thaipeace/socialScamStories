# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP25` (`BayQuangCaoMaHiem` · V1).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V1: Chuyển hóa 100% chất liệu hư cấu không trùng bài báo gốc; nhân vật chính Business Girl `Na` ~26t Hệ A2 hiện đại, mát mẻ, lôi cuốn, dày dạn kinh nghiệm cung ứng B2B; bẫy ép mã hiệu/quy chuẩn xuất xứ + bảo tự chọn kho → ăn cơm cùng Chị Tư tra mạng không ra nhưng lướt mạng xã hội bật quảng cáo kho đúng y mã → đầu tư 2 góc máy cân não trước cú cọc `20tr` (`s4a` 2.5D #2 + `s4b` cận tay 1.15s nhịp câm `heartbeat`) → phớt gọn bài cũ "sai nội dung" bằng bản lĩnh dừng tay & gọi video → chặn sạch cả hai → Anh Ba bóc trần lưới quảng cáo theo lịch sử tìm kiếm → Coda Vũ trụ Anh IT `Achird` danh sách hàng loạt đầu mối B2B `+420tr` & Cô Lành `EP05`/`EP18`/`EP24` phớt qua 100% câm thoại gập kính lão).
  - 7 voice độc lập tách biệt 100% (`Leda` Na · `Orus` Anh Ba · `Zephyr` Chị Tư · `Fenrir` Khách đặt giả · `Aoede` Kho giả · `Charon` Người Bóc Trần · `Achird` Anh IT phòng tối).
  - Tự động căn timeline theo độ dài WAV thật (`audio/tts/tts_manifest_gate2.json`) và nạp ROI từ `source/face_rois.json`.
"""
from __future__ import annotations

import json
from pathlib import Path

EP_DIR = Path(__file__).resolve().parent.parent
OUT_JSON = EP_DIR / "episode.json"
TTS_MANIFEST = EP_DIR / "audio" / "tts" / "tts_manifest_gate2.json"
FACE_ROIS_FILE = Path(__file__).resolve().parent / "face_rois.json"


def r2(x: float) -> float:
    return round(float(x), 2)


def load_wav_durations() -> dict[str, float]:
    defaults = {
        "l1a": 4.65,
        "l1b": 2.35,
        "l2": 4.70,
        "l3a": 2.15,
        "l3b": 4.25,
        "l4a": 4.10,
        "l4b": 4.80,
        "l4c": 3.40,
        "l5a": 3.55,
        "l5b": 2.25,
        "l5c": 2.00,
        "l6a": 3.25,
        "l6b": 5.00,
        "l7": 5.20,
        "l8": 4.60,
    }
    if not TTS_MANIFEST.is_file():
        return defaults
    try:
        m = json.loads(TTS_MANIFEST.read_text(encoding="utf-8"))
        for ln in m.get("lines", []):
            lid = ln.get("line_id")
            dur = (ln.get("metrics") or {}).get("duration_sec")
            if lid and dur and float(dur) > 0.5:
                defaults[lid] = float(dur)
    except Exception:
        pass
    return defaults


def load_face_rois() -> dict:
    defaults = {
        "s1_na_eye": [0.240, 0.395, 0.390, 0.445],
        "s1_na_mouth": [0.270, 0.450, 0.375, 0.495],
        "s1_anhba_eye": [0.600, 0.375, 0.745, 0.425],
        "s1_anhba_mouth": [0.620, 0.430, 0.725, 0.475],
        "s1_phone_circle": [0.400, 0.520, 0.580, 0.660],
        "s2_na_eye": [0.420, 0.365, 0.585, 0.420],
        "s3_chitu_eye": [0.200, 0.395, 0.340, 0.445],
        "s3_chitu_mouth": [0.220, 0.450, 0.325, 0.495],
        "s3_na_eye": [0.605, 0.385, 0.755, 0.435],
        "s3_na_mouth": [0.625, 0.440, 0.735, 0.485],
        "s3_ad_circle": [0.380, 0.620, 0.620, 0.790],
        "s4a_chitu_eye": [0.210, 0.375, 0.355, 0.425],
        "s4a_chitu_mouth": [0.230, 0.430, 0.335, 0.475],
        "s4a_na_eye": [0.580, 0.395, 0.740, 0.448],
        "s4a_na_mouth": [0.605, 0.455, 0.720, 0.502],
        "s4a_docs_highlight": [0.160, 0.620, 0.540, 0.770],
        "s4b_na_eye": [0.520, 0.275, 0.750, 0.345],
        "s4b_na_mouth": [0.555, 0.360, 0.715, 0.420],
        "s5_top_na_eye": [0.400, 0.280, 0.620, 0.365],
        "s5_top_na_mouth": [0.430, 0.385, 0.595, 0.455],
        "s5_bot_graph_circle": [0.180, 0.580, 0.820, 0.850],
        "s6_na_eye": [0.215, 0.390, 0.365, 0.442],
        "s6_na_mouth": [0.235, 0.448, 0.345, 0.495],
        "s6_anhba_eye": [0.585, 0.370, 0.745, 0.425],
        "s6_anhba_mouth": [0.605, 0.430, 0.725, 0.480],
        "s6_history_highlight": [0.330, 0.600, 0.670, 0.760],
        "s7_trap_circle": [0.150, 0.100, 0.850, 0.640],
        "s7_shield_highlight": [0.120, 0.690, 0.880, 0.725],
    }
    if FACE_ROIS_FILE.is_file():
        try:
            saved = json.loads(FACE_ROIS_FILE.read_text(encoding="utf-8"))
            defaults.update(saved)
        except Exception:
            pass
    return defaults


def build() -> dict:
    durs = load_wav_durations()
    rois = load_face_rois()
    has_real_tts = TTS_MANIFEST.is_file()

    # Scene 1: HOOK — Văn phòng sáng: Na sốc vì bay 20tr dù dừng liền + Anh Ba hỏi vặn
    s1_start = 0.0
    l1a_start = 0.32
    l1b_start = r2(l1a_start + durs["l1a"] + 0.18)
    s1_circle_at = r2(l1a_start + 0.65)
    s1_end = r2(l1b_start + durs["l1b"] + 0.34)

    # Scene 2: Hồi tưởng sáng (2.5D #1 · Na nhận cuộc gọi ép thương hiệu + chuẩn xuất xứ, bảo tự chọn kho)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.34)
    s2_end = r2(l2_start + durs["l2"] + 0.38)

    # Scene 3: Bữa cơm trưa cùng Chị Tư — tra mạng không ra → lướt mạng hiện quảng cáo đúng y mã
    s3_start = s2_end
    l3a_start = r2(s3_start + 0.30)
    l3b_start = r2(l3a_start + durs["l3a"] + 0.18)
    s3_reveal_at = r2(l3b_start + max(0.85, durs["l3b"] * 0.28))
    s3_circle_at = r2(s3_reveal_at + 0.28)
    s3_end = r2(l3b_start + durs["l3b"] + 0.38)

    # Scene 4a: Trọng tâm tâm lý (2.5D #2 · Bàn làm việc: Chị Tư hỏi vặn ↔ Na giải thích 2 tầng lý lẽ kinh nghiệm)
    s4a_start = s3_end
    l4a_start = r2(s4a_start + 0.32)
    l4b_start = r2(l4a_start + durs["l4a"] + 0.18)
    s4a_hl_at = r2(l4a_start + 0.55)
    s4a_end = r2(l4b_start + durs["l4b"] + 0.34)

    # Scene 4b: Cắt góc cận tay & ánh mắt — 1.15s nhịp câm heartbeat → quyết định chuyển 20tr → bank_ting
    s4b_start = s4a_end
    l4c_start = r2(s4b_start + 1.15)
    s4b_reveal_at = r2(l4c_start + max(1.90, durs["l4c"] - 0.55))
    s4b_end = r2(max(l4c_start + durs["l4c"] + 0.55, s4b_reveal_at + 0.95))

    # Scene 5: Split-screen trên–dưới — phớt gọn "sai nội dung" → gọi video → [1.0s phone_ring→call_end] → chặn cả hai
    s5_start = s4b_end
    l5a_start = r2(s5_start + 0.32)
    l5b_start = r2(l5a_start + durs["l5a"] + 0.18)
    s5_call_at = r2(l5b_start + durs["l5b"] + 0.08)
    s5_reveal_at = r2(s5_call_at + 0.88)
    l5c_start = r2(s5_reveal_at + 0.14)
    s5_end = r2(l5c_start + durs["l5c"] + 0.38)

    # Scene 6: Văn phòng — Na hỏi sao cùng ruột ↔ Anh Ba bóc trần gài mã hiếm thả quảng cáo theo lịch sử tìm
    s6_start = s5_end
    l6a_start = r2(s6_start + 0.32)
    l6b_start = r2(l6a_start + durs["l6a"] + 0.18)
    s6_reveal_at = r2(l6b_start + 0.30)
    s6_hl_at = r2(s6_reveal_at + 0.35)
    s6_end = r2(l6b_start + durs["l6b"] + 0.38)

    # Scene 7: Bóc trần 1 câu duy nhất (l7 Người Bóc Trần)
    s7_start = s6_end
    l7_start = r2(s7_start + 0.34)
    s7_reveal_at = r2(l7_start + max(0.75, durs["l7"] * 0.24))
    s7_circle_at = r2(s7_reveal_at + 0.26)
    s7_hl_at = r2(l7_start + max(1.95, durs["l7"] * 0.55))
    s7_end = r2(l7_start + durs["l7"] + 0.40)

    # Scene 8: Thẻ NHỚ KỸ (5.0s không thoại trên nền văn phòng sáng dịu)
    s8_start = s7_end
    s8_end = r2(s8_start + 5.00)

    # Scene 9: KẾT MỞ VŨ TRỤ — Anh IT hoodie xám trước danh sách hàng loạt đầu mối B2B (+420tr) + 1.8s câm Cô Lành phớt qua gập kính
    s9_start = s8_end
    l8_start = r2(s9_start + 0.38)
    s9_reveal_at = r2(l8_start + max(2.20, durs["l8"] - 0.30))
    s9_end = r2(max(l8_start + durs["l8"] + 1.85, s9_reveal_at + 2.15))

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.6s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.60)

    total_dur = s10_end

    def blink_times(start: float, end: float, offset: float = 1.10, step: float = 2.85) -> list[float]:
        pts = []
        t = start + offset
        while t < end - 0.42:
            pts.append(r2(t))
            t += step
        if not pts and (end - start) > 1.0:
            pts.append(r2((start + end) * 0.5))
        return pts

    ep = {
        "episode_id": "EP25",
        "slug": "BayQuangCaoMaHiem",
        "title": "Bay 20 Triệu Dù Thấy Mùi Dừng Liền! Bẫy Mã Hiếm & Quảng Cáo Theo Lịch Sử Tìm Kiếm",
        "version": "v1-level3-teo-canh-giac-real-tts" if has_real_tts else "v1-level3-teo-canh-giac-draft",
        "scam_family": "VAR-ALG-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "DÂN CUNG ỨNG LÃO LUYỆN VẪN SẬP BẪY!",
            "title": "Thấy mùi dừng liền không chuyển thêm… sao vẫn bay 20 triệu?",
            "start": 0.25,
            "end": r2(min(5.00, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_bay_hai_chuc_trieu",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook viral 0.3s: Business Girl Na sốc vì bay 20 triệu dù dừng liền khi thấy mùi, Anh Ba hỏi vặn kho tự tìm sao vẫn dính + animated_counter -20tr + red_circle_draw + Living-Char Na & Anh Ba",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.50, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_na_blink.jpg",
                        "region": rois["s1_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.05, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l1a"],
                        "region": rois["s1_na_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_na_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_na_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_anhba_blink.jpg",
                        "region": rois["s1_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.65, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l1b"],
                        "region": rois["s1_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.32,
                        "end": r2(s1_end - 0.15),
                        "from_val": 0,
                        "to_val": -20000000,
                        "count_dur": 1.35,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "",
                        "suffix": "",
                        "label": "TIỀN CỌC ĐẦU ĐÃ MẤT",
                        "pos": [0.50, 0.305],
                        "easing": "ease_out",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s1_phone_circle"],
                        "at": s1_circle_at,
                        "dur": 0.45,
                        "end": r2(s1_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.16,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
            },
            {
                "id": "s2_hoi_tuong_ep_ma_hieu_xuat_xu",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng sáng tại văn phòng: Khách giả gọi đặt 100 máy lọc không khí ép thương hiệu & chuẩn xuất xứ nhưng bảo tự chọn kho để hạ phòng vệ + Rack Focus + Breathing + Head Micro-Tilt + phone_waveform + Na blink",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.04, 1.06],
                    "focus": [[0.47, 0.50], [0.53, 0.48]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "parallax": {
                    "camera": "pan_right",
                    "dolly": [1.04, 1.07],
                    "shift_x": [-8.0, 8.0],
                    "shift_y": [0.0, -1.5],
                    "focus": [0.50, 0.48],
                    "strength": 0.85,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s2_bg.jpg",
                            "depth": 0.40,
                            "blur_from": 0.6,
                            "blur_to": 3.8,
                            "blur_at": r2(s2_start + 0.8),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.6,
                            "breathe_period": 3.6,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.72],
                            "tilt_speaker": "ke_gia_danh",
                            "tilt_line_ids": ["l2"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_na_blink.jpg",
                        "region": rois["s2_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.15, 2.7),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_gia_danh",
                        "line_ids": ["l2"],
                        "start": l2_start,
                        "end": r2(s2_end - 0.14),
                        "pos": [0.50, 0.205],
                        "label": "KHÁCH ĐẶT HÀNG",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.68],
                        "radius": [0.24, 0.16],
                        "color": [125, 205, 255],
                        "intensity": 0.18,
                        "mode": "pulse",
                        "start": r2(s2_start + 0.20),
                        "end": r2(s2_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.12,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_an_com_tra_mang_hien_quang_cao",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Quán cơm trưa cùng Chị Tư: tra mạng không ra mã hiếm → detail_reveal ăn xong lướt mạng xã hội bật bài quảng cáo kho đúng y mã hiếm + red_circle_draw + Living-Char Chị Tư & Na",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.04, 1.07],
                    "focus": [[0.52, 0.48], [0.48, 0.46]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s3_reveal.jpg",
                        "at": s3_reveal_at,
                        "dur": 0.32,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_chitu_blink.jpg",
                        "region": rois["s3_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.00, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l3a"],
                        "region": rois["s3_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_na_blink.jpg",
                        "region": rois["s3_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.60, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l3b"],
                        "region": rois["s3_na_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_na_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_na_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_ad_circle"],
                        "at": s3_circle_at,
                        "dur": 0.45,
                        "end": r2(s3_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.12,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s4a_can_nao_hai_chuc_trieu_ban_lam_viec",
                "image": "assets/s4a.jpg",
                "start": s4a_start,
                "end": s4a_end,
                "beat_type": "climax",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 trọng tâm tâm lý tại bàn làm việc: Chị Tư hỏi vặn ảnh lệnh 200tr chưa nổi ↔ Business Girl Na bình tĩnh phân tích 2 tầng lý lẽ kinh nghiệm bên vỏ bọc kho chỉn chu + Rack Focus + Breathing + Head Micro-Tilt + 4-state Na #1 + Chị Tư",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.07, 1.03],
                    "focus": [[0.48, 0.48], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "parallax": {
                    "camera": "pull_out",
                    "dolly": [1.08, 1.03],
                    "shift_x": [4.0, -4.0],
                    "shift_y": [-1.5, 1.0],
                    "focus": [0.50, 0.48],
                    "strength": 0.82,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s4a_bg.jpg",
                            "depth": 0.42,
                            "blur_from": 3.4,
                            "blur_to": 0.8,
                            "blur_at": r2(l4b_start),
                            "blur_dur": 2.0,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s4a_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.5,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.55, 0.72],
                            "tilt_speaker": "be_na",
                            "tilt_line_ids": ["l4b"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s4a_chitu_blink.jpg",
                        "region": rois["s4a_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4a_start, s4a_end, 1.05, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l4a"],
                        "region": rois["s4a_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4a_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s4a.jpg",
                        "open_image": "assets/s4a_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4a_na_blink.jpg",
                        "region": rois["s4a_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4a_start, s4a_end, 1.65, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l4b"],
                        "region": rois["s4a_na_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4a.jpg",
                        "mid_image": "assets/s4a_na_mouth_mid.jpg",
                        "open_image": "assets/s4a_na_mouth_open.jpg",
                        "round_image": "assets/s4a_na_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                        "layer": "fg",
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s4a_docs_highlight"],
                        "at": s4a_hl_at,
                        "dur": 0.52,
                        "end": r2(s4a_end - 0.15),
                        "color": [250, 200, 65],
                        "opacity": 0.30,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.14,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s4b_can_ngon_tay_chuyen_coc_20tr",
                "image": "assets/s4b.jpg",
                "start": s4b_start,
                "end": s4b_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cắt góc cận tay & ánh mắt: 1.15s nhịp câm heartbeat ngón tay Na lơ lửng trên nút Chuyển 20tr → cân rủi ro chốt 'hợp lý, chuyển!' → detail_reveal màn hình bấm chuyển thành công + chromatic_pulse + shakes nhẹ + Living-Char Na",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.52], [0.48, 0.55]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4b_reveal.jpg",
                        "at": s4b_reveal_at,
                        "dur": 0.26,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4b_na_blink.jpg",
                        "region": rois["s4b_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4b_start, s4b_end, 0.85, 2.7),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l4c"],
                        "region": rois["s4b_na_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4b.jpg",
                        "mid_image": "assets/s4b_na_mouth_mid.jpg",
                        "open_image": "assets/s4b_na_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s4b_reveal_at,
                        "dur": 0.28,
                        "shift_px": 6,
                        "zoom_blur": 0.016,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.18,
                        "vignette": 0.16,
                        "grain": 0.006,
                    },
                ],
                "shakes": [{"at": s4b_reveal_at, "amp": 10}],
                "transition_in": {"type": "zoom_punch", "dur": 0.26},
            },
            {
                "id": "s5_split_phot_qua_sai_noi_dung_chan_sach",
                "image": "assets/s5_bot.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên Na phớt gọn bài cũ 'sai nội dung', bấm gọi video → detail_reveal cả Khách lẫn Kho đồng loạt Đã chặn + Living-Char Na ↔ Panel dưới phòng tối đôi tay tắt 2 máy bên đồ thị từ khóa & dấu tích xanh +20tr",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.50,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s5_top.jpg",
                            "speaker": "be_na",
                            "line_ids": ["l5b", "l5c"],
                            "label": "",
                            "label_rgb": [220, 235, 255],
                            "waveform": False,
                            "crop_x": 0.50,
                            "crop_y": 0.45,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.04, 1.00],
                                "focus": [[0.50, 0.46], [0.50, 0.50]],
                            },
                            "detail_fx": [
                                {
                                    "type": "detail_reveal",
                                    "image": "assets/s5_top_reveal.jpg",
                                    "at": s5_reveal_at,
                                    "dur": 0.26,
                                },
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s5_top_na_blink.jpg",
                                    "region": rois["s5_top_na_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s5_start, s5_end, 1.25, 2.9),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "be_na",
                                    "line_ids": ["l5b", "l5c"],
                                    "region": rois["s5_top_na_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s5_top.jpg",
                                    "mid_image": "assets/s5_top_na_mouth_mid.jpg",
                                    "open_image": "assets/s5_top_na_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.58,
                                },
                            ],
                        },
                        {
                            "image": "assets/s5_bot.jpg",
                            "speaker": "ke_ngot_ngao_nu",
                            "line_ids": ["l5a"],
                            "label": "",
                            "label_rgb": [255, 130, 130],
                            "waveform": True,
                            "crop_x": 0.50,
                            "crop_y": 0.50,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.07],
                                "focus": [[0.50, 0.50], [0.50, 0.48]],
                            },
                            "detail_fx": [],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "chromatic_pulse",
                        "at": s5_reveal_at,
                        "dur": 0.28,
                        "shift_px": 6,
                        "zoom_blur": 0.015,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s5_bot_graph_circle"],
                        "at": r2(s5_start + 0.55),
                        "dur": 0.48,
                        "end": r2(s5_end - 0.15),
                        "style": "circle",
                        "color": [24, 196, 142],
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s6_anh_ba_boc_luoi_thuat_toan",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "C",
                "motion_intent": "Văn phòng sáng: Na hỏi sao kho tự tìm lại cùng ruột với khách ↔ Anh Ba chỉ thẳng màn hình lịch sử tìm kiếm nối bài quảng cáo vạch trần bẫy gài mã hiếm + thúc báo công an + detail_reveal + highlighter_sweep + 4-state Anh Ba #2 + Na",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.04, 1.06],
                    "focus": [[0.48, 0.48], [0.52, 0.46]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s6_reveal.jpg",
                        "at": s6_reveal_at,
                        "dur": 0.32,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_na_blink.jpg",
                        "region": rois["s6_na_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.00, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l6a"],
                        "region": rois["s6_na_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_na_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_na_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhba_blink.jpg",
                        "region": rois["s6_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.75, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l6b"],
                        "region": rois["s6_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6.jpg",
                        "mid_image": "assets/s6_anhba_mouth_mid.jpg",
                        "open_image": "assets/s6_anhba_mouth_open.jpg",
                        "round_image": "assets/s6_anhba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.62,
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s6_history_highlight"],
                        "at": s6_hl_at,
                        "dur": 0.50,
                        "end": r2(s6_end - 0.15),
                        "color": [238, 65, 65],
                        "opacity": 0.34,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s7_boc_tran_luoi_thuat_toan",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi chuỗi Mã hiếm → Lịch sử tìm kiếm → Quảng cáo kho giả → Bẫy cọc đầu vs khiên xanh ngọc gọi video & tiền nổi mới cọc + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.50, 0.48]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s7_reveal.jpg",
                        "at": s7_reveal_at,
                        "dur": 0.42,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s7_trap_circle"],
                        "at": s7_circle_at,
                        "dur": 0.50,
                        "end": r2(s7_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s7_shield_highlight"],
                        "at": s7_hl_at,
                        "dur": 0.48,
                        "end": r2(s7_end - 0.15),
                        "color": [45, 220, 150],
                        "opacity": 0.42,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 20,
                        "opacity": 0.28,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.28,
                        "vignette": 0.22,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "glitch", "dur": 0.35},
            },
            {
                "id": "s8_red_flags_card",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Nền sáng dịu văn phòng ban ngày hiển thị Thẻ NHỚ KỸ (5.0s, không thoại, không rung)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.40},
            },
            {
                "id": "s9_coda_anh_it_list_b2b_co_lanh",
                "image": "assets/s9_coda.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Kết mở Vũ trụ (phân mảng canon Cô Lành = Kinh doanh & Kỹ thuật): Anh IT hoodie xám đậm (ẩn mặt) trước màn hình danh sách hàng loạt đầu mối kinh doanh B2B dính cọc đầu + animated_counter +420.000.000đ → detail_reveal ~1.8s câm thoại Cô Lành (~50t, búi tóc thấp, vest than, khẽ gập kính lão gọng mảnh) nhẹ nhàng phớt qua sau lưng Anh IT mỉm cười rất khẽ + screen_glow xanh ngọc #18C48E",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.06, 1.01],
                    "focus": [[0.54, 0.50], [0.48, 0.44]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s9_coda_reveal.jpg",
                        "at": s9_reveal_at,
                        "dur": 0.65,
                    },
                    {
                        "type": "animated_counter",
                        "start": r2(s9_start + 0.35),
                        "end": r2(s9_end - 0.15),
                        "from_val": 20000000,
                        "to_val": 420000000,
                        "count_dur": 3.40,
                        "fmt": "vnd",
                        "style": "safe",
                        "prefix": "+",
                        "suffix": "",
                        "label": "CHIẾN DỊCH CỌC ĐẦU · 18 ĐẦU MỐI",
                        "pos": [0.64, 0.215],
                        "easing": "ease_out",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.50, 0.58],
                        "radius": [0.28, 0.18],
                        "color": [24, 196, 142],
                        "intensity": 0.30,
                        "mode": "pulse",
                        "start": r2(s9_start + 0.25),
                        "end": r2(s9_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 16,
                        "opacity": 0.24,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.24,
                        "vignette": 0.22,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "fade_black", "dur": 0.38},
            },
            {
                "id": "s10_black_disclaimer",
                "image": "assets/s10_black.jpg",
                "start": s10_start,
                "end": s10_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Cắt đen đột ngột sau cú phớt qua câm thoại của Cô Lành hiển thị bảng LƯU Ý hư cấu hóa cuối video",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1a",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "speaker_label": "Na – Business Girl làm cung ứng trung gian (~26 tuổi)",
                "start": l1a_start,
                "window": r2(l1b_start - l1a_start - 0.05),
                "text": "Mất hai chục triệu! Em làm cung ứng mấy năm, thấy mùi dừng liền vẫn dính!",
                "style": "Giọng nữ trẻ miền Nam Sài Gòn 26 tuổi, sắc sảo, rõ chữ, tự tin kiểu dân kinh doanh hiện đại; lúc này đang bàng hoàng, ấm ức và bất ngờ vì mình vốn rất cẩn thận mà vẫn dính bẫy.",
            },
            {
                "id": "l1b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "speaker_label": "Anh Ba – anh đồng nghiệp/người nhà kỹ tính (35 tuổi)",
                "start": l1b_start,
                "window": r2(s1_end - l1b_start - 0.05),
                "text": "Kho hàng tự em tìm mà cũng dính hả?",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, điềm đạm rõ chữ; ngạc nhiên nhíu mày hỏi vặn lại em gái.",
            },
            {
                "id": "l2",
                "speaker": "ke_gia_danh",
                "af": "phone",
                "label_short": "KHÁCH ĐẶT",
                "speaker_label": "Khách đặt hàng B2B giả (ẩn mặt)",
                "start": l2_start,
                "window": r2(s2_end - l2_start - 0.05),
                "text": "Cần trăm máy đúng hiệu, chuẩn xuất xứ, tự chọn kho, lời bốn chục triệu!",
                "style": "Giọng nam miền Nam Sài Gòn 38 tuổi, lịch sự, đĩnh đạc, gọn gàng và đầy vẻ chuyên nghiệp như quản lý mua hàng doanh nghiệp; nhấn tự nhiên vào câu tự chọn kho để tạo cảm giác cực kỳ sòng phẳng.",
            },
            {
                "id": "l3a",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "speaker_label": "Chị Tư – đồng nghiệp ngồi ăn trưa & làm cùng (34 tuổi)",
                "start": l3a_start,
                "window": r2(l3b_start - l3a_start - 0.05),
                "text": "Tra mạng ra mã đó chưa Na?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, ấm áp rõ chữ, tự nhiên đời thường khi đang ngồi ăn cơm trưa hỏi thăm đồng nghiệp.",
            },
            {
                "id": "l3b",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l3b_start,
                "window": r2(s3_end - l3b_start - 0.05),
                "text": "Không có… ơ, ăn xong lướt mạng hiện quảng cáo đúng y mã luôn!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc trong sáng sắc sảo như câu đầu; đầu câu hơi thở dài rồi chợt reo lên mừng rỡ bất ngờ khi thấy bài quảng cáo hiện ra.",
            },
            {
                "id": "l4a",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "start": l4a_start,
                "window": r2(l4b_start - l4a_start - 0.05),
                "text": "Ảnh lệnh hai trăm triệu chưa nổi, cọc hai chục triệu có chắc không?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, giữ cố định âm sắc ấm rõ như câu trước; giọng thận trọng, nghi ngại nhắc nhở đồng nghiệp trước khi bấm chuyển tiền.",
            },
            {
                "id": "l4b",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l4b_start,
                "window": r2(s4a_end - l4b_start - 0.05),
                "text": "Kho hàng tự em tìm! Mấy đơn trước toàn ứng trước, chiều tiền về!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc sắc sảo; điềm tĩnh, tự tin phân tích bằng kinh nghiệm thực chiến lâu năm, không hề vội vàng hấp tấp.",
            },
            {
                "id": "l4c",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l4c_start,
                "window": r2(s4b_end - l4c_start - 0.05),
                "text": "Cọc mười phần trăm lời bốn chục… hợp lý, chuyển!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc sắc sảo; chậm lại nửa nhịp như đang cân nhắc kỹ lưỡng lần cuối rồi chốt dứt khoát bản lĩnh dân làm ăn.",
            },
            {
                "id": "l5a",
                "speaker": "ke_ngot_ngao_nu",
                "af": "phone",
                "label_short": "KHO HÀNG",
                "speaker_label": "Nhân viên kho hàng giả (ẩn mặt)",
                "start": l5a_start,
                "window": r2(l5b_start - l5a_start - 0.05),
                "text": "Em cọc sai nội dung, bù thêm bốn chục mới hoàn!",
                "style": "Giọng nữ miền Nam Sài Gòn 30 tuổi, ngọt gọn chuyên nghiệp nhưng gấp gáp hối thúc qua điện thoại.",
            },
            {
                "id": "l5b",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l5b_start,
                "window": r2(s5_call_at - l5b_start - 0.02),
                "text": "Bài cũ rồi! Gọi video coi kho!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc sắc sảo; đổi giọng lạnh tanh, tỉnh táo và dứt khoát cắt ngang mánh cũ của kẻ gian.",
            },
            {
                "id": "l5c",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l5c_start,
                "window": r2(s5_end - l5c_start - 0.05),
                "text": "Ủa… chặn sạch cả hai luôn?!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc sắc sảo; khựng lại sững sờ hụt hẫng khi thấy cả hai đầu dây đồng loạt chặn liên lạc.",
            },
            {
                "id": "l6a",
                "speaker": "be_na",
                "af": "default",
                "label_short": "NA",
                "start": l6a_start,
                "window": r2(l6b_start - l6a_start - 0.05),
                "text": "Kho hàng tự em tìm mà, sao cùng ruột với khách?!",
                "style": "Giọng nữ miền Nam Sài Gòn 26 tuổi, giữ cố định đúng âm sắc sắc sảo; vẫn còn hoang mang không hiểu nổi vì sao hai bên tách biệt lại thông đồng.",
            },
            {
                "id": "l6b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l6b_start,
                "window": r2(s6_end - l6b_start - 0.05),
                "text": "Nó gài mã hiếm, thả quảng cáo theo đúng lịch sử em tìm! Báo công an ngay!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm chắc; giải thích sắc bén rành mạch và dứt khoát giục báo công an ngay.",
            },
            {
                "id": "l7",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l7_start,
                "window": r2(s7_end - l7_start - 0.05),
                "text": "Quảng cáo hiện đúng mã hiếm vừa tìm có thể là bẫy: tiền chưa nổi đừng cọc!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn rõ quảng cáo đúng mã hiếm có thể là lưới và tiền chưa nổi đừng cọc.",
            },
            {
                "id": "l8",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "IT PHÒNG TỐI",
                "speaker_label": "Chuyên gia IT–AI phòng tối (EP08/EP20/EP24 · hoodie xám đậm)",
                "start": l8_start,
                "window": r2(s9_end - l8_start - 0.15),
                "text": "Dân sành đâu chuyển lần hai… rải trăm mối ăn chắc cọc đầu là đủ!",
                "style": "Giọng nam miền Nam Sài Gòn 28 tuổi, giữ cố định âm sắc trầm mượt, điềm tĩnh, tỉnh rụi và lạnh tính của tay kỹ thuật IT trong phòng tối; buông giọng thản nhiên đầy toan tính.",
            },
        ],
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s8_start,
            "end": s8_end,
            "stagger_sec": 0.36,
            "title": "NHỚ KỸ",
            "items": [
                "Khách ép mã hàng hiếm, chuẩn xuất xứ lạ rồi để bạn tự tìm — quảng cáo hiện đúng mã vừa tra có thể là lưới gài sẵn",
                "Không tin ảnh chụp lệnh chuyển khoản doanh nghiệp hẹn chiều nổi — chỉ tin số dư đã vào tài khoản ngân hàng của mình",
                "Kho mới lần đầu giao dịch dù hồ sơ đẹp vẫn phải gọi video quay kho trực tiếp và kiểm tra tên tài khoản doanh nghiệp trước khi cọc",
            ],
            "action": "Nguyên tắc cung ứng an toàn: tiền chưa nổi tài khoản thì không ứng cọc cho kho lạ! Lỡ chuyển gặp dấu hiệu đòi bù sai nội dung hoặc bị chặn: dừng ngay, lưu toàn bộ tin nhắn, biên lai và số tài khoản trình báo cơ quan công an gần nhất!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo thủ đoạn đặt hàng mã hiếm kết hợp quảng cáo bám lịch sử tìm kiếm.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "office", "start": s1_start, "end": s3_start, "gain_db": -8.0},
                {"preset": "crowd", "start": s3_start, "end": s4a_start, "gain_db": -10.5},
                {"preset": "office", "start": s4a_start, "end": s9_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s9_start, "end": s10_start, "gain_db": -8.0},
            ],
            "foley": [
                # s1: Hook văn phòng
                {"preset": "bank_ting", "at": 0.30, "gain_db": 0.6},
                {"preset": "low_accent", "at": 0.42, "dur": 0.78, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s1_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s2: Hồi tưởng sáng nhận kèo ép mã hiếm
                {"preset": "phone_ring", "at": r2(s2_start + 0.05), "dur": 0.85, "gain_db": -1.5},
                {"preset": "click", "at": r2(s2_start + 0.30), "gain_db": -0.2},
                # s3: Ăn cơm trưa tra mạng → bật quảng cáo đúng mã
                {"preset": "notification", "at": r2(s3_reveal_at - 0.08), "gain_db": 0.4},
                {"preset": "low_accent", "at": s3_reveal_at, "dur": 0.72, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s4a: Bàn làm việc cân não
                {"preset": "marker_draw", "at": s4a_hl_at, "dur": 0.48, "gain_db": 0.3},
                # s4b: Cận tay 1.15s nhịp câm heartbeat → bấm chuyển 20tr
                {"preset": "heartbeat", "at": r2(s4b_start + 0.12), "dur": 1.05, "gain_db": 0.5},
                {"preset": "click", "at": r2(s4b_reveal_at - 0.06), "gain_db": 0.4},
                {"preset": "bank_ting", "at": s4b_reveal_at, "gain_db": 0.9},
                {"preset": "impact", "at": r2(s4b_reveal_at + 0.06), "dur": 0.65, "gain_db": 0.7},
                # s5: Split-screen phớt sai nội dung → gọi video → cụp máy chặn cả hai
                {"preset": "notification", "at": r2(s5_start + 0.20), "gain_db": 0.3},
                {"preset": "phone_ring", "at": s5_call_at, "dur": 0.85, "gain_db": 0.2},
                {"preset": "call_end", "at": r2(s5_reveal_at - 0.08), "gain_db": 0.6},
                {"preset": "low_accent", "at": s5_reveal_at, "dur": 0.75, "gain_db": 0.4},
                # s6: Anh Ba bóc trần lưới quảng cáo
                {"preset": "click", "at": s6_reveal_at, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s6_hl_at, "dur": 0.48, "gain_db": 0.4},
                # s7: Bóc trần 1 câu
                {"preset": "glitch", "at": r2(s7_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s7_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.46, "gain_db": 0.6},
                # s9_coda: Anh IT danh sách B2B + Cô Lành phớt qua câm thoại
                {"preset": "keyboard", "at": r2(s9_start + 0.20), "dur": 0.65, "gain_db": -0.4},
                {"preset": "counter_tick", "at": r2(s9_start + 0.45), "dur": 2.40, "gain_db": -2.5},
                {"preset": "low_accent", "at": s9_reveal_at, "dur": 0.90, "gain_db": 0.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s2_start, "end": s4a_start, "gain_db": -1.5},
                {"preset": "suspense_pulse", "start": s4a_start, "end": s4b_start, "gain_db": -0.7},
                {"preset": "action_climax", "start": s4b_start, "end": s6_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": -1.2},
                {"preset": "tension_drone", "start": s7_start, "end": s8_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s8_start, "end": s9_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s9_start, "end": s10_start, "gain_db": 0.4},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Bay 20 triệu dù thấy mùi dừng liền: Bẫy mã hiếm & quảng cáo gài! #shorts #tèocảnhgiác",
                "Tự tìm thấy kho qua quảng cáo vẫn mất 20 triệu cọc đầu! #shorts #cảnhgiác",
                "Dân cung ứng lão luyện vẫn sập bẫy: Coi chừng quảng cáo đúng mã vừa tìm! #shorts",
            ],
            "description": (
                "Làm cung ứng trung gian nhiều năm, thấy kho báo 'sai nội dung chuyển bù' liền tỉnh táo dừng ngay không chuyển thêm đồng nào — vì sao cô gái vẫn mất trắng 20 triệu tiền cọc đầu tiên?\n\n"
                "Trong tình huống cảnh giác đời thực này, Na nhận đơn đặt hộ 100 máy lọc không khí đòi đúng mã hiệu và chuẩn xuất xứ hiếm, nhưng khách cố tình bảo 'tự chọn kho' để hạ sạch phòng vệ. "
                "Tra mạng cả buổi không thấy, ăn cơm trưa xong lướt mạng xã hội lại thấy bài quảng cáo kho hàng hiện đúng y mã hiếm đó. "
                "Tin chắc kho do mình tự tìm độc lập, cộng với hồ sơ kho chỉn chu và thói quen nhiều đơn doanh nghiệp cũ toàn ứng cọc 10% trước chiều tiền công ty nổi, Na đắn đo rồi vẫn bấm chuyển 20 triệu. "
                "Tới khi thấy bài cũ 'sai nội dung' liền gọi video kiểm tra kho thì cả khách lẫn kho chặn sạch liên lạc — hóa ra kẻ gian đã gài mã hiếm và thả quảng cáo theo đúng lịch sử tìm kiếm để ăn chắc cú cọc đầu trên hàng loạt đầu mối kinh doanh.\n\n"
                "🔎 3 nguyên tắc vàng cho dân kinh doanh, cung ứng & chủ shop:\n"
                "- Gặp khách ép mã hàng hiếm, chuẩn xuất xứ lạ rồi để bạn tự tìm nguồn: cảnh giác khi mạng xã hội đột nhiên hiện quảng cáo đúng y mã vừa tra.\n"
                "- Không tin ảnh chụp lệnh chuyển khoản doanh nghiệp hẹn chiều mới nổi — chỉ tin số dư đã vào thực tế trong tài khoản ngân hàng của mình.\n"
                "- Kho mới lần đầu giao dịch dù trang nhiều tương tác và có ảnh giấy tờ vẫn bắt buộc gọi video quay kho trực tiếp, kiểm tra kênh chính thức và tên tài khoản doanh nghiệp trước khi chuyển cọc đồng đầu tiên.\n\n"
                "👉 Chia sẻ ngay cho bạn bè làm kinh doanh, bán hàng và cung ứng để tránh cú cọc đầu đau điếng! "
                "Khi bình luận, vui lòng không đăng tên thật, tên công ty/ngân hàng, số điện thoại hay số tài khoản; tuyệt đối không tin các dịch vụ 'hỗ trợ lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Nhiều người làm kinh doanh rất tỉnh, gặp bài 'sai nội dung chuyển bù' là dừng ngay — nhưng đường dây lừa đảo B2B hiện nay chỉ cần rải trăm mối để ăn chắc cú cọc đầu 10%!\n"
                "1️⃣ Đừng tin tuyệt đối vào 'kho tự mình thấy qua quảng cáo' ngay sau khi tra mã hàng hiếm.\n"
                "2️⃣ Tiền chưa nổi thực tế trong ứng dụng ngân hàng của mình thì tuyệt đối không ứng tiền túi cọc giữ hàng cho kho lạ.\n"
                "3️⃣ Luôn gọi video quay kho trực tiếp, kiểm tra kênh chính thức và tên tài khoản công ty trước khi chuyển đồng đầu tiên; nếu đã lỡ chuyển thì dừng ngay, lưu toàn bộ tin nhắn, biên lai, số tài khoản trình báo cơ quan công an gần nhất!\n"
                "(Lưu ý: không bình luận tên thật, tên công ty/ngân hàng, SĐT hay STK; cảnh giác mọi lời mời 'hỗ trợ lấy lại tiền' nhé!)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#canhgiac"],
            "tags": [
                "bẫy đặt hàng hộ B2B",
                "lừa đảo quảng cáo theo lịch sử tìm kiếm",
                "lừa đảo cọc đầu nhà cung cấp",
                "ảnh lệnh chuyển khoản công ty giả",
                "kinh nghiệm cung ứng trung gian",
                "tèo cảnh giác",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s4b_reveal_at + 0.12),
        },
    }
    return ep


def main() -> None:
    ep = build()
    OUT_JSON.write_text(json.dumps(ep, ensure_ascii=False, indent=2), encoding="utf-8")
    total_w = sum(len(ln["text"].split()) for ln in ep["dialogue"])
    max_w = max(len(ln["text"].split()) for ln in ep["dialogue"])
    print(
        f"Built {OUT_JSON.name} ({ep['version']}): {ep['duration_sec']}s · "
        f"{len(ep['scenes'])} scenes · {len(ep['dialogue'])} lines · {total_w} words (max {max_w}/line)"
    )


if __name__ == "__main__":
    main()
