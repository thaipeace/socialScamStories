# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP21` (`DuaMatLaCoTien` · V1).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (Bẫy cho thuê tài khoản ngân hàng & quét sinh trắc học 2026: hợp lý kỹ thuật sinh trắc học chính chủ + cập nhật mức phạt 100–200 triệu theo Nghị định 340/2025/NĐ-CP & rủi ro hình sự + Kết mở mắt xích tuyển bạn).
  - 5 voice độc lập tách biệt 100% (`Puck`, `Achird`, `Kore`, `Charon`, `Fenrir`).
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
        "l2": 5.30,
        "l3": 2.40,
        "l4": 4.90,
        "l5": 4.40,
        "l6": 4.80,
        "l7": 4.10,
        "l8": 4.40,
        "l9": 4.10,
        "l10": 5.90,
        "l11": 5.60,
        "l12": 5.30,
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
        "s3_tung_eye": [0.410, 0.280, 0.630, 0.360],
        "s3_tung_mouth": [0.450, 0.375, 0.600, 0.445],
        "s3_scan_circle": [0.220, 0.500, 0.720, 0.800],
        "s4_top_tung_eye": [0.390, 0.280, 0.610, 0.370],
        "s4_top_tung_mouth": [0.430, 0.390, 0.580, 0.470],
        "s5_tung_eye": [0.380, 0.300, 0.600, 0.380],
        "s5_tung_mouth": [0.420, 0.395, 0.570, 0.465],
        "s6_chiba_eye": [0.240, 0.290, 0.450, 0.365],
        "s6_chiba_mouth": [0.280, 0.380, 0.430, 0.445],
        "s6_tung_eye": [0.580, 0.340, 0.780, 0.415],
        "s7_biometric_circle": [0.200, 0.160, 0.800, 0.470],
        "s7_shield_highlight": [0.140, 0.700, 0.860, 0.840],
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

    # Scene 1: HOOK — Nửa đêm nhảy hàng trăm triệu & khóa xác minh (l1 Tùng)
    s1_start = 0.0
    l1_start = 0.45
    s1_end = r2(l1_start + durs["l1"] + 0.50)

    # Scene 2: Hồi tưởng — Mồi "việc nhẹ" mở tài khoản chính chủ giao đăng nhập, ghé quét mặt (2.5D #1 · l2 Tuấn, l3 Tùng)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.40)
    l3_start = r2(l2_start + durs["l2"] + 0.35)
    s2_end = r2(l3_start + durs["l3"] + 0.45)

    # Scene 3: Hạ phòng vệ & ca quét khuôn mặt sinh trắc học trong phòng kín (l4 Tuấn, l5 Tùng)
    s3_start = s2_end
    l4_start = r2(s3_start + 0.40)
    l5_start = r2(l4_start + durs["l4"] + 0.35)
    s3_reveal_at = r2(l5_start + max(0.85, durs["l5"] * 0.32))
    s3_end = r2(l5_start + durs["l5"] + 0.50)

    # Scene 4: Split-Screen trên-dưới — Cuộc gọi nửa đêm: Tùng hốt hoảng hỏi tiền lạ vs Tuấn gom máy chặn số (l6 Tùng, l7 Tuấn)
    s4_start = s3_end
    l6_start = r2(s4_start + 0.40)
    l7_start = r2(l6_start + durs["l6"] + 0.35)
    s4_lock_at = r2(l7_start + durs["l7"] + 0.12)
    s4_end = r2(s4_lock_at + 0.85)

    # Scene 5: Đêm mưa chạy tới căn phòng thuê cũ thấy khóa cửa dọn sạch (l8 Tùng)
    s5_start = s4_end
    l8_start = r2(s5_start + 0.45)
    s5_end = r2(l8_start + durs["l8"] + 0.55)

    # Scene 6: Sáng hôm sau — Chị Ba gỡ nút pháp lý 2026 & giục khóa tài khoản trình báo (2.5D #2 · l9 Tùng, l10 Chị Ba)
    s6_start = s5_end
    l9_start = r2(s6_start + 0.40)
    l10_start = r2(l9_start + durs["l9"] + 0.35)
    s6_end = r2(l10_start + durs["l10"] + 0.55)

    # Scene 7: Đồ họa bóc trần 1 câu (l11 Người Bóc Trần)
    s7_start = s6_end
    l11_start = r2(s7_start + 0.40)
    s7_reveal_at = r2(l11_start + max(0.80, durs["l11"] * 0.26))
    s7_circle_at = r2(s7_reveal_at + 0.35)
    s7_hl_at = r2(l11_start + max(2.20, durs["l11"] * 0.56))
    s7_end = r2(l11_start + durs["l11"] + 0.55)

    # Scene 8: Thẻ NHỚ KỸ (5.0s không thoại)
    s8_start = s7_end
    s8_end = r2(s8_start + 5.00)

    # Scene 9: Kết mở lạnh gáy chuẩn 2026 — Số lạ gọi rủ mở tài khoản mới & dắt thêm bạn ăn hoa hồng (l12 Số lạ)
    s9_start = s8_end
    s9_chat_at = r2(s9_start + 1.10)
    l12_start = r2(s9_start + 0.55)
    s9_end = r2(l12_start + durs["l12"] + 0.70)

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
        "title": "Đưa mặt là có tiền? Bẫy cho thuê tài khoản & quét sinh trắc học!",
        "version": "v1-level3-teo-canh-giac-real-tts" if has_real_tts else "v1-level3-teo-canh-giac-draft",
        "scam_family": "VAR-MULE-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "ĐƯA MẶT LÀ CÓ TIỀN?",
            "title": "Chỉ quét mặt nhận tiền, sao dính vòng lao lý?",
            "start": 0.25,
            "end": r2(min(4.80, s1_end - 0.30)),
        },
        "scenes": [
            {
                "id": "s1_hook_nua_dem_khoa_xac_minh",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook phòng trọ nửa đêm: điện thoại Tùng nhảy biến động hàng trăm triệu rồi khóa xác minh + animated_counter + screen_glow đỏ + Living-Char Tùng",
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
                        "label": "BIẾN ĐỘNG LẠ · TẠM KHÓA XÁC MINH",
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
                "id": "s2_moi_viec_nhe_sinh_trac_hoc",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng căn phòng làm việc nhỏ buổi tối: hậu cảnh kệ hộp điện thoại (Rack Focus), tiền cảnh Tuấn đặt xấp tiền mời mở tài khoản giao đăng nhập & ghé quét mặt + Breathing + Head Micro-Tilt + eye_blink Tùng",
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
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.20,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_ha_phong_ve_quet_khuon_mat",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Hạ phòng vệ bằng tiền mặt & ca quét khuôn mặt sinh trắc học trong phòng kín + detail_reveal khung quét chớp xanh sang viền đỏ + red_circle_draw + 4-state mouth_sync Tùng + eye_blink",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.05, 1.06],
                    "focus": [[0.53, 0.49], [0.47, 0.49]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s3_reveal.jpg",
                        "at": s3_reveal_at,
                        "dur": 0.45,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_tung_blink.jpg",
                        "region": rois["s3_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l5"],
                        "region": rois["s3_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_tung_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_tung_mouth_open.jpg",
                        "round_image": "assets/s3_tung_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_scan_circle"],
                        "at": r2(s3_reveal_at + 0.25),
                        "dur": 0.50,
                        "end": r2(s3_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.68],
                        "radius": [0.22, 0.14],
                        "color": [72, 215, 255],
                        "intensity": 0.22,
                        "mode": "pulse",
                        "start": s3_start,
                        "end": s3_reveal_at,
                        "fade": 0.20,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.18,
                        "vignette": 0.16,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.30},
            },
            {
                "id": "s4_split_cuoc_goi_nua_dem_chan_so",
                "image": "assets/s4_top.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên-dưới: Panel trên Tùng hốt hoảng gọi nửa đêm hỏi dòng tiền lạ + Panel dưới bóng bàn tay Tuấn gom dãy điện thoại bỏ túi rồi chặn số + animated_counter + chromatic_pulse + shakes",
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
                            "line_ids": ["l6"],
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
                                    "line_ids": ["l6"],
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
                            "line_ids": ["l7"],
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
                        "count_dur": 2.4,
                        "from_val": 45000000,
                        "to_val": 180000000,
                        "fmt": "vnd",
                        "label": "TIỀN LẠ CHẠY QUA TÀI KHOẢN",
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
                "shakes": [{"at": s4_lock_at, "amp": 16}],
                "transition_in": {"type": "whip_pan_right", "dur": 0.25},
            },
            {
                "id": "s5_phong_khoa_trai_dem_mua",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "aftermath",
                "motion_level": "C",
                "motion_intent": "Đêm mưa chạy tới căn phòng thuê thấy khóa cửa dọn sạch, không liên lạc được + rain_layer + light_sweep + Living-Char Tùng",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.08, 1.02],
                    "focus": [[0.50, 0.48], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s5_tung_blink.jpg",
                        "region": rois["s5_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5_start, s5_end, 1.2, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l8"],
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
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s6_chi_ba_go_nut_phap_ly_2026",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 sáng hôm sau phòng khách sáng rõ: hậu cảnh ô cửa ban ngày (Rack Focus), tiền cảnh Chị Ba Hệ A1 phân tích thẳng mức phạt 100-200tr & rủi ro hình sự 2026, giục Tùng khóa ngay tài khoản trình báo + Breathing + Head Micro-Tilt + 4-state mouth_sync Chị Ba + eye_blink",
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
                            "blur_at": r2(l10_start),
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
                            "tilt_speaker": "chi_ba",
                            "tilt_line_ids": ["l10"],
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
                        "speaker": "chi_ba",
                        "line_ids": ["l10"],
                        "region": rois["s6_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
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
                "motion_intent": "Đồ họa bóc trần 1 câu: kính lúp đỏ soi khung quét mặt sinh trắc nối thẻ chip & ổ khóa đỏ trong khi bóng người điều khiển tan biến + detail_reveal + red_circle_draw + highlighter_sweep khiên xanh ngọc + ambient_particles",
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
                "id": "s9_ket_mo_tuyen_mat_xich_moi",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Kết mở lạnh gáy chuẩn kỹ thuật 2026: bóng bàn tay phòng tối bên dãy điện thoại úp màn hình gọi số mới rủ mở tài khoản & dắt thêm bạn nhận hoa hồng + rain_layer + light_sweep + typing_indicator + chat_bubble + phone_waveform đỏ",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.05, 1.05],
                    "focus": [[0.47, 0.50], [0.53, 0.49]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "typing_indicator",
                        "start": r2(s9_start + 0.15),
                        "end": s9_chat_at,
                        "side": "left",
                        "y": 460,
                        "sender": "Số lạ",
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_gia_danh",
                        "line_ids": ["l12"],
                        "start": l12_start,
                        "end": r2(l12_start + durs["l12"]),
                        "pos": [0.50, 0.165],
                        "label": "CUỘC GỌI ĐẾN · SỐ LẠ",
                        "color": [255, 105, 115],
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
                        "intensity": 0.22,
                        "repeat": 1,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.52, 0.72],
                        "radius": [0.26, 0.16],
                        "color": [62, 195, 255],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": s9_start,
                        "end": r2(s9_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.34,
                        "vignette": 0.26,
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
                "speaker_label": "Tùng – nam thanh niên 20 tuổi đang kẹt tiền tìm việc",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Trời ơi! Tài khoản em nhảy hàng trăm triệu rồi bị khóa xác minh luôn?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc trẻ sáng tự nhiên; đang hốt hoảng tột độ khi thấy điện thoại rung nửa đêm.",
            },
            {
                "id": "l2",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "TUẤN",
                "speaker_label": "Tuấn – tay môi giới tuyển người (~28 tuổi, nói ngọt lịch sự)",
                "start": l2_start,
                "window": r2(l3_start - l2_start - 0.05),
                "text": "Mở tài khoản chính chủ, giao đăng nhập đây. Chuyển khoản lớn ghé quét mặt, tháng chục triệu!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, mượt mà, lịch sự và tự tin như nhân sự tuyển dụng chuyên nghiệp đang giới thiệu công việc nhẹ nhàng.",
            },
            {
                "id": "l3",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l3_start,
                "window": r2(s2_end - l3_start - 0.05),
                "text": "Lỡ có chuyện gì thì sao anh?",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng như câu trước; ngập ngừng hơi dè dặt hỏi lại.",
            },
            {
                "id": "l4",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "TUẤN",
                "start": l4_start,
                "window": r2(l5_start - l4_start - 0.05),
                "text": "Tiền công ty luân chuyển thôi! Em có lấy của ai đồng nào đâu mà sai?",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, giữ cố định đúng một âm sắc mượt mà lịch sự như trước; cười nhẹ trấn an tự nhiên như chuyện hiển nhiên vô hại.",
            },
            {
                "id": "l5",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l5_start,
                "window": r2(s3_end - l5_start - 0.05),
                "text": "Tối nào em cũng ghé quét mặt vài giây, cầm tiền công êm ru...",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng; giọng nhẹ tênh pha chút chủ quan khi nhớ lại những ngày đầu nhận tiền công dễ dàng.",
            },
            {
                "id": "l6",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l6_start,
                "window": r2(l7_start - l6_start - 0.05),
                "text": "Anh Tuấn! Tiền đâu không phải của em mà tài khoản chuyển đi liên tục vậy?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định đúng một âm sắc trẻ sáng; gấp gáp hốt hoảng hỏi dồn qua điện thoại lúc nửa đêm.",
            },
            {
                "id": "l7",
                "speaker": "ke_ngot_ngao_nam",
                "af": "phone",
                "label_short": "TUẤN",
                "start": l7_start,
                "window": r2(s4_lock_at - l7_start - 0.05),
                "text": "Hệ thống đang chạy thôi. Em có mất đồng nào đâu mà lo?",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 28 tuổi, giữ cố định cùng âm sắc như các câu trước nhưng chuyển sang thái độ tỉnh bơ, lạnh nhạt và phủi trách nhiệm qua điện thoại.",
            },
            {
                "id": "l8",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l8_start,
                "window": r2(s5_end - l8_start - 0.05),
                "text": "Chặn số rồi... Tới phòng thì khóa cửa dọn sạch không còn ai!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định cùng âm sắc trẻ sáng; hụt hẫng, run nhẹ và bàng hoàng giữa đêm mưa.",
            },
            {
                "id": "l9",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l9_start,
                "window": r2(l10_start - l9_start - 0.05),
                "text": "Em chỉ quét mặt lấy tiền công, có lừa ai đâu chị Ba?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 20 tuổi, giữ cố định cùng âm sắc trẻ sáng; bối rối thanh minh trong nỗi lo sợ.",
            },
            {
                "id": "l10",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – người chị tỉnh táo 35 tuổi, chỉ thẳng hậu quả pháp lý 2026 & hướng xử lý",
                "start": l10_start,
                "window": r2(s6_end - l10_start - 0.05),
                "text": "Cho thuê tài khoản phạt từ trăm triệu, dính tiền lừa đảo còn xử hình sự! Khóa ngay rồi trình báo!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trầm chắc, tỉnh táo và dứt khoát như người chị cả đang kéo em kịp thời ra khỏi rắc rối lớn; không la hét mắng nhiếc.",
            },
            {
                "id": "l11",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l11_start,
                "window": r2(s7_end - l11_start - 0.05),
                "text": "Tài khoản tên bạn, mặt bạn quét: kẻ điều khiển biến mất, còn bạn ở lại gánh hậu quả!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc lạnh và dứt khoát; nhấn rõ tài khoản tên bạn và mặt bạn quét.",
            },
            {
                "id": "l12",
                "speaker": "ke_gia_danh",
                "af": "phone",
                "label_short": "SỐ LẠ",
                "speaker_label": "Số lạ (tuyến tuyển mới giấu mặt) – giọng trầm lạnh gọi mở đường",
                "start": l12_start,
                "window": r2(s9_end - l12_start - 0.05),
                "text": "Anh Tuấn giới thiệu! Mở tài khoản mới, rủ thêm bạn quét mặt nhận hoa hồng, làm không?",
                "style": "Giọng nam miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trầm lạnh, đều giọng, lịch sự mà đầy ám ảnh qua điện thoại.",
            },
        ],
        "chat_bubbles": [
            {
                "start": s9_chat_at,
                "end": r2(s9_end - 0.15),
                "side": "left",
                "sender": "Số lạ",
                "text": "Anh Tuấn giới thiệu · Mở tài khoản mới, rủ thêm bạn có hoa hồng",
                "y": 460,
                "stamp": "vừa xong",
                "anim": "slide_up",
            }
        ],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s8_start,
            "end": s8_end,
            "stagger_sec": 0.36,
            "title": "NHỚ KỸ",
            "items": [
                "Tuyển việc nhẹ mở tài khoản chính chủ, giao đăng nhập rồi ghé quét mặt là chiêu lách sinh trắc học để chuyển dòng tiền bất hợp pháp",
                "Quy định hiện hành nghiêm cấm cho thuê, cho mượn tài khoản: cá nhân bị phạt 100–200 triệu đồng, dính tiền phạm tội còn xử lý hình sự",
                "Dù không trực tiếp đi lừa, tài khoản đứng tên bạn và mặt bạn xác thực khiến bạn ở lại chịu trách nhiệm khi kẻ thuê biến mất",
            ],
            "action": "Tuyệt đối không mở hộ, bán, cho thuê tài khoản hay quét mặt hộ · Lỡ tham gia: ra ngân hàng khóa/đóng tài khoản ngay, giữ tin nhắn bên thuê và trình báo công an!",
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
                {"preset": "room_tone", "start": s2_start, "end": s4_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s4_start, "end": s5_start, "gain_db": -7.0},
                {"preset": "rain", "start": s5_start, "end": s6_start, "gain_db": -6.5},
                {"preset": "room_tone", "start": s6_start, "end": s9_start, "gain_db": -8.0},
                {"preset": "rain", "start": s9_start, "end": s10_end, "gain_db": -6.5},
            ],
            "foley": [
                {"preset": "phone_vibrate", "at": 0.15, "dur": 0.70, "gain_db": -0.5},
                {"preset": "bank_ting", "at": 0.45, "gain_db": 0.4},
                {"preset": "counter_tick", "at": 0.75, "gain_db": -2.0},
                {"preset": "click", "at": r2(s2_start + 0.35), "gain_db": -1.0},
                {"preset": "notification", "at": s3_reveal_at, "gain_db": -0.8},
                {"preset": "marker_draw", "at": r2(s3_reveal_at + 0.28), "dur": 0.48, "gain_db": 0.4},
                {"preset": "phone_ring", "at": r2(s4_start + 0.18), "dur": 0.55, "gain_db": -1.5},
                {"preset": "bank_ting", "at": r2(s4_start + 1.15), "gain_db": 0.4},
                {"preset": "bank_ting", "at": s4_lock_at, "gain_db": 0.8},
                {"preset": "impact", "at": r2(s4_lock_at + 0.08), "dur": 0.85, "gain_db": 1.3},
                {"preset": "call_end", "at": r2(s4_lock_at + 0.32), "gain_db": 0.2},
                {"preset": "footsteps", "at": r2(s5_start + 0.20), "dur": 0.80, "gain_db": -1.0},
                {"preset": "door_knock", "at": r2(s5_start + 1.05), "gain_db": 0.2},
                {"preset": "light_switch", "at": r2(s6_start + 0.18), "gain_db": -0.6},
                {"preset": "low_accent", "at": l10_start, "dur": 0.85, "gain_db": 0.2},
                {"preset": "glitch", "at": r2(s7_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.85, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s7_circle_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.48, "gain_db": 0.7},
                {"preset": "notification", "at": s9_chat_at, "gain_db": -0.5},
                {"preset": "low_accent", "at": r2(s9_start + 0.30), "dur": 0.90, "gain_db": 0.5},
                {"preset": "impact", "at": r2(s9_end - 0.30), "dur": 0.90, "gain_db": 1.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s2_start, "end": s3_start, "gain_db": -1.5},
                {"preset": "suspense_pulse", "start": s3_start, "end": s4_start, "gain_db": -1.0},
                {"preset": "action_climax", "start": s4_start, "end": s5_start, "gain_db": -0.8},
                {"preset": "suspense_pulse", "start": s5_start, "end": s6_start, "gain_db": -1.0},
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
                "Đưa mặt là có tiền? Cái giá của việc cho thuê tài khoản ngân hàng & quét sinh trắc học! #shorts #tèocảnhgiác",
                "Chỉ ghé quét khuôn mặt nhận lương tháng, sao bị phạt cả trăm triệu đến xử lý hình sự? #shorts #bóctrầnlừađảo",
                "Việc nhẹ lương cao 2026: Tài khoản tên bạn, mặt bạn quét — kẻ thuê biến mất, ai gánh hậu quả? #shorts #cảnhgiác",
            ],
            "description": (
                "Nghe lời rủ 'việc nhẹ lương cao': tự mở vài tài khoản ngân hàng chính chủ, giao đăng nhập rồi tối tối ghé quét khuôn mặt "
                "mấy giây để nhận chục triệu mỗi tháng — nhiều bạn trẻ tưởng mình chẳng lấy tiền của ai nên vô hại...\n\n"
                "Cho đến khi nửa đêm thông báo biến động hàng trăm triệu nổ dồn dập, tài khoản bị tạm khóa xác minh, còn người thuê khóa cửa dọn phòng biến mất!\n\n"
                "✅ Quy định hiện hành từ năm 2026 cần nhớ kỹ:\n"
                "1. Pháp luật nghiêm cấm tuyệt đối hành vi mua, bán, thuê, cho thuê, cho mượn tài khoản thanh toán.\n"
                "2. Cá nhân vi phạm bị xử phạt hành chính từ 100 đến 200 triệu đồng (buộc nộp lại toàn bộ tiền công bất hợp pháp); nếu tiếp tay cho dòng tiền lừa đảo/phạm tội còn có thể bị truy cứu trách nhiệm hình sự.\n"
                "3. Nếu lỡ tham gia: đến ngay quầy ngân hàng khóa/đóng tài khoản, giữ nguyên tin nhắn bên thuê và chủ động trình báo cơ quan công an sớm nhất!\n\n"
                "Lưu ý: Tình huống được dựng lại để cảnh báo. Nhân vật, tên, số liệu đều là hư cấu. "
                "Nội dung nhằm nâng cao nhận thức, không phản ánh hay cáo buộc cá nhân hay tổ chức cụ thể."
            ),
            "pinned_comment": (
                "📌 Chia sẻ ngay cho các bạn sinh viên, người đang tìm việc để tránh bẫy 'đưa mặt là có tiền'! "
                "Khi ngân hàng siết chặt xác thực sinh trắc học cho giao dịch lớn, nhiều đường dây xấu tìm cách thuê người đứng tên mở tài khoản chính chủ "
                "rồi ghé quét khuôn mặt hộ hoặc rủ thêm bạn bè ăn hoa hồng. Theo quy định hiện hành từ 2026 (Nghị định 52/2024/NĐ-CP & Nghị định 340/2025/NĐ-CP), "
                "hành vi cho thuê/cho mượn tài khoản thanh toán bị phạt hành chính 100–200 triệu đồng đối với cá nhân, và có thể bị truy cứu trách nhiệm hình sự nếu tiếp tay cho dòng tiền phạm tội. "
                "Lỡ trót tham gia: đến ngay ngân hàng khóa/đóng tài khoản, lưu toàn bộ tin nhắn đối tượng thuê và chủ động trình báo cơ quan công an sớm nhất! "
                "(Lưu ý: không đăng SĐT, STK hay tên ngân hàng/người thật dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#vạnchuyện", "#cảnhgiác"],
            "tags": [
                "đưa mặt là có tiền",
                "cho thuê tài khoản ngân hàng",
                "quét khuôn mặt sinh trắc học",
                "bẫy việc nhẹ lương cao",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s4_lock_at - 0.10),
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
