# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP23` (`MatSongSimBayTien` · V2).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V2: Cặp vợ chồng chuẩn miền Nam `Anh Ba – Chị Ba`, hợp lý hóa tri thức người vợ bằng *"Báo mới đăng / Báo nói"*, khử định danh 100%, giữ chặt rào chắn `L2` Không dạy lừa).
  - 5 voice độc lập tách biệt 100% (`Orus` Anh Ba · `Puck` Tùng · `Fenrir` Kẻ giấu mặt · `Kore` Chị Ba · `Charon` Người Bóc Trần).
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
        "l1": 5.00,
        "l2": 4.00,
        "l3": 4.40,
        "l4": 4.50,
        "l5": 5.20,
        "l6": 4.40,
        "l7": 5.60,
        "l8a": 5.20,
        "l8b": 5.20,
        "l9": 5.80,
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
        "s1_anhba_eye": [0.360, 0.300, 0.600, 0.390],
        "s1_anhba_mouth": [0.400, 0.405, 0.560, 0.485],
        "s1_signal_circle": [0.540, 0.570, 0.800, 0.720],
        "s2_tung_eye": [0.180, 0.340, 0.390, 0.425],
        "s2_tung_mouth": [0.220, 0.435, 0.365, 0.505],
        "s2_anhba_eye": [0.580, 0.320, 0.790, 0.405],
        "s2_anhba_mouth": [0.610, 0.420, 0.755, 0.495],
        "s3_top_anhba_eye": [0.360, 0.250, 0.600, 0.355],
        "s3_bot_sim_circle": [0.160, 0.540, 0.520, 0.860],
        "s4_anhba_eye": [0.350, 0.270, 0.610, 0.360],
        "s4_anhba_mouth": [0.400, 0.380, 0.565, 0.460],
        "s5_signal_circle": [0.100, 0.340, 0.480, 0.580],
        "s6_anhba_eye": [0.180, 0.330, 0.390, 0.415],
        "s6_anhba_mouth": [0.215, 0.425, 0.365, 0.495],
        "s6_chiba_eye": [0.580, 0.340, 0.790, 0.425],
        "s6_chiba_mouth": [0.615, 0.435, 0.760, 0.505],
        "s7_chiba_eye": [0.360, 0.290, 0.620, 0.385],
        "s7_chiba_mouth": [0.405, 0.405, 0.580, 0.485],
        "s7_news_highlight": [0.140, 0.640, 0.660, 0.800],
        "s8_lock_circle": [0.180, 0.140, 0.820, 0.520],
        "s8_shield_highlight": [0.080, 0.695, 0.920, 0.720],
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

    # Scene 1: HOOK — Anh Ba tái mét ("Không bấm link, không đọc OTP, không quét mặt… sao bay 120 triệu?!")
    s1_start = 0.0
    l1_start = 0.40
    s1_circle_at = r2(l1_start + 1.05)
    s1_end = r2(l1_start + durs["l1"] + 0.48)

    # Scene 2: Hồi tưởng 30 phút trước (2.5D #1 · quán cà phê sáng · l2 Tùng, l3 Anh Ba)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.38)
    l3_start = r2(l2_start + durs["l2"] + 0.28)
    s2_end = r2(l3_start + durs["l3"] + 0.44)

    # Scene 3: Split-screen trên–dưới — Anh Ba yên tâm bỏ túi ↔ phòng tối cắm SIM trắng & khung AI (l4 Kẻ giấu mặt)
    s3_start = s2_end
    l4_start = r2(s3_start + 0.55)
    s3_circle_at = r2(l4_start + max(1.05, durs["l4"] * 0.35))
    s3_end = r2(l4_start + durs["l4"] + 0.52)

    # Scene 4: Cao trào Wi-Fi (~2.6s nhịp câm bùng nổ âm thanh trước thoại · 4-state mouth_sync Anh Ba #1)
    s4_start = s3_end
    s4_wifi_at = r2(s4_start + 0.45)
    s4_reveal_at = r2(s4_start + 1.25)
    l5_start = r2(s4_start + 2.60)
    s4_end = r2(l5_start + durs["l5"] + 0.48)

    # Scene 5: CẢNH CÂM ĐIỆN ẢNH (3.0s · 0 thoại · film_burn) — Cận cột sóng gạch chéo đỏ & bàn tay Chị Ba lấy thẻ
    s5_start = s4_end
    s5_reveal_at = r2(s5_start + 1.15)
    s5_circle_at = r2(s5_reveal_at + 0.18)
    s5_end = r2(s5_start + 3.00)

    # Scene 6: 2.5D #2 — Chị Ba gọi số sau thẻ khóa kịp phần còn lại & nhắc bài báo mới đăng (l6 Anh Ba, l7 Chị Ba)
    s6_start = s5_end
    l6_start = r2(s6_start + 0.38)
    l7_start = r2(l6_start + durs["l6"] + 0.28)
    s6_end = r2(l7_start + durs["l7"] + 0.44)

    # Scene 7: Cận trung Chị Ba chỉ màn hình bài báo cảnh báo ("Báo nói..." · l8a, l8b · 4-state mouth_sync Chị Ba #2)
    s7_start = s6_end
    l8a_start = r2(s7_start + 0.36)
    l8b_start = r2(l8a_start + durs["l8a"] + 0.28)
    s7_reveal_at = r2(l8a_start + 0.55)
    s7_hl_at = r2(l8b_start + 0.35)
    s7_end = r2(l8b_start + durs["l8b"] + 0.50)

    # Scene 8: Bóc trần 1 câu duy nhất (l9 Người Bóc Trần)
    s8_start = s7_end
    l9_start = r2(s8_start + 0.38)
    s8_reveal_at = r2(l9_start + max(0.85, durs["l9"] * 0.25))
    s8_circle_at = r2(s8_reveal_at + 0.30)
    s8_hl_at = r2(l9_start + max(2.20, durs["l9"] * 0.56))
    s8_end = r2(l9_start + durs["l9"] + 0.50)

    # Scene 9: Thẻ NHỚ KỸ (5.0s không thoại trên nền phòng thủ sáng hôm sau)
    s9_start = s8_end
    s9_end = r2(s9_start + 5.00)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.8s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.80)

    total_dur = s10_end

    def blink_times(start: float, end: float, offset: float = 1.15, step: float = 2.95) -> list[float]:
        pts = []
        t = start + offset
        while t < end - 0.45:
            pts.append(r2(t))
            t += step
        if not pts and (end - start) > 1.0:
            pts.append(r2((start + end) * 0.5))
        return pts

    ep = {
        "episode_id": "EP23",
        "slug": "MatSongSimBayTien",
        "title": "Không bấm link, không đọc OTP, không quét mặt: Cẩn trọng lúc SIM đột ngột mất sóng!",
        "version": "v2-level3-teo-canh-giac-real-tts" if has_real_tts else "v2-level3-teo-canh-giac-draft",
        "scam_family": "VAR-SIM-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "KHÔNG LINK, KHÔNG OTP VẪN MẤT TIỀN?",
            "title": "Cẩn trọng giây phút SIM đột ngột mất sóng!",
            "start": 0.25,
            "end": r2(min(4.80, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_khong_otp_bay_120_trieu",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook phòng khách tông lạnh: Anh Ba bàng hoàng nhìn điện thoại báo mất 120 triệu dù không bấm link, không đọc OTP, không quét mặt + animated_counter + red_circle_draw + screen_glow đỏ + Living-Char Anh Ba",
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
                        "image": "assets/s1_anhba_blink.jpg",
                        "region": rois["s1_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.05, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l1"],
                        "region": rois["s1_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "animated_counter",
                        "start": 0.45,
                        "end": r2(s1_end - 0.15),
                        "from_val": 0,
                        "to_val": 120000000,
                        "count_dur": 1.35,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "-",
                        "suffix": "",
                        "label": "ĐÃ TRỪ TIỀN · SIM MẤT SÓNG",
                        "pos": [0.50, 0.215],
                        "easing": "ease_out",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s1_signal_circle"],
                        "at": s1_circle_at,
                        "dur": 0.45,
                        "end": r2(s1_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.50, 0.72],
                        "radius": [0.24, 0.16],
                        "color": [255, 72, 72],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": 0.25,
                        "end": r2(s1_end - 0.10),
                        "fade": 0.20,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.22,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
            },
            {
                "id": "s2_hoi_tuong_quan_ca_phe_mat_song",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng 30 phút trước ở quán cà phê sáng: máy Tùng đầy 4 vạch sóng vs máy Anh Ba mất sạch vạch, Anh Ba cười xòa tưởng lỗi mạng/lỏng SIM + Rack Focus + Breathing + Head Micro-Tilt + Living-Char Tùng & Anh Ba",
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
                            "blur_from": 0.5,
                            "blur_to": 3.8,
                            "blur_at": r2(s2_start + 1.1),
                            "blur_dur": 2.2,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.7,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.74],
                            "tilt_speaker": "anh_ba",
                            "tilt_line_ids": ["l3"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_tung_blink.jpg",
                        "region": rois["s2_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.1, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l2"],
                        "region": rois["s2_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_tung_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.34,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_anhba_blink.jpg",
                        "region": rois["s2_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.8, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l3"],
                        "region": rois["s2_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.18,
                        "vignette": 0.10,
                        "grain": 0.004,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_split_bo_tui_va_sim_trang_phong_toi",
                "image": "assets/s3_bot.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên Anh Ba ung dung cất máy vào túi về nhà + Living-Char blink ↔ Panel dưới phòng tối đôi bàn tay gắn SIM trắng hứng OTP & khung lưới khuôn mặt AI (L2 an toàn) + red_circle_draw + typing_indicator",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.45,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s3_top.jpg",
                            "speaker": "none",
                            "line_ids": [],
                            "label": "",
                            "label_rgb": [255, 225, 165],
                            "waveform": False,
                            "crop_x": 0.5,
                            "crop_y": 0.22,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.06, 1.02],
                                "focus": [[0.50, 0.30], [0.50, 0.34]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s3_top_anhba_blink.jpg",
                                    "region": rois["s3_top_anhba_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s3_start, s3_end, 1.1, 2.8),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                            ],
                        },
                        {
                            "image": "assets/s3_bot.jpg",
                            "speaker": "ke_gia_danh",
                            "line_ids": ["l4"],
                            "label": "",
                            "label_rgb": [255, 130, 130],
                            "waveform": False,
                            "crop_x": 0.5,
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
                        "type": "red_circle_draw",
                        "region": rois["s3_bot_sim_circle"],
                        "at": s3_circle_at,
                        "dur": 0.46,
                        "end": r2(s3_end - 0.14),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "typing_indicator",
                        "start": r2(s3_start + 0.35),
                        "end": r2(s3_circle_at + 0.15),
                        "pos": [0.24, 0.56],
                        "side": "left",
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s4_cao_trao_bat_wifi_no_chuoi_tru_tien",
                "image": "assets/s4.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cao trào điện ảnh Wi-Fi: 2.6s nhịp câm bùng nổ âm thanh khi về nhà bắt Wi-Fi nổ liên hoàn báo đăng nhập lạ & 2 lệnh trừ 120 triệu + detail_reveal + animated_counter + 4-state mouth_sync Anh Ba #1 + chromatic_pulse + shakes",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.04, 1.07],
                    "focus": [[0.52, 0.48], [0.48, 0.46]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4_reveal.jpg",
                        "at": s4_reveal_at,
                        "dur": 0.26,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4_anhba_blink.jpg",
                        "region": rois["s4_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4_start, s4_end, 0.95, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l5"],
                        "region": rois["s4_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s4.jpg",
                        "open_image": "assets/s4_anhba_mouth_open.jpg",
                        "round_image": "assets/s4_anhba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "animated_counter",
                        "start": s4_reveal_at,
                        "end": r2(s4_end - 0.15),
                        "from_val": 0,
                        "to_val": 120000000,
                        "count_dur": 1.30,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "-",
                        "suffix": "",
                        "label": "ĐĂNG NHẬP MÁY LẠ · 2 LỆNH",
                        "pos": [0.50, 0.145],
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s4_reveal_at,
                        "dur": 0.30,
                        "shift_px": 7,
                        "zoom_blur": 0.020,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.22,
                        "vignette": 0.20,
                        "grain": 0.007,
                    },
                ],
                "shakes": [{"at": s4_reveal_at, "amp": 14}],
                "transition_in": {"type": "whip_pan_right", "dur": 0.24},
            },
            {
                "id": "s5_cam_mat_song_ban_tay_vo_lay_the",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "aftermath",
                "motion_level": "C",
                "motion_intent": "Cảnh câm 3.0s (film_burn): cận điện thoại Anh Ba gạch chéo đỏ hết phiên đăng nhập + bàn tay Chị Ba đặt máy có sóng xuống & chụp dứt khoát thẻ ngân hàng lật mặt sau + detail_reveal + red_circle_draw + light_sweep",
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
                        "dur": 0.32,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s5_signal_circle"],
                        "at": s5_circle_at,
                        "dur": 0.46,
                        "end": r2(s5_end - 0.10),
                        "style": "circle",
                        "color": [238, 65, 65],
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
                        "strength": 0.26,
                        "vignette": 0.20,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.38},
            },
            {
                "id": "s6_vo_khoa_kip_nhac_bai_bao_moi_dang",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 phòng khách ban ngày: Anh Ba sững sờ hỏi sao qua được sinh trắc học ↔ Chị Ba vừa gọi số sau thẻ khóa kịp phần còn lại & nhắc bài báo mới đăng chiêu SIM trắng + Rack Focus + Breathing + Head Micro-Tilt + Living-Char Anh Ba & Chị Ba",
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
                            "image": "assets/s6_bg.jpg",
                            "depth": 0.42,
                            "blur_from": 3.6,
                            "blur_to": 0.8,
                            "blur_at": r2(l7_start),
                            "blur_dur": 2.0,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.6,
                            "breathe_period": 3.9,
                            "head_tilt_deg": 0.9,
                            "head_pivot": [0.68, 0.72],
                            "tilt_speaker": "chi_ba",
                            "tilt_line_ids": ["l7"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhba_blink.jpg",
                        "region": rois["s6_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.1, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l6"],
                        "region": rois["s6_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_chiba_blink.jpg",
                        "region": rois["s6_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.7, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l7"],
                        "region": rois["s6_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_chiba_mouth_open.jpg",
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
                "id": "s7_chi_ba_can_trung_bao_noi_ai_gia_mat",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cận trung Chị Ba đưa màn hình bài báo cảnh báo trừu tượng giải thích báo nói gom ảnh chân dung + AI đánh lừa quét mặt & chốt báo nhà mạng khóa SIM, hạ hạn mức, bớt đăng ảnh rõ mặt + 4-state mouth_sync Chị Ba #2 + detail_reveal + highlighter_sweep",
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
                        "image": "assets/s7_reveal.jpg",
                        "at": s7_reveal_at,
                        "dur": 0.32,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s7_chiba_blink.jpg",
                        "region": rois["s7_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 1.25, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l8a", "l8b"],
                        "region": rois["s7_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s7.jpg",
                        "mid_image": "assets/s7_chiba_mouth_mid.jpg",
                        "open_image": "assets/s7_chiba_mouth_open.jpg",
                        "round_image": "assets/s7_chiba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s7_news_highlight"],
                        "at": s7_hl_at,
                        "dur": 0.50,
                        "end": r2(s7_end - 0.15),
                        "color": [238, 65, 65],
                        "opacity": 0.34,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.16,
                        "vignette": 0.15,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s8_boc_tran_sim_trang_va_phut_vang",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi 3 mắt xích (SIM gạch chéo mất sóng → SIM trắng 6 chấm OTP → khung lưới mặt AI nối ổ khóa đỏ) vs khiên xanh ngọc gọi khóa & hạ hạn mức + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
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
                        "image": "assets/s8_reveal.jpg",
                        "at": s8_reveal_at,
                        "dur": 0.42,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s8_lock_circle"],
                        "at": s8_circle_at,
                        "dur": 0.50,
                        "end": r2(s8_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s8_shield_highlight"],
                        "at": s8_hl_at,
                        "dur": 0.48,
                        "end": r2(s8_end - 0.15),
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
                "id": "s9_red_flags_card",
                "image": "assets/s9.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Nền sáng dịu sáng hôm sau (vợ chồng Anh Ba – Chị Ba cùng chỉnh bảo mật & hạ hạn mức) hiển thị Thẻ NHỚ KỸ (5.0s, không thoại, không rung)",
                "motion": {"preset": "static_hold", "wobble": "none"},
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
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "speaker_label": "Anh Ba – chồng Chị Ba, kỹ tính (35 tuổi)",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Trời ơi! Không bấm link, không đọc OTP, không quét mặt… sao tài khoản bay trăm hai triệu?!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc rõ chữ tự nhiên; đang bàng hoàng, sửng sốt và hốt hoảng khi thấy tài khoản mất tiền vô lý.",
            },
            {
                "id": "l2",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "speaker_label": "Tùng – đồng nghiệp/cậu em (~24 tuổi)",
                "start": l2_start,
                "window": r2(l3_start - l2_start - 0.05),
                "text": "Ủa anh Ba, máy em đầy sóng mà sao máy anh mất sạch vạch vậy?",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trẻ sáng tự nhiên; hỏi thắc mắc nhẹ nhàng khi thấy điện thoại đàn anh mất sóng.",
            },
            {
                "id": "l3",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l3_start,
                "window": r2(s2_end - l3_start - 0.05),
                "text": "Chắc lỗi mạng hay lỏng SIM thôi! Để anh khởi động lại rồi về, lát tự lên!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ như câu trước; cười xòa chủ quan, bình thản coi nhẹ chuyện mất sóng.",
            },
            {
                "id": "l4",
                "speaker": "ke_gia_danh",
                "af": "default",
                "label_short": "KẺ GIAN",
                "speaker_label": "Kẻ giấu mặt trong phòng tối",
                "start": l4_start,
                "window": r2(s3_end - l4_start - 0.05),
                "text": "Đổi xong SIM trắng rồi. Có mã OTP, ghép ảnh mặt vô là qua chốt!",
                "style": "Giọng nam miền Nam Sài Gòn 40 tuổi, trầm lạnh, gọn gàng, tỉnh rụi và sắc lạnh trong phòng tối; nói vừa phải không gào thét, đầy toan tính.",
            },
            {
                "id": "l5",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l5_start,
                "window": r2(s4_end - l5_start - 0.05),
                "text": "Vừa bắt Wi-Fi đã báo đăng nhập máy lạ, trừ hai lệnh liên tiếp… mà máy không gọi được!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ như các câu trước; căng thẳng, hoảng hốt và bất lực khi máy không gọi đi được.",
            },
            {
                "id": "l6",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l6_start,
                "window": r2(l7_start - l6_start - 0.05),
                "text": "Anh đâu có bấm link hay quét mặt đâu? Sao nó qua được lớp sinh trắc học?!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ như các câu trước; bàng hoàng, ngơ ngác khó hiểu hỏi vợ.",
            },
            {
                "id": "l7",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – vợ Anh Ba (35 tuổi)",
                "start": l7_start,
                "window": r2(s6_end - l7_start - 0.05),
                "text": "Em gọi số sau thẻ khóa kịp phần còn lại rồi! Báo mới đăng chiêu đổi SIM trắng hứng OTP đó!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc rõ chữ, nhanh nhạy, tỉnh táo và hơi thở phào vì kịp khóa tài khoản cho chồng.",
            },
            {
                "id": "l8a",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l8a_start,
                "window": r2(l8b_start - l8a_start - 0.05),
                "text": "Báo nói nó gom ảnh chân dung trên mạng, dùng AI giả chuyển động đánh lừa quét mặt luôn!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc rõ chữ như câu trước; nghiêm túc, rõ ràng như người vợ đang kể lại đúng bài báo cảnh báo vừa đọc cho chồng hiểu.",
            },
            {
                "id": "l8b",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l8b_start,
                "window": r2(s7_end - l8b_start - 0.05),
                "text": "Giờ báo nhà mạng khóa SIM, trình báo công an! Nhớ hạ hạn mức, bớt đăng ảnh rõ mặt!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc rõ chữ, dứt khoát và thực tế; giục chồng đi xử lý ngay và nhắc chuyện phòng thủ về sau.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l9_start,
                "window": r2(s8_end - l9_start - 0.05),
                "text": "SIM bỗng mất sóng lúc máy khác đầy vạch: đừng chờ, lấy máy khác khóa ngân hàng, báo nhà mạng ngay!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn rõ đừng chờ, lấy máy khác khóa ngân hàng và báo nhà mạng ngay.",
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
                "SIM đột ngột mất sóng (Không có dịch vụ) giữa lúc máy người bên cạnh đầy vạch — đừng chủ quan tưởng lỗi mạng rồi chờ",
                "Kẻ gian chiếm quyền sang SIM trắng để hứng OTP, rồi dùng ảnh chân dung rõ mặt kết hợp AI đánh lừa bước quét khuôn mặt",
                "Phòng thủ từ trước: hạ hạn mức chuyển khoản vừa đủ dùng, bật cảnh báo qua ứng dụng và email, hạn chế đăng ảnh rõ mặt kèm giấy tờ",
            ],
            "action": "Mất sóng bất thường: dùng máy khác hoặc Wi-Fi kiểm tra ngay, gọi số chính thức in mặt sau thẻ khóa khẩn cấp ngân hàng, báo nhà mạng khóa SIM và trình báo cơ quan công an gần nhất!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo rủi ro chiếm quyền SIM và vượt xác thực sinh trắc học.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "room_tone", "start": s1_start, "end": s2_start, "gain_db": -8.0},
                {"preset": "street", "start": s2_start, "end": s4_start, "gain_db": -8.5},
                {"preset": "room_tone", "start": s4_start, "end": s10_start, "gain_db": -8.0},
            ],
            "foley": [
                # s1: Hook trừ tiền & khoanh cột sóng
                {"preset": "bank_ting", "at": 0.25, "gain_db": 0.4},
                {"preset": "low_accent", "at": 0.40, "dur": 0.78, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s1_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s2: Quán cà phê sáng
                {"preset": "click", "at": r2(s2_start + 0.32), "gain_db": -1.0},
                # s3: Split-screen — đóng khay SIM trắng + tin nhắn OTP + khoanh tròn
                {"preset": "click", "at": r2(s3_start + 0.30), "gain_db": 0.6},
                {"preset": "notification", "at": r2(s3_start + 0.55), "gain_db": 0.4},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.46, "gain_db": 0.4},
                {"preset": "low_accent", "at": r2(s3_circle_at + 0.15), "dur": 0.78, "gain_db": 0.3},
                # s4: Cao trào Wi-Fi — 2.6s nhịp câm bùng nổ âm thanh trước thoại
                {"preset": "notification", "at": s4_wifi_at, "gain_db": 0.2},
                {"preset": "phone_vibrate", "at": r2(s4_wifi_at + 0.35), "dur": 0.65, "gain_db": 0.5},
                {"preset": "bank_ting", "at": s4_reveal_at, "gain_db": 0.8},
                {"preset": "impact", "at": r2(s4_reveal_at + 0.08), "dur": 0.76, "gain_db": 1.0},
                {"preset": "bank_ting", "at": r2(s4_reveal_at + 0.65), "gain_db": 0.7},
                # s5: Cảnh câm điện ảnh ngắt sóng & lấy thẻ
                {"preset": "call_end", "at": r2(s5_start + 0.35), "gain_db": 0.4},
                {"preset": "notification", "at": s5_reveal_at, "gain_db": 0.2},
                {"preset": "marker_draw", "at": s5_circle_at, "dur": 0.44, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(s5_reveal_at + 0.15), "dur": 0.78, "gain_db": 0.3},
                # s6: Chị Ba hạ máy khóa kịp
                {"preset": "click", "at": r2(s6_start + 0.25), "gain_db": -0.5},
                {"preset": "low_accent", "at": r2(l7_start - 0.10), "dur": 0.75, "gain_db": 0.1},
                # s7: Chị Ba chỉ màn hình bài báo
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.78, "gain_db": 0.2},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.46, "gain_db": 0.5},
                # s8: Bóc trần
                {"preset": "glitch", "at": r2(s8_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s8_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s8_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s8_hl_at, "dur": 0.46, "gain_db": 0.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s2_start, "end": s3_start, "gain_db": -1.6},
                {"preset": "suspense_pulse", "start": s3_start, "end": s4_start, "gain_db": -0.7},
                {"preset": "action_climax", "start": s4_start, "end": s5_start, "gain_db": -0.8},
                {"preset": "suspense_pulse", "start": s5_start, "end": s6_start, "gain_db": -0.9},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": -1.4},
                {"preset": "suspense_pulse", "start": s7_start, "end": s8_start, "gain_db": -0.5},
                {"preset": "tension_drone", "start": s8_start, "end": s9_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s9_start, "end": s10_start, "gain_db": -0.2},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Không bấm link, không OTP, không quét mặt: Sao bay 120 triệu? #shorts #tèocảnhgiác",
                "SIM bỗng mất sóng lúc máy khác đầy vạch: Coi chừng bị đổi SIM trắng! #shorts #tèocảnhgiác",
                "Tài khoản bay tiền dù không quét mặt: 15 phút vàng phải làm gì? #shorts #cảnhgiác",
            ],
            "description": (
                "Không bấm link lạ, không đọc mã OTP, không tự quét khuôn mặt — vì sao tiền trong tài khoản ngân hàng vẫn có thể 'bốc hơi' chỉ sau 15 phút điện thoại đột ngột mất sóng?\n\n"
                "Trong tình huống này, Anh Ba vốn rất kỹ tính nhưng lại bỏ qua một dấu hiệu tưởng bình thường ngoài quán cà phê: máy của anh đột ngột mất sạch vạch sóng trong khi điện thoại người ngồi kế bên vẫn đầy sóng. "
                "Chủ quan nghĩ lỗi mạng nên khởi động lại rồi bỏ túi, đến khi về nhà vừa bắt Wi-Fi thì máy đã báo đăng nhập thiết bị lạ và trừ liên tiếp 120 triệu mà không gọi đi được. "
                "Nhờ vợ anh (Chị Ba) mới đọc bài báo cảnh báo lập tức dùng máy khác gọi số chính thức in mặt sau thẻ ngân hàng mới kịp khóa phần tiền còn lại.\n\n"
                "🔎 3 điểm cảnh giác thực tế cần nhớ kỹ:\n"
                "- Nếu SIM đột ngột báo 'Không có dịch vụ' ở nơi quen trong khi máy khác vẫn đầy sóng, tuyệt đối đừng bỏ mặc chờ tự lên sóng.\n"
                "- Phản xạ phút vàng: dùng máy khác hoặc Wi-Fi kiểm tra tài khoản, gọi ngay số chính thức in mặt sau thẻ để khóa ngân hàng khẩn cấp, báo nhà mạng khóa SIM và trình báo cơ quan công an gần nhất nếu có giao dịch trái phép.\n"
                "- Phòng thủ từ trước: cài hạn mức chuyển khoản vừa đủ dùng hằng ngày, bật nhận thông báo biến động qua ứng dụng và email (không chỉ phụ thuộc SMS), hạn chế đăng công khai ảnh chân dung chính diện rõ nét kèm giấy tờ tùy thân.\n\n"
                "👉 Chia sẻ ngay cho người thân và bạn bè để không ai chủ quan trước một cú mất sóng bất thường! "
                "Khi bình luận, vui lòng không đăng tên thật, tên nhà mạng, tên ngân hàng, số điện thoại hay số tài khoản; cảnh giác với mọi lời mời 'hỗ trợ lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Ai cũng nghĩ 'mình không bấm link lạ, không đọc OTP, không quét mặt thì sao mất tiền được' — nhưng đừng bao giờ bỏ qua khoảnh khắc SIM đột ngột mất sóng (Không có dịch vụ) giữa lúc máy người kế bên vẫn đầy vạch! "
                "(1) Phút vàng cần làm ngay: lấy điện thoại khác (hoặc Wi-Fi) kiểm tra ứng dụng ngân hàng → gọi ngay số tổng đài chính thức in mặt sau thẻ để tạm khóa tài khoản/thẻ → báo ngay nhà mạng kiểm tra và khóa SIM → có giao dịch lạ thì lưu bằng chứng trình báo cơ quan công an gần nhất. "
                "(2) Phòng thủ từ trước: đặt hạn mức chuyển khoản vừa đủ dùng hằng ngày, bật thông báo biến động qua ứng dụng & email (tránh mù thông tin khi mất SIM), và hạn chế đăng công khai ảnh chân dung chính diện rõ nét kèm thông tin cá nhân! "
                "(Lưu ý: không để lại tên thật, tên nhà mạng/ngân hàng, SĐT hay STK dưới bình luận, và tuyệt đối không tin bất kỳ dịch vụ 'hỗ trợ lấy lại tiền' nào trên mạng nhé!)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#canhgiac"],
            "tags": [
                "chiếm quyền SIM mất sóng bay tiền",
                "không đọc OTP vẫn mất tiền",
                "vượt sinh trắc học khuôn mặt",
                "SIM bỗng mất sóng không có dịch vụ",
                "đổi SIM trắng hứng OTP",
                "tèo cảnh giác",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s4_reveal_at + 0.15),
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
