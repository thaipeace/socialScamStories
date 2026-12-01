# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP18` (`BayLayMaQRVanPhong` · V3).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (~80% cảnh giác chính · ~17% Kết mở Hai Quân Sư Ông Tám & Bà Cô Mắt Mờ ↔ Chị Hai · ~3% Lưu ý).
  - 8 voice độc lập tách biệt 100% (`Zephyr`, `Aoede`, `Puck`, `Leda`, `Charon`, `Algieba`, `Despina`, `Kore`).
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
        "l1": 4.90,
        "l2": 5.50,
        "l3": 3.80,
        "l4": 5.20,
        "l5": 4.10,
        "l6": 5.30,
        "l7": 5.20,
        "l8": 5.40,
        "l9": 4.90,
        "l10": 5.80,
        "l11": 4.40,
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
        "s1_chitu_eye": [0.160, 0.360, 0.360, 0.430],
        "s1_chitu_mouth": [0.200, 0.440, 0.320, 0.500],
        "s1_bena_eye": [0.580, 0.370, 0.780, 0.440],
        "s2_hanh_eye": [0.360, 0.300, 0.580, 0.375],
        "s2_hanh_mouth": [0.400, 0.385, 0.540, 0.445],
        "s2_phone_screen": [0.320, 0.540, 0.660, 0.780],
        "s3_tung_eye": [0.160, 0.340, 0.360, 0.415],
        "s3_tung_mouth": [0.200, 0.425, 0.330, 0.485],
        "s3_hanh_eye": [0.600, 0.340, 0.800, 0.415],
        "s3_hanh_mouth": [0.640, 0.425, 0.770, 0.485],
        "s4_top_bena_eye": [0.500, 0.300, 0.720, 0.380],
        "s4_top_bena_mouth": [0.540, 0.400, 0.680, 0.470],
        "s4_bot_chitu_eye": [0.240, 0.280, 0.460, 0.360],
        "s4_bot_chitu_mouth": [0.280, 0.380, 0.420, 0.450],
        "s5_tung_eye": [0.550, 0.340, 0.760, 0.415],
        "s5_tung_mouth": [0.585, 0.425, 0.725, 0.485],
        "s5_chitu_eye": [0.160, 0.360, 0.360, 0.430],
        "s6_qr_circle": [0.240, 0.160, 0.760, 0.400],
        "s6_shield_highlight": [0.120, 0.720, 0.880, 0.830],
        "s8_colanh_eye": [0.520, 0.310, 0.740, 0.385],
        "s8_colanh_mouth": [0.555, 0.400, 0.695, 0.465],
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

    # Scene 1: HOOK — Nghịch lý 1 người tìm dịch vụ, sao 4 tài khoản cùng sập? (l1 Chị Tư)
    s1_start = 0.0
    l1_start = 0.45
    s1_end = r2(l1_start + durs["l1"] + 0.55)

    # Scene 2: Nguồn cơn + nhịp câm 1.6s màn hình treo đen không mất tiền (2.5D #1 · l2 Hạnh)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.40)
    s2_freeze_at = r2(l2_start + durs["l2"] + 0.15)
    s2_end = r2(s2_freeze_at + 1.65)

    # Scene 3: Tầng 1 — Tùng phản biện thẳng mặt & bị 2 lý lẽ cực đời của Hạnh bẻ gãy (l3 Tùng, l4 Hạnh)
    s3_start = s2_end
    l3_start = r2(s3_start + 0.40)
    l4_start = r2(l3_start + durs["l3"] + 0.28)
    s3_end = r2(l4_start + durs["l4"] + 0.45)

    # Scene 4: Tầng 2 & 3 — Split-Screen trên-dưới: Bé Na thấy Tùng test rồi phụ & Chị Tư vội họp bấm mã xác thực (l5 Na, l6 Chị Tư)
    s4_start = s3_end
    l5_start = r2(s4_start + 0.45)
    l6_start = r2(l5_start + durs["l5"] + 0.35)
    s4_end = r2(l6_start + durs["l6"] + 0.45)

    # Scene 5: Cú chốt 15 phút sau — 4 tiếng ting-ting trừ sạch, Hạnh diễn tròn vai nạn nhân (l7 Tùng)
    s5_start = s4_end
    l7_start = r2(s5_start + 0.90)
    s5_end = r2(l7_start + durs["l7"] + 0.55)

    # Scene 6: Bóc trần siêu gọn 1 câu (l8 Người Bóc Trần)
    s6_start = s5_end
    l8_start = r2(s6_start + 0.40)
    s6_end = r2(l8_start + durs["l8"] + 0.55)

    # Scene 7: Thẻ NHỚ KỸ (5.0s không thoại)
    s7_start = s6_end
    s7_end = r2(s7_start + 5.00)

    # Scene 8: Kết mở 1 — Hai Quân Sư Tâm Lý: Ông Tám (EP14) & Bà Cô Mắt Mờ Cô Lành (EP05) (2.5D #2 · l9 Ông Tám, l10 Cô Lành)
    s8_start = s7_end
    l9_start = r2(s8_start + 0.55)
    l10_start = r2(l9_start + durs["l9"] + 0.35)
    s8_end = r2(l10_start + durs["l10"] + 0.55)

    # Scene 9: Kết mở 2 — Bóng lưng Chị Hai (EP10/EP14) chọn cả hai, tách địa bàn xa chạy độc lập (l11 Chị Hai)
    s9_start = s8_end
    l11_start = r2(s9_start + 0.45)
    s9_reveal_at = r2(l11_start + max(1.0, durs["l11"] * 0.38))
    s9_end = r2(l11_start + durs["l11"] + 0.70)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.8s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.80)

    total_dur = s10_end

    def blink_times(start: float, end: float, offset: float = 1.3, step: float = 3.1) -> list[float]:
        pts = []
        t = start + offset
        while t < end - 0.50:
            pts.append(r2(t))
            t += step
        if not pts and (end - start) > 1.0:
            pts.append(r2((start + end) * 0.5))
        return pts

    s6_reveal_at = r2(l8_start + max(0.8, durs["l8"] * 0.25))
    s6_circle_at = r2(s6_reveal_at + 0.35)
    s6_hl_at = r2(l8_start + max(2.2, durs["l8"] * 0.58))

    ep = {
        "episode_id": "EP18",
        "slug": "BayLayMaQRVanPhong",
        "title": "Khai báo người phụ thuộc: Một người tìm dịch vụ, bốn tài khoản cùng sập!",
        "version": "v3-level3-teo-canh-giac-real-tts" if has_real_tts else "v3-level3-teo-canh-giac-draft",
        "scam_family": "VAR-CHAIN-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "KHAI BÁO NGƯỜI PHỤ THUỘC",
            "title": "Một người tìm dịch vụ, sao bốn tài khoản cùng sập?",
            "start": 0.25,
            "end": r2(min(4.85, s1_end - 0.35)),
        },
        "scenes": [
            {
                "id": "s1_hook_bon_tai_khoan_sap",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook chiều muộn văn phòng: 4 điện thoại sáng đỏ trừ tiền khác nhau + animated_counter -98tr + screen_glow đỏ + Living-Char Chị Tư & Bé Na",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.50], [0.49, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_chitu_blink.jpg",
                        "region": rois["s1_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l1"],
                        "region": rois["s1_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_bena_blink.jpg",
                        "region": rois["s1_bena_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 2.0, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.45,
                        "end": r2(s1_end - 0.15),
                        "count_dur": 2.4,
                        "from_val": 0,
                        "to_val": -98000000,
                        "fmt": "vnd",
                        "label": "4 TÀI KHOẢN CÙNG PHÒNG",
                        "pos": [0.54, 0.255],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.50, 0.78],
                        "radius": [0.30, 0.14],
                        "color": [235, 55, 65],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": 0.25,
                        "end": r2(s1_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.28,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
            },
            {
                "id": "s2_nguon_con_may_treo_khong_mat_tien",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 văn phòng ban ngày: Hạnh tìm dịch vụ khai báo người phụ thuộc trên mạng + 4-state mouth_sync + Rack Focus + Breathing + Head Micro-Tilt + detail_reveal màn hình treo tối đen (không trừ tiền) + red_circle_draw",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.05, 1.06],
                    "focus": [[0.47, 0.50], [0.53, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "parallax": {
                    "camera": "pan_right",
                    "dolly": [1.04, 1.07],
                    "shift_x": [-10.0, 10.0],
                    "shift_y": [0.0, -1.5],
                    "focus": [0.50, 0.48],
                    "strength": 0.85,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s2_bg.jpg",
                            "depth": 0.40,
                            "blur_from": 0.4,
                            "blur_to": 3.8,
                            "blur_at": r2(s2_start + 1.0),
                            "blur_dur": 2.4,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.9,
                            "breathe_period": 3.6,
                            "head_tilt_deg": 1.0,
                            "head_pivot": [0.48, 0.74],
                            "tilt_speaker": "ke_ngot_ngao_nu",
                            "tilt_line_ids": ["l2"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_hanh_blink.jpg",
                        "region": rois["s2_hanh_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.3, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l2"],
                        "region": rois["s2_hanh_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_hanh_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_hanh_mouth_open.jpg",
                        "round_image": "assets/s2_hanh_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "detail_reveal",
                        "image": "assets/s2_freeze.jpg",
                        "region": rois["s2_phone_screen"],
                        "feather": 0.006,
                        "at": s2_freeze_at,
                        "dur": 0.35,
                        "layer": "fg",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s2_phone_screen"],
                        "at": r2(s2_freeze_at + 0.30),
                        "dur": 0.45,
                        "end": r2(s2_end - 0.10),
                        "style": "box",
                        "color": [235, 70, 70],
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.16,
                        "vignette": 0.08,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.28},
            },
            {
                "id": "s3_tung_phan_bien_bi_be_gay",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Quét trái bàn Tùng ban ngày: Tùng cảnh giác giơ tay cản lừa đảo & Hạnh đáp cực tự nhiên 'tự chị tìm, máy chỉ treo chưa mất đồng nào' + Living-Char cả 2",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.06, 1.06],
                    "focus": [[0.53, 0.50], [0.47, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_tung_blink.jpg",
                        "region": rois["s3_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.1, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l3"],
                        "region": rois["s3_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_tung_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_hanh_blink.jpg",
                        "region": rois["s3_hanh_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 2.0, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l4"],
                        "region": rois["s3_hanh_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_hanh_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_hanh_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.18,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s4_split_domino_bena_chitu",
                "image": "assets/s4_top.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên-dưới: Panel trên Bé Na thấy Tùng test rồi nên nhiệt tình phụ + Panel dưới Chị Tư vội họp nhập vội mã xác thực + Living-Char độc lập cả 2 panel",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.43,
                    "divider_width": 6,
                    "inactive_dim": 0.20,
                    "slide_in_dur": 0.28,
                    "panels": [
                        {
                            "image": "assets/s4_top.jpg",
                            "speaker": "be_na",
                            "line_ids": ["l5"],
                            "label": "",
                            "label_rgb": [155, 220, 255],
                            "waveform": True,
                            "waveform_rgb": [155, 220, 255],
                            "crop_x": 0.5,
                            "crop_y": 0.46,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.07],
                                "focus": [[0.50, 0.48], [0.50, 0.46]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s4_top_bena_blink.jpg",
                                    "region": rois["s4_top_bena_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s4_start, s4_end, 1.4, 3.2),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "be_na",
                                    "line_ids": ["l5"],
                                    "region": rois["s4_top_bena_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s4_top_bena_mouth_closed.jpg",
                                    "mid_image": "assets/s4_top.jpg",
                                    "open_image": "assets/s4_top_bena_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.64,
                                },
                            ],
                        },
                        {
                            "image": "assets/s4_bot.jpg",
                            "speaker": "chi_tu",
                            "line_ids": ["l6"],
                            "label": "",
                            "label_rgb": [185, 245, 215],
                            "waveform": True,
                            "waveform_rgb": [185, 245, 215],
                            "crop_x": 0.5,
                            "crop_y": 0.46,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.07, 1.02],
                                "focus": [[0.50, 0.46], [0.50, 0.48]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s4_bot_chitu_blink.jpg",
                                    "region": rois["s4_bot_chitu_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s4_start, s4_end, 2.2, 3.2),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "chi_tu",
                                    "line_ids": ["l6"],
                                    "region": rois["s4_bot_chitu_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s4_bot_chitu_mouth_closed.jpg",
                                    "mid_image": "assets/s4_bot.jpg",
                                    "open_image": "assets/s4_bot_chitu_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.64,
                                },
                            ],
                        },
                    ],
                },
                "detail_fx": [],
                "transition_in": {"type": "whip_pan_right", "dur": 0.25},
            },
            {
                "id": "s5_cu_chot_15_phut_sau",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cú chốt 15 phút sau: 4 tiếng bank_ting nổ liên hoàn, 4 tài khoản bốc hơi sạch, Hạnh diễn tròn vai gục bàn như nạn nhân thật + chromatic_pulse + shakes + Living-Char Tùng & Chị Tư",
                "motion": {
                    "preset": "tense_push",
                    "scale": [1.03, 1.11],
                    "focus": [[0.50, 0.50], [0.50, 0.47]],
                    "wobble": "breathe",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s5_tung_blink.jpg",
                        "region": rois["s5_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5_start, s5_end, 1.5, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l7"],
                        "region": rois["s5_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s5_tung_mouth_closed.jpg",
                        "mid_image": "assets/s5.jpg",
                        "open_image": "assets/s5_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s5_chitu_blink.jpg",
                        "region": rois["s5_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5_start, s5_end, 2.3, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "animated_counter",
                        "start": r2(s5_start + 0.15),
                        "end": r2(s5_end - 0.15),
                        "count_dur": 1.9,
                        "from_val": 1,
                        "to_val": 4,
                        "fmt": "int",
                        "suffix": " / 4 TÀI KHOẢN",
                        "label": "15 PHÚT SAU · BỐC HƠI SẠCH",
                        "pos": [0.50, 0.165],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": r2(s5_start + 0.30),
                        "dur": 0.32,
                        "shift_px": 7,
                        "zoom_blur": 0.024,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.40,
                        "vignette": 0.22,
                        "grain": 0.010,
                    },
                ],
                "shakes": [{"at": r2(s5_start + 0.30), "amp": 20}],
                "transition_in": {"type": "zoom_punch", "dur": 0.28},
            },
            {
                "id": "s6_boc_tran_day_lay_lan",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa điều tra bóc trần bẫy lây QR trì hoãn trừ tiền: kính lúp đỏ + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles + noir_evidence",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.06, 1.06],
                    "focus": [[0.47, 0.49], [0.53, 0.49]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s6_reveal.jpg",
                        "at": s6_reveal_at,
                        "dur": 0.45,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s6_qr_circle"],
                        "at": s6_circle_at,
                        "dur": 0.50,
                        "end": r2(s6_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s6_shield_highlight"],
                        "at": s6_hl_at,
                        "dur": 0.50,
                        "end": r2(s6_end - 0.15),
                        "color": [45, 220, 150],
                        "opacity": 0.42,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 20,
                        "opacity": 0.28,
                        "color": [180, 235, 220],
                        "drift_dir": "up",
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.36,
                        "vignette": 0.20,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "glitch", "dur": 0.32},
            },
            {
                "id": "s7_the_nho_ky",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Giữ tĩnh dịu mắt 5.0s trên nền văn phòng sáng an toàn cho Thẻ NHỚ KỸ",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.32},
            },
            {
                "id": "s8_ket_mo_hai_quan_su_ong_tam_co_lanh",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "suspicion",
                "motion_level": "B",
                "motion_intent": "Kết mở 1 (2.5D Parallax #2): Hai quân sư tâm lý Ông Tám (polo đen + lắc bạc EP14) & Cô Lành / Bà Cô Mắt Mờ (áo than + kính lão gập trên hồ sơ QR EP05) + Rack Focus + Breathing + Head Micro-Tilt + 4-state mouth_sync Cô Lành + screen_glow xanh ngọc lục bảo",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.07, 1.01],
                    "focus": [[0.52, 0.48], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "parallax": {
                    "camera": "pull_out",
                    "dolly": [1.07, 1.01],
                    "shift_x": [0.0, 0.0],
                    "shift_y": [-2.0, 1.8],
                    "focus": [0.50, 0.50],
                    "strength": 0.85,
                    "easing": "ease_out",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s8_bg.jpg",
                            "depth": 0.42,
                            "blur_from": 3.8,
                            "blur_to": 0.4,
                            "blur_at": r2(s8_start + 0.65),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s8_fg.png",
                            "depth": 1.26,
                            "breathe_y": 1.7,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.9,
                            "head_pivot": [0.64, 0.72],
                            "tilt_speaker": "co_hanh",
                            "tilt_line_ids": ["l10"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s8_colanh_blink.jpg",
                        "region": rois["s8_colanh_eye"],
                        "feather": 0.008,
                        "times": blink_times(s8_start, s8_end, 1.8, 3.4),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "co_hanh",
                        "line_ids": ["l10"],
                        "region": rois["s8_colanh_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s8_colanh_mouth_closed.jpg",
                        "mid_image": "assets/s8.jpg",
                        "open_image": "assets/s8_colanh_mouth_open.jpg",
                        "round_image": "assets/s8_colanh_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.62],
                        "radius": [0.16, 0.11],
                        "color": [24, 196, 142],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": r2(s8_start + 0.25),
                        "end": r2(s8_end - 0.10),
                        "fade": 0.30,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 18,
                        "opacity": 0.28,
                        "color": [205, 238, 226],
                        "drift_dir": "up",
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.30,
                        "vignette": 0.24,
                        "grain": 0.010,
                    },
                ],
                "transition_in": {"type": "fade_black", "dur": 0.38},
            },
            {
                "id": "s9_ket_mo_chi_hai_chia_dia_ban",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Kết mở 2: Bóng lưng giấu mặt Chị Hai (tóc bob đen + áo xanh ngọc EP10) đêm mưa chốt chọn cả hai nhánh, detail_reveal bản đồ 2 địa bàn tách xa ánh xanh ngọc lục bảo + rain_layer + light_sweep",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.48, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s9_reveal.jpg",
                        "at": s9_reveal_at,
                        "dur": 0.45,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.38, 0.58],
                        "radius": [0.22, 0.16],
                        "color": [24, 196, 142],
                        "intensity": 0.26,
                        "mode": "pulse",
                        "start": r2(s9_start + 0.20),
                        "end": r2(s9_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "rain_layer",
                        "opacity": 0.24,
                        "density": 0.72,
                        "angle_deg": -14.0,
                        "speed": 1100.0,
                        "seed": 18,
                    },
                    {
                        "type": "light_sweep",
                        "mode": "light",
                        "intensity": 0.22,
                        "repeat": 1,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.34,
                        "vignette": 0.26,
                        "grain": 0.010,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s10_black_disclaimer",
                "image": "assets/s10_black.jpg",
                "start": s10_start,
                "end": s10_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Cắt đen đột ngột hiển thị bảng LƯU Ý hư cấu hóa cuối video",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1",
                "speaker": "chi_tu",
                "label_short": "CHỊ TƯ",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Ủa… mình chị Hạnh tìm dịch vụ thuế trên mạng, sao ba tụi mình cũng sạch tiền?!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc rõ chữ tự nhiên; đang bàng hoàng sửng sốt hỏi dồn đồng nghiệp khi cả bốn tài khoản cùng bị rút sạch.",
            },
            {
                "id": "l2",
                "speaker": "ke_ngot_ngao_nu",
                "label_short": "HẠNH",
                "start": l2_start,
                "window": r2(s2_freeze_at - l2_start - 0.05),
                "text": "Sắp trễ hạn khai báo người phụ thuộc, rối quá chị tìm dịch vụ trên mạng làm cho lẹ!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc thân tình, hiền hậu, đời thường như đồng nghiệp cùng phòng đang tất bật lo việc giấy tờ cho con, tuyệt đối không gian xảo.",
            },
            {
                "id": "l3",
                "speaker": "thang_tun",
                "label_short": "TÙNG",
                "start": l3_start,
                "window": r2(l4_start - l3_start - 0.05),
                "text": "Khoan chị! Mã trên mạng coi chừng lừa đảo, quét bậy mất tiền!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, nhanh nhảu tỉnh táo; nghiêm giọng cảnh giác cản chị đồng nghiệp lại.",
            },
            {
                "id": "l4",
                "speaker": "ke_ngot_ngao_nu",
                "label_short": "HẠNH",
                "start": l4_start,
                "window": r2(s3_end - l4_start - 0.05),
                "text": "Tự chị kiếm chỗ làm mà! Máy chỉ treo chứ có mất đồng nào đâu, giúp chị đi!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, giữ cố định cùng một âm sắc hiền lành thân thiết như câu trước; giọng hơi sốt ruột lo lắng rất chân thật, nài nỉ đồng nghiệp giúp cho kịp giờ, tuyệt đối không gian xảo.",
            },
            {
                "id": "l5",
                "speaker": "be_na",
                "label_short": "NA",
                "start": l5_start,
                "window": r2(l6_start - l5_start - 0.05),
                "text": "Đừng ngại chị, anh Tùng rành máy còn quét thử mà! Để em phụ!",
                "style": "Giọng cô gái trẻ miền Nam Sài Gòn 22 tuổi, phát âm chuẩn phương ngữ miền Nam trong trẻo, nhiệt tình chân thành; cười nhẹ trấn an chị đồng nghiệp rồi vui vẻ lấy máy giúp.",
            },
            {
                "id": "l6",
                "speaker": "chi_tu",
                "label_short": "CHỊ TƯ",
                "start": l6_start,
                "window": r2(s4_end - l6_start - 0.05),
                "text": "Sát giờ họp rồi, thấy hai đứa quét êm, để em nhập mã xác thực lẹ cho xong!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, giữ cố định cùng một âm sắc rõ chữ chín chắn; nói nhanh gọn vì đang vội vào phòng họp, hoàn toàn yên tâm khi thấy hai đàn em đã quét ổn.",
            },
            {
                "id": "l7",
                "speaker": "thang_tun",
                "label_short": "TÙNG",
                "start": l7_start,
                "window": r2(s5_end - l7_start - 0.05),
                "text": "Mười lăm phút sau, bốn tài khoản bốc hơi sạch! Nãy rõ ràng có mất đồng nào đâu?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, giữ cố định cùng một âm sắc rõ chữ; bàng hoàng hốt hoảng tột độ không tin vào mắt mình khi bốn tài khoản bị rút sạch cùng lúc.",
            },
            {
                "id": "l8",
                "speaker": "nguoi_boc_tran",
                "label_short": "BÓC TRẦN",
                "start": l8_start,
                "window": r2(s6_end - l8_start - 0.05),
                "text": "Chúng không rút ngay: làm đơ một máy để lòng tin đồng nghiệp tự kéo sập cả phòng!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc lạnh và gọn dứt khoát; nhấn rõ không rút ngay và lòng tin đồng nghiệp.",
            },
            {
                "id": "l9",
                "speaker": "ong_tam",
                "label_short": "ÔNG TÁM",
                "start": l9_start,
                "window": r2(l10_start - l9_start - 0.05),
                "text": "Thử nghiệm máy lạnh xong rồi. Đánh đúng lúc kiệt sức, họ tự gật đầu.",
                "style": "Giọng nam miền Nam Sài Gòn khoảng 58 đến 60 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ từng tiếng, trầm mượt, điềm đạm, trí thức và thong thả như một quân sư tâm lý đang báo cáo cấp trên; tuyệt đối không gắt gỏng.",
            },
            {
                "id": "l10",
                "speaker": "co_hanh",
                "label_short": "CÔ LÀNH",
                "start": l10_start,
                "window": r2(s8_end - l10_start - 0.05),
                "text": "Vở mã lây của tôi cũng đạt. Đứa mở màn trong phòng đó, nhớ gửi hoa hồng xứng đáng.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn khoảng 50 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ từng tiếng, trầm lạnh, điềm tĩnh, chậm chắc và đầy quyền lực ngầm sắc sảo như một quân sư lão luyện sau màn kịch; tuyệt đối không giả giọng bà già run rẩy.",
            },
            {
                "id": "l11",
                "speaker": "chi_ba",
                "voice": "Kore",
                "label_short": "CHỊ HAI",
                "speaker_label": "Chị Hai – đầu não tuyến ngầm giấu mặt (đồng bộ EP04, EP10, EP14), sắc lạnh kiệm lời",
                "start": l11_start,
                "window": r2(s9_end - l11_start - 0.05),
                "text": "Chọn cả hai. Tách địa bàn thật xa ra, cho hoạt động độc lập.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc sắc lạnh, trầm tĩnh, kiệm lời đầy uy quyền, nói ngắn cắt gọn không chút cảm xúc, tuyệt đối giữ giọng nữ thanh gọn.",
            },
        ],
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s7_start,
            "end": s7_end,
            "stagger_sec": 0.36,
            "title": "NHỚ KỸ",
            "items": [
                "Quét mã QR cài ứng dụng ngoài kho làm hồ sơ người phụ thuộc dễ bị chiếm quyền, gây đơ hoặc tối màn hình",
                "Kẻ gian cố tình chưa rút tiền ngay để cả phòng tưởng lỗi máy, kéo thêm đồng nghiệp quét hộ và vội nhập mã xác thực",
                "Dù là người quen đứng trước mặt nhờ — vô tình hay cố ý — máy họ vừa quét mã mà đơ là dấu hiệu đỏ",
            ],
            "action": "Tự làm thủ tục qua kênh chính thống · Tuyệt đối không lấy máy mình quét lại mã vừa làm đơ máy người khác · Ngắt mạng máy bị đơ ngay, khóa thẻ và báo cả nhóm!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "office", "start": s1_start, "end": s6_start, "gain_db": -8.5},
                {"preset": "room_tone", "start": s6_start, "end": s8_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s8_start, "end": s9_start, "gain_db": -6.0},
                {"preset": "rain", "start": s9_start, "end": s10_end, "gain_db": -6.5},
            ],
            "foley": [
                {"preset": "bank_ting", "at": 0.18, "gain_db": -1.0},
                {"preset": "counter_tick", "at": 0.55, "gain_db": -1.5},
                {"preset": "bank_ting", "at": 1.05, "gain_db": -1.5},
                {"preset": "click", "at": r2(s2_start + 0.55), "gain_db": 0.2},
                {"preset": "glitch", "at": s2_freeze_at, "dur": 0.30, "gain_db": 0.5},
                {"preset": "marker_draw", "at": r2(s2_freeze_at + 0.30), "dur": 0.45, "gain_db": 0.6},
                {"preset": "low_accent", "at": r2(s3_start + 0.20), "dur": 0.85, "gain_db": 0.2},
                {"preset": "click", "at": r2(s4_start + 0.25), "gain_db": 0.2},
                {"preset": "notification", "at": r2(l6_start - 0.15), "gain_db": -1.5},
                {"preset": "bank_ting", "at": r2(s5_start + 0.15), "gain_db": 0.6},
                {"preset": "impact", "at": r2(s5_start + 0.30), "dur": 0.90, "gain_db": 1.4},
                {"preset": "bank_ting", "at": r2(s5_start + 0.55), "gain_db": 0.4},
                {"preset": "bank_ting", "at": r2(s5_start + 0.95), "gain_db": 0.2},
                {"preset": "bank_ting", "at": r2(s5_start + 1.35), "gain_db": 0.0},
                {"preset": "glitch", "at": r2(s6_start + 0.05), "dur": 0.32, "gain_db": 0.8},
                {"preset": "low_accent", "at": s6_reveal_at, "dur": 0.85, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s6_circle_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "marker_draw", "at": s6_hl_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "low_accent", "at": r2(s8_start + 0.35), "dur": 0.90, "gain_db": 0.4},
                {"preset": "click", "at": r2(l10_start - 0.15), "gain_db": -0.8},
                {"preset": "notification", "at": s9_reveal_at, "gain_db": -2.5},
                {"preset": "impact", "at": r2(s9_end - 0.30), "dur": 0.90, "gain_db": 1.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s4_start, "gain_db": -1.6},
                {"preset": "tension_drone", "start": s4_start, "end": s6_start, "gain_db": 0.4},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s7_start, "end": s8_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s8_start, "end": s9_end, "gain_db": 0.5},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Khai báo người phụ thuộc: Một người tìm dịch vụ, sao bốn tài khoản cùng sập? #shorts #tèocảnhgiác",
                "Đừng bao giờ lấy máy mình quét lại mã QR vừa làm đơ máy đồng nghiệp! #shorts #vạnchuyện",
                "Máy chỉ treo chứ chưa mất tiền — cái bẫy kéo sập cả phòng làm việc! #shorts #cảnhgiác",
            ],
            "description": (
                "Sắp hết hạn khai báo người phụ thuộc, chỉ một đồng nghiệp lên mạng tìm dịch vụ làm nhanh — nhưng 15 phút sau, "
                "cả bốn tài khoản trong phòng làm việc cùng bốc hơi sạch tiền!\n\n"
                "Chiêu này cực kỳ thâm ở chỗ: sau khi quét mã QR cài ứng dụng ngoài kho làm máy đầu tiên đơ cứng, kẻ gian CỐ TÌNH KHÔNG RÚT TIỀN NGAY. "
                "Chính cảm giác 'tự mình đi tìm' và 'máy chỉ treo chứ có mất đồng nào đâu' đã đánh gãy sự cảnh giác của đồng nghiệp rành máy, "
                "tạo hiệu ứng domino khiến cả phòng yên tâm quét phụ và vội nhập mã xác thực.\n\n"
                "✅ Nhớ kỹ để bảo vệ mình và đồng nghiệp:\n"
                "1. Tự làm thủ tục thuế / khai báo người phụ thuộc qua kênh chính thống, không cài ứng dụng ngoài kho qua mã QR lạ.\n"
                "2. Thấy máy người khác vừa quét mã mà đơ, tối màn hình hoặc văng ứng dụng — đó là dấu hiệu đỏ, tuyệt đối không lấy máy mình thử lại.\n"
                "3. Ngắt Wi-Fi/4G trên máy bị đơ ngay lập tức, khóa thẻ ngân hàng và báo cả nhóm không bấm vào mã đó.\n\n"
                "Lưu ý: Tình huống được dựng lại để cảnh báo. Nhân vật, tên, số liệu đều là hư cấu. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Anh chị em văn phòng và gia đình nhớ gửi ngay clip này cho đồng nghiệp & người thân! "
                "Nguy hiểm nhất không phải mã QR từ người lạ gửi tới, mà là khi chính người quen đứng ngay trước mặt cầu cứu vì máy vừa quét mã bị treo — "
                "lại chưa thấy mất đồng nào nên cả phòng hạ hết đề phòng! Nguyên tắc bất di bất dịch: máy ai vừa quét mã mà đơ thì DỪNG NGAY, "
                "tuyệt đối không lấy máy mình quét thử lại! (Lưu ý: không đăng SĐT, STK hay tên cá nhân/công ty thật dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#vạnchuyện", "#cảnhgiác"],
            "tags": [
                "bẫy lây mã qr văn phòng",
                "khai báo người phụ thuộc",
                "lừa đảo quét mã qr đơ máy",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s5_start + 1.8),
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
