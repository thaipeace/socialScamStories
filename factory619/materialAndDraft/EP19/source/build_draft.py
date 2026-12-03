# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP19` (`BayShipper107Ngan` · V3).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (Cha mẹ trên 60 mua hàng mạng: tư duy chợ búa + nỗi sợ công nghệ + con cái hướng dẫn lại).
  - 6 voice độc lập tách biệt 100% (`Kore`, `Algenib`, `Achird`, `Aoede`, `Fenrir`, `Charon`).
  - Khóa chặt xưng hô V3: Hiện tại (`s1`, `s7`) gọi `ba`; Hồi tưởng (`s2`–`s6`) diễn trực tiếp 100% (`chú`/`chú Tư` – `con`, `tui` – `con`, `mình`/`tụi nhỏ`).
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
        "l1": 4.40,
        "l2": 4.20,
        "l3": 4.10,
        "l4": 4.60,
        "l5": 4.00,
        "l6a": 3.20,
        "l6b": 3.40,
        "l7": 4.20,
        "l8": 4.30,
        "l9": 4.60,
        "l10": 5.10,
        "l11": 5.80,
    }
    if not TTS_MANIFEST.is_file():
        return defaults
    try:
        m = json.loads(TTS_MANIFEST.read_text(encoding="utf-8"))
        for ln in m.get("lines", []):
            lid = ln.get("line_id")
            dur = (ln.get("metrics") or {}).get("duration_sec")
            if lid and dur and float(dur) > 0.4:
                defaults[lid] = float(dur)
    except Exception:
        pass
    return defaults


def load_face_rois() -> dict:
    defaults = {
        "s1_chiba_eye": [0.245, 0.365, 0.469, 0.430],
        "s1_chiba_mouth": [0.306, 0.434, 0.444, 0.495],
        "s1_ongtu_eye": [0.556, 0.434, 0.824, 0.505],
        "s2_ongtu_eye": [0.456, 0.334, 0.754, 0.420],
        "s2_ongtu_mouth": [0.520, 0.420, 0.704, 0.490],
        "s3_ongtu_eye": [0.456, 0.345, 0.754, 0.423],
        "s3_ongtu_mouth": [0.525, 0.422, 0.704, 0.493],
        "s3_phone_alert": [0.050, 0.675, 0.430, 0.835],
        "s4_ongtu_eye": [0.245, 0.315, 0.574, 0.405],
        "s4_ongtu_mouth": [0.356, 0.415, 0.544, 0.480],
        "s4_phone_err": [0.055, 0.775, 0.470, 0.905],
        "s5_top_ongtu_eye": [0.316, 0.306, 0.624, 0.464],
        "s5_top_otp_box": [0.755, 0.510, 0.975, 0.630],
        "s6_ongtu_eye": [0.270, 0.440, 0.584, 0.525],
        "s6_ongtu_mouth": [0.348, 0.520, 0.541, 0.619],
        "s7_chiba_eye": [0.356, 0.315, 0.594, 0.387],
        "s7_chiba_mouth": [0.435, 0.382, 0.574, 0.440],
        "s7_ongtu_eye": [0.606, 0.345, 0.824, 0.420],
        "s8_loop_circle": [0.360, 0.440, 0.640, 0.615],
        "s8_shield_hl": [0.280, 0.720, 0.740, 0.910],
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

    # Scene 1: HOOK — Hiện tại buổi tối: Chị Ba sững sờ khi ba mất 67 triệu từ đơn 107 ngàn (l1 Chị Ba)
    s1_start = 0.0
    l1_start = 0.45
    s1_end = r2(l1_start + durs["l1"] + 0.55)

    # Scene 2: Hồi tưởng chiều sáng (2.5D #1) — Tư duy chợ búa & ngại phiền tụi nhỏ + vỏ hộp còn tem (l2 Giả giao hàng, l3 Ông Tư)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.45)
    l3_start = r2(l2_start + durs["l2"] + 0.32)
    s2_end = r2(l3_start + durs["l3"] + 0.50)

    # Scene 3: Hồi tưởng 5p sau — Nỗi sợ công nghệ: nhầm số hội viên tự trừ 7tr/tháng + s3_alert (l4 Giả giao hàng, l5 Ông Tư)
    s3_start = s2_end
    l4_start = r2(s3_start + 0.45)
    s3_alert_at = r2(l4_start + max(1.10, durs["l4"] * 0.42))
    l5_start = r2(l4_start + durs["l4"] + 0.30)
    s3_end = r2(l5_start + durs["l5"] + 0.45)

    # Scene 4: Hồi tưởng phòng tối dần — Cọc tạm 3tr + nhịp bank_ting 0.8s + sai nội dung 3tr + mắt mờ tay run (l6a, l6b, l7)
    s4_start = s3_end
    l6a_start = r2(s4_start + 0.40)
    s4_ting1_at = r2(l6a_start + durs["l6a"] + 0.15)
    s4_err_at = r2(s4_ting1_at + 0.42)
    l6b_start = r2(s4_ting1_at + 0.80)
    s4_ting2_at = r2(l6b_start + durs["l6b"] + 0.12)
    l7_start = r2(l6b_start + durs["l6b"] + 0.40)
    s4_end = r2(l7_start + durs["l7"] + 0.45)

    # Scene 5: Hồi tưởng Split-Screen trên–dưới — "Cứu tinh giả" bấm giùm: chia sẻ màn hình + mã xác thực (l8 Giả kỹ thuật)
    s5_start = s4_end
    l8_start = r2(s5_start + 0.45)
    s5_end = r2(l8_start + durs["l8"] + 0.55)

    # Scene 6: Hồi tưởng cao trào — Nổ 2 lệnh 61 triệu & chặn số (l9 Ông Tư)
    s6_start = s5_end
    l9_start = r2(s6_start + 0.80)
    s6_end = r2(l9_start + durs["l9"] + 0.55)

    # Scene 7: Hiện tại đèn bật sáng (2.5D #2) — Con gái dịch sang ngôn ngữ chợ búa + 15 phút vàng khóa thẻ (l10 Chị Ba)
    s7_start = s6_end
    l10_start = r2(s7_start + 0.45)
    s7_end = r2(l10_start + durs["l10"] + 0.60)

    # Scene 8: Bóc trần gửi thế hệ con cái (l11 Người Bóc Trần)
    s8_start = s7_end
    l11_start = r2(s8_start + 0.40)
    s8_reveal_at = r2(l11_start + max(0.80, durs["l11"] * 0.24))
    s8_circle_at = r2(s8_reveal_at + 0.35)
    s8_hl_at = r2(l11_start + max(2.10, durs["l11"] * 0.56))
    s8_end = r2(l11_start + durs["l11"] + 0.60)

    # Scene 9: Thẻ NHỚ KỸ (5.0s không thoại)
    s9_start = s8_end
    s9_end = r2(s9_start + 5.00)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.7s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.70)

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
        "episode_id": "EP19",
        "slug": "BayShipper107Ngan",
        "title": "Đừng chỉ mua điện thoại cho cha mẹ: Đơn 107 ngàn & bẫy chia sẻ màn hình bay 67 triệu!",
        "version": "v3-level3-teo-canh-giac-real-tts" if has_real_tts else "v3-level3-teo-canh-giac-draft",
        "scam_family": "VAR-COM-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "CHA MẸ TRÊN 60 MUA HÀNG MẠNG",
            "title": "Trả 107 ngàn giao hàng, sao bay sạch 67 triệu?",
            "start": 0.25,
            "end": r2(min(4.85, s1_end - 0.35)),
        },
        "scenes": [
            {
                "id": "s1_hook_nghich_ly_107k_67tr",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook buổi tối phòng khách: Chị Ba sững sờ hỏi ba mất 67 triệu chỉ từ đơn giao hàng 107 ngàn + animated_counter -67tr + screen_glow đỏ + Living-Char Chị Ba & Ông Tư",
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
                        "image": "assets/s1_chiba_blink.jpg",
                        "region": rois["s1_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l1"],
                        "region": rois["s1_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_ongtu_blink.jpg",
                        "region": rois["s1_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 2.0, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.45,
                        "end": r2(s1_end - 0.15),
                        "count_dur": 2.3,
                        "from_val": -107000,
                        "to_val": -67000000,
                        "fmt": "vnd",
                        "label": "TỪ ĐƠN HÀNG 107 NGÀN",
                        "pos": [0.50, 0.255],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.55, 0.72],
                        "radius": [0.22, 0.14],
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
                        "strength": 0.26,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
            },
            {
                "id": "s2_tu_duy_cho_bua_don_107k",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "normal",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng chiều sáng: Ông Tư nghe đúng tên đúng nhà, trả 107k khỏi phiền tụi nhỏ + Rack Focus hộp hàng còn tem bên cửa + Breathing + Head Micro-Tilt + 4-state mouth_sync Ông Tư + phone_waveform",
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
                            "blur_at": r2(l3_start - 0.20),
                            "blur_dur": 2.2,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.8,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 1.0,
                            "head_pivot": [0.60, 0.72],
                            "tilt_speaker": "ong_bay",
                            "tilt_line_ids": ["l3"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_ongtu_blink.jpg",
                        "region": rois["s2_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.4, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l3"],
                        "region": rois["s2_ongtu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_ongtu_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_ongtu_mouth_open.jpg",
                        "round_image": "assets/s2_ongtu_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nam",
                        "line_ids": ["l2"],
                        "start": r2(l2_start - 0.10),
                        "end": r2(l3_start - 0.10),
                        "pos": [0.29, 0.145],
                        "label": "GỌI GIAO HÀNG",
                        "color": [70, 210, 165],
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.18,
                        "vignette": 0.08,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s3_noi_so_cong_nghe_nham_so_7tr",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Quét trái 5 phút sau: giả giao hàng hù gửi nhầm số hội viên tự trừ 7tr/tháng đánh thẳng nỗi sợ công nghệ của Ông Tư + detail_reveal s3_alert + red_circle_draw + phone_waveform đỏ + Living-Char Ông Tư",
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
                        "image": "assets/s3_alert.jpg",
                        "at": s3_alert_at,
                        "dur": 0.35,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_phone_alert"],
                        "at": r2(s3_alert_at + 0.25),
                        "dur": 0.45,
                        "end": r2(s3_end - 0.15),
                        "style": "box",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nam",
                        "line_ids": ["l4"],
                        "start": r2(l4_start - 0.10),
                        "end": r2(l5_start - 0.10),
                        "pos": [0.29, 0.145],
                        "label": "BÁO NHẦM SỐ · -7TR/THÁNG",
                        "color": [240, 75, 75],
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_ongtu_blink.jpg",
                        "region": rois["s3_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.3, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l5"],
                        "region": rois["s3_ongtu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_ongtu_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_ongtu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.22,
                        "vignette": 0.14,
                        "grain": 0.004,
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s4_coc_tam_3tr_mat_mo_tay_run",
                "image": "assets/s4.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Đẩy căng phòng tối dần: cọc tạm 3tr đối chiếu rồi báo sai nội dung thêm 3tr đánh trúng mặc cảm mắt mờ tay run của Ông Tư + detail_reveal s4_error + animated_counter -3tr→-6tr + phone_waveform + Living-Char Ông Tư",
                "motion": {
                    "preset": "tense_push",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.50], [0.47, 0.46]],
                    "wobble": "breathe",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4_error.jpg",
                        "at": s4_err_at,
                        "dur": 0.35,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s4_phone_err"],
                        "at": r2(s4_err_at + 0.25),
                        "dur": 0.42,
                        "end": r2(s4_end - 0.15),
                        "style": "box",
                        "color": [238, 60, 60],
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l6a", "l6b"],
                        "start": r2(l6a_start - 0.10),
                        "end": r2(l7_start - 0.15),
                        "pos": [0.27, 0.115],
                        "label": "TRANG HỦY GÓI GIẢ",
                        "color": [245, 110, 80],
                    },
                    {
                        "type": "animated_counter",
                        "start": s4_ting1_at,
                        "end": r2(s4_end - 0.15),
                        "count_dur": r2(max(1.5, s4_ting2_at - s4_ting1_at + 0.5)),
                        "from_val": -3000000,
                        "to_val": -6000000,
                        "fmt": "vnd",
                        "label": "ĐÃ CHUYỂN CỌC HỦY",
                        "pos": [0.73, 0.115],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4_ongtu_blink.jpg",
                        "region": rois["s4_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4_start, s4_end, 1.6, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l7"],
                        "region": rois["s4_ongtu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4_ongtu_mouth_closed.jpg",
                        "mid_image": "assets/s4.jpg",
                        "open_image": "assets/s4_ongtu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.28,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.28},
            },
            {
                "id": "s5_split_chia_se_man_hinh",
                "image": "assets/s5_top.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên Ông Tư tin 'cứu tinh bấm giùm' bật chia sẻ màn hình có khung 6 chấm mã xác thực + Panel dưới bóng tay kẻ gian phòng tối nhìn trọn màn hình phản chiếu gõ lệnh",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.48,
                    "divider_width": 6,
                    "inactive_dim": 0.08,
                    "slide_in_dur": 0.28,
                    "panels": [
                        {
                            "image": "assets/s5_top.jpg",
                            "speaker": "ong_bay",
                            "line_ids": [],
                            "label": "",
                            "label_rgb": [255, 220, 150],
                            "waveform": False,
                            "crop_x": 0.50,
                            "crop_y": 0.45,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.08],
                                "focus": [[0.50, 0.48], [0.55, 0.50]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s5_top_ongtu_blink.jpg",
                                    "region": rois["s5_top_ongtu_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s5_start, s5_end, 1.5, 3.0),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                            ],
                        },
                        {
                            "image": "assets/s5_bot.jpg",
                            "speaker": "ke_gia_danh",
                            "line_ids": ["l8"],
                            "label": "",
                            "label_rgb": [255, 110, 110],
                            "waveform": True,
                            "waveform_rgb": [240, 80, 80],
                            "crop_x": 0.50,
                            "crop_y": 0.50,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.08, 1.02],
                                "focus": [[0.55, 0.48], [0.50, 0.50]],
                            },
                            "detail_fx": [],
                        },
                    ],
                },
                "detail_fx": [],
                "transition_in": {"type": "whip_pan_right", "dur": 0.25},
            },
            {
                "id": "s6_cu_no_61_trieu_chan_so",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cao trào rút 2 lệnh 61 triệu & chặn số: zoom_punch + slow_pull_out + animated_counter -61tr + chromatic_pulse + shakes + Living-Char Ông Tư bàng hoàng",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.10, 1.02],
                    "focus": [[0.48, 0.48], [0.50, 0.50]],
                    "wobble": "breathe",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_ongtu_blink.jpg",
                        "region": rois["s6_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.6, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l9"],
                        "region": rois["s6_ongtu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_ongtu_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_ongtu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "animated_counter",
                        "start": r2(s6_start + 0.15),
                        "end": r2(s6_end - 0.15),
                        "count_dur": 1.8,
                        "from_val": 0,
                        "to_val": -61000000,
                        "fmt": "vnd",
                        "label": "HAI LỆNH RÚT · CHẶN SỐ",
                        "pos": [0.50, 0.175],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": r2(s6_start + 0.28),
                        "dur": 0.34,
                        "shift_px": 7,
                        "zoom_blur": 0.024,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.38,
                        "vignette": 0.24,
                        "grain": 0.010,
                    },
                ],
                "shakes": [{"at": r2(s6_start + 0.28), "amp": 18}],
                "transition_in": {"type": "zoom_punch", "dur": 0.28},
            },
            {
                "id": "s7_con_gai_dich_ngon_ngu_cho_bua",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 hiện tại đèn bật sáng ấm: Chị Ba tắt mạng gọi tổng đài khóa thẻ và giải thích bằng ngôn ngữ chợ búa cho Ông Tư + Rack Focus hộp carton còn tem bên cửa + Breathing + Head Micro-Tilt + 4-state mouth_sync Chị Ba",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.06, 1.02],
                    "focus": [[0.48, 0.48], [0.52, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "parallax": {
                    "camera": "pull_out",
                    "dolly": [1.07, 1.01],
                    "shift_x": [-6.0, 6.0],
                    "shift_y": [-1.5, 1.5],
                    "focus": [0.50, 0.48],
                    "strength": 0.85,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s7_bg.jpg",
                            "depth": 0.42,
                            "blur_from": 3.4,
                            "blur_to": 0.3,
                            "blur_at": r2(s7_start + 1.0),
                            "blur_dur": 2.6,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s7_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.8,
                            "breathe_period": 3.6,
                            "head_tilt_deg": 1.0,
                            "head_pivot": [0.46, 0.72],
                            "tilt_speaker": "chi_ba",
                            "tilt_line_ids": ["l10"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s7_chiba_blink.jpg",
                        "region": rois["s7_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 1.4, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l10"],
                        "region": rois["s7_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s7_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s7.jpg",
                        "open_image": "assets/s7_chiba_mouth_open.jpg",
                        "round_image": "assets/s7_chiba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s7_ongtu_blink.jpg",
                        "region": rois["s7_ongtu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 2.3, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.20,
                        "vignette": 0.08,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s8_boc_tran_cho_con_cai",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần gửi thế hệ con cái: kính lúp đỏ soi chuỗi 3 nấc bẫy vs khiên xanh ngọc tiền mặt 1 chiều + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.50, 0.50], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s8_reveal.jpg",
                        "at": s8_reveal_at,
                        "dur": 0.45,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s8_loop_circle"],
                        "at": s8_circle_at,
                        "dur": 0.50,
                        "end": r2(s8_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s8_shield_hl"],
                        "at": s8_hl_at,
                        "dur": 0.50,
                        "end": r2(s8_end - 0.15),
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
                "transition_in": {"type": "glitch", "dur": 0.32},
            },
            {
                "id": "s9_the_nho_ky",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Giữ tĩnh dịu mắt 5.0s trên nền phòng khách sáng ấm hộp đã xé sạch tem cho Thẻ NHỚ KỸ",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.32},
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
                "speaker": "chi_ba",
                "label_short": "CHỊ BA",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Ba mất sáu mươi bảy triệu?! Nãy chỉ trả đơn một trăm lẻ bảy ngàn mà?!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, giữ cố định một âm sắc ấm áp đời thực; đang hốt hoảng bàng hoàng hỏi gấp ba mình khi thấy tài khoản mất tới sáu mươi bảy triệu.",
            },
            {
                "id": "l2",
                "speaker": "ke_ngot_ngao_nam",
                "label_short": "GIAO HÀNG",
                "af": "phone",
                "start": l2_start,
                "window": r2(l3_start - l2_start - 0.05),
                "text": "Chú Tư ơi, đơn một trăm lẻ bảy ngàn tới nhà rồi, chuyển khoản nha!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi qua điện thoại, phát âm chuẩn phương ngữ miền Nam nhanh nhẹn, niềm nở, lịch sự như nhân viên giao hàng bình thường quen thuộc.",
            },
            {
                "id": "l3",
                "speaker": "ong_bay",
                "label_short": "ÔNG TƯ",
                "start": l3_start,
                "window": r2(s2_end - l3_start - 0.05),
                "text": "Đọc đúng tên, đúng nhà, có trăm ngàn… trả liền khỏi phiền tụi nhỏ!",
                "style": "Giọng người ba miền Nam Sài Gòn 64 tuổi, trầm ấm, hơi khàn nhẹ tự nhiên, rõ chữ, chân chất; giọng thoải mái yên tâm tự nhủ một mình khi thấy đọc đúng thông tin nhà mình.",
            },
            {
                "id": "l4",
                "speaker": "ke_ngot_ngao_nam",
                "label_short": "GIAO HÀNG",
                "af": "phone",
                "start": l4_start,
                "window": r2(l5_start - l4_start - 0.05),
                "text": "Tiêu con rồi chú! Gửi nhầm số hội viên, tối nay tự trừ bảy triệu mỗi tháng!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi qua điện thoại, giữ đúng cùng một âm sắc như câu trước nhưng chuyển sang hoảng hốt, hối hả đầy áp lực như vừa gây ra lỗi lớn.",
            },
            {
                "id": "l5",
                "speaker": "ong_bay",
                "label_short": "ÔNG TƯ",
                "start": l5_start,
                "window": r2(s3_end - l5_start - 0.05),
                "text": "Máy móc tui đâu rành! Trừ hoài sao, gửi chỗ hủy liền đi con!",
                "style": "Giọng người ba miền Nam Sài Gòn 64 tuổi, giữ đúng một âm sắc trầm hơi khàn nhẹ chân chất như câu trước; giọng hốt hoảng lo sợ công nghệ, cuống cuồng giục đầu dây gửi cách hủy.",
            },
            {
                "id": "l6a",
                "speaker": "ke_ngot_ngao_nu",
                "label_short": "CSKH GIẢ",
                "af": "phone",
                "start": l6a_start,
                "window": r2(s4_ting1_at - l6a_start + 0.10),
                "text": "Chú cọc tạm ba triệu đối chiếu hủy, xong hoàn liền!",
                "style": "Giọng nữ miền Nam Sài Gòn 30 tuổi qua điện thoại, phát âm chuẩn phương ngữ miền Nam ngọt ngào, điềm tĩnh, chuyên nghiệp tạo cảm giác an tâm tuyệt đối như nhân viên hỗ trợ thật.",
            },
            {
                "id": "l6b",
                "speaker": "ke_ngot_ngao_nu",
                "label_short": "CSKH GIẢ",
                "af": "phone",
                "start": l6b_start,
                "window": r2(l7_start - l6b_start - 0.05),
                "text": "Chú gõ sai nội dung! Chuyển thêm ba triệu mới hoàn đủ!",
                "style": "Giọng nữ miền Nam Sài Gòn 30 tuổi qua điện thoại, giữ cố định cùng một âm sắc như câu trước nhưng thúc gấp và đổ lỗi rõ ràng khiến người lớn tuổi cuống lên.",
            },
            {
                "id": "l7",
                "speaker": "ong_bay",
                "label_short": "ÔNG TƯ",
                "start": l7_start,
                "window": r2(s4_end - l7_start - 0.05),
                "text": "Mắt mờ tay run, chắc mình bấm lộn thiệt… lỡ mất sáu triệu rồi!",
                "style": "Giọng người ba miền Nam Sài Gòn 64 tuổi, giữ đúng một âm sắc trầm hơi khàn nhẹ chân chất; giọng thấp xuống đầy tự trách, bối rối và xót của khi nghĩ mình già bấm nhầm.",
            },
            {
                "id": "l8",
                "speaker": "ke_gia_danh",
                "label_short": "KỸ THUẬT GIẢ",
                "af": "phone",
                "start": l8_start,
                "window": r2(s5_end - l8_start - 0.05),
                "text": "Chú không rành thì bật chia sẻ màn hình, đọc mã con hủy giùm cho!",
                "style": "Giọng nam miền Nam Sài Gòn 40 tuổi qua điện thoại, phát âm chuẩn phương ngữ miền Nam rõ chữ, chắc nịch và dồn dập giả vẻ tận tình như người hướng dẫn kỹ thuật bấm giùm.",
            },
            {
                "id": "l9",
                "speaker": "ong_bay",
                "label_short": "ÔNG TƯ",
                "start": l9_start,
                "window": r2(s6_end - l9_start - 0.05),
                "text": "Trời đất ơi! Vừa đọc mã, trừ liền sáu mươi mốt triệu… chặn số luôn rồi!",
                "style": "Giọng người ba miền Nam Sài Gòn 64 tuổi, giữ đúng một âm sắc trầm hơi khàn nhẹ chân chất; giọng bàng hoàng thảng thốt, hụt hơi thất thần khi thấy tiền bay sạch và bị chặn liên lạc.",
            },
            {
                "id": "l10",
                "speaker": "chi_ba",
                "label_short": "CHỊ BA",
                "start": l10_start,
                "window": r2(s7_end - l10_start - 0.05),
                "text": "Chuyển khoản giống trả tiền mặt ngoài chợ: đưa một lần là xong, không tự trừ đâu ba!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định cùng một âm sắc ấm áp như câu đầu; nói chậm rãi, dịu dàng, rõ từng chữ đầy yêu thương như con gái giải thích dễ hiểu cho ba không hề trách móc.",
            },
            {
                "id": "l11",
                "speaker": "nguoi_boc_tran",
                "label_short": "BÓC TRẦN",
                "start": l11_start,
                "window": r2(s8_end - l11_start - 0.05),
                "text": "Mua điện thoại cho cha mẹ, nhớ dặn kỹ: chuyển khoản không tự trừ hàng tháng, cấm chia sẻ màn hình!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm ấm, rõ ràng và sâu sắc nhấn mạnh lời dặn thiết thực cho thế hệ con cái.",
            },
        ],
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s9_start,
            "end": s9_end,
            "stagger_sec": 0.36,
            "title": "NHỚ KỸ",
            "items": [
                "Người trên 60 quen tư duy chợ búa: đọc đúng tên, nhà là tin; nghe cọc tạm 3 triệu đối chiếu xong hoàn liền dễ làm theo",
                "Kẻ gian khoét nỗi sợ công nghệ & mắt mờ tay run: hù trừ 7 triệu/tháng, chê gõ sai nội dung rồi dụ chia sẻ màn hình bấm giùm",
                "Nói cho cha mẹ dễ hiểu nhất: chuyển khoản giống trả tiền mặt ngoài chợ — đưa một lần là xong, không tự trừ hàng tháng",
            ],
            "action": "Con cái nhớ dặn cha mẹ: kiểm tra đơn trong ứng dụng & xé tem vỏ hộp · không cọc hủy gói · cấm chia sẻ màn hình và đọc mã xác thực; lỡ dính thì ngắt mạng, gọi tổng đài sau thẻ khóa tài khoản và báo công an!",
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
                {"preset": "night_room", "start": s1_start, "end": s2_start, "gain_db": -7.0},
                {"preset": "room_tone", "start": s2_start, "end": s4_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s4_start, "end": s7_start, "gain_db": -6.5},
                {"preset": "room_tone", "start": s7_start, "end": s10_end, "gain_db": -8.5},
            ],
            "foley": [
                {"preset": "bank_ting", "at": 0.18, "gain_db": -1.0},
                {"preset": "counter_tick", "at": 0.55, "gain_db": -1.5},
                {"preset": "phone_ring", "at": r2(s2_start + 0.12), "gain_db": -2.5},
                {"preset": "click", "at": r2(s2_end - 0.55), "gain_db": 0.2},
                {"preset": "bank_ting", "at": r2(s2_end - 0.32), "gain_db": -2.0},
                {"preset": "phone_vibrate", "at": r2(s3_start + 0.12), "gain_db": -1.0},
                {"preset": "notification", "at": s3_alert_at, "gain_db": -1.2},
                {"preset": "marker_draw", "at": r2(s3_alert_at + 0.25), "dur": 0.45, "gain_db": 0.4},
                {"preset": "click", "at": r2(s4_ting1_at - 0.10), "gain_db": 0.2},
                {"preset": "bank_ting", "at": s4_ting1_at, "gain_db": 0.2},
                {"preset": "notification", "at": s4_err_at, "gain_db": -0.8},
                {"preset": "marker_draw", "at": r2(s4_err_at + 0.25), "dur": 0.42, "gain_db": 0.5},
                {"preset": "bank_ting", "at": s4_ting2_at, "gain_db": 0.4},
                {"preset": "notification", "at": r2(s5_start + 0.20), "gain_db": -1.2},
                {"preset": "keyboard", "at": r2(l8_start + 1.20), "dur": 0.90, "gain_db": -3.5},
                {"preset": "bank_ting", "at": r2(s6_start + 0.14), "gain_db": 0.6},
                {"preset": "impact", "at": r2(s6_start + 0.28), "dur": 0.85, "gain_db": 1.3},
                {"preset": "bank_ting", "at": r2(s6_start + 0.54), "gain_db": 0.5},
                {"preset": "call_end", "at": r2(s6_end - 0.55), "gain_db": -0.5},
                {"preset": "light_switch", "at": r2(s7_start + 0.15), "gain_db": -1.5},
                {"preset": "low_accent", "at": r2(s7_start + 0.35), "dur": 0.80, "gain_db": -0.5},
                {"preset": "glitch", "at": r2(s8_start + 0.05), "dur": 0.32, "gain_db": 0.8},
                {"preset": "low_accent", "at": s8_reveal_at, "dur": 0.85, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s8_circle_at, "dur": 0.50, "gain_db": 0.7},
                {"preset": "marker_draw", "at": s8_hl_at, "dur": 0.50, "gain_db": 0.7},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -1.6},
                {"preset": "investigative_story", "start": s2_start, "end": s3_start, "gain_db": -1.2},
                {"preset": "suspense_pulse", "start": s3_start, "end": s5_start, "gain_db": -1.2},
                {"preset": "tension_drone", "start": s5_start, "end": s7_start, "gain_db": 0.3},
                {"preset": "investigative_story", "start": s7_start, "end": s9_start, "gain_db": -0.2},
                {"preset": "warm_outro", "start": s9_start, "end": s10_start, "gain_db": -0.2},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Đừng chỉ mua điện thoại cho cha mẹ: Đơn 107 ngàn & bẫy chia sẻ màn hình bay 67 triệu! #shorts #tèocảnhgiác",
                "Gửi ngay cho cha mẹ hay mua hàng mạng: Chuyển khoản giống trả tiền mặt, KHÔNG tự trừ hàng tháng! #shorts #bóctrầnlừađảo",
                "Tại sao cha mẹ trên 60 dễ sập bẫy giao hàng 107 ngàn và bấm cọc 3 triệu hủy gói? #shorts #cảnhgiáclừađảo",
            ],
            "description": (
                "Rất nhiều cha mẹ trên 60 tuổi mới tập mua hàng trên mạng vẫn mang tư duy chợ búa và nỗi sợ công nghệ: "
                "thấy người gọi đọc đúng tên, đúng địa chỉ nhà, đơn có 107 ngàn là chuyển liền cho khỏi phiền con cái!\n\n"
                "Chỉ 5 phút sau, kẻ giả giao hàng gọi lại hù gửi nhầm số hội viên tối nay tự trừ 7 triệu mỗi tháng. "
                "Đánh trúng nỗi sợ máy móc tự trừ, thói quen cọc tạm đối chiếu rồi hoàn lại và mặc cảm mắt mờ tay run hay bấm lộn chữ, "
                "chúng khóa tâm lý bằng 6 triệu trước khi đóng vai người bấm giùm, dụ bật chia sẻ màn hình và đọc mã xác thực để rút sạch 61 triệu!\n\n"
                "✅ Con cái nhớ ngồi dặn cha mẹ đúng 3 điều dễ hiểu nhất:\n"
                "1. Chuyển khoản giống trả tiền mặt ngoài chợ: đưa 1 lần là xong, KHÔNG BAO GIỜ tự trừ tiền hàng tháng.\n"
                "2. Luôn kiểm tra đơn ngay trong ứng dụng mua hàng, xé tem vận đơn trên vỏ hộp trước khi bỏ rác, có gì lạ cứ gọi con liền đừng ngại phiền.\n"
                "3. Tuyệt đối KHÔNG chuyển tiền cọc hủy gói, KHÔNG bật chia sẻ màn hình hay đọc mã xác thực cho người lạ. Lỡ dính thì ngắt mạng ngay, gọi tổng đài ngân hàng in sau thẻ khóa tài khoản và trình báo công an!\n\n"
                "Lưu ý: Tình huống được dựng lại để cảnh báo. Nhân vật, tên, số liệu đều là hư cấu. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Nếu bạn đã mua điện thoại thông minh cho cha mẹ trên 60 tuổi tập mua hàng mạng, nhớ lưu video này và ngồi giải thích lại bằng ngôn ngữ đời thường cho ba mẹ nhé! "
                "Đừng dùng thuật ngữ công nghệ khó hiểu — hãy nói đúng 3 câu thật dễ nhớ: "
                "(1) Chuyển khoản giống trả tiền mặt ngoài chợ: đưa 1 lần là xong, KHÔNG BAO GIỜ tự trừ 7 triệu hàng tháng; "
                "(2) Có ai báo gửi nhầm số, kêu cọc tạm 3 triệu đối chiếu rồi hoàn hay chê gõ sai nội dung — cúp máy gọi con liền, đừng ngại làm phiền con; "
                "(3) Tuyệt đối KHÔNG bật chia sẻ màn hình hay đọc mã xác thực cho người lạ bấm giùm, và nhớ xé tem vận đơn trên vỏ hộp trước khi bỏ rác. "
                "Nếu lỡ bị mất tiền: ngắt mạng ngay, gọi tổng đài ngân hàng in sau thẻ khóa tài khoản, giữ biên lai đi trình báo công an và cảnh giác dịch vụ lấy lại tiền trên mạng! "
                "(Lưu ý: không đăng SĐT, STK hay tên người thật dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#vạnchuyện", "#cảnhgiác"],
            "tags": [
                "bẫy giao hàng 107 ngàn",
                "lừa đảo shipper giả",
                "bẫy chia sẻ màn hình",
                "cha mẹ trên 60 mua hàng mạng",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s6_start + 2.25),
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
