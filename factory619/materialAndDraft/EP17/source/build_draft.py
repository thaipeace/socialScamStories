# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP17` (`MotGiacMoDatGia` · V3).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - ~80% hội thoại 6 giọng độc lập (Anh Hai · Chị Hai · Chuyên viên tư vấn minh bạch · Bé Na · Cô Tư · Người Bóc Trần).
  - 3 bước nhảy thời gian (`film_burn`), tiến hóa dạn dày tinh tế của Anh Hai & sự lớn lên của con trai,
    kết hợp khoảng lặng điện ảnh 2.7s (`s6` 2.5D Rack Focus + `eye_gaze`).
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
        "l1": 3.40,
        "l2": 3.80,
        "l3": 6.20,
        "l4": 3.40,
        "l5": 5.40,
        "l6": 5.60,
        "l7": 6.20,
        "l8": 3.90,
        "l9": 6.40,
        "l10": 5.00,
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
        "s1_chihai_eye": [0.180, 0.340, 0.360, 0.410],
        "s1_chihai_mouth": [0.210, 0.420, 0.330, 0.475],
        "s1_anhhai_eye": [0.560, 0.330, 0.760, 0.410],
        "s1_anhhai_mouth": [0.580, 0.415, 0.720, 0.480],
        "s2_tuvan_eye": [0.200, 0.340, 0.390, 0.410],
        "s2_tuvan_mouth": [0.230, 0.420, 0.355, 0.475],
        "s2_anhhai_eye": [0.600, 0.330, 0.790, 0.405],
        "s2_anhhai_mouth": [0.620, 0.415, 0.760, 0.475],
        "s3_bena_eye": [0.200, 0.340, 0.400, 0.415],
        "s3_bena_mouth": [0.235, 0.425, 0.365, 0.485],
        "s3_anhhai_eye": [0.600, 0.330, 0.800, 0.410],
        "s4_cotu_eye": [0.200, 0.350, 0.390, 0.420],
        "s4_cotu_mouth": [0.235, 0.430, 0.360, 0.490],
        "s4_anhhai_eye": [0.590, 0.330, 0.790, 0.410],
        "s5_anhhai_eye": [0.180, 0.330, 0.390, 0.410],
        "s5_anhhai_mouth": [0.210, 0.420, 0.365, 0.490],
        "s5_chihai_eye": [0.580, 0.340, 0.780, 0.415],
        "s5_chihai_mouth": [0.600, 0.425, 0.745, 0.490],
        "s6_anhhai_eye": [0.540, 0.330, 0.760, 0.415],
        "s7_anhhai_eye": [0.380, 0.330, 0.600, 0.410],
        # Evidence & detail regions (calibrated after image inspection)
        "s2_risk_highlight": [0.18, 0.63, 0.76, 0.72],
        "s2_risk_circle": [0.46, 0.68, 0.78, 0.84],
        "s4_envelope_circle": [0.30, 0.64, 0.68, 0.82],
        "s8_hourglass_circle": [0.22, 0.49, 0.78, 0.75],
        "s8_stopline_highlight": [0.12, 0.77, 0.88, 0.85],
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

    # Scene 1: Hook — Năm 1 (~32t) soi món hàng vài trăm ngàn (l1 Chị Hai A2, l2 Anh Hai)
    s1_start = 0.0
    l1_start = 0.40
    l2_start = r2(l1_start + durs["l1"] + 0.25)
    s1_end = r2(l2_start + durs["l2"] + 0.45)

    # Scene 2: Văn phòng tư vấn minh bạch — Năm 1 (2.5D #1 · l3 Tư vấn B, l4 Anh Hai)
    s2_start = s1_end
    l3_start = r2(s2_start + 0.40)
    l4_start = r2(l3_start + durs["l3"] + 0.30)
    s2_end = r2(l4_start + durs["l4"] + 0.50)

    # Scene 3: Bước nhảy thời gian #1 (~5 năm · ~37t · Quán cà phê · l5 Bé Na A1)
    s3_start = s2_end
    l5_start = r2(s3_start + 0.50)
    s3_end = r2(l5_start + durs["l5"] + 0.55)

    # Scene 4: Bước nhảy thời gian #2 (~7 năm · ~40t · Nhà mẹ · Vay người nhà & kỳ vọng · l6 Cô Tư)
    s4_start = s3_end
    l6_start = r2(s4_start + 0.50)
    s4_end = r2(l6_start + durs["l6"] + 0.60)

    # Scene 5: Bước nhảy thời gian #3 (~8–10 năm · ~41t · Đỉnh cao đối thoại · l7 Anh Hai, l8 Chị Hai)
    s5_start = s4_end
    l7_start = r2(s5_start + 0.50)
    l8_start = r2(l7_start + durs["l7"] + 0.45)
    s5_end = r2(l8_start + durs["l8"] + 0.55)

    # Scene 6: Khoảng lặng điện ảnh 2.7s KHÔNG THOẠI (2.5D #2 + Rack Focus + eye_gaze → vợ & con trai cấp 2)
    s6_start = s5_end
    s6_end = r2(s6_start + 2.70)

    # Scene 7: Đêm mưa ngồi lặng trước xấp biên nhận & cuốn sổ vay (l9 Người Bóc Trần)
    s7_start = s6_end
    l9_start = r2(s7_start + 0.45)
    s7_end = r2(l9_start + durs["l9"] + 0.55)

    # Scene 8: Đồ họa chốt thông điệp — Biết dừng lại đúng lúc (l10 Người Bóc Trần)
    s8_start = s7_end
    l10_start = r2(s8_start + 0.35)
    s8_end = r2(l10_start + durs["l10"] + 0.55)

    # Scene 9: Thẻ NHỚ KỸ gọn dứt khoát (3.2s không thoại)
    s9_start = s8_end
    s9_end = r2(s9_start + 3.20)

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

    s2_reveal_at = r2(l3_start + max(1.1, durs["l3"] * 0.35))
    s2_hl_at = r2(l3_start + max(1.6, durs["l3"] * 0.52))
    s2_circle_at = r2(l3_start + max(2.4, durs["l3"] * 0.74))
    s4_reveal_at = r2(l6_start + max(1.2, durs["l6"] * 0.38))
    s4_circle_at = r2(s4_reveal_at + 0.35)
    s6_gaze_at = r2(s6_start + 0.75)
    s8_circle_at = r2(l10_start + 0.35)
    s8_reveal_at = r2(l10_start + max(1.5, durs["l10"] * 0.45))
    s8_hl_at = r2(s8_reveal_at + 0.20)

    ep = {
        "episode_id": "EP17",
        "slug": "MotGiacMoDatGia",
        "title": "Một giấc mơ đắt giá: Vài trăm nghìn sợ bị lừa, cả gia tài lại dám đặt cược!",
        "version": "v3-level3-teo-canh-giac-real-tts" if has_real_tts else "v3-level3-teo-canh-giac-draft",
        "scam_family": "VAR-SUNK-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "LAO ĐỘNG ĐỊNH CƯ NƯỚC NGOÀI",
            "title": "Một giấc mơ đắt giá: biết dừng lúc nào?",
            "start": 0.25,
            "end": r2(min(4.65, s1_end - 0.30)),
        },
        "scenes": [
            {
                "id": "s1_hook_nam1_mon_hang_vai_tram_ngan",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook Năm 1 (~32t): Anh Hai soi kỹ món hàng vài trăm ngàn & Chị Hai (Style A2 áo thun + quần short) đứng cạnh trêu + Living-Char cả 2 nhân vật",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.49, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_chihai_blink.jpg",
                        "region": rois["s1_chihai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l1"],
                        "region": rois["s1_chihai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_chihai_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_chihai_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_anhhai_blink.jpg",
                        "region": rois["s1_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 2.0, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_hai",
                        "line_ids": ["l2"],
                        "region": rois["s1_anhhai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_anhhai_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_anhhai_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.18,
                        "vignette": 0.08,
                        "grain": 0.0,
                    },
                ],
            },
            {
                "id": "s2_nam1_van_phong_minh_bach",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 văn phòng ban ngày minh bạch: Chuyên viên tư vấn (Style B đầm đỏ đô trầm lịch sự) nói thẳng mọi rủi ro & Anh Hai (~32t) yên tâm chốt + Rack Focus + Breathing + highlighter_sweep + red_circle_draw + Living-Char cả 2",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.05, 1.06],
                    "focus": [[0.47, 0.50], [0.53, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "parallax": {
                    "camera": "pan_right",
                    "dolly": [1.04, 1.06],
                    "shift_x": [-11.0, 11.0],
                    "shift_y": [0.0, -1.5],
                    "focus": [0.50, 0.48],
                    "strength": 0.85,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s2_bg.jpg",
                            "depth": 0.40,
                            "blur_from": 0.5,
                            "blur_to": 3.6,
                            "blur_at": r2(s2_start + 0.9),
                            "blur_dur": 2.6,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.8,
                            "breathe_period": 3.6,
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s2_reveal.jpg",
                        "region": [0.28, 0.76, 0.94, 0.99],
                        "feather": 0.025,
                        "at": s2_reveal_at,
                        "dur": 0.50,
                        "layer": "fg",
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s2_risk_highlight"],
                        "at": s2_hl_at,
                        "dur": 0.52,
                        "end": r2(s2_end - 0.15),
                        "color": [255, 224, 70],
                        "opacity": 0.36,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s2_risk_circle"],
                        "at": s2_circle_at,
                        "dur": 0.52,
                        "end": r2(s2_end - 0.15),
                        "style": "circle",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_tuvan_blink.jpg",
                        "region": rois["s2_tuvan_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.3, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l3"],
                        "region": rois["s2_tuvan_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_tuvan_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_tuvan_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_anhhai_blink.jpg",
                        "region": rois["s2_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 2.2, 3.3),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_hai",
                        "line_ids": ["l4"],
                        "region": rois["s2_anhhai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_anhhai_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_anhhai_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.16,
                        "vignette": 0.08,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s3_nam5_quan_caphe_dam_dong",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Bước nhảy thời gian #1 (film_burn · ~5 năm sau): Bé Na (Style A1 váy ngắn pastel) đại diện hiệu ứng đám đông & chi phí chìm; Anh Hai (~37t) bắt đầu dạn dày bên xấp biên nhận dày dần + animated_counter NĂM 1→5 + Living-Char",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.07],
                    "focus": [[0.49, 0.50], [0.51, 0.48]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "animated_counter",
                        "start": r2(s3_start + 0.25),
                        "end": r2(s3_end - 0.15),
                        "count_dur": 1.8,
                        "from_val": 1,
                        "to_val": 5,
                        "fmt": "int",
                        "prefix": "NĂM THỨ ",
                        "label": "THỜI GIAN CHỜ HỒ SƠ",
                        "pos": [0.68, 0.16],
                        "style": "warn",
                        "easing": "ease_out",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_bena_blink.jpg",
                        "region": rois["s3_bena_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l5"],
                        "region": rois["s3_bena_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_bena_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_bena_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_anhhai_blink.jpg",
                        "region": rois["s3_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 2.0, 3.2),
                        "close_dur": 0.06,
                        "hold_dur": 0.05,
                        "open_dur": 0.09,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.42},
            },
            {
                "id": "s4_nam7_vay_nguoi_nha_ky_vong",
                "image": "assets/s4.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Bước nhảy thời gian #2 (film_burn · ~7 năm sau): Cô Tư rạng rỡ đưa tiền mượn & gửi trọn kỳ vọng gia đình; Anh Hai (~40t) gượng cười trĩu áp lực + animated_counter NĂM 5→7 + detail_reveal + red_circle_draw + Living-Char",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.06, 1.06],
                    "focus": [[0.53, 0.49], [0.47, 0.49]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "animated_counter",
                        "start": r2(s4_start + 0.25),
                        "end": r2(s4_end - 0.15),
                        "count_dur": 1.6,
                        "from_val": 5,
                        "to_val": 7,
                        "fmt": "int",
                        "prefix": "NĂM THỨ ",
                        "label": "TIẾP TỤC CHỜ ĐỢI",
                        "pos": [0.68, 0.16],
                        "style": "warn",
                        "easing": "ease_out",
                    },
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4_reveal.jpg",
                        "at": s4_reveal_at,
                        "dur": 0.50,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s4_envelope_circle"],
                        "at": s4_circle_at,
                        "dur": 0.50,
                        "end": r2(s4_end - 0.15),
                        "style": "box",
                        "color": [242, 178, 56],
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4_cotu_blink.jpg",
                        "region": rois["s4_cotu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4_start, s4_end, 1.3, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "co_tu",
                        "line_ids": ["l6"],
                        "region": rois["s4_cotu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4_cotu_mouth_closed.jpg",
                        "mid_image": "assets/s4.jpg",
                        "open_image": "assets/s4_cotu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4_anhhai_blink.jpg",
                        "region": rois["s4_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4_start, s4_end, 2.2, 3.2),
                        "close_dur": 0.06,
                        "hold_dur": 0.055,
                        "open_dur": 0.09,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.20,
                        "vignette": 0.14,
                        "grain": 0.006,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.42},
            },
            {
                "id": "s5_nam9_dinh_cao_doi_thoai",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Bước nhảy thời gian #3 (film_burn · ~8–10 năm · ~41t): Đỉnh cao đối thoại không phản diện giữa Anh Hai (4-state mouth_sync, dạn dày có vài sợi mai bạc nhẹ) & Chị Hai (4-state mouth_sync) bên chồng biên nhận cũ mới + sổ vay",
                "motion": {
                    "preset": "tense_push",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.49], [0.49, 0.47]],
                    "wobble": "breathe",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "animated_counter",
                        "start": r2(s5_start + 0.25),
                        "end": r2(l8_start - 0.15),
                        "count_dur": 1.6,
                        "from_val": 7,
                        "to_val": 9,
                        "fmt": "int",
                        "prefix": "NĂM THỨ ",
                        "label": "CHƯA RÕ NGÀY ĐÍCH",
                        "pos": [0.68, 0.16],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s5_anhhai_blink.jpg",
                        "region": rois["s5_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5_start, s5_end, 1.4, 3.2),
                        "close_dur": 0.06,
                        "hold_dur": 0.05,
                        "open_dur": 0.09,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_hai",
                        "line_ids": ["l7"],
                        "region": rois["s5_anhhai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s5_anhhai_mouth_closed.jpg",
                        "mid_image": "assets/s5.jpg",
                        "open_image": "assets/s5_anhhai_mouth_open.jpg",
                        "round_image": "assets/s5_anhhai_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s5_chihai_blink.jpg",
                        "region": rois["s5_chihai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5_start, s5_end, 2.3, 3.3),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l8"],
                        "region": rois["s5_chihai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s5_chihai_mouth_closed.jpg",
                        "mid_image": "assets/s5.jpg",
                        "open_image": "assets/s5_chihai_mouth_open.jpg",
                        "round_image": "assets/s5_chihai_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.20,
                        "vignette": 0.18,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.42},
            },
            {
                "id": "s6_khoang_lang_gia_dinh",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "climax",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 Khoảng lặng 2.7s KHÔNG THOẠI: tiền cảnh Anh Hai (~41t) im lặng sững người tay cầm phiếu đóng đợt mới (breathing + head_micro_tilt + eye_blink + eye_gaze liếc về gia đình), hậu cảnh Rack Focus mở nét rõ Chị Hai cùng cậu con trai giờ đã thành thiếu niên cấp 2",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.07, 1.02],
                    "focus": [[0.52, 0.48], [0.49, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "parallax": {
                    "camera": "pull_out",
                    "dolly": [1.08, 1.02],
                    "shift_x": [4.0, -4.0],
                    "shift_y": [-2.0, 1.0],
                    "focus": [0.50, 0.48],
                    "strength": 0.90,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s6_bg.jpg",
                            "depth": 0.38,
                            "blur_from": 5.4,
                            "blur_to": 0.6,
                            "blur_at": r2(s6_start + 0.35),
                            "blur_dur": 1.65,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6_fg.png",
                            "depth": 1.26,
                            "breathe_y": 2.2,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.85,
                            "head_pivot": [0.68, 0.62],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhhai_blink.jpg",
                        "region": rois["s6_anhhai_eye"],
                        "feather": 0.008,
                        "times": [r2(s6_start + 0.50)],
                        "close_dur": 0.065,
                        "hold_dur": 0.055,
                        "open_dur": 0.095,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_gaze",
                        "image": "assets/s6_anhhai_gaze.jpg",
                        "region": rois["s6_anhhai_eye"],
                        "feather": 0.008,
                        "at": s6_gaze_at,
                        "dur": 0.22,
                        "hold_dur": r2(max(1.2, s6_end - s6_gaze_at - 0.25)),
                        "layer": "fg",
                    },
                    {
                        "type": "ambient_particles",
                        "count": 20,
                        "opacity": 0.28,
                        "color": [255, 232, 195],
                        "drift_dir": "float",
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.22,
                        "vignette": 0.18,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s7_dem_mua_ngoi_lang_bien_nhan",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "aftermath",
                "motion_level": "C",
                "motion_intent": "Đêm mưa tĩnh lặng: Anh Hai (~41t) ngồi lặng trước chồng biên nhận dày & sổ vay người nhà + slow_pull_out + rain_layer + light_sweep + eye_blink chậm + noir_evidence",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.08, 1.02],
                    "focus": [[0.50, 0.46], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "rain_layer",
                        "opacity": 0.26,
                        "density": 0.85,
                        "speed": 980.0,
                        "angle_deg": -10.0,
                    },
                    {
                        "type": "light_sweep",
                        "mode": "light",
                        "intensity": 0.16,
                        "repeat": 2,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s7_anhhai_blink.jpg",
                        "region": rois["s7_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 1.6, 3.6),
                        "close_dur": 0.075,
                        "hold_dur": 0.07,
                        "open_dur": 0.11,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.26,
                        "vignette": 0.22,
                        "grain": 0.009,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.38},
            },
            {
                "id": "s8_do_hoa_biet_dung_dung_luc",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa chốt thông điệp: gói hàng nhỏ dưới kính lúp đỏ vs. đồng hồ cát mờ sương & vạch dừng xanh ngọc + slow_push_in + detail_reveal + red_circle_draw + highlighter_sweep",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.07],
                    "focus": [[0.50, 0.50], [0.50, 0.52]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s8_reveal.jpg",
                        "at": s8_reveal_at,
                        "dur": 0.55,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s8_hourglass_circle"],
                        "at": s8_circle_at,
                        "dur": 0.55,
                        "end": r2(s8_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s8_stopline_highlight"],
                        "at": s8_hl_at,
                        "dur": 0.55,
                        "end": r2(s8_end - 0.15),
                        "color": [55, 225, 145],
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
                        "strength": 0.22,
                        "vignette": 0.16,
                        "grain": 0.006,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.34},
            },
            {
                "id": "s9_the_nho_ky",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Cảnh kết tĩnh dịu mắt cho thẻ NHỚ KỸ",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.35},
            },
            {
                "id": "s10_luu_y_cat_den",
                "image": "assets/s10_black.jpg",
                "start": s10_start,
                "end": s10_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Cắt đen sâu hiển thị bảng LƯU Ý hư cấu hóa",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1",
                "speaker": "chi_hai",
                "start": l1_start,
                "window": r2(l2_start - l1_start - 0.05),
                "text": "Món hàng có mấy trăm ngàn mà anh soi kỹ dữ vậy?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 32 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc ấm, trầm vừa, tự nhiên như đời thực; hơi bật cười trêu nhẹ chồng một cách gần gũi.",
            },
            {
                "id": "l2",
                "speaker": "anh_hai",
                "start": l2_start,
                "window": r2(s1_end - l2_start - 0.05),
                "text": "Mấy trăm ngàn cũng là tiền, phải kiểm tra kỹ kẻo bị lừa!",
                "style": "Giọng nam miền Nam Sài Gòn 32 tuổi, giữ cố định cùng một âm sắc thẳng tính, tự tin và tỉnh táo đời thường khi đang kiểm tra món hàng.",
            },
            {
                "id": "l3",
                "speaker": "ke_ngot_ngao_nu",
                "start": l3_start,
                "window": r2(l4_start - l3_start - 0.05),
                "text": "Bên em nói trước: diện lao động định cư chờ thứ tự nhiều năm, đóng từng chặng, nhiều khoản không hoàn.",
                "style": "Giọng nữ miền Nam Sài Gòn 30 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, điềm tĩnh, lịch sự, chuyên nghiệp và hoàn toàn minh bạch khi tư vấn điều khoản hồ sơ, tuyệt đối không hối thúc, không gian tà.",
            },
            {
                "id": "l4",
                "speaker": "anh_hai",
                "start": l4_start,
                "window": r2(s2_end - l4_start - 0.05),
                "text": "Rõ ràng vậy anh yên tâm. Cơ hội đổi đời, anh làm!",
                "style": "Giọng nam miền Nam Sài Gòn 32 tuổi, giữ cố định cùng một âm sắc; cởi mở, yên tâm và hào hứng với cơ hội đổi đời cho gia đình.",
            },
            {
                "id": "l5",
                "speaker": "be_na",
                "start": l5_start,
                "window": r2(s3_end - l5_start - 0.05),
                "text": "Em mới đóng đợt nữa. Nhóm mình nhiều người vẫn chờ tới lượt, bỏ giờ uổng lắm anh!",
                "style": "Giọng cô gái miền Nam Sài Gòn 26 tuổi, phát âm chuẩn phương ngữ miền Nam trong trẻo, tự nhiên; có chút lo lắng nhưng cố tự trấn an khi kể về nhóm người cùng chờ hồ sơ.",
            },
            {
                "id": "l6",
                "speaker": "co_tu",
                "start": l6_start,
                "window": r2(s4_end - l6_start - 0.05),
                "text": "Tiền mẹ với cô chú cho mượn cứ để đó, cả nhà đều mong ngày con đi đổi đời!",
                "style": "Giọng người mẹ miền Nam Sài Gòn ngoài 55 tuổi, phát âm chuẩn phương ngữ miền Nam ấm áp, chân thành, tràn đầy yêu thương và tự hào kỳ vọng vào con trai, tuyệt đối không giả giọng bà già run rẩy.",
            },
            {
                "id": "l7",
                "speaker": "anh_hai",
                "start": l7_start,
                "window": r2(l8_start - l7_start - 0.05),
                "text": "Anh biết có thể mất, chờ lâu. Nhưng đã đi tới đây, nợ cả nhà kỳ vọng… dừng sao đành em?",
                "style": "Giọng nam miền Nam Sài Gòn 40 tuổi, giữ cố định cùng một âm sắc nam trầm chững chạc; giọng lắng xuống, thấm mệt và nặng trĩu áp lực nhưng vẫn chân thành với vợ, không gắt gỏng.",
            },
            {
                "id": "l8",
                "speaker": "chi_hai",
                "start": l8_start,
                "window": r2(s5_end - l8_start - 0.05),
                "text": "Vậy anh đã biết mình sẽ mất gì nếu thất bại chưa?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 38 tuổi, giữ cố định cùng một âm sắc trầm vừa, điềm tĩnh, chậm rãi và sâu sắc; hỏi nhẹ nhàng mà chạm thẳng vào suy tư của chồng, tuyệt đối không trách móc hay lớn tiếng.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "start": l9_start,
                "window": r2(s7_end - l9_start - 0.05),
                "text": "Vài trăm nghìn thì sợ bị lừa. Nhưng cả gia tài lại dám giao cho giấc mơ mình không kiểm soát được.",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc trầm ấm, điềm tĩnh, sâu lắng và không phán xét.",
            },
            {
                "id": "l10",
                "speaker": "nguoi_boc_tran",
                "start": l10_start,
                "window": r2(s8_end - l10_start - 0.05),
                "text": "Cảnh giác không chỉ là tránh bị lừa. Mà còn là biết dừng lại đúng lúc.",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, giữ cố định cùng một âm sắc trầm ấm, rõ ràng và đọng lại sâu sắc ở câu chốt 'biết dừng lại đúng lúc'.",
            },
        ],
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s9_start,
            "end": s9_end,
            "stagger_sec": 0.22,
            "title": "NHỚ KỸ",
            "items": [
                "Biết có rủi ro chưa phải là hiểu hết hậu quả tài chính và gia đình nếu thất bại",
                "Luôn hỏi tài liệu độc lập xác nhận tiến độ và khoản đóng tiếp dùng vào việc gì",
                "Đừng để tiền đã đóng, khoản vay người nhà hay áp lực kỳ vọng kéo mình đi tiếp",
            ],
            "action": "Trước khi bước vào hành trình dài hạn: hỏi rõ mình chịu mất tới đâu, không vay quá sức và thống nhất điểm dừng với gia đình!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Câu chuyện hư cấu từ các tình huống tìm việc ở nước ngoài.",
                "Nhân vật, tổ chức và tình tiết đã được thay đổi.",
                "Nhằm nâng cao nhận thức, không cáo buộc cá nhân hay tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.5,
            "ambience": [
                {"preset": "room_tone", "start": s1_start, "end": s2_start, "gain_db": -9.0},
                {"preset": "office", "start": s2_start, "end": s3_start, "gain_db": -9.5},
                {"preset": "crowd", "start": s3_start, "end": s4_start, "gain_db": -12.0},
                {"preset": "room_tone", "start": s4_start, "end": s5_start, "gain_db": -9.0},
                {"preset": "night_room", "start": s5_start, "end": s7_start, "gain_db": -8.5},
                {"preset": "rain", "start": s7_start, "end": s8_start, "gain_db": -7.5},
                {"preset": "room_tone", "start": s8_start, "end": s10_end, "gain_db": -9.5},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.30, "dur": 0.80, "gain_db": -1.0},
                {"preset": "low_accent", "at": s2_reveal_at, "dur": 0.80, "gain_db": -0.5},
                {"preset": "marker_draw", "at": s2_hl_at, "dur": 0.48, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s2_circle_at, "dur": 0.48, "gain_db": 0.6},
                {"preset": "low_accent", "at": r2(s3_start + 0.15), "dur": 0.75, "gain_db": -0.6},
                {"preset": "counter_tick", "at": r2(s3_start + 0.45), "gain_db": -2.0},
                {"preset": "counter_tick", "at": r2(s3_start + 1.45), "gain_db": -2.0},
                {"preset": "low_accent", "at": r2(s4_start + 0.15), "dur": 0.75, "gain_db": -0.6},
                {"preset": "counter_tick", "at": r2(s4_start + 0.45), "gain_db": -2.0},
                {"preset": "low_accent", "at": s4_reveal_at, "dur": 0.80, "gain_db": -0.4},
                {"preset": "marker_draw", "at": s4_circle_at, "dur": 0.48, "gain_db": 0.4},
                {"preset": "low_accent", "at": r2(s5_start + 0.15), "dur": 0.85, "gain_db": -0.3},
                {"preset": "counter_tick", "at": r2(s5_start + 0.45), "gain_db": -2.0},
                {"preset": "heartbeat", "at": r2(s6_start + 0.10), "dur": r2(max(2.0, s6_end - s6_start - 0.2)), "gain_db": -2.0},
                {"preset": "low_accent", "at": r2(s7_start + 0.25), "dur": 0.90, "gain_db": -0.4},
                {"preset": "marker_draw", "at": s8_circle_at, "dur": 0.48, "gain_db": 0.5},
                {"preset": "low_accent", "at": s8_reveal_at, "dur": 0.85, "gain_db": 0.2},
                {"preset": "marker_draw", "at": s8_hl_at, "dur": 0.48, "gain_db": 0.6},
            ],
            "bgm": [
                {"preset": "investigative_story", "start": s1_start, "end": s5_start, "gain_db": -1.8},
                {"preset": "tension_drone", "start": s5_start, "end": s7_start, "gain_db": -1.6},
                {"preset": "investigative_story", "start": s7_start, "end": s9_start, "gain_db": -1.2},
                {"preset": "warm_outro", "start": s9_start, "end": s9_end, "gain_db": -0.5},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Một giấc mơ đắt giá: Vài trăm nghìn sợ bị lừa, cả gia tài lại dám đặt cược! #shorts #vạnchuyện",
                "Rủi ro đã nói trước rất rõ — sao nhiều năm rồi vẫn không thể dừng lại? #shorts #tèocảnhgiác",
                "Cảnh giác không chỉ là tránh bị lừa, mà còn là biết dừng lại đúng lúc! #shorts #cảnhgiác",
            ],
            "description": (
                "Tèo Cảnh Giác không chỉ nói về lừa đảo — mà còn cảnh giác để không tự đưa mình vào thế khó.\n\n"
                "Có những hành trình mọi rủi ro đều được nói trước rất minh bạch: chờ thứ tự nhiều năm, quy định có thể thay đổi, "
                "đóng phí theo từng chặng và nhiều khoản không hoàn lại. Nhưng khi khoản tiền gắn liền với giấc mơ đổi đời, "
                "cộng thêm số tiền đã đóng quá lớn, khoản vay người nhà và kỳ vọng của cả gia đình, việc dừng lại trở nên khó hơn bao giờ hết.\n\n"
                "3 câu hỏi nên tự đặt ra trước bất kỳ cam kết dài hạn nào:\n"
                "1. Mình đã thực sự hiểu mình sẽ mất gì nếu thất bại chưa?\n"
                "2. Có tài liệu độc lập xác nhận tiến độ và mục đích của từng khoản đóng tiếp theo không?\n"
                "3. Đâu là hạn mức chịu rủi ro và điểm dừng mà mình đã thống nhất trước với gia đình?\n\n"
                "Lưu ý: Câu chuyện được hư cấu từ các tình huống tìm việc ở nước ngoài. Nhân vật, tổ chức và tình tiết đã được thay đổi. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc một cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Câu chuyện này không kết tội công ty hay người tham gia — bởi có những hành trình mọi rủi ro đều được nói rõ từ đầu. "
                "Điều đáng suy ngẫm là tâm lý chi phí chìm, khoản vay người thân và kỳ vọng gia đình dễ biến thành áp lực khiến ta khó dừng lại. "
                "Cảnh giác không chỉ là tránh bị lừa, mà còn là biết dừng lại đúng lúc! "
                "(Lưu ý: không đăng tên cá nhân, tên công ty, SĐT hay STK dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#vạnchuyện", "#tèocảnhgiác", "#cảnhgiác"],
            "tags": [
                "một giấc mơ đắt giá",
                "lao động định cư nước ngoài",
                "chi phí chìm",
                "áp lực kỳ vọng gia đình",
                "biết dừng lại đúng lúc",
                "tèo cảnh giác",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s5_start + 2.5),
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
