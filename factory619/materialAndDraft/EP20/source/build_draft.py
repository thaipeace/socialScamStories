# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP20` (`BayKetNoiTrungNien` · V1).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (~76% tâm lý dẫn dắt tuổi 48–55 & cú chuyển mở màn · ~20% Kết mở Chuyên gia IT–AI EP08 ↔ Ông Tám & Chị Hai mờ ảo · ~4% Lưu ý).
  - 7 voice độc lập tách biệt 100% (`Zephyr`, `Orus`, `Aoede`, `Charon`, `Achird`, `Algieba`, `Kore`).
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
        "l1": 4.30,
        "l2": 5.60,
        "l3": 5.10,
        "l4": 4.50,
        "l5": 4.90,
        "l6": 2.90,
        "l7": 5.10,
        "l8": 4.20,
        "l9": 5.40,
        "l10": 5.50,
        "l11": 4.80,
        "l12": 4.60,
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
        "s1_comai_eye": [0.420, 0.310, 0.640, 0.385],
        "s1_comai_mouth": [0.460, 0.400, 0.600, 0.465],
        "s2_comai_eye": [0.360, 0.280, 0.580, 0.360],
        "s3_comai_eye": [0.380, 0.270, 0.600, 0.350],
        "s3_comai_mouth": [0.420, 0.360, 0.560, 0.425],
        "s4_comai_eye": [0.380, 0.270, 0.600, 0.350],
        "s4_comai_mouth": [0.420, 0.360, 0.560, 0.425],
        "s4_phone_screen": [0.300, 0.560, 0.680, 0.800],
        "s5_bot_comai_eye": [0.360, 0.280, 0.600, 0.380],
        "s5_bot_comai_mouth": [0.410, 0.390, 0.560, 0.470],
        "s6_spiral_circle": [0.220, 0.160, 0.780, 0.450],
        "s6_shield_highlight": [0.140, 0.700, 0.860, 0.840],
        "s8_monitor_box": [0.240, 0.220, 0.780, 0.580],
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

    # Scene 1: HOOK — Bàn cơm 1 người & cú bấm mở cửa (l1 Cô Mai)
    s1_start = 0.0
    l1_start = 0.45
    s1_end = r2(l1_start + durs["l1"] + 0.55)

    # Scene 2: Điểm đúng huyệt — Gọi video thấy mặt & nói trúng nỗi lòng (2.5D #1 · l2 Anh Quân)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.45)
    s2_end = r2(l2_start + durs["l2"] + 0.50)

    # Scene 3: Chuỗi lấy lòng trước khâu tiền bạc — Dặn từ từ, hộp trà, hẹn gặp (l3 Anh Quân, l4 Cô Mai)
    s3_start = s2_end
    l3_start = r2(s3_start + 0.40)
    s3_reveal_at = r2(l3_start + max(1.2, durs["l3"] * 0.42))
    l4_start = r2(l3_start + durs["l3"] + 0.35)
    s3_end = r2(l4_start + durs["l4"] + 0.45)

    # Scene 4: Phòng ghép đôi 3 người & vỏ "tạm ứng bốc số" — Cô Mai vẫn cảnh giác hỏi thẳng (l5 TVV, l6 Cô Mai)
    s4_start = s3_end
    l5_start = r2(s4_start + 0.40)
    s4_reveal_at = r2(l5_start + max(0.8, durs["l5"] * 0.32))
    l6_start = r2(l5_start + durs["l5"] + 0.35)
    s4_end = r2(l6_start + durs["l6"] + 0.45)

    # Scene 5: Split-Screen trên-dưới — Anh Quân gửi biên lai chuyển mức 1 trước → Cô Mai bấm chuyển đầu tiên (l7 Anh Quân, l8 Cô Mai)
    s5_start = s4_end
    l7_start = r2(s5_start + 0.45)
    l8_start = r2(l7_start + durs["l7"] + 0.35)
    s5_ting_at = r2(l8_start + durs["l8"] + 0.15)
    s5_end = r2(s5_ting_at + 0.85)

    # Scene 6: Bóc trần ngay tại cú chuyển đầu tiên — Cửa mở vòng rút cạn (l9 Người Bóc Trần)
    s6_start = s5_end
    l9_start = r2(s6_start + 0.40)
    s6_reveal_at = r2(l9_start + max(0.8, durs["l9"] * 0.25))
    s6_circle_at = r2(s6_reveal_at + 0.35)
    s6_hl_at = r2(l9_start + max(2.2, durs["l9"] * 0.56))
    s6_end = r2(l9_start + durs["l9"] + 0.55)

    # Scene 7: Thẻ NHỚ KỸ (5.0s không thoại)
    s7_start = s6_end
    s7_end = r2(s7_start + 5.00)

    # Scene 8: Kết mở 1 — Chuyên gia IT-AI EP08 (2.5D #2 · AI lọc MXH 3 phút + deepface/voice fake · l10 IT)
    s8_start = s7_end
    l10_start = r2(s8_start + 0.50)
    s8_off_at = r2(l10_start + max(1.6, durs["l10"] * 0.58))
    s8_end = r2(l10_start + durs["l10"] + 0.65)

    # Scene 9: Kết mở 2 — Bóng mờ ảo Phó tướng tâm lý Ông Tám & Chị Hai qua kính mưa đêm (l11 Ông Tám, l12 Chị Hai)
    s9_start = s8_end
    l11_start = r2(s9_start + 0.45)
    l12_start = r2(l11_start + durs["l11"] + 0.38)
    s9_end = r2(l12_start + durs["l12"] + 0.70)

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

    ep = {
        "episode_id": "EP20",
        "slug": "BayKetNoiTrungNien",
        "title": "Kết nối tuổi trung niên: 52 tuổi kỹ tính, sao tự bấm chuyển tiền?",
        "version": "v1-level3-teo-canh-giac-real-tts" if has_real_tts else "v1-level3-teo-canh-giac-draft",
        "scam_family": "VAR-ROM-02",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "KẾT NỐI TUỔI TRUNG NIÊN",
            "title": "52 tuổi kỹ tính, sao tự bấm chuyển tiền?",
            "start": 0.25,
            "end": r2(min(4.85, s1_end - 0.30)),
        },
        "scenes": [
            {
                "id": "s1_hook_ban_com_mot_nguoi",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook phòng ăn buổi tối: mâm cơm 1 người cạnh hộp trà thảo mộc, Cô Mai 52t kỹ tính mỉm cười tin tưởng đặt tay lên nút chuyển 3tr + animated_counter + screen_glow + Living-Char Cô Mai",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.50], [0.50, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_comai_blink.jpg",
                        "region": rois["s1_comai_eye"],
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
                        "region": rois["s1_comai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1.jpg",
                        "mid_image": "assets/s1_comai_mouth_mid.jpg",
                        "open_image": "assets/s1_comai_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.45,
                        "end": r2(s1_end - 0.15),
                        "count_dur": 2.2,
                        "from_val": 0,
                        "to_val": 3000000,
                        "fmt": "vnd",
                        "label": "TẠM ỨNG BỐC SỐ MỨC 1",
                        "pos": [0.50, 0.255],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.72],
                        "radius": [0.24, 0.14],
                        "color": [255, 196, 110],
                        "intensity": 0.20,
                        "mode": "pulse",
                        "start": 0.25,
                        "end": r2(s1_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.22,
                        "vignette": 0.16,
                        "grain": 0.006,
                    },
                ],
            },
            {
                "id": "s2_diem_dung_huyet_goi_video",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 phòng khách buổi tối: hậu cảnh ảnh gia đình con ở xa (Rack Focus), tiền cảnh Cô Mai nghe Anh Quân gọi video rõ mặt nói trúng nỗi lòng + Breathing + Head Micro-Tilt + eye_blink + phone_waveform ấm",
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
                            "blur_at": r2(s2_start + 0.9),
                            "blur_dur": 2.4,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.8,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.74],
                            "tilt_speaker": "anh_hai",
                            "tilt_line_ids": ["l2"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_comai_blink.jpg",
                        "region": rois["s2_comai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.4, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "anh_hai",
                        "line_ids": ["l2"],
                        "start": l2_start,
                        "end": r2(l2_start + durs["l2"]),
                        "pos": [0.50, 0.165],
                        "label": "CUỘC GỌI VIDEO · ANH QUÂN",
                        "color": [125, 220, 255],
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.22,
                        "vignette": 0.12,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s3_chuoi_hanh_dong_lay_long",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "information",
                "motion_level": "C",
                "motion_intent": "Quét trái phòng khách chiều ấm: chuỗi hành động lấy lòng trước khâu tiền bạc (hộp trà thảo mộc buộc dây gai detail_reveal + hẹn cuối tuần) + 4-state mouth_sync & eye_blink Cô Mai + phone_waveform Anh Quân",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.06, 1.06],
                    "focus": [[0.53, 0.50], [0.47, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s3_reveal.jpg",
                        "at": s3_reveal_at,
                        "dur": 0.55,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_comai_blink.jpg",
                        "region": rois["s3_comai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.3, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l4"],
                        "region": rois["s3_comai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_comai_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_comai_mouth_open.jpg",
                        "round_image": "assets/s3_comai_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "anh_hai",
                        "line_ids": ["l3"],
                        "start": l3_start,
                        "end": r2(l3_start + durs["l3"]),
                        "pos": [0.54, 0.115],
                        "label": "GỌI VIDEO · ANH QUÂN",
                        "color": [255, 212, 130],
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.24,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s4_phong_3_nguoi_tam_ung_boc_so",
                "image": "assets/s4.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Đẩy căng phòng khách dịu lạnh: Tư vấn viên trong nhóm 3 người đưa vỏ 'tạm ứng bốc số' (detail_reveal + red_circle_draw + phone_waveform), Cô Mai nhíu mày cảnh giác hỏi thẳng + 4-state mouth_sync & eye_blink",
                "motion": {
                    "preset": "tense_push",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.50], [0.50, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4_reveal.jpg",
                        "at": s4_reveal_at,
                        "dur": 0.40,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s4_phone_screen"],
                        "at": r2(s4_reveal_at + 0.35),
                        "dur": 0.50,
                        "end": r2(s4_end - 0.15),
                        "style": "box",
                        "color": [238, 70, 70],
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4_comai_blink.jpg",
                        "region": rois["s4_comai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4_start, s4_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l6"],
                        "region": rois["s4_comai_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4_comai_mouth_closed.jpg",
                        "mid_image": "assets/s4.jpg",
                        "open_image": "assets/s4_comai_mouth_open.jpg",
                        "round_image": "assets/s4_comai_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l5"],
                        "start": l5_start,
                        "end": r2(l5_start + durs["l5"]),
                        "pos": [0.50, 0.165],
                        "label": "NHÓM 3 NGƯỜI · TƯ VẤN VIÊN",
                        "color": [255, 145, 165],
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.24,
                        "vignette": 0.16,
                        "grain": 0.006,
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s5_split_chuyen_tien_chung_mo_man",
                "image": "assets/s5_top.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên-dưới: Panel trên Anh Quân gửi biên lai chuyển mức 1 trước trong nhóm 3 người + Panel dưới Cô Mai cả nể ngại mất duyên bấm cú chuyển đầu tiên (3-state mouth_sync + eye_blink + chromatic_pulse + shakes tại bank_ting)",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.44,
                    "divider_width": 6,
                    "inactive_dim": 0.18,
                    "slide_in_dur": 0.28,
                    "panels": [
                        {
                            "image": "assets/s5_top.jpg",
                            "speaker": "anh_hai",
                            "line_ids": ["l7"],
                            "label": "",
                            "label_rgb": [155, 225, 255],
                            "waveform": True,
                            "waveform_rgb": [155, 225, 255],
                            "crop_x": 0.5,
                            "crop_y": 0.50,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.07],
                                "focus": [[0.50, 0.50], [0.50, 0.48]],
                            },
                            "detail_fx": [],
                        },
                        {
                            "image": "assets/s5_bot.jpg",
                            "speaker": "chi_tu",
                            "line_ids": ["l8"],
                            "label": "",
                            "label_rgb": [255, 225, 175],
                            "waveform": True,
                            "waveform_rgb": [255, 225, 175],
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
                                    "image": "assets/s5_bot_comai_blink.jpg",
                                    "region": rois["s5_bot_comai_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s5_start, s5_end, 2.0, 3.2),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "chi_tu",
                                    "line_ids": ["l8"],
                                    "region": rois["s5_bot_comai_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s5_bot_comai_mouth_closed.jpg",
                                    "mid_image": "assets/s5_bot.jpg",
                                    "open_image": "assets/s5_bot_comai_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.64,
                                },
                            ],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "animated_counter",
                        "start": r2(s5_ting_at - 0.15),
                        "end": r2(s5_end - 0.05),
                        "count_dur": 0.70,
                        "from_val": 0,
                        "to_val": -3000000,
                        "fmt": "vnd",
                        "label": "CÚ CHUYỂN MỞ MÀN",
                        "pos": [0.50, 0.46],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s5_ting_at,
                        "dur": 0.34,
                        "shift_px": 7,
                        "zoom_blur": 0.024,
                    },
                ],
                "shakes": [{"at": s5_ting_at, "amp": 18}],
                "transition_in": {"type": "whip_pan_right", "dur": 0.25},
            },
            {
                "id": "s6_boc_tran_cu_chuyen_mo_man",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Bóc trần ngay tại cú chuyển đầu tiên: kính lúp đỏ soi nút bấm hoa sen mở ra vòng xoáy bậc thang rút cạn + detail_reveal + red_circle_draw + highlighter_sweep khiên xanh ngọc + ambient_particles",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.08, 1.02],
                    "focus": [[0.50, 0.48], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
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
                        "region": rois["s6_spiral_circle"],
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
                        "strength": 0.34,
                        "vignette": 0.20,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "glitch", "dur": 0.34},
            },
            {
                "id": "s7_the_nho_ky",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Giữ tĩnh dịu mắt 5.0s trên nền phòng khách sáng ấm an toàn cho Thẻ NHỚ KỸ",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.32},
            },
            {
                "id": "s8_ket_mo_chuyen_gia_it_ai_ep08",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "suspicion",
                "motion_level": "B",
                "motion_intent": "Kết mở 1 (2.5D Parallax #2): Chuyên gia IT-AI áo hoodie xám đậm EP08 phòng tối ánh xanh cyan, màn hình trái AI lọc MXH 3 phút ra nỗi lòng, màn hình chính tắt phụt lớp giả mặt 55t (detail_reveal) + Rack Focus + Breathing",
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
                            "blur_from": 3.4,
                            "blur_to": 0.3,
                            "blur_at": r2(s8_start + 0.55),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s8_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.6,
                            "breathe_period": 3.8,
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s8_off.jpg",
                        "region": rois["s8_monitor_box"],
                        "feather": 0.008,
                        "at": s8_off_at,
                        "dur": 0.35,
                        "layer": "bg",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.50, 0.40],
                        "radius": [0.30, 0.20],
                        "color": [54, 194, 255],
                        "intensity": 0.22,
                        "mode": "pulse",
                        "start": r2(s8_start + 0.20),
                        "end": r2(s8_off_at + 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 18,
                        "opacity": 0.26,
                        "color": [175, 232, 255],
                        "drift_dir": "up",
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.32,
                        "vignette": 0.24,
                        "grain": 0.010,
                    },
                ],
                "transition_in": {"type": "fade_black", "dur": 0.38},
            },
            {
                "id": "s9_ket_mo_bong_mo_ong_tam_chi_hai",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Kết mở 2: Bóng mờ ảo sau vách kính mưa đêm của Phó tướng tâm lý Ông Tám (trái, lắc bạc) & Chị Hai (phải, ánh xanh ngọc lục bảo) chốt mạch thay máu tay làm ẩu EP10 + rain_layer + light_sweep",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.50, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "screen_glow",
                        "pos": [0.68, 0.58],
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
                        "opacity": 0.26,
                        "density": 0.78,
                        "angle_deg": -14.0,
                        "speed": 1100.0,
                        "seed": 20,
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
                        "strength": 0.36,
                        "vignette": 0.28,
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
                "label_short": "CÔ MAI",
                "speaker_label": "Cô Mai – phụ nữ trung niên 52 tuổi độc thân, kỹ tính nhưng cô đơn khi con ở xa",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Cả đời tui đâu chuyển tiền người lạ… mà anh này tử tế quá.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 52 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc ấm, chín chắn, nhẹ nhàng và tự nhiên; đang tự nhủ trong sự mềm lòng tin tưởng, tuyệt đối không giả giọng bà già run rẩy.",
            },
            {
                "id": "l2",
                "speaker": "anh_hai",
                "af": "phone",
                "label_short": "ANH QUÂN",
                "speaker_label": "Anh Quân (giọng giả AI) – hình tượng đàn ông chín chắn ~55 tuổi điềm đạm, ấm áp",
                "start": l2_start,
                "window": r2(s2_end - l2_start - 0.05),
                "text": "Thấy em đăng trời lạnh nhức vai, giữ ấm nha. Con xa nhà, ăn một mình buồn lắm.",
                "style": "Giọng nam trung niên miền Nam Sài Gòn khoảng 54 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trầm ấm, điềm đạm, chín chắn và chân thành như người đàn ông trưởng thành biết quan tâm; nhịp nói khoan thai bình tĩnh, không sến sẩm hay vồ vập.",
            },
            {
                "id": "l3",
                "speaker": "anh_hai",
                "af": "phone",
                "label_short": "ANH QUÂN",
                "start": l3_start,
                "window": r2(l4_start - l3_start - 0.05),
                "text": "Cứ từ từ tìm hiểu. Hộp trà anh gửi đỡ mỏi vai, cuối tuần mình gặp.",
                "style": "Giọng nam trung niên miền Nam Sài Gòn khoảng 54 tuổi, giữ cố định đúng một âm sắc trầm ấm, điềm đạm, trưởng thành như câu trước; nói thong thả trấn an, cực kỳ lịch thiệp và đáng tin.",
            },
            {
                "id": "l4",
                "speaker": "chi_tu",
                "label_short": "CÔ MAI",
                "start": l4_start,
                "window": r2(s3_end - l4_start - 0.05),
                "text": "Gọi thấy mặt, chu đáo từng chút… chắc tuổi này gặp đúng người thiệt.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 52 tuổi, giữ cố định cùng một âm sắc ấm áp chín chắn như câu đầu; giọng khẽ dịu xuống đầy rung động và yên tâm.",
            },
            {
                "id": "l5",
                "speaker": "ke_ngot_ngao_nu",
                "af": "phone",
                "label_short": "TƯ VẤN VIÊN",
                "speaker_label": "Tư vấn viên phòng ghép đôi 3 người – lịch sự, quy củ như nhân sự chương trình",
                "start": l5_start,
                "window": r2(l6_start - l5_start - 0.05),
                "text": "Trước lúc gặp, anh chị tạm ứng bốc số nhận quà tài trợ, xong hoàn liền!",
                "style": "Giọng nữ miền Nam Sài Gòn 30 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, nhẹ nhàng, chuyên nghiệp và cực kỳ lịch sự như tư vấn viên chương trình hẹn hò, không hề hối gấp.",
            },
            {
                "id": "l6",
                "speaker": "chi_tu",
                "label_short": "CÔ MAI",
                "start": l6_start,
                "window": r2(s4_end - l6_start - 0.05),
                "text": "Ủa… cái này là đóng tiền vào hả anh?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 52 tuổi, giữ cố định cùng một âm sắc chín chắn rõ chữ; thoáng khựng lại cảnh giác và hỏi thẳng rất tự nhiên.",
            },
            {
                "id": "l7",
                "speaker": "anh_hai",
                "af": "phone",
                "label_short": "ANH QUÂN",
                "start": l7_start,
                "window": r2(l8_start - l7_start - 0.05),
                "text": "Anh chuyển mức một trước rồi nè! Tạm ứng đúng quy trình, lát hoàn liền em.",
                "style": "Giọng nam trung niên miền Nam Sài Gòn khoảng 54 tuổi, giữ cố định đúng một âm sắc trầm ấm điềm đạm như trước; nói nhẹ nhàng trấn an, tự nhiên như người đồng hành đã tự làm trước để bạn yên tâm.",
            },
            {
                "id": "l8",
                "speaker": "chi_tu",
                "label_short": "CÔ MAI",
                "start": l8_start,
                "window": r2(s5_ting_at - l8_start - 0.05),
                "text": "Ảnh chuyển trước cùng mình… thôi chuyển theo cho xong, ngại mất duyên.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 52 tuổi, giữ cố định cùng một âm sắc chín chắn; giọng hơi mềm xuống vì cả nể và ngại làm phật ý người mới quen.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "label_short": "BÓC TRẦN",
                "start": l9_start,
                "window": r2(s6_end - l9_start - 0.05),
                "text": "Cú chuyển đầu mở màn vòng rút cạn: hẹn hò tử tế không bao giờ bắt tạm ứng!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc lạnh và dứt khoát; nhấn mạnh cú chuyển đầu và không bao giờ bắt tạm ứng.",
            },
            {
                "id": "l10",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "IT PHÒNG TỐI",
                "speaker_label": "Chuyên gia IT–AI phòng tối (nâng cấp từ tay kỹ thuật áo hoodie xám EP08/EP08b)",
                "start": l10_start,
                "window": r2(s8_end - l10_start - 0.05),
                "text": "AI lọc mạng xã hội ba phút ra nỗi lòng, giả mặt giả giọng bình tĩnh như thật.",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, bình tĩnh, gọn gàng, tỉnh bơ và hơi lạnh lùng của dân kỹ thuật chuyên nghiệp đang báo cáo kết quả.",
            },
            {
                "id": "l11",
                "speaker": "ong_tam",
                "af": "default",
                "label_short": "ÔNG TÁM",
                "speaker_label": "Ông Tám – Phó tướng tâm lý (mờ ảo sau kính mưa đêm, đồng bộ EP07/EP14/EP18)",
                "start": l11_start,
                "window": r2(l12_start - l11_start - 0.05),
                "text": "Chạm đúng nỗi cô đơn họ tự mở cửa. Công nghệ chỉ làm mượt thêm.",
                "style": "Giọng nam miền Nam Sài Gòn khoảng 58 đến 60 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ từng tiếng, trầm mượt, điềm đạm, trí thức và thong thả như quân sư tâm lý nhấp trà trong bóng tối; tuyệt đối không gắt gỏng.",
            },
            {
                "id": "l12",
                "speaker": "chi_ba",
                "voice": "Kore",
                "af": "default",
                "label_short": "CHỊ HAI",
                "speaker_label": "Chị Hai – đầu não đường dây (mờ ảo sau kính mưa đêm, đồng bộ EP04/EP10/EP18)",
                "start": l12_start,
                "window": r2(s9_end - l12_start - 0.05),
                "text": "Khá hơn tay làm ẩu đợt trước. Bước đầu mở rồi, phần sau giao đội dưới lo.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ từng dấu thanh (nhấn rõ chữ đội nặng thanh, không đọc thành đổi), giữ cố định một âm sắc sắc lạnh, trầm tĩnh, kiệm lời đầy uy quyền, nói ngắn cắt gọn không chút cảm xúc.",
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
                "Công khai tâm sự cô đơn, sức khỏe, thói quen sống lên mạng xã hội dễ bị gom nhanh bằng AI để nói trúng nỗi lòng",
                "Gọi video thấy mặt, tặng quà nhỏ lấy lòng hay chuyển tiền chung trước trong phòng ghép đôi 3 người đều có thể là kịch bản dựng sẵn",
                "Đổi nhãn làm nhiệm vụ thành tạm ứng bốc số nhận quà tài trợ: cú chuyển đầu tiên chính là cửa mở của vòng rút cạn quen thuộc",
            ],
            "action": "Khóa riêng tư bài đăng đời sống cá nhân · Hễ ghép đôi, hẹn hò mà đòi tạm ứng hay chuyển tiền dưới mọi hình thức đều dừng ngay và hỏi con cháu hoặc người thân tin cậy!",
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
                {"preset": "night_room", "start": s1_start, "end": s3_start, "gain_db": -8.0},
                {"preset": "room_tone", "start": s3_start, "end": s8_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s8_start, "end": s9_start, "gain_db": -6.0},
                {"preset": "rain", "start": s9_start, "end": s10_end, "gain_db": -6.5},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.25, "dur": 0.85, "gain_db": 0.0},
                {"preset": "counter_tick", "at": 0.55, "gain_db": -2.0},
                {"preset": "notification", "at": r2(s2_start + 0.25), "gain_db": -2.0},
                {"preset": "door_knock", "at": r2(s3_reveal_at - 0.20), "gain_db": -1.5},
                {"preset": "click", "at": r2(s3_reveal_at + 0.15), "gain_db": -0.5},
                {"preset": "notification", "at": r2(s4_start + 0.25), "gain_db": -1.2},
                {"preset": "marker_draw", "at": r2(s4_reveal_at + 0.35), "dur": 0.48, "gain_db": 0.5},
                {"preset": "notification", "at": r2(s5_start + 0.30), "gain_db": -1.0},
                {"preset": "click", "at": r2(s5_ting_at - 0.18), "gain_db": 0.4},
                {"preset": "bank_ting", "at": s5_ting_at, "gain_db": 0.8},
                {"preset": "impact", "at": r2(s5_ting_at + 0.10), "dur": 0.90, "gain_db": 1.4},
                {"preset": "glitch", "at": r2(s6_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s6_reveal_at, "dur": 0.85, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s6_circle_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "marker_draw", "at": s6_hl_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "keyboard", "at": r2(s8_start + 0.35), "dur": 0.65, "gain_db": -1.0},
                {"preset": "click", "at": s8_off_at, "gain_db": 0.2},
                {"preset": "glitch", "at": r2(s8_off_at + 0.08), "dur": 0.24, "gain_db": -0.5},
                {"preset": "low_accent", "at": r2(s9_start + 0.30), "dur": 0.90, "gain_db": 0.5},
                {"preset": "impact", "at": r2(s9_end - 0.30), "dur": 0.90, "gain_db": 1.6},
            ],
            "bgm": [
                {"preset": "investigative_story", "start": s1_start, "end": s3_start, "gain_db": -1.5},
                {"preset": "warm_outro", "start": s3_start, "end": s4_start, "gain_db": -2.0},
                {"preset": "suspense_pulse", "start": s4_start, "end": s6_start, "gain_db": -0.8},
                {"preset": "tension_drone", "start": s6_start, "end": s7_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s7_start, "end": s8_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s8_start, "end": s9_end, "gain_db": 0.6},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Gửi ngay cho cô dì, cha mẹ độc thân: 52 tuổi kỹ tính vẫn bấm chuyển vì nhóm ghép đôi 3 người! #shorts #tèocảnhgiác",
                "Gọi thấy mặt, tặng trà lấy lòng, chuyển tiền chung trước — bẫy kết nối tuổi trung niên mới! #shorts #bóctrầnlừađảo",
                "3 phút AI đọc sạch nỗi lòng trên mạng xã hội: Cú chuyển đầu mở màn vòng rút cạn! #shorts #cảnhgiáclừađảo",
            ],
            "description": (
                "Cả đời kỹ tính chẳng bao giờ tin chuyện kiếm tiền trên mạng, nhưng một người phụ nữ 52 tuổi sống một mình "
                "lại tự tay bấm chuyển 3 triệu đầu tiên chỉ sau khi bước vào một phòng ghép đôi 3 người...\n\n"
                "Cái bẫy không nằm ở chiêu làm nhiệm vụ cũ mà nằm ở lớp dẫn tâm lý thế hệ mới: gom bài đăng công khai trên mạng xã hội "
                "để nói trúng nỗi lòng, gọi video thấy mặt bình tĩnh, tặng quà nhỏ lấy lòng, rồi để 'đối tượng ghép đôi' chuyển mức 1 trước "
                "khiến người trong cuộc nể và ngại mất duyên.\n\n"
                "✅ Nhớ kỹ để bảo vệ mình và người thân tuổi trung niên:\n"
                "1. Hạn chế công khai nỗi cô đơn, tình trạng sức khỏe hay thói quen sinh hoạt hàng ngày lên mạng xã hội.\n"
                "2. Gọi thấy mặt, tặng quà nhỏ hay chuyển tiền chung trước trong nhóm 3 người đều có thể là kịch bản dựng sẵn.\n"
                "3. Hẹn hò tử tế không bao giờ bắt tạm ứng bốc số hay nhận quà tài trợ — dừng ngay từ cú chuyển đầu tiên và hỏi người thân!\n\n"
                "Lưu ý: Tình huống được dựng lại để cảnh báo. Nhân vật, tên, số liệu đều là hư cấu. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Nhớ gửi ngay clip này cho cô dì, cha mẹ độc thân tuổi 45–60! Chiêu lừa cũ giờ đổi lớp vỏ cực êm: "
                "trang kết nối tuổi trung niên văn minh, gọi video thấy mặt bình tĩnh nói trúng nỗi lòng từ bài đăng mạng xã hội, "
                "tặng quà nhỏ lấy lòng rồi chủ động chuyển tiền mức 1 trước trong nhóm 3 người cho mình nể và ngại mất duyên. "
                "Cứ nhớ đúng một nguyên tắc: hẹn hò tử tế KHÔNG BAO GIỜ bắt tạm ứng bốc số hay chuyển tiền trước — dừng ngay từ đồng đầu tiên! "
                "(Lưu ý: không đăng SĐT, STK hay tên trang/người thật dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#vạnchuyện", "#cảnhgiác"],
            "tags": [
                "bẫy kết nối tuổi trung niên",
                "lừa đảo hẹn hò trung niên",
                "tạm ứng bốc số nhận quà",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s5_ting_at - 0.10),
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
