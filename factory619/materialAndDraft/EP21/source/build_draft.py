# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP21` (`DuaMatLaCoTien` · V3).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V3: cắt sạch lặp thoại l4–l5 · dồn thời lượng s3 cho trường đoạn điện ảnh ping quét mặt liên tục trong đêm ~9s · s5 cảnh câm điện ảnh cận tờ giấy mời khổ lớn ước lệ tối giản + mất liên lạc, ghép thẳng sang đối thoại Chị Ba ở s6 · s9 Kết mở Vũ trụ Chị Hai cảnh báo Tuấn, hé lộ hoạt động cốt lõi sau các phi vụ là rửa tiền).
  - 5 voice độc lập tách biệt 100% (`Puck` Tùng · `Achird` Tuấn · `Sulafat` Chị Ba · `Charon` Người Bóc Trần · `Kore` Chị Hai).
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
        "l2": 5.30,
        "l3": 3.40,
        "l4": 4.80,
        "l5": 4.40,
        "l6": 4.30,
        "l7": 5.60,
        "l8": 5.80,
        "l9": 5.60,
        "l10": 6.00,
        "l11": 3.30,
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
        "s1_tung_eye": [0.400, 0.300, 0.620, 0.380],
        "s1_tung_mouth": [0.440, 0.395, 0.590, 0.465],
        "s2_tung_eye": [0.560, 0.310, 0.760, 0.385],
        "s2_tung_mouth": [0.600, 0.400, 0.740, 0.465],
        "s3_tung_eye": [0.410, 0.280, 0.630, 0.360],
        "s3_tung_mouth": [0.450, 0.375, 0.600, 0.445],
        "s3_scan_circle": [0.220, 0.520, 0.740, 0.820],
        "s4_top_tung_eye": [0.390, 0.280, 0.610, 0.370],
        "s4_top_tung_mouth": [0.430, 0.390, 0.580, 0.470],
        "s5_phone_circle": [0.650, 0.725, 0.888, 0.831],
        "s6_chiba_eye": [0.240, 0.290, 0.450, 0.365],
        "s6_chiba_mouth": [0.280, 0.380, 0.430, 0.445],
        "s6_tung_eye": [0.580, 0.340, 0.780, 0.415],
        "s7_biometric_circle": [0.200, 0.160, 0.800, 0.470],
        "s7_shield_highlight": [0.060, 0.703, 0.940, 0.721],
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

    # Scene 1: HOOK — Ngân hàng khóa tài khoản & giấy mời nghi rửa tiền (l1 Tùng)
    s1_start = 0.0
    l1_start = 0.45
    s1_end = r2(l1_start + durs["l1"] + 0.50)

    # Scene 2: Hồi tưởng gọn gàng — Tuấn ứng 2 triệu hứa chục triệu & Tùng sung sướng (2.5D #1 · l2 Tuấn, l3 Tùng)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.40)
    l3_start = r2(l2_start + durs["l2"] + 0.32)
    s2_end = r2(l3_start + durs["l3"] + 0.45)

    # Scene 3: TRƯỜNG ĐOẠN ĐIỆN ẢNH — 3.4s đầu thuần hình/âm thanh ping quét mặt dồn dập trong đêm + l4 Tùng
    s3_start = s2_end
    s3_ping1_at = r2(s3_start + 0.35)
    s3_ping2_at = r2(s3_start + 1.45)
    s3_reveal_at = s3_ping2_at
    s3_circle_at = r2(s3_reveal_at + 0.30)
    l4_start = r2(s3_start + 3.40)
    s3_revert_at = r2(l4_start - 0.35)
    s3_end = r2(l4_start + durs["l4"] + 0.55)

    # Scene 4: Split-Screen trên-dưới — Bắt đầu sợ (ngân hàng khóa tài khoản) vs Tuấn điềm tĩnh câu giờ (l5 Tùng, l6 Tuấn)
    s4_start = s3_end
    l5_start = r2(s4_start + 0.40)
    l6_start = r2(l5_start + durs["l5"] + 0.35)
    s4_lock_at = r2(l5_start + max(1.60, durs["l5"] * 0.65))
    s4_end = r2(l6_start + durs["l6"] + 0.55)

    # Scene 5: CẢNH CÂM ĐIỆN ẢNH (3.6s · 0 thoại · film_burn nhảy mấy hôm sau) — Cận tờ giấy mời khổ lớn ước lệ + gọi lại mất tín hiệu
    s5_start = s4_end
    s5_reveal_at = r2(s5_start + 1.95)
    s5_circle_at = r2(s5_reveal_at + 0.15)
    s5_end = r2(s5_start + 3.60)

    # Scene 6: GHÉP THẲNG ĐỐI THOẠI CHỊ BA — Tùng kể trực tiếp + Chị Ba chốt chế tài 2026 & kéo đi trình báo (2.5D #2 · l7 Tùng, l8 Chị Ba)
    s6_start = s5_end
    l7_start = r2(s6_start + 0.40)
    l8_start = r2(l7_start + durs["l7"] + 0.35)
    s6_end = r2(l8_start + durs["l8"] + 0.55)

    # Scene 7: Đồ họa bóc trần 1 câu (l9 Người Bóc Trần)
    s7_start = s6_end
    l9_start = r2(s7_start + 0.40)
    s7_reveal_at = r2(l9_start + max(0.80, durs["l9"] * 0.26))
    s7_circle_at = r2(s7_reveal_at + 0.35)
    s7_hl_at = r2(l9_start + max(2.20, durs["l9"] * 0.56))
    s7_end = r2(l9_start + durs["l9"] + 0.55)

    # Scene 8: Thẻ NHỚ KỸ (5.0s không thoại)
    s8_start = s7_end
    s8_end = r2(s8_start + 5.00)

    # Scene 9: KẾT MỞ VŨ TRỤ — Chị Hai cảnh báo Tuấn & hé lộ rửa tiền là hoạt động chính sau các phi vụ (l10 Chị Hai, l11 Tuấn)
    s9_start = s8_end
    l10_start = r2(s9_start + 0.50)
    l11_start = r2(l10_start + durs["l10"] + 0.38)
    s9_end = r2(l11_start + durs["l11"] + 0.70)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.8s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.80)

    total_dur = s10_end

    def blink_times(start: float, end: float, offset: float = 1.2, step: float = 3.0) -> list[float]:
        pts = []
        t = start + offset
        while t < end - 0.50:
            pts.append(r2(t))
            t += step
        if not pts and (end - start) > 1.0:
            pts.append(r2((start + end) * 0.5))
        return pts

    ep = {
        "episode_id": "EP21",
        "slug": "DuaMatLaCoTien",
        "title": "Đưa mặt là có tiền? Đêm réo quét mặt, giấy mời rửa tiền & cảnh báo của Chị Hai!",
        "version": "v3-level3-teo-canh-giac-real-tts" if has_real_tts else "v3-level3-teo-canh-giac-draft",
        "scam_family": "VAR-MULE-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "ĐƯA MẶT LÀ CÓ TIỀN?",
            "title": "Quét mặt nhận lương, sao dính giấy mời rửa tiền?",
            "start": 0.25,
            "end": r2(min(4.80, s1_end - 0.30)),
        },
        "scenes": [
            {
                "id": "s1_hook_giay_moi_nghi_rua_tien",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook phòng trọ mờ lạnh: Tùng bàng hoàng cầm tờ giấy mời ước lệ tối giản cạnh điện thoại báo khóa tài khoản + animated_counter + screen_glow đỏ + Living-Char Tùng",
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
                        "image": "assets/s1_tung_blink.jpg",
                        "region": rois["s1_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.1, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l1"],
                        "region": rois["s1_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_tung_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.40,
                        "end": r2(s1_end - 0.15),
                        "count_dur": 2.1,
                        "from_val": 0,
                        "to_val": 180000000,
                        "fmt": "vnd",
                        "label": "TRUY GỐC RỬA TIỀN · TẠM KHÓA",
                        "pos": [0.50, 0.255],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.72],
                        "radius": [0.25, 0.16],
                        "color": [255, 72, 72],
                        "intensity": 0.26,
                        "mode": "pulse",
                        "start": 0.20,
                        "end": r2(s1_end - 0.10),
                        "fade": 0.22,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.26,
                        "vignette": 0.20,
                        "grain": 0.007,
                    },
                ],
            },
            {
                "id": "s2_moi_ung_2tr_chuc_trieu_sung_suong",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng gọn gàng không lặp: hậu cảnh kệ hộp điện thoại (Rack Focus), tiền cảnh Tuấn ứng trước 2 triệu hứa tháng chục triệu, Tùng cười sung sướng hào hứng + Breathing + Head Micro-Tilt + eye_blink & mouth_sync Tùng",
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
                            "breathe_y": 1.8,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.74],
                            "tilt_speaker": "ke_ngot_ngao_nam",
                            "tilt_line_ids": ["l2"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_tung_blink.jpg",
                        "region": rois["s2_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.4, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l3"],
                        "region": rois["s2_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_tung_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.22,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_ping_quet_mat_lien_tuc_trong_dem",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Trường đoạn điện ảnh ~9s: 3.4s đầu thuần hình/âm thanh ping quét mặt dồn dập trong đêm (vibrate + notification + bank_ting + detail_reveal xanh sang đỏ + animated_counter + chromatic_pulse + red_circle_draw) trước khi Tùng bàng hoàng cất tiếng l4 (4-state mouth_sync)",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.05, 1.05],
                    "focus": [[0.53, 0.49], [0.47, 0.48]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_tung_blink.jpg",
                        "region": rois["s3_tung_eye"],
                        "feather": 0.008,
                        "times": [r2(s3_start + 0.85), r2(l4_start + 1.40), r2(l4_start + 4.10)],
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l4"],
                        "region": rois["s3_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3.jpg",
                        "mid_image": "assets/s3_tung_mouth_mid.jpg",
                        "open_image": "assets/s3_tung_mouth_open.jpg",
                        "round_image": "assets/s3_tung_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "detail_reveal",
                        "image": "assets/s3_reveal.jpg",
                        "at": s3_reveal_at,
                        "dur": 0.25,
                        "revert_at": s3_revert_at,
                        "revert_dur": 0.25,
                    },
                    {
                        "type": "animated_counter",
                        "start": s3_ping1_at,
                        "end": r2(s3_end - 0.15),
                        "count_dur": 3.0,
                        "from_val": 12000000,
                        "to_val": 180000000,
                        "fmt": "vnd",
                        "label": "02:18 SÁNG · QUÉT MẶT LIÊN TỤC",
                        "pos": [0.50, 0.195],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_scan_circle"],
                        "at": s3_circle_at,
                        "dur": 0.50,
                        "end": r2(s3_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.48, 0.68],
                        "radius": [0.24, 0.16],
                        "color": [72, 215, 255],
                        "intensity": 0.28,
                        "mode": "pulse",
                        "start": s3_start,
                        "end": s3_reveal_at,
                        "fade": 0.15,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.48, 0.68],
                        "radius": [0.26, 0.18],
                        "color": [255, 76, 76],
                        "intensity": 0.28,
                        "mode": "pulse",
                        "start": s3_reveal_at,
                        "end": s3_revert_at,
                        "fade": 0.18,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.48, 0.68],
                        "radius": [0.24, 0.16],
                        "color": [72, 215, 255],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": s3_revert_at,
                        "end": r2(s3_end - 0.10),
                        "fade": 0.18,
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s3_reveal_at,
                        "dur": 0.30,
                        "shift_px": 6,
                        "zoom_blur": 0.018,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.24,
                        "vignette": 0.20,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s4_split_bat_dau_so_tran_an_cau_gio",
                "image": "assets/s4_top.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên-dưới: Panel trên Tùng mới bắt đầu hoảng sợ gọi Tuấn khi ngân hàng khóa tài khoản + Panel dưới Tuấn điềm tĩnh câu giờ hứa cuối tháng trả đủ (không chụp giật) + animated_counter + chromatic_pulse + shakes",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.48,
                    "divider_width": 6,
                    "inactive_dim": 0.18,
                    "slide_in_dur": 0.28,
                    "panels": [
                        {
                            "image": "assets/s4_top.jpg",
                            "speaker": "thang_tun",
                            "line_ids": ["l5"],
                            "label": "",
                            "label_rgb": [255, 225, 165],
                            "waveform": True,
                            "waveform_rgb": [255, 225, 165],
                            "crop_x": 0.5,
                            "crop_y": 0.46,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.07],
                                "focus": [[0.50, 0.46], [0.50, 0.44]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s4_top_tung_blink.jpg",
                                    "region": rois["s4_top_tung_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s4_start, s4_end, 1.5, 3.0),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "thang_tun",
                                    "line_ids": ["l5"],
                                    "region": rois["s4_top_tung_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s4_top_tung_mouth_closed.jpg",
                                    "mid_image": "assets/s4_top.jpg",
                                    "open_image": "assets/s4_top_tung_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.64,
                                },
                            ],
                        },
                        {
                            "image": "assets/s4_bot.jpg",
                            "speaker": "ke_ngot_ngao_nam",
                            "line_ids": ["l6"],
                            "label": "",
                            "label_rgb": [255, 125, 135],
                            "waveform": True,
                            "waveform_rgb": [255, 125, 135],
                            "crop_x": 0.5,
                            "crop_y": 0.50,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.07, 1.02],
                                "focus": [[0.50, 0.50], [0.50, 0.52]],
                            },
                            "detail_fx": [],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "animated_counter",
                        "start": r2(s4_start + 0.35),
                        "end": r2(s4_end - 0.05),
                        "count_dur": 2.2,
                        "from_val": 95000000,
                        "to_val": 180000000,
                        "fmt": "vnd",
                        "label": "NGÂN HÀNG TẠM KHÓA XÁC MINH",
                        "pos": [0.50, 0.48],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s4_lock_at,
                        "dur": 0.34,
                        "shift_px": 7,
                        "zoom_blur": 0.024,
                    },
                ],
                "shakes": [{"at": s4_lock_at, "amp": 15}],
                "transition_in": {"type": "whip_pan_right", "dur": 0.25},
            },
            {
                "id": "s5_cam_giay_moi_uoc_le_mat_lien_lac",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "aftermath",
                "motion_level": "C",
                "motion_intent": "Cảnh câm điện ảnh 3.6s (film_burn nhảy mấy hôm sau, 0 thoại — bỏ nói một mình): cận tờ giấy mời khổ lớn ước lệ tối giản (0 chữ/con dấu thật) + detail_reveal điện thoại gọi Tuấn ngắt kết nối đỏ + red_circle_draw khoanh biểu tượng ngắt kết nối + rain_layer + light_sweep",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.08, 1.02],
                    "focus": [[0.50, 0.46], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s5_reveal.jpg",
                        "at": s5_reveal_at,
                        "dur": 0.38,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s5_phone_circle"],
                        "at": s5_circle_at,
                        "dur": 0.48,
                        "end": r2(s5_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "rain_layer",
                        "opacity": 0.34,
                        "density": 1.0,
                        "angle": -11.0,
                    },
                    {
                        "type": "light_sweep",
                        "mode": "light",
                        "intensity": 0.20,
                        "repeat": 1,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.28,
                        "vignette": 0.22,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.40},
            },
            {
                "id": "s6_chi_ba_go_nut_phap_ly_2026",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 ghép thẳng đối thoại Chị Ba: hậu cảnh ô cửa ban ngày (Rack Focus), tiền cảnh tờ giấy mời ước lệ trên bàn, Tùng kể trực tiếp với Chị Ba & Chị Ba chốt chế tài 2026 (4-state mouth_sync Chị Ba Sulafat + Breathing + Head Micro-Tilt + eye_blink)",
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
                    "focus": [0.46, 0.48],
                    "strength": 0.82,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s6_bg.jpg",
                            "depth": 0.42,
                            "blur_from": 3.6,
                            "blur_to": 0.8,
                            "blur_at": r2(l8_start),
                            "blur_dur": 2.2,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.6,
                            "breathe_period": 3.9,
                            "head_tilt_deg": 0.9,
                            "head_pivot": [0.36, 0.72],
                            "tilt_speaker": "chi_hai",
                            "tilt_line_ids": ["l8"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_chiba_blink.jpg",
                        "region": rois["s6_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.3, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_tung_blink.jpg",
                        "region": rois["s6_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 2.0, 3.3),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l8"],
                        "region": rois["s6_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6.jpg",
                        "mid_image": "assets/s6_chiba_mouth_mid.jpg",
                        "open_image": "assets/s6_chiba_mouth_open.jpg",
                        "round_image": "assets/s6_chiba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.16,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s7_boc_tran_danh_tinh_sinh_trac",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu: kính lúp đỏ soi khung quét mặt sinh trắc nối thẻ chip & ổ khóa đỏ trong khi bóng kẻ điều khiển tan mờ rút êm + detail_reveal + red_circle_draw + highlighter_sweep khiên xanh ngọc + ambient_particles",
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
                        "dur": 0.45,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s7_biometric_circle"],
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
                        "dur": 0.50,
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
                "motion_intent": "Nền sáng dịu cố định hiển thị Thẻ NHỚ KỸ chuẩn pháp lý 2026 (5.0s, không thoại, không rung)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.40},
            },
            {
                "id": "s9_ket_mo_chi_hai_canh_bao_tuan_rua_tien",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Kết mở Vũ trụ Chị Hai (~10s): bóng lưng mờ ảo Chị Hai ánh xanh ngọc lục bảo #18C48E cảnh báo thẳng Tuấn về rửa tiền cho các nhánh giữa đợt làm gắt + Tuấn cung kính đáp để tính thêm + rain_layer + light_sweep + screen_glow xanh ngọc + ambient_particles + noir_evidence",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.05, 1.05],
                    "focus": [[0.47, 0.50], [0.53, 0.49]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "rain_layer",
                        "opacity": 0.34,
                        "density": 1.0,
                        "angle": -11.0,
                    },
                    {
                        "type": "light_sweep",
                        "mode": "light",
                        "intensity": 0.22,
                        "repeat": 1,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.28, 0.68],
                        "radius": [0.28, 0.20],
                        "color": [24, 196, 142],
                        "intensity": 0.28,
                        "mode": "pulse",
                        "start": s9_start,
                        "end": r2(s9_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 18,
                        "opacity": 0.26,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.36,
                        "vignette": 0.28,
                        "grain": 0.010,
                    },
                ],
                "transition_in": {"type": "fade_black", "dur": 0.40},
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
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "speaker_label": "Tùng – nam thanh niên 20 tuổi đang tìm việc",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Trời ơi! Ngân hàng khóa tài khoản, công an gửi giấy mời nghi rửa tiền?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc trẻ sáng tự nhiên; đang bàng hoàng hốt hoảng tột độ khi cầm tờ giấy mời trên tay.",
            },
            {
                "id": "l2",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "TUẤN",
                "speaker_label": "Tuấn – tay điều phối tuyến tài khoản thuê/rửa dòng tiền dưới trướng Chị Hai (~28 tuổi)",
                "start": l2_start,
                "window": r2(l3_start - l2_start - 0.05),
                "text": "Mở tài khoản chính chủ, ứng trước hai triệu. Máy réo thì quét mặt xác nhận, tháng chục triệu!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, mượt mà, lịch sự và tự tin như nhân sự chuyên nghiệp đang giới thiệu công việc nhẹ nhàng.",
            },
            {
                "id": "l3",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l3_start,
                "window": r2(s2_end - l3_start - 0.05),
                "text": "Tự nhiên có chục triệu mỗi tháng, sướng dữ vậy anh?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng như câu trước; giọng mừng rỡ, sung sướng và cực kỳ hào hứng vì thấy cơ hội quá dễ.",
            },
            {
                "id": "l4",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l4_start,
                "window": r2(s3_end - l4_start - 0.05),
                "text": "Đêm nào máy cũng réo quét mặt liên tục… tiền trăm triệu chạy đi đâu vậy?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng; mệt mỏi giữa đêm khuya và bắt đầu chột dạ hoang mang nhìn dòng tiền lạ chạy liên hồi.",
            },
            {
                "id": "l5",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l5_start,
                "window": r2(l6_start - l5_start - 0.05),
                "text": "Anh Tuấn! Trăm triệu chảy liên tục rồi ngân hàng khóa tài khoản em?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng; hốt hoảng sợ hãi hỏi dồn qua điện thoại lúc nửa đêm.",
            },
            {
                "id": "l6",
                "speaker": "ke_ngot_ngao_nam",
                "af": "phone",
                "label_short": "TUẤN",
                "start": l6_start,
                "window": r2(s4_end - l6_start - 0.05),
                "text": "Hệ thống đối soát thôi, em có mất đâu! Cuối tháng anh trả đủ!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, giữ cố định cùng âm sắc mượt mà như trước; cực kỳ điềm tĩnh, trấn an gọn gàng kiểu làm ăn bài bản để câu giờ.",
            },
            {
                "id": "l7",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l7_start,
                "window": r2(l8_start - l7_start - 0.05),
                "text": "Chị Ba ơi, giấy mời truy gốc rửa tiền! Em mới cầm hai triệu ứng trước, giờ ảnh rút êm!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định cùng âm sắc trẻ sáng; run rẩy hoảng loạn cầu cứu người chị trước tờ giấy mời trên bàn.",
            },
            {
                "id": "l8",
                "speaker": "chi_hai",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – người chị tỉnh táo 35 tuổi (voice Sulafat, tách sạch khỏi Chị Hai Kore)",
                "start": l8_start,
                "window": r2(s6_end - l8_start - 0.05),
                "text": "Cho thuê tài khoản phạt trăm triệu, dính rửa tiền còn xử hình sự! Gom tin nhắn trình báo ngay!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trầm chắc, tỉnh táo và dứt khoát như người chị cả đang kéo em kịp thời đi khai báo thành khẩn; không la hét mắng nhiếc.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l9_start,
                "window": r2(s7_end - l9_start - 0.05),
                "text": "Tài khoản tên bạn, mặt bạn quét: kẻ điều khiển rút êm, còn bạn ở lại gánh hậu quả!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc lạnh và dứt khoát; nhấn rõ tài khoản tên bạn và mặt bạn quét.",
            },
            {
                "id": "l10",
                "speaker": "chi_ba",
                "voice": "Kore",
                "af": "default",
                "label_short": "CHỊ HAI",
                "speaker_label": "Chị Hai – đầu não thế giới ngầm (mờ ảo ánh xanh ngọc lục bảo, đồng bộ EP04/EP10/EP18/EP20)",
                "start": l10_start,
                "window": r2(l11_start - l10_start - 0.05),
                "text": "Rửa tiền cho mấy nhánh mà để truy gốc. Đợt này đang làm gắt, cậu phải kiếm cách gọn gàng hơn.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ từng dấu thanh, sắc lạnh, trầm tĩnh, kiệm lời đầy uy quyền cảnh cáo cấp dưới; nói chậm gọn lạnh băng không chút cảm xúc.",
            },
            {
                "id": "l11",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "TUẤN",
                "start": l11_start,
                "window": r2(s9_end - l11_start - 0.05),
                "text": "Dạ, em rút sạch đợt này rồi. Để em tính thêm.",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, giữ cố định đúng một âm sắc như ở các cảnh trước nhưng hạ tông nghiêm trang, cung kính và dè chừng khi báo cáo trước sếp lớn.",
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
                "Tuyển việc nhẹ mở tài khoản chính chủ, ứng trước ít tiền rồi máy réo quét mặt liên tục trong đêm là chiêu lách sinh trắc học để rửa dòng tiền bất hợp pháp",
                "Quy định hiện hành nghiêm cấm cho thuê, cho mượn tài khoản: cá nhân bị phạt 100–200 triệu đồng, dính dòng tiền phạm tội còn xử lý hình sự",
                "Khi ngân hàng khóa tài khoản và có giấy mời truy gốc, kẻ điều khiển rút êm không trả tiền công, còn chính chủ tài khoản ở lại gánh hậu quả",
            ],
            "action": "Tuyệt đối không mở hộ, bán, cho thuê tài khoản hay quét mặt hộ · Lỡ tham gia: đến ngân hàng khóa/đóng sạch tài khoản, giữ nguyên tin nhắn đối tượng thuê và chủ động trình báo công an!",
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
                {"preset": "night_room", "start": s1_start, "end": s2_start, "gain_db": -7.5},
                {"preset": "room_tone", "start": s2_start, "end": s3_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s3_start, "end": s5_start, "gain_db": -7.0},
                {"preset": "rain", "start": s5_start, "end": s6_start, "gain_db": -6.5},
                {"preset": "room_tone", "start": s6_start, "end": s9_start, "gain_db": -8.0},
                {"preset": "rain", "start": s9_start, "end": s10_end, "gain_db": -6.5},
            ],
            "foley": [
                {"preset": "bank_ting", "at": 0.28, "gain_db": 0.4},
                {"preset": "counter_tick", "at": 0.55, "gain_db": -2.0},
                {"preset": "low_accent", "at": 0.35, "dur": 0.80, "gain_db": 0.2},
                {"preset": "click", "at": r2(s2_start + 0.35), "gain_db": -1.0},
                # s3: chuỗi ping quét mặt dồn dập trong đêm (3.4s điện ảnh trước l4)
                {"preset": "phone_vibrate", "at": s3_ping1_at, "dur": 0.55, "gain_db": 0.0},
                {"preset": "notification", "at": r2(s3_ping1_at + 0.25), "gain_db": -0.2},
                {"preset": "bank_ting", "at": r2(s3_ping1_at + 0.65), "gain_db": 0.2},
                {"preset": "phone_vibrate", "at": s3_ping2_at, "dur": 0.55, "gain_db": 0.2},
                {"preset": "notification", "at": r2(s3_ping2_at + 0.25), "gain_db": 0.0},
                {"preset": "bank_ting", "at": s3_reveal_at, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.48, "gain_db": 0.5},
                # s4: gọi đêm & ngân hàng khóa
                {"preset": "phone_ring", "at": r2(s4_start + 0.18), "dur": 0.55, "gain_db": -1.5},
                {"preset": "bank_ting", "at": s4_lock_at, "gain_db": 0.8},
                {"preset": "impact", "at": r2(s4_lock_at + 0.08), "dur": 0.80, "gain_db": 1.1},
                # s5: cảnh câm cận giấy mời ước lệ + gọi lại ngắt kết nối
                {"preset": "phone_ring", "at": r2(s5_reveal_at - 0.55), "dur": 0.50, "gain_db": -1.0},
                {"preset": "call_end", "at": s5_reveal_at, "gain_db": 0.5},
                {"preset": "marker_draw", "at": s5_circle_at, "dur": 0.48, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(s5_reveal_at + 0.12), "dur": 0.85, "gain_db": 0.5},
                # s6: Chị Ba sáng hôm sau
                {"preset": "light_switch", "at": r2(s6_start + 0.18), "gain_db": -0.6},
                {"preset": "low_accent", "at": l8_start, "dur": 0.85, "gain_db": 0.2},
                # s7: Bóc trần
                {"preset": "glitch", "at": r2(s7_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.85, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s7_circle_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.48, "gain_db": 0.7},
                # s9: Kết mở Chị Hai cảnh báo Tuấn
                {"preset": "low_accent", "at": r2(s9_start + 0.30), "dur": 0.90, "gain_db": 0.5},
                {"preset": "impact", "at": r2(s9_end - 0.30), "dur": 0.90, "gain_db": 1.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s2_start, "end": s3_start, "gain_db": -1.5},
                {"preset": "suspense_pulse", "start": s3_start, "end": s4_start, "gain_db": -0.6},
                {"preset": "action_climax", "start": s4_start, "end": s5_start, "gain_db": -0.8},
                {"preset": "suspense_pulse", "start": s5_start, "end": s6_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": -1.5},
                {"preset": "tension_drone", "start": s7_start, "end": s8_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s8_start, "end": s9_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s9_start, "end": s9_end, "gain_db": 0.6},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Đưa mặt là có tiền? Đêm nào máy cũng réo quét mặt, cuối cùng nhận giấy mời truy gốc rửa tiền! #shorts #tèocảnhgiác",
                "Ứng trước 2 triệu, hứa tháng chục triệu: Ngân hàng khóa tài khoản, đường dây rút êm, ai gánh hậu quả? #shorts #bóctrầnlừađảo",
                "Cho thuê tài khoản ngân hàng 2026: Phạt 100–200 triệu đến truy cứu hình sự & bí mật phía sau! #shorts #cảnhgiác",
            ],
            "description": (
                "Nghe lời rủ 'việc nhẹ': tự mở tài khoản ngân hàng chính chủ, nhận 2 triệu ứng trước rồi khi máy réo thì quét khuôn mặt xác nhận "
                "để cuối tháng lãnh chục triệu — ban đầu ai cũng thấy quá dễ, quá hời...\n\n"
                "Cho đến khi đêm nào điện thoại cũng rung réo bắt quét mặt liên tục, tiền trăm triệu chảy điên cuồng rồi ngân hàng khóa tài khoản. "
                "Vài hôm sau tờ giấy mời truy gốc rửa tiền gửi về tận tay — gọi lại thì đường dây đã rút êm, tiền công chục triệu mất hút!\n\n"
                "✅ Quy định hiện hành từ năm 2026 cần nhớ kỹ:\n"
                "1. Pháp luật nghiêm cấm tuyệt đối hành vi mua, bán, thuê, cho thuê, cho mượn tài khoản thanh toán.\n"
                "2. Cá nhân vi phạm bị xử phạt hành chính từ 100 đến 200 triệu đồng (buộc nộp lại toàn bộ tiền công bất hợp pháp); dính dòng tiền phạm tội/rửa tiền còn có thể bị truy cứu trách nhiệm hình sự.\n"
                "3. Nếu lỡ tham gia: đến ngay ngân hàng khóa/đóng sạch tài khoản, giữ nguyên mọi tin nhắn đối tượng thuê và chủ động trình báo cơ quan công an sớm nhất!\n\n"
                "Lưu ý: Tình huống được dựng lại để cảnh báo. Nhân vật, tên, số liệu đều là hư cấu. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Chia sẻ ngay cho các bạn sinh viên, người đang tìm việc để tránh bẫy 'đưa mặt là có tiền'! "
                "Nhiều đường dây chỉ ứng trước 2 triệu rồi hứa cuối tháng trả chục triệu để thuê mở tài khoản chính chủ, sau đó đêm nào máy cũng réo bắt quét khuôn mặt xác thực liên tục cho dòng tiền trăm triệu chạy qua. "
                "Khi ngân hàng khóa tài khoản, chúng trấn an câu giờ rồi rút êm không trả tiền công, để lại chính chủ nhận giấy mời truy gốc rửa tiền! "
                "Theo quy định hiện hành từ 2026 (Nghị định 52/2024/NĐ-CP & Nghị định 340/2025/NĐ-CP), cá nhân cho thuê/cho mượn tài khoản thanh toán bị phạt hành chính 100–200 triệu đồng, "
                "dính dòng tiền phạm tội còn có thể bị truy cứu trách nhiệm hình sự. Lỡ tham gia: đến ngay ngân hàng khóa/đóng sạch tài khoản, giữ nguyên tin nhắn đối tượng thuê và chủ động trình báo công an sớm nhất! "
                "(Lưu ý: không đăng SĐT, STK hay tên ngân hàng/người thật dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#vạnchuyện", "#cảnhgiác"],
            "tags": [
                "đưa mặt là có tiền",
                "cho thuê tài khoản ngân hàng",
                "quét khuôn mặt sinh trắc học",
                "rửa tiền qua tài khoản thuê",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s3_reveal_at + 0.10),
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
