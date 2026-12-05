# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP22` (`HinhTrenMangDungVoiLamAn` · V5).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V5: Không dạy đời đạo đức; 3 tuyến nghề thực tế — Tùng tiệm bánh mì in hình ngôi sao lên bảng hiệu, tiệm tóc dán ảnh mạng, Bé Na thợ may dùng AI chỉnh màu mẫu thiết kế về may bán; cơ chế lập vi bằng âm thầm NĐ 08/2020 + phạt kép NĐ 87/2026 & NĐ 341/2025 + ranh giới hình sự Điều 225 BLHS + bồi thường dân sự riêng).
  - 5 voice độc lập tách biệt 100% (`Puck` Tùng · `Orus` Anh Hai · `Leda` Bé Na · `Kore` Chị Ba · `Charon` Người Bóc Trần).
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
        "l1": 4.20,
        "l2": 4.20,
        "l3": 3.60,
        "l4": 5.80,
        "l5": 4.30,
        "l6": 5.40,
        "l7": 5.30,
        "l8a": 5.80,
        "l8b": 6.20,
        "l9": 6.00,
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
        "s1_tung_eye": [0.380, 0.340, 0.600, 0.420],
        "s1_tung_mouth": [0.420, 0.435, 0.570, 0.505],
        "s1_sign_circle": [0.120, 0.080, 0.880, 0.270],
        "s2_anhhai_eye": [0.220, 0.360, 0.420, 0.435],
        "s2_anhhai_mouth": [0.250, 0.445, 0.390, 0.510],
        "s2_tung_eye": [0.580, 0.370, 0.780, 0.445],
        "s2_tung_mouth": [0.610, 0.455, 0.750, 0.520],
        "s3_bot_bena_eye": [0.380, 0.250, 0.600, 0.345],
        "s3_bot_bena_mouth": [0.420, 0.365, 0.570, 0.450],
        "s3_bot_screen_circle": [0.150, 0.620, 0.560, 0.880],
        "s4a_sign_circle": [0.220, 0.140, 0.780, 0.440],
        "s4b_tung_eye": [0.380, 0.270, 0.610, 0.355],
        "s4b_tung_mouth": [0.420, 0.370, 0.575, 0.445],
        "s5_phone_circle": [0.620, 0.680, 0.890, 0.830],
        "s6_chiba_eye": [0.140, 0.340, 0.340, 0.415],
        "s6_chiba_mouth": [0.175, 0.430, 0.315, 0.495],
        "s6_tung_eye": [0.410, 0.350, 0.590, 0.425],
        "s6_bena_eye": [0.660, 0.355, 0.860, 0.430],
        "s6_bena_mouth": [0.690, 0.440, 0.835, 0.505],
        "s7_chiba_eye": [0.360, 0.310, 0.620, 0.400],
        "s7_chiba_mouth": [0.410, 0.420, 0.580, 0.500],
        "s7_dossier_highlight": [0.140, 0.750, 0.860, 0.795],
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

    # Scene 1: HOOK — Bảng hiệu ngôi sao & hồ sơ vi bằng ("Gì phạt 40 triệu?! Gỡ bảng xóa bài là huề?!")
    s1_start = 0.0
    l1_start = 0.42
    s1_end = r2(l1_start + durs["l1"] + 0.48)

    # Scene 2: Hồi tưởng khai trương gọn (2.5D #1 · l2 Anh Hai, l3 Tùng)
    s2_start = s1_end
    l2_start = r2(s2_start + 0.36)
    l3_start = r2(l2_start + durs["l2"] + 0.28)
    s2_end = r2(l3_start + durs["l3"] + 0.42)

    # Scene 3: Split-screen trên–dưới — Tiệm tóc dán ảnh mạng & Bé Na thợ may dùng AI chỉnh màu mẫu đem bán (l4 Bé Na)
    s3_start = s2_end
    l4_start = r2(s3_start + 0.36)
    s3_circle_at = r2(l4_start + max(1.60, durs["l4"] * 0.45))
    s3_end = r2(l4_start + durs["l4"] + 0.48)

    # Scene 4a: CẢNH CÂM (~2.6s · 0 thoại) — Thừa phát lại thường phục âm thầm chụp bảng hiệu lập vi bằng
    s4a_start = s3_end
    s4a_snap1_at = r2(s4a_start + 0.55)
    s4a_reveal_at = r2(s4a_start + 1.35)
    s4a_circle_at = r2(s4a_start + 0.70)
    s4a_end = r2(s4a_start + 2.60)

    # Scene 4b: Tùng bàng hoàng nhận tập hồ sơ vi bằng & máy báo gỡ bài đỏ (l5 Tùng · 4-state mouth_sync #1)
    s4b_start = s4a_end
    l5_start = r2(s4b_start + 0.38)
    s4b_reveal_at = r2(s4b_start + 0.28)
    s4b_end = r2(l5_start + durs["l5"] + 0.48)

    # Scene 5: CẢNH CÂM ĐIỆN ẢNH (2.6s · 0 thoại · film_burn) — Cận tập hồ sơ vi bằng & chồng túi giấy bỏ không
    s5_start = s4b_end
    s5_reveal_at = r2(s5_start + 1.15)
    s5_circle_at = r2(s5_reveal_at + 0.16)
    s5_end = r2(s5_start + 2.60)

    # Scene 6: 2.5D #2 — Chị Ba chặn tay Tùng xóa bài (phạt 20–40tr) & Bé Na cãi chuyện nhờ AI chỉnh màu (l6 Chị Ba, l7 Bé Na)
    s6_start = s5_end
    l6_start = r2(s6_start + 0.36)
    l7_start = r2(l6_start + durs["l6"] + 0.30)
    s6_end = r2(l7_start + durs["l7"] + 0.45)

    # Scene 7: CAO TRÀO PHÁP LÝ 2026 — Cận trung Chị Ba thách mở luật + NĐ 341 + hình sự Đ225 BLHS (l8a, l8b · 4-state mouth_sync #2)
    s7_start = s6_end
    l8a_start = r2(s7_start + 0.35)
    l8b_start = r2(l8a_start + durs["l8a"] + 0.28)
    s7_reveal_at = r2(l8b_start + 0.25)
    s7_hl_at = r2(l8b_start + 0.45)
    s7_end = r2(l8b_start + durs["l8b"] + 0.52)

    # Scene 8: Bóc trần 1 câu duy nhất (l9 Người Bóc Trần)
    s8_start = s7_end
    l9_start = r2(s8_start + 0.38)
    s8_reveal_at = r2(l9_start + max(0.85, durs["l9"] * 0.25))
    s8_circle_at = r2(s8_reveal_at + 0.32)
    s8_hl_at = r2(l9_start + max(2.20, durs["l9"] * 0.56))
    s8_end = r2(l9_start + durs["l9"] + 0.52)

    # Scene 9: Thẻ NHỚ KỸ (5.0s không thoại trên nền sáng dịu tự làm sáng hôm sau)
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
        "episode_id": "EP22",
        "slug": "HinhTrenMangDungVoiLamAn",
        "title": "Thấy hình trên mạng, đừng vội lấy làm ăn: Lập vi bằng, dùng AI sửa mẫu vẫn dính luật & NĐ 341!",
        "version": "v5-level3-teo-canh-giac-real-tts" if has_real_tts else "v5-level3-teo-canh-giac-draft",
        "scam_family": "VAR-IP-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "LẤY HÌNH MẠNG LÀM ĂN: XÓA LÀ XONG?",
            "title": "Lập vi bằng xong, gỡ bảng hiệu cũng đã muộn!",
            "start": 0.25,
            "end": r2(min(4.70, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_go_bang_hieu_vi_bang",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook mặt tiền tiệm bánh mì nhỏ: Tùng tái mét cầm tập hồ sơ vi bằng ước lệ, vội kéo gỡ bảng hiệu in hình ngôi sao hư cấu + animated_counter 40tr + red_circle_draw + screen_glow đỏ + Living-Char Tùng",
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
                        "times": blink_times(s1_start, s1_end, 1.05, 2.8),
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
                        "count_dur": 1.9,
                        "from_val": 0,
                        "to_val": 40000000,
                        "fmt": "vnd",
                        "label": "NĐ 87/2026 · DÙNG HÌNH KHÔNG PHÉP",
                        "pos": [0.50, 0.255],
                        "style": "danger",
                        "easing": "ease_out",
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
                "id": "s2_hoi_tuong_khai_truong_chu_quan",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng khai trương: hậu cảnh bảng hiệu vàng–đỏ hình ngôi sao hư cấu (Rack Focus), tiền cảnh Anh Hai nhắc coi chừng dính luật, Tùng cười khẩy chủ quan + Breathing + Head Micro-Tilt + Living-Char Anh Hai & Tùng",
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
                            "tilt_speaker": "anh_hai",
                            "tilt_line_ids": ["l2"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_anhhai_blink.jpg",
                        "region": rois["s2_anhhai_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.1, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_hai",
                        "line_ids": ["l2"],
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
                        "type": "eye_blink",
                        "image": "assets/s2_tung_blink.jpg",
                        "region": rois["s2_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.8, 2.9),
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
                        "strength": 0.20,
                        "vignette": 0.12,
                        "grain": 0.004,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_split_tiem_toc_va_be_na_tho_may_ai",
                "image": "assets/s3_bot.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên tiệm tóc kế bên dán kín kính ảnh mẫu trên mạng + Panel dưới Bé Na thợ may (Hệ A2 + thước dây vàng) tải mẫu thiết kế nhờ AI sửa màu chút rồi may bán + Living-Char Bé Na + red_circle_draw + typing_indicator",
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
                            "crop_y": 0.50,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.07, 1.02],
                                "focus": [[0.50, 0.48], [0.50, 0.52]],
                            },
                            "detail_fx": [],
                        },
                        {
                            "image": "assets/s3_bot.jpg",
                            "speaker": "be_na",
                            "line_ids": ["l4"],
                            "label": "",
                            "label_rgb": [255, 210, 225],
                            "waveform": False,
                            "crop_x": 0.5,
                            "crop_y": 0.48,
                            "motion": {
                                "preset": "slow_push_in",
                                "scale": [1.02, 1.07],
                                "focus": [[0.50, 0.48], [0.50, 0.45]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s3_bot_bena_blink.jpg",
                                    "region": rois["s3_bot_bena_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s3_start, s3_end, 1.2, 2.9),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "be_na",
                                    "line_ids": ["l4"],
                                    "region": rois["s3_bot_bena_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s3_bot_bena_mouth_closed.jpg",
                                    "mid_image": "assets/s3_bot.jpg",
                                    "open_image": "assets/s3_bot_bena_mouth_open.jpg",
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
                        "type": "red_circle_draw",
                        "region": rois["s3_bot_screen_circle"],
                        "at": s3_circle_at,
                        "dur": 0.48,
                        "end": r2(s3_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "typing_indicator",
                        "start": r2(s3_start + 0.40),
                        "end": r2(s3_circle_at + 0.15),
                        "pos": [0.24, 0.56],
                        "side": "left",
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s4a_cam_thua_phat_lai_chup_vi_bang",
                "image": "assets/s4a.jpg",
                "start": s4a_start,
                "end": s4a_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Cảnh câm 2.6s lạnh gáy: hai người thường phục công sở sau vai giơ máy âm thầm chụp bảng hiệu ngôi sao lập vi bằng + detail_reveal chớp flash + red_circle_draw khung ngắm",
                "motion": {
                    "preset": "pan_left",
                    "scale": [1.05, 1.06],
                    "focus": [[0.53, 0.48], [0.47, 0.47]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4a_reveal.jpg",
                        "at": s4a_reveal_at,
                        "dur": 0.22,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s4a_sign_circle"],
                        "at": s4a_circle_at,
                        "dur": 0.45,
                        "end": r2(s4a_end - 0.10),
                        "style": "box",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.26,
                        "vignette": 0.22,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s4b_tung_bang_hoang_nhan_vi_bang",
                "image": "assets/s4b.jpg",
                "start": s4b_start,
                "end": s4b_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Tùng tái mặt bàng hoàng tại quầy khi tập hồ sơ vi bằng đặt xuống & máy báo gỡ bài đỏ + 4-state mouth_sync Tùng #1 + detail_reveal + chromatic_pulse + shakes",
                "motion": {
                    "preset": "subtle_push_right",
                    "scale": [1.02, 1.08],
                    "focus": [[0.48, 0.48], [0.51, 0.46]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s4b_reveal.jpg",
                        "at": s4b_reveal_at,
                        "dur": 0.24,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s4b_tung_blink.jpg",
                        "region": rois["s4b_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4b_start, s4b_end, 1.15, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l5"],
                        "region": rois["s4b_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4b.jpg",
                        "mid_image": "assets/s4b_tung_mouth_mid.jpg",
                        "open_image": "assets/s4b_tung_mouth_open.jpg",
                        "round_image": "assets/s4b_tung_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.64,
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s4b_reveal_at,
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
                "shakes": [{"at": s4b_reveal_at, "amp": 14}],
                "transition_in": {"type": "whip_pan_right", "dur": 0.24},
            },
            {
                "id": "s5_cam_ho_so_vi_bang_dong_tui_giay",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "aftermath",
                "motion_level": "C",
                "motion_intent": "Cảnh câm 2.6s (film_burn): cận hồ sơ vi bằng ước lệ tối giản bên đống túi giấy/tờ rơi bỏ không + detail_reveal màn hình khóa bài đỏ + red_circle_draw + light_sweep chiều tà",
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
                        "dur": 0.34,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s5_phone_circle"],
                        "at": s5_circle_at,
                        "dur": 0.44,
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
                        "strength": 0.28,
                        "vignette": 0.22,
                        "grain": 0.008,
                    },
                ],
                "transition_in": {"type": "film_burn", "dur": 0.38},
            },
            {
                "id": "s6_chi_ba_chan_tay_be_na_cai_ai",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 chiều muộn trong tiệm: hậu cảnh bảng hiệu cũ đã tháo dựa tường (Rack Focus), tiền cảnh Chị Ba chặn tay Tùng định xóa bài (phạt 20–40tr) & Bé Na ôm váy cãi chuyện nhờ AI chỉnh màu + Breathing + Head Micro-Tilt + Living-Char Chị Ba, Bé Na, Tùng",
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
                    "focus": [0.48, 0.48],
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
                            "head_pivot": [0.30, 0.72],
                            "tilt_speaker": "chi_ba",
                            "tilt_line_ids": ["l6"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_chiba_blink.jpg",
                        "region": rois["s6_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.2, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l6"],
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
                        "type": "eye_blink",
                        "image": "assets/s6_tung_blink.jpg",
                        "region": rois["s6_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 2.0, 3.2),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_bena_blink.jpg",
                        "region": rois["s6_bena_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.6, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "be_na",
                        "line_ids": ["l7"],
                        "region": rois["s6_bena_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_bena_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_bena_mouth_open.jpg",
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
                "id": "s7_chi_ba_can_trung_thach_mo_luat_nd341",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cao trào pháp lý 2026: Cận trung Chị Ba thách mở luật + bản quyền tự có + nhờ AI sửa vẫn dính + NĐ 341 phạt tới 50tr & hình sự Đ225 BLHS + 4-state mouth_sync Chị Ba #2 + animated_counter + detail_reveal + highlighter_sweep",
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
                        "times": blink_times(s7_start, s7_end, 1.3, 3.0),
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
                        "type": "animated_counter",
                        "start": r2(l8b_start - 0.10),
                        "end": r2(s7_end - 0.15),
                        "count_dur": 2.0,
                        "from_val": 20000000,
                        "to_val": 50000000,
                        "fmt": "vnd",
                        "label": "NĐ 341/2025 · Đ225 BLHS",
                        "pos": [0.50, 0.195],
                        "style": "danger",
                        "easing": "ease_out",
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s7_dossier_highlight"],
                        "at": s7_hl_at,
                        "dur": 0.50,
                        "end": r2(s7_end - 0.15),
                        "color": [238, 65, 65],
                        "opacity": 0.36,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.18,
                        "vignette": 0.16,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s8_boc_tran_ranh_gioi_ban_quyen",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi cụm tài sản sáng tạo (chân dung/ảnh/mẫu AI/nhạc/video) qua ống kính vi bằng tới ổ khóa đỏ & cán cân pháp lý vs khiên xanh ngọc bóng đèn ý tưởng + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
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
                "motion_intent": "Nền sáng dịu sáng hôm sau (bảng gỗ tự vẽ, Tùng tự chụp bánh mì & Bé Na tự phác thảo mẫu) hiển thị Thẻ NHỚ KỸ pháp lý 2026 (5.0s, không thoại, không rung)",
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
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "speaker_label": "Tùng – chủ tiệm bánh mì nhỏ đầu hẻm (~24 tuổi)",
                "start": l1_start,
                "window": r2(s1_end - l1_start - 0.05),
                "text": "Gì phạt bốn chục triệu?! Em gỡ bảng hiệu, xóa bài là huề chứ gì?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc trẻ sáng tự nhiên; đang hốt hoảng, bực dọc và cãi lại vội vàng khi cầm tập hồ sơ trên tay.",
            },
            {
                "id": "l2",
                "speaker": "anh_hai",
                "af": "default",
                "label_short": "ANH HAI",
                "speaker_label": "Anh Hai – người anh tỉnh táo 35 tuổi",
                "start": l2_start,
                "window": r2(l3_start - l2_start - 0.05),
                "text": "Lấy hình người nổi tiếng in bảng hiệu không phép, coi chừng dính luật đó!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, thẳng tính, điềm tĩnh, trầm chắc; nhắc nhở chân thành và nghiêm túc với đàn em.",
            },
            {
                "id": "l3",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l3_start,
                "window": r2(s2_end - l3_start - 0.05),
                "text": "Tiệm trong hẻm ai rảnh kiện! Có ai nói thì em gỡ liền!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, giữ cố định cùng âm sắc trẻ sáng như trước; cười xòa chủ quan, coi nhẹ mọi chuyện.",
            },
            {
                "id": "l4",
                "speaker": "be_na",
                "af": "default",
                "label_short": "BÉ NA",
                "speaker_label": "Bé Na – thợ may nhỏ bán đồ online (22 tuổi)",
                "start": l4_start,
                "window": r2(s3_end - l4_start - 0.05),
                "text": "Tiệm tóc còn lấy ảnh mạng! Em tải mẫu người ta, nhờ AI sửa màu chút rồi may bán cho lẹ!",
                "style": "Giọng cô gái trẻ miền Nam Sài Gòn 22 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, nhanh nhẹn, hồn nhiên và hào hứng khoe mẹo làm nhanh đỡ tốn công.",
            },
            {
                "id": "l5",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "start": l5_start,
                "window": r2(s4b_end - l5_start - 0.05),
                "text": "Không nhắc tiếng nào, họ chụp bảng hiệu lập vi bằng gửi đơn thẳng luôn?!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 24 tuổi, giữ cố định cùng âm sắc trẻ sáng; bàng hoàng, choáng váng và sợ hãi khi nhìn tập hồ sơ vi bằng trên quầy.",
            },
            {
                "id": "l6",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – người chị sắc bén, thực tế 35 tuổi",
                "start": l6_start,
                "window": r2(l7_start - l6_start - 0.05),
                "text": "Lập vi bằng rồi, xóa cũng muộn! Dùng hình quảng cáo không phép phạt hai tới bốn chục triệu!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc rõ chữ, dứt khoát, tỉnh táo và chắc nịch; không la hét, nói thẳng vào sự thật pháp lý.",
            },
            {
                "id": "l7",
                "speaker": "be_na",
                "af": "default",
                "label_short": "BÉ NA",
                "start": l7_start,
                "window": r2(s6_end - l7_start - 0.05),
                "text": "Ủa, mẫu em lấy trên mạng còn nhờ AI chỉnh lại màu rồi mà, đâu có chép y chang?!",
                "style": "Giọng cô gái trẻ miền Nam Sài Gòn 22 tuổi, giữ cố định đúng âm sắc trẻ trong như câu trước; giật mình ngỡ ngàng và cãi lại vì tưởng nhờ AI chỉnh màu là không vi phạm.",
            },
            {
                "id": "l8a",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l8a_start,
                "window": r2(l8b_start - l8a_start - 0.05),
                "text": "Không tin mở luật ra đọc đi! Bản quyền tự có, không cần đăng ký, nhờ AI sửa lại vẫn dính!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc rõ chữ như câu trước; dứt khoát, đanh thép và cực kỳ chắc nịch như đang chặn đứng sự hoài nghi của người nghe.",
            },
            {
                "id": "l8b",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l8b_start,
                "window": r2(s7_end - l8b_start - 0.05),
                "text": "Nghị định ba bốn mốt phạt tới năm chục triệu, bán quy mô lớn còn dính hình sự, chưa tính bồi thường!",
                "subtitle": [
                    "Nghị định 341 phạt tới 50 triệu,",
                    "bán quy mô lớn còn dính hình sự,",
                    "chưa tính bồi thường!",
                ],
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc rõ chữ, chắc nịch và nghiêm nghị; nhấn mạnh từng con số và cụm dính hình sự, chưa tính bồi thường.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l9_start,
                "window": r2(s8_end - l9_start - 0.05),
                "text": "Học ý tưởng được, lấy hình, mẫu, video bán hàng là dính luật: chưa rõ quyền dùng thì hỏi hoặc tự làm!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và thực tế; nhấn rõ học ý tưởng được và chưa rõ quyền dùng thì hỏi hoặc tự làm.",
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
                "Lập vi bằng khóa chứng cứ trước khi gửi đơn (NĐ 08/2020): chụp bảng hiệu, mẫu hàng, bài bán online xong thì gỡ muộn cũng không huề",
                "Bản quyền tự có từ lúc tạo ra, không cần đăng ký (Khoản 1 Điều 6 Luật SHTT) — dùng AI sửa màu, chỉnh nét mẫu thiết kế vẫn vi phạm",
                "Phạt 20–40 triệu dùng hình quảng cáo không phép (NĐ 87/2026), tới 50 triệu theo NĐ 341/2025 (tổ chức gấp đôi), quy mô lớn bị hình sự (Điều 225 BLHS) và bồi thường riêng",
            ],
            "action": "Học ý tưởng, cách làm chung thì được — nhưng chưa rõ quyền dùng thì hỏi người có chuyên môn, xin phép trước hoặc tự thiết kế, tự chụp/tự quay, dùng nguồn có giấy phép thương mại!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo rủi ro pháp lý về bản quyền và quyền hình ảnh.",
                "Nhân vật, tiệm quán và tình tiết đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, cơ sở kinh doanh cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "street", "start": s1_start, "end": s4b_start, "gain_db": -8.0},
                {"preset": "room_tone", "start": s4b_start, "end": s9_start, "gain_db": -8.0},
                {"preset": "street", "start": s9_start, "end": s10_start, "gain_db": -9.0},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.30, "dur": 0.78, "gain_db": 0.3},
                {"preset": "counter_tick", "at": 0.50, "gain_db": -2.0},
                {"preset": "click", "at": r2(s2_start + 0.30), "gain_db": -1.2},
                # s3: tiệm tóc & Bé Na bấm AI
                {"preset": "typing", "at": r2(s3_start + 0.45), "dur": 0.75, "gain_db": -1.8},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.46, "gain_db": 0.4},
                # s4a: Thừa phát lại âm thầm bấm máy chụp bảng hiệu
                {"preset": "click", "at": s4a_snap1_at, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s4a_circle_at, "dur": 0.44, "gain_db": 0.5},
                {"preset": "click", "at": s4a_reveal_at, "gain_db": 0.9},
                {"preset": "low_accent", "at": r2(s4a_reveal_at + 0.15), "dur": 0.80, "gain_db": 0.4},
                # s4b: Hồ sơ đặt lên quầy & cảnh báo đỏ
                {"preset": "door_knock", "at": r2(s4b_start + 0.12), "gain_db": 0.2},
                {"preset": "notification", "at": s4b_reveal_at, "gain_db": 0.4},
                {"preset": "impact", "at": r2(s4b_reveal_at + 0.06), "dur": 0.78, "gain_db": 1.1},
                # s5: Cảnh câm cận hồ sơ vi bằng
                {"preset": "notification", "at": s5_reveal_at, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s5_circle_at, "dur": 0.44, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(s5_reveal_at + 0.12), "dur": 0.80, "gain_db": 0.4},
                # s6: Chị Ba chặn tay
                {"preset": "low_accent", "at": r2(s6_start + 0.25), "dur": 0.78, "gain_db": 0.1},
                # s7: Chốt NĐ 341 + Đ225 BLHS
                {"preset": "low_accent", "at": l8a_start, "dur": 0.78, "gain_db": 0.2},
                {"preset": "counter_tick", "at": r2(l8b_start + 0.10), "gain_db": -1.5},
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
                {"preset": "suspense_pulse", "start": s3_start, "end": s4b_start, "gain_db": -0.7},
                {"preset": "action_climax", "start": s4b_start, "end": s5_start, "gain_db": -0.8},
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
                "Tải mẫu về nhờ AI sửa màu đem may bán: Vẫn dính luật, quy mô lớn bị hình sự! #shorts #tèocảnhgiác",
                "Lấy hình mạng in bảng hiệu: Xóa bài, gỡ bảng vẫn phạt 40 triệu! #shorts #tèocảnhgiác",
                "Chưa kịp gỡ bảng đã dính vi bằng: Nghị định 341 phạt tới 50 triệu! #shorts #cảnhgiác",
            ],
            "description": (
                "Lấy hình người nổi tiếng in bảng hiệu bánh mì, lấy ảnh tiệm tóc trên mạng quảng cáo, hay tải mẫu thiết kế về nhờ AI sửa màu chút xíu rồi may bán — "
                "đừng tưởng 'tiệm nhỏ ai kiện, nhờ AI chỉnh lại rồi đâu có chép y chang'!\n\n"
                "Thực tế pháp luật xử lý rất gắt: chủ hình ảnh và tác giả có thể thuê Thừa phát lại âm thầm lập vi bằng chụp bảng hiệu, sản phẩm và bài đăng bán hàng "
                "trước khi gửi đơn — lúc nhận giấy mới chạy đi gỡ bảng, xóa bài cũng đã muộn. Thậm chí tại Việt Nam đã có vụ dùng AI sao chép, chỉnh sửa mẫu thiết kế "
                "thời trang để bán quy mô thương mại bị truy tố hình sự về tội xâm phạm quyền tác giả.\n\n"
                "3 điều pháp lý thực tế 2026 người mở quán, tiệm may và bán hàng online phải nắm:\n"
                "- Quyền tác giả tự động phát sinh từ lúc tạo ra (Khoản 1 Điều 6 Luật Sở hữu trí tuệ — không cần đăng ký hay đóng dấu) cho ảnh, mẫu thiết kế, bài viết, nhạc, video và phần mềm; dùng AI chỉnh nhẹ màu sắc/đường nét vẫn có thể vi phạm.\n"
                "- Phạt hành chính 20–40 triệu đồng với cá nhân dùng hình ảnh cá nhân quảng cáo không phép (Nghị định 87/2026/NĐ-CP), 5–50 triệu đồng khi sao chép và 30–50 triệu đồng khi đăng lại trái phép trên mạng (Nghị định 341/2025/NĐ-CP; tổ chức gấp đôi), buộc tiêu hủy tang vật và nộp lại lợi bất hợp pháp.\n"
                "- Bán quy mô thương mại lớn có thể bị truy cứu trách nhiệm hình sự theo Điều 225 Bộ luật Hình sự, chưa tính bồi thường dân sự riêng.\n\n"
                "Gửi ngay cho bạn bè đang mở quán, làm tiệm may, tiệm tóc hoặc bán hàng online để đừng tiếc chút công tự làm mà vướng rắc rối pháp lý lớn! "
                "(Lưu ý: không bình luận tên thật, tên quán, SĐT hay thông tin cá nhân của bất kỳ ai.)"
            ),
            "pinned_comment": (
                "📌 Đừng tưởng 'dùng AI chỉnh lại màu, sửa chút nét là thoát bản quyền' hay 'bị nhắc thì gỡ bảng xóa bài là huề'! "
                "Thực tế pháp luật hiện hành 2026 đã xử lý rất mạnh tay cả hành chính lẫn hình sự: "
                "(1) Lập vi bằng khóa chứng cứ trước khi bạn kịp gỡ (Nghị định 08/2020/NĐ-CP): Thừa phát lại chụp bảng hiệu, mẫu hàng, màn hình bài đăng là đủ căn cứ; "
                "(2) Bản quyền tự có từ lúc tạo ra, không cần đăng ký hay đóng dấu (Khoản 1 Điều 6 Luật SHTT); "
                "phạt hành chính 20–40 triệu dùng hình cá nhân quảng cáo không phép (NĐ 87/2026/NĐ-CP), 5–50 triệu sao chép mẫu/tác phẩm và 30–50 triệu đăng lại trên mạng (NĐ 341/2025/NĐ-CP hiệu lực 15/02/2026; tổ chức gấp đôi) + tiêu hủy hàng vi phạm & nộp lại lợi nhuận; "
                "(3) Bán quy mô thương mại lớn có thể bị truy tố hình sự theo Điều 225 Bộ luật Hình sự và bồi thường dân sự riêng (Điều 32 BLDS 2015 & Điều 202 Luật SHTT). "
                "Học ý tưởng thì được, nhưng chưa rõ quyền dùng thì hỏi người có chuyên môn, xin phép hoặc tự thiết kế, tự chụp/tự quay cho chắc ăn! "
                "(Lưu ý: không nêu tên quán, tên cá nhân hay vụ việc cụ thể dưới phần bình luận nhé.)"
            ),
            "hashtags": ["#tèocảnhgiác", "#cảnhgiác", "#bảnquyền"],
            "tags": [
                "thấy hình trên mạng đừng vội lấy làm ăn",
                "vi phạm bản quyền bảng hiệu",
                "dùng AI sao chép mẫu thiết kế",
                "nghị định 341 bản quyền",
                "lập vi bằng quảng cáo không phép",
                "tèo cảnh giác",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s4b_reveal_at + 0.15),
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
