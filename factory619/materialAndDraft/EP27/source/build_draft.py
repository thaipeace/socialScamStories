# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP27` (`BayThuHoiHoanTien` · V3).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V3: Hư cấu hóa 100%, biến thể mua hàng online 2026: giọng CSKH giả cực kỳ lịch sự đọc đúng tên/món máy sấy/giờ giao, xin lỗi lỗi dây nguồn & làm phiếu hoàn tiền để hạ phòng vệ → kéo ra kênh bảo hành bên ngoài gửi link/QR lấy tài khoản + OTP rút sạch 45 triệu → cao trào sụp đổ bật khóc của Chị Ba bên Chị Tư (`s5b`) → Chị Ba mở ứng dụng kiểm chứng đơn bình thường & Anh Ba khóa thẻ lưu tin nhắn báo công an → Kết mở Vũ trụ Cô Lành ↔ Chị Hai về dòng tiền mùa mua sắm).
  - 8 nhân vật = 8 voice độc lập 100% (`Orus` Anh Ba · `Sulafat` Chị Ba · `Zephyr` Chị Tư · `Aoede` CSKH giả · `Achird` Kẻ phòng tối · `Charon` Người Bóc Trần · `Despina` Cô Lành · `Kore` Chị Hai).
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
        "l1a": 3.40,
        "l1b": 3.80,
        "l2a": 6.08,
        "l2b": 2.90,
        "l2c": 3.10,
        "l3": 4.58,
        "l4a": 3.10,
        "l4b": 3.00,
        "l4c": 4.80,
        "l4d": 2.60,
        "l5a": 3.80,
        "l5b": 4.60,
        "l6": 6.18,
        "l7": 5.62,
        "l8": 1.85,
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
        "s1_chiba_eye": [0.285, 0.398, 0.402, 0.432],
        "s1_chiba_mouth": [0.320, 0.438, 0.392, 0.468],
        "s1_anhba_eye": [0.558, 0.365, 0.678, 0.400],
        "s1_anhba_mouth": [0.600, 0.414, 0.674, 0.446],
        "s1_phone_circle": [0.425, 0.505, 0.560, 0.585],
        "s2_chitu_eye": [0.275, 0.418, 0.388, 0.448],
        "s2_chitu_mouth": [0.298, 0.458, 0.370, 0.488],
        "s2_chiba_eye": [0.598, 0.436, 0.708, 0.468],
        "s2_chiba_mouth": [0.620, 0.480, 0.696, 0.510],
        "s3_chiba_eye": [0.423, 0.363, 0.608, 0.403],
        "s3_phone_circle": [0.635, 0.500, 0.885, 0.658],
        "s4_top_chiba_eye": [0.500, 0.305, 0.675, 0.362],
        "s4_top_chiba_mouth": [0.542, 0.410, 0.650, 0.462],
        "s4_bot_otp_circle": [0.275, 0.585, 0.735, 0.680],
        "s5b_chitu_eye": [0.252, 0.412, 0.380, 0.446],
        "s5b_chitu_mouth": [0.282, 0.458, 0.362, 0.492],
        "s5b_chiba_eye": [0.592, 0.434, 0.718, 0.470],
        "s5b_chiba_mouth": [0.622, 0.478, 0.706, 0.514],
        "s6_chiba_eye": [0.282, 0.400, 0.396, 0.432],
        "s6_chiba_mouth": [0.304, 0.446, 0.372, 0.480],
        "s6_anhba_eye": [0.575, 0.368, 0.688, 0.402],
        "s6_anhba_mouth": [0.608, 0.415, 0.680, 0.454],
        "s6_order_highlight": [0.415, 0.502, 0.552, 0.586],
        "s7_trap_circle": [0.175, 0.100, 0.825, 0.455],
        "s7_shield_highlight": [0.365, 0.745, 0.635, 0.895],
        "s9_colanh_eye": [0.338, 0.308, 0.462, 0.340],
        "s9_colanh_mouth": [0.368, 0.368, 0.444, 0.398],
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

    # Scene 1: HOOK — Phòng khách chiều tối: Anh Ba sững người thấy mất 45tr, Chị Ba kể hãng gọi thu hồi máy sấy lỗi mất trắng
    s1_start = 0.0
    l1a_start = 0.30
    l1b_start = r2(l1a_start + durs["l1a"] + 0.16)
    s1_circle_at = r2(l1b_start + 0.32)
    s1_end = r2(l1b_start + durs["l1b"] + 0.30)

    # Scene 2: Hồi tưởng 1 (2.5D #1) — Cuộc gọi hãng cực kỳ lịch sự xin lỗi lỗi dây nguồn & làm phiếu hoàn tiền
    s2_start = s1_end
    l2a_start = r2(s2_start + 0.30)
    l2b_start = r2(l2a_start + durs["l2a"] + 0.16)
    l2c_start = r2(l2b_start + durs["l2b"] + 0.16)
    s2_end = r2(l2c_start + durs["l2c"] + 0.28)

    # Scene 3: Mời kết bạn bên bảo hành gửi mã thu hồi hoàn tiền về thẻ + 1.50s nhịp câm detail_reveal link/QR viền đỏ
    s3_start = s2_end
    l3_start = r2(s3_start + 0.28)
    s3_reveal_at = r2(l3_start + durs["l3"] + 0.08)
    s3_circle_at = r2(s3_reveal_at + 0.26)
    s3_end = r2(s3_reveal_at + 1.50)

    # Scene 4: Split-screen trên–dưới — Chị Ba bấm link nhập tài khoản & OTP ↔ Phòng tối gom sạch rút trong tích tắc
    s4_start = s3_end
    l4a_start = r2(s4_start + 0.28)
    l4b_start = r2(l4a_start + durs["l4a"] + 0.16)
    s4_circle_at = r2(l4b_start + 0.40)
    s4_end = r2(l4b_start + durs["l4b"] + 0.32)

    # Scene 5a: Cảnh câm điện ảnh (1.90s không thoại · film_burn) — 2 tiếng bank_ting trừ 45 triệu & chặn số
    s5a_start = s4_end
    s5a_reveal_at = r2(s5a_start + 0.62)
    s5a_end = r2(s5a_start + 1.90)

    # Scene 5b: CAO TRÀO SỤP ĐỔ CỦA NGƯỜI BỊ HẠI (zoom_punch) — Chị Ba bật khóc tái mặt run rẩy ôm ngực & Chị Tư hoảng hốt giục gọi anh Ba khóa thẻ
    s5b_start = s5a_end
    s5b_shock_at = r2(s5b_start + 0.08)
    l4c_start = r2(s5b_start + 0.24)
    l4d_start = r2(l4c_start + durs["l4c"] + 0.18)
    s5b_end = r2(l4d_start + durs["l4d"] + 0.42)

    # Scene 6: Hiện tại (2.5D #2) — Chị Ba mở ứng dụng kiểm chứng đơn bình thường & Anh Ba khóa thẻ, lưu tin nhắn báo công an
    s6_start = s5b_end
    l5a_start = r2(s6_start + 0.28)
    s6_reveal_at = r2(l5a_start + max(0.85, durs["l5a"] * 0.40))
    l5b_start = r2(l5a_start + durs["l5a"] + 0.18)
    s6_end = r2(l5b_start + durs["l5b"] + 0.30)

    # Scene 7: Bóc trần 1 câu duy nhất (l6 Người Bóc Trần)
    s7_start = s6_end
    l6_start = r2(s7_start + 0.30)
    s7_reveal_at = r2(l6_start + max(0.75, durs["l6"] * 0.24))
    s7_circle_at = r2(s7_reveal_at + 0.24)
    s7_hl_at = r2(l6_start + max(1.85, durs["l6"] * 0.54))
    s7_end = r2(l6_start + durs["l6"] + 0.34)

    # Scene 8: Thẻ NHỚ KỸ (5.0s không thoại trên nền sáng dịu gia đình sáng hôm sau)
    s8_start = s7_end
    s8_end = r2(s8_start + 5.00)

    # Scene 9: Kết mở Vũ trụ — Cô Lành hỏi ý kiến Chị Hai về dòng tiền mùa mua sắm & đường rửa → 0.40s im lặng → Chị Hai chốt lạnh
    s9_start = s8_end
    l7_start = r2(s9_start + 0.38)
    l8_start = r2(l7_start + durs["l7"] + 0.40)
    s9_impact_at = r2(l8_start + durs["l8"] + 0.08)
    s9_end = r2(l8_start + durs["l8"] + 0.44)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.7s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.70)

    total_dur = s10_end

    def blink_times(start: float, end: float, offset: float = 1.05, step: float = 2.85) -> list[float]:
        pts = []
        t = start + offset
        while t < end - 0.42:
            pts.append(r2(t))
            t += step
        if not pts and (end - start) > 1.0:
            pts.append(r2((start + end) * 0.5))
        return pts

    ep = {
        "episode_id": "EP27",
        "slug": "BayThuHoiHoanTien",
        "title": "Hãng Gọi Xin Lỗi Hoàn Tiền, Sao Bay Sạch 45 Triệu? & Kết Mở Cô Lành ↔ Chị Hai",
        "version": "v3-level3-teo-canh-giac-real-tts" if has_real_tts else "v3-level3-teo-canh-giac-draft",
        "scam_family": "VAR-COM-06",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "GỌI BÁO HÀNG LỖI HOÀN TIỀN",
            "title": "Hãng gọi xin lỗi hoàn tiền, sao bay 45 triệu?",
            "start": 0.25,
            "end": r2(min(5.00, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_hoan_tien_bay_45tr",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook phòng khách chiều tối: Chị Ba tái mặt ôm điện thoại báo trừ sạch 45 triệu bên máy sấy mới & vỏ hộp còn tem giấy mờ ↔ Anh Ba sững người hỏi gấp + animated_counter -45.000.000đ + red_circle_draw + screen_glow đỏ + Living-Char Chị Ba & Anh Ba",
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
                        "image": "assets/s1_chiba_blink.jpg",
                        "region": rois["s1_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.00, 2.80),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l1b"],
                        "region": rois["s1_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_anhba_blink.jpg",
                        "region": rois["s1_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.60, 2.80),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l1a"],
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
                        "start": 0.30,
                        "end": r2(s1_end - 0.12),
                        "from_val": 0,
                        "to_val": 45000000,
                        "count_dur": 1.40,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "-",
                        "suffix": "",
                        "label": "SỐ DƯ BỊ TRỪ",
                        "pos": [0.50, 0.235],
                        "easing": "ease_out",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s1_phone_circle"],
                        "at": s1_circle_at,
                        "dur": 0.44,
                        "end": r2(s1_end - 0.10),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.42, 0.66],
                        "radius": [0.22, 0.16],
                        "color": [245, 70, 75],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": 0.25,
                        "end": r2(s1_end - 0.08),
                        "fade": 0.20,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.16,
                        "vignette": 0.14,
                        "grain": 0.004,
                    },
                ],
            },
            {
                "id": "s2_hoi_tuong_cuoc_goi_hang_uy_tin",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng buổi chiều: Chị Ba & Chị Tư uống trà cạnh máy sấy mới & vỏ hộp còn tem giấy mờ, loa ngoài vang giọng CSKH giả lịch sự xin lỗi lỗi dây nguồn & làm phiếu hoàn tiền + Rack Focus + Breathing + Head Micro-Tilt + phone_waveform (trên bàn không đè phụ đề) + Living-Char 3-state Chị Tư & Chị Ba",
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
                    "strength": 0.84,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s2_bg.jpg",
                            "depth": 0.40,
                            "blur_from": 0.6,
                            "blur_to": 3.8,
                            "blur_at": r2(l2b_start),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.5,
                            "breathe_period": 3.6,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.64, 0.72],
                            "tilt_speaker": "chi_hai",
                            "tilt_line_ids": ["l2c"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_chitu_blink.jpg",
                        "region": rois["s2_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.15, 2.90),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l2b"],
                        "region": rois["s2_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.56,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_chiba_blink.jpg",
                        "region": rois["s2_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.75, 2.90),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l2c"],
                        "region": rois["s2_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2.jpg",
                        "mid_image": "assets/s2_chiba_mouth_mid.jpg",
                        "open_image": "assets/s2_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.54,
                        "layer": "fg",
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l2a"],
                        "pos": [0.47, 0.855],
                        "width": 0.24,
                        "height": 0.042,
                        "bars": 16,
                        "color": [75, 215, 165],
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
                "id": "s3_keo_ra_kenh_bao_hanh_link_qr",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "CSKH giả mời kết bạn bên bảo hành gửi mã thu hồi hoàn tiền về thẻ → 1.50s nhịp câm detail_reveal bong bóng chat trung tính bật link lạ + khung mã QR viền đỏ + red_circle_draw + phone_waveform (phần trên thoáng) + screen_glow + Living-Char Chị Ba",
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
                        "dur": 0.30,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_chiba_blink.jpg",
                        "region": rois["s3_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.05, 2.75),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "phone_waveform",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l3"],
                        "pos": [0.50, 0.185],
                        "width": 0.26,
                        "height": 0.044,
                        "bars": 18,
                        "color": [255, 110, 120],
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_phone_circle"],
                        "at": s3_circle_at,
                        "dur": 0.45,
                        "end": r2(s3_end - 0.10),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.74, 0.58],
                        "radius": [0.22, 0.16],
                        "color": [255, 95, 95],
                        "intensity": 0.22,
                        "mode": "pulse",
                        "start": s3_reveal_at,
                        "end": r2(s3_end - 0.08),
                        "fade": 0.20,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.16,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s4_split_nhap_otp_va_phong_toi",
                "image": "assets/s4_bot.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên Chị Ba bấm link quét mã nhập tài khoản & OTP + 4-state Chị Ba #1 ↔ Panel dưới phòng tối đôi bàn tay gom đủ tài khoản & 6 chấm OTP rút sạch + waveform + red_circle_draw",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.50,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s4_top.jpg",
                            "speaker": "chi_hai",
                            "line_ids": ["l4a"],
                            "label": "",
                            "label_rgb": [255, 238, 210],
                            "waveform": False,
                            "crop_x": 0.50,
                            "crop_y": 0.46,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.04, 1.00],
                                "focus": [[0.50, 0.46], [0.50, 0.50]],
                            },
                            "detail_fx": [
                                {
                                    "type": "eye_blink",
                                    "image": "assets/s4_top_chiba_blink.jpg",
                                    "region": rois["s4_top_chiba_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s4_start, s4_end, 1.15, 2.85),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "chi_hai",
                                    "line_ids": ["l4a"],
                                    "region": rois["s4_top_chiba_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s4_top.jpg",
                                    "mid_image": "assets/s4_top_chiba_mouth_mid.jpg",
                                    "open_image": "assets/s4_top_chiba_mouth_open.jpg",
                                    "round_image": "assets/s4_top_chiba_mouth_round.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.58,
                                },
                            ],
                        },
                        {
                            "image": "assets/s4_bot.jpg",
                            "speaker": "ke_ngot_ngao_nam",
                            "line_ids": ["l4b"],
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
                        "type": "red_circle_draw",
                        "region": rois["s4_bot_otp_circle"],
                        "at": s4_circle_at,
                        "dur": 0.44,
                        "end": r2(s4_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s5a_cam_no_45_trieu_chan_so",
                "image": "assets/s5.jpg",
                "start": s5a_start,
                "end": s5a_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cú đánh câm 1.90s (film_burn): điện thoại trên bàn cạnh máy sấy & vỏ hộp nổ 2 tiếng bank_ting trừ -45.000.000đ + call_end chặn số + detail_reveal + animated_counter + chromatic_pulse + shakes",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.52], [0.50, 0.50]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s5_reveal.jpg",
                        "at": s5a_reveal_at,
                        "dur": 0.22,
                    },
                    {
                        "type": "animated_counter",
                        "start": s5a_reveal_at,
                        "end": r2(s5a_end - 0.06),
                        "from_val": 0,
                        "to_val": 45000000,
                        "count_dur": 0.90,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "-",
                        "suffix": "",
                        "label": "ĐÃ CHẶN · MẤT TRẮNG",
                        "pos": [0.50, 0.255],
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s5a_reveal_at,
                        "dur": 0.26,
                        "shift_px": 7,
                        "zoom_blur": 0.018,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.20,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
                "shakes": [{"at": s5a_reveal_at, "amp": 12}],
                "transition_in": {"type": "film_burn", "dur": 0.34},
            },
            {
                "id": "s5b_phan_ung_sup_do_chi_ba_chi_tu",
                "image": "assets/s5b.jpg",
                "start": s5b_start,
                "end": s5b_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cao trào cảm xúc người bị hại (zoom_punch + slow_pull_out): cắt thẳng vào gương mặt tái nhợt rưng rưng nước mắt của Chị Ba tay ôm ngực run rẩy cầm điện thoại đỏ rực báo chặn số khóc thét mất 45 triệu tiền dành dụm cả năm ↔ Chị Tư ngồi cạnh hoảng hốt giữ tay giục gọi anh Ba khóa thẻ liền + Living-Char Chị Ba & Chị Tư + screen_glow đỏ + chromatic_pulse + shakes",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.09, 1.02],
                    "focus": [[0.58, 0.45], [0.50, 0.48]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s5b_chiba_blink.jpg",
                        "region": rois["s5b_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5b_start, s5b_end, 1.20, 2.75),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l4c"],
                        "region": rois["s5b_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s5b_chiba_mouth_closed.jpg",
                        "mid_image": "assets/s5b.jpg",
                        "open_image": "assets/s5b_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.52,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s5b_chitu_blink.jpg",
                        "region": rois["s5b_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s5b_start, s5b_end, 1.85, 2.75),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l4d"],
                        "region": rois["s5b_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s5b_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s5b.jpg",
                        "open_image": "assets/s5b_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.54,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.51, 0.56],
                        "radius": [0.24, 0.18],
                        "color": [245, 55, 65],
                        "intensity": 0.26,
                        "mode": "pulse",
                        "start": s5b_start,
                        "end": r2(s5b_end - 0.08),
                        "fade": 0.18,
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s5b_shock_at,
                        "dur": 0.26,
                        "shift_px": 6,
                        "zoom_blur": 0.014,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.22,
                        "vignette": 0.20,
                        "grain": 0.007,
                    },
                ],
                "shakes": [{"at": s5b_shock_at, "amp": 10}],
                "transition_in": {"type": "zoom_punch", "dur": 0.24},
            },
            {
                "id": "s6_hien_tai_mo_app_kiem_chung_khoa_the",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 phòng khách sáng đèn: Chị Ba mở ứng dụng mua hàng chính thức kiểm chứng đơn bình thường không thu hồi + Anh Ba vừa gọi số mặt sau khóa thẻ chốt lưu tin nhắn báo công an + Rack Focus + Breathing + Head Micro-Tilt + 4-state Anh Ba #2 + 3-state Chị Ba + screen_glow xanh ngọc tự nhiên",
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
                            "blur_from": 3.4,
                            "blur_to": 0.8,
                            "blur_at": r2(l5b_start),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.5,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.64, 0.72],
                            "tilt_speaker": "anh_ba",
                            "tilt_line_ids": ["l5b"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s6_reveal.jpg",
                        "region": rois["s6_order_highlight"],
                        "feather": 0.015,
                        "at": s6_reveal_at,
                        "dur": 0.30,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_chiba_blink.jpg",
                        "region": rois["s6_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.00, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_hai",
                        "line_ids": ["l5a"],
                        "region": rois["s6_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6.jpg",
                        "mid_image": "assets/s6_chiba_mouth_mid.jpg",
                        "open_image": "assets/s6_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.56,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhba_blink.jpg",
                        "region": rois["s6_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.65, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l5b"],
                        "region": rois["s6_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6.jpg",
                        "mid_image": "assets/s6_anhba_mouth_mid.jpg",
                        "open_image": "assets/s6_anhba_mouth_open.jpg",
                        "round_image": "assets/s6_anhba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.54,
                        "layer": "fg",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.48, 0.545],
                        "radius": [0.16, 0.13],
                        "color": [45, 220, 150],
                        "intensity": 0.24,
                        "mode": "turn_on",
                        "start": s6_reveal_at,
                        "end": r2(s6_end - 0.10),
                        "fade": 0.24,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.12,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.28},
            },
            {
                "id": "s7_boc_tran_thu_hoi_hoan_tien",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi chuỗi Đọc đúng đơn + Lịch sự xin lỗi hoàn tiền → Kéo ra ngoài gửi link/QR lấy OTP vs khiên xanh ngọc Mở ứng dụng mua hàng kiểm tra + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
                "motion": {
                    "preset": "pan_right",
                    "scale": [1.03, 1.07],
                    "focus": [[0.48, 0.50], [0.52, 0.48]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s7_reveal.jpg",
                        "at": s7_reveal_at,
                        "dur": 0.40,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s7_trap_circle"],
                        "at": s7_circle_at,
                        "dur": 0.48,
                        "end": r2(s7_end - 0.14),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s7_shield_highlight"],
                        "at": s7_hl_at,
                        "dur": 0.46,
                        "end": r2(s7_end - 0.14),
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
                "motion_intent": "Nền sáng dịu sáng hôm sau (Chị Ba xé tem vận đơn trên vỏ hộp, vợ chồng kiểm tra đơn trong ứng dụng) hiển thị Thẻ NHỚ KỸ (5.0s, không thoại, không rung)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.40},
            },
            {
                "id": "s9_coda_co_lanh_chi_hai_mua_mua_sam",
                "image": "assets/s9_coda.jpg",
                "start": s9_start,
                "end": s9_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Kết mở Vũ trụ Cô Lành ↔ Chị Hai: cắt lạnh warm_outro sang phòng tối mưa đêm ánh xanh ngọc #18C48E — Cô Lành (búi tóc thấp, vest than, gập kính lão) hỏi ý kiến dòng tiền mùa mua sắm & đường rửa → 0.40s im lặng tiếng mưa rơi → bóng lưng mờ ảo 100% không lộ mặt của Chị Hai chốt lạnh 6 chữ rồi cắt đen + impact + rain_layer + light_sweep + screen_glow #18C48E + Living-Char Cô Lành",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.08],
                    "focus": [[0.44, 0.50], [0.56, 0.46]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s9_colanh_blink.jpg",
                        "region": rois["s9_colanh_eye"],
                        "feather": 0.008,
                        "times": blink_times(s9_start, s9_end, 1.15, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "co_hanh",
                        "line_ids": ["l7"],
                        "region": rois["s9_colanh_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s9_colanh_mouth_closed.jpg",
                        "mid_image": "assets/s9_coda.jpg",
                        "open_image": "assets/s9_colanh_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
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
                        "pos": [0.52, 0.62],
                        "radius": [0.28, 0.20],
                        "color": [24, 196, 142],
                        "intensity": 0.30,
                        "mode": "pulse",
                        "start": s9_start,
                        "end": r2(s9_end - 0.08),
                        "fade": 0.22,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 16,
                        "opacity": 0.24,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.34,
                        "vignette": 0.26,
                        "grain": 0.009,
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
                "motion_intent": "Cắt đen đột ngột sau câu chốt lạnh của Chị Hai hiển thị bảng LƯU Ý hư cấu hóa cuối video (2.7s, không thoại)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1a",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "speaker_label": "Anh Ba – chồng Chị Ba (35 tuổi)",
                "start": l1a_start,
                "window": r2(l1b_start - l1a_start - 0.04),
                "text": "Trời ơi, mất bốn lăm triệu?! Em mua gì vậy?!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ; lúc này sững sờ hốt hoảng hỏi gấp vợ khi thấy tài khoản vừa bị rút mất bốn mươi lăm triệu.",
            },
            {
                "id": "l1b",
                "speaker": "chi_hai",
                "voice": "Sulafat",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – vợ Anh Ba (35 tuổi, dùng voice Sulafat tách sạch khỏi Chị Hai Kore)",
                "start": l1b_start,
                "window": r2(s1_end - l1b_start - 0.04),
                "text": "Đâu có mua! Hãng gọi thu hồi máy sấy lỗi… mất trắng!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, trầm vừa, phát âm rõ dấu sắc hỏi ngã nặng từng chữ (nhấn rõ chữ 'mất trắng'); lúc này còn hoảng hốt bàng hoàng kể vội cho chồng nghe.",
            },
            {
                "id": "l2a",
                "speaker": "ke_ngot_ngao_nu",
                "af": "phone",
                "label_short": "CSKH GIẢ",
                "speaker_label": "Giọng nữ giả chăm sóc khách hàng qua điện thoại (~30 tuổi)",
                "start": l2a_start,
                "window": r2(l2b_start - l2a_start - 0.04),
                "text": "Dạ chào chị Ba, hãng xin lỗi máy sấy chiều qua lỗi dây nguồn, em làm phiếu hoàn tiền ạ.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 30 tuổi, cực kỳ lịch sự, nhỏ nhẹ, điềm tĩnh và chuẩn mực như nhân viên chăm sóc khách hàng hãng lớn đang gọi xin lỗi hỗ trợ khách hàng; tuyệt đối không vội vàng hay hăm dọa.",
            },
            {
                "id": "l2b",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "speaker_label": "Chị Tư – bạn hàng xóm ghé uống trà (36 tuổi)",
                "start": l2b_start,
                "window": r2(l2c_start - l2b_start - 0.04),
                "text": "Ủa, sao biết đúng tên, đúng món chiều qua?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, ấm áp điềm tĩnh tự nhiên; hơi ngạc nhiên tò mò hỏi bạn khi nghe đầu dây đọc trúng thông tin đơn hàng.",
            },
            {
                "id": "l2c",
                "speaker": "chi_hai",
                "voice": "Sulafat",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l2c_start,
                "window": r2(s2_end - l2c_start - 0.04),
                "text": "Đúng giờ giao luôn! Họ hoàn tiền, đâu đòi tiền!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm vừa rõ chữ như câu trước; giọng nhẹ nhõm tin tưởng hoàn toàn vì thấy đúng giờ giao và không bị đòi tiền.",
            },
            {
                "id": "l3",
                "speaker": "ke_ngot_ngao_nu",
                "af": "phone",
                "label_short": "CSKH GIẢ",
                "start": l3_start,
                "window": r2(s3_reveal_at - l3_start - 0.02),
                "text": "Dạ chị kết bạn bên bảo hành, em gửi mã thu hồi hoàn tiền về thẻ ạ.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 30 tuổi, giữ cố định đúng âm sắc lịch sự, nhỏ nhẹ chuyên nghiệp như câu trước; mượt mà mời khách kết bạn qua kênh bảo hành để nhận hoàn tiền về thẻ.",
            },
            {
                "id": "l4a",
                "speaker": "chi_hai",
                "voice": "Sulafat",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l4a_start,
                "window": r2(l4b_start - l4a_start - 0.04),
                "text": "Gửi link, mã quét… nhập tài khoản, mã xác thực!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm vừa rõ chữ; nói nhanh tự nhiên khi vừa thao tác theo hướng dẫn vừa kể với bạn.",
            },
            {
                "id": "l4b",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "PHÒNG TỐI",
                "speaker_label": "Kẻ phòng tối rút tiền (ẩn mặt)",
                "start": l4b_start,
                "window": r2(s4_end - l4b_start - 0.04),
                "text": "Đủ tài khoản với OTP rồi… rút sạch!",
                "style": "Giọng nam miền Nam Sài Gòn 28 tuổi trong phòng tối, trầm lạnh, gọn gàng và tỉnh rụi; phát âm rõ từng chữ 'rút sạch' khi đã gom đủ thông tin tài khoản và mã xác thực.",
            },
            {
                "id": "l4c",
                "speaker": "chi_hai",
                "voice": "Sulafat",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l4c_start,
                "window": r2(l4d_start - l4c_start - 0.04),
                "text": "Trời ơi! Trừ hết bốn lăm triệu!! Chặn số luôn… tiền dành dụm cả năm!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ đúng chất giọng Chị Ba nhưng lúc này HOẢNG LOẠN TỘT ĐỘ, giọng run rẩy nghẹn thở gần như bật khóc, thảng thốt đau đớn thật sự khi thấy bốn mươi lăm triệu tiền dành dụm cả năm vừa bị rút sạch và bị chặn số.",
            },
            {
                "id": "l4d",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "start": l4d_start,
                "window": r2(s5b_end - l4d_start - 0.04),
                "text": "Nguy rồi! Gọi anh Ba khóa thẻ liền!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, giữ đúng chất giọng Chị Tư nhưng lúc này hốt hoảng gấp gáp, lo lắng cuống cuồng giục bạn gọi chồng khóa thẻ ngân hàng ngay lập tức.",
            },
            {
                "id": "l5a",
                "speaker": "chi_hai",
                "voice": "Sulafat",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l5a_start,
                "window": r2(l5b_start - l5a_start - 0.04),
                "text": "Mở ứng dụng coi… đơn bình thường, đâu có thu hồi!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm vừa rõ chữ; giọng bàng hoàng vỡ lẽ đầy hối hận khi tự mở ứng dụng mua hàng kiểm tra lại đơn.",
            },
            {
                "id": "l5b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l5b_start,
                "window": r2(s6_end - l5b_start - 0.04),
                "text": "Khóa thẻ rồi! Hoàn tiền chỉ coi trong ứng dụng, lưu tin nhắn báo công an!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc rõ chữ; điềm tĩnh, dứt khoát và chắc chắn khi vừa khóa thẻ xong và nhắc nguyên tắc an toàn.",
            },
            {
                "id": "l6",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l6_start,
                "window": r2(s7_end - l6_start - 0.04),
                "text": "Đọc đúng đơn, lịch sự kéo ra ngoài lấy OTP: gặp gọi thu hồi, mở ứng dụng kiểm tra!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn rõ bẫy đọc đúng đơn lịch sự kéo ra ngoài và luôn mở ứng dụng kiểm tra.",
            },
            {
                "id": "l7",
                "speaker": "co_hanh",
                "af": "default",
                "label_short": "CÔ LÀNH",
                "speaker_label": "Cô Lành / Bà Cô Mắt Mờ (~50 tuổi, quân sư tuyến ngầm)",
                "start": l7_start,
                "window": r2(l8_start - l7_start - 0.05),
                "text": "Mùa mua sắm, dòng tiền nhánh này về dày. Chị chốt đường rửa chưa?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn khoảng 50 tuổi, trầm mượt, điềm tĩnh, sắc sảo và gọn gàng của quân sư cấp cao; hỏi nhẹ mà dò xét thẳng vào đầu ra dòng tiền cuối năm với người cầm trịch.",
            },
            {
                "id": "l8",
                "speaker": "chi_ba",
                "voice": "Kore",
                "af": "default",
                "label_short": "CHỊ HAI",
                "speaker_label": "Chị Hai – đầu não thế giới ngầm (~35 tuổi, bóng lưng ẩn mặt)",
                "start": l8_start,
                "window": r2(s9_end - l8_start - 0.05),
                "text": "Đó không phải việc của cô.",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, trầm tĩnh, lạnh băng, kiệm lời và đầy uy quyền tuyệt đối của trùm cuối; nói ngắn gọn dứt khoát không chút giải thích.",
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
                "Kẻ gian gọi đọc đúng tên, món hàng, giờ giao và nói chuyện cực kỳ lịch sự 'hãng xin lỗi hoàn tiền' để xóa sạch phòng vệ",
                "Mọi yêu cầu kết bạn bên ngoài, bấm link lạ, quét mã QR, cài app, nhập tài khoản/OTP hay chuyển tiền trước nhận bồi thường đều là bẫy",
                "Kiểm tra độc lập: mở trực tiếp ứng dụng mua hàng hoặc liên hệ chăm sóc khách hàng chính thức để xác minh đơn",
            ],
            "action": "Nghi ngờ bị lừa: ngừng giao dịch ngay, gọi tổng đài chính thức in mặt sau thẻ khóa tài khoản, lưu tin nhắn – số điện thoại – lịch sử giao dịch và trình báo cơ quan công an gần nhất!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo thủ đoạn giả danh thu hồi hàng lỗi, hoàn tiền khi mua hàng trực tuyến.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, nhãn hàng hay tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "room_tone", "start": s1_start, "end": s8_start, "gain_db": -8.5},
                {"preset": "room_tone", "start": s8_start, "end": s9_start, "gain_db": -9.0},
                {"preset": "rain", "start": s9_start, "end": s10_start, "gain_db": -7.5},
            ],
            "foley": [
                # s1: Hook phòng khách
                {"preset": "bank_ting", "at": 0.28, "gain_db": 0.6},
                {"preset": "low_accent", "at": 0.42, "dur": 0.72, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s1_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s2: Cuộc gọi hãng cực uy tín
                {"preset": "phone_ring", "at": r2(s2_start + 0.04), "dur": 0.65, "gain_db": -1.8},
                {"preset": "click", "at": r2(s2_start + 0.26), "gain_db": -0.2},
                # s3: Kéo ra kênh bảo hành → 1.50s nhịp câm link/QR viền đỏ
                {"preset": "notification", "at": r2(s3_reveal_at - 0.06), "gain_db": 0.4},
                {"preset": "low_accent", "at": s3_reveal_at, "dur": 0.75, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s4: Split-screen nhập OTP ↔ Phòng tối rút sạch
                {"preset": "keyboard", "at": r2(l4b_start - 0.08), "dur": 0.55, "gain_db": -0.4},
                {"preset": "marker_draw", "at": s4_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s5a: Cảnh câm 1.90s nổ 45tr & chặn số
                {"preset": "phone_vibrate", "at": r2(s5a_start + 0.16), "dur": 0.45, "gain_db": 0.3},
                {"preset": "bank_ting", "at": s5a_reveal_at, "gain_db": 0.9},
                {"preset": "bank_ting", "at": r2(s5a_reveal_at + 0.34), "gain_db": 0.8},
                {"preset": "impact", "at": r2(s5a_reveal_at + 0.04), "dur": 0.62, "gain_db": 0.7},
                {"preset": "call_end", "at": r2(s5a_reveal_at + 0.74), "gain_db": 0.6},
                # s5b: Cao trào sụp đổ bật khóc của Chị Ba & Chị Tư
                {"preset": "impact", "at": s5b_shock_at, "dur": 0.65, "gain_db": 0.7},
                {"preset": "heartbeat", "at": r2(s5b_start + 0.25), "dur": r2(max(2.0, s5b_end - s5b_start - 0.50)), "gain_db": -1.5},
                {"preset": "low_accent", "at": r2(l4d_start - 0.12), "dur": 0.72, "gain_db": 0.3},
                # s6: Hiện tại mở app kiểm chứng & khóa thẻ
                {"preset": "click", "at": s6_reveal_at, "gain_db": 0.2},
                # s7: Bóc trần 1 câu
                {"preset": "glitch", "at": r2(s7_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s7_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.46, "gain_db": 0.6},
                # s9_coda: Cô Lành ↔ Chị Hai
                {"preset": "low_accent", "at": r2(s9_start + 0.12), "dur": 0.82, "gain_db": 0.4},
                {"preset": "impact", "at": s9_impact_at, "dur": 0.70, "gain_db": 0.9},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -1.0},
                {"preset": "investigative_story", "start": s2_start, "end": s4_start, "gain_db": -1.4},
                {"preset": "action_climax", "start": s4_start, "end": s6_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": -1.2},
                {"preset": "tension_drone", "start": s7_start, "end": s8_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s8_start, "end": s9_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s9_start, "end": s10_start, "gain_db": 0.5},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Hãng gọi xin lỗi hoàn tiền món vừa mua: Sao bay sạch 45 triệu? #shorts #tèocảnhgiác",
                "Đọc đúng tên, đúng món hàng, đúng giờ giao: Coi chừng cuộc gọi thu hồi hoàn tiền! #shorts",
                "Mua hàng online nhận cuộc gọi hoàn tiền bồi thường: Mở ngay chỗ này kiểm tra! #shorts",
            ],
            "description": (
                "Cuộc gọi xưng nhân viên hãng cực kỳ lịch sự, đọc đúng họ tên, đúng món máy sấy vừa nhận và đúng giờ giao hôm qua để xin lỗi lỗi dây nguồn, chủ động làm phiếu hoàn tiền — vì sao chỉ ít phút sau tài khoản lại bay sạch 45 triệu?\n\n"
                "Đánh trúng tâm lý người mua hàng trực tuyến thấy thông tin đơn quá chính xác và nghe 'hoàn tiền chứ không đòi tiền', kẻ gian khéo léo mời kết bạn qua kênh nhắn tin bên ngoài để gửi đường dẫn giả, mã QR hoàn tiền về thẻ. "
                "Chỉ một lượt bấm link và nhập thông tin tài khoản cùng mã xác thực, toàn bộ 45 triệu tiền dành dụm cả năm đã bị rút sạch trước khi nạn nhân kịp mở lại ứng dụng mua hàng kiểm chứng thấy đơn vẫn bình thường.\n\n"
                "🔎 3 điều nhớ kỹ khi mua hàng online mùa mua sắm:\n"
                "- Đọc đúng tên, món hàng và giờ giao vẫn không chứng minh là nhân viên hãng hay đơn vị vận chuyển thật.\n"
                "- Mọi yêu cầu kết bạn bên ngoài, bấm đường dẫn lạ, quét mã QR, cài ứng dụng lạ, cung cấp tài khoản/mã OTP hay chuyển tiền trước để nhận hoàn tiền, bồi thường đều là bẫy.\n"
                "- Luôn mở trực tiếp ứng dụng mua hàng hoặc liên hệ kênh chăm sóc khách hàng chính thức để kiểm tra đơn; nếu nghi ngờ bị lừa, ngừng ngay giao dịch, gọi tổng đài in mặt sau thẻ khóa tài khoản, lưu tin nhắn và trình báo cơ quan công an gần nhất.\n\n"
                "👉 Chia sẻ ngay cho người thân và bạn bè hay đặt hàng online mùa mua sắm! "
                "Khi bình luận, vui lòng không đăng tên thật, tên sàn/nhãn hàng/ngân hàng, số điện thoại hay số tài khoản; cảnh giác mọi dịch vụ 'hỗ trợ lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Mùa mua sắm đặt hàng nhiều, gặp cuộc gọi đọc đúng tên, đúng món vừa nhận để báo 'hàng lỗi cần thu hồi hoàn tiền' — nhớ dừng lại kiểm tra 3 điểm này nhé!\n"
                "1️⃣ Đọc đúng thông tin đơn hàng và nói chuyện cực kỳ lịch sự vẫn có thể là kẻ giả danh.\n"
                "2️⃣ Tuyệt đối KHÔNG kết bạn ra kênh nhắn tin bên ngoài, không bấm link lạ, không quét mã QR, không cài ứng dụng lạ, không nhập tài khoản/OTP hay chuyển tiền trước để nhận hoàn tiền.\n"
                "3️⃣ Tự mở trực tiếp ứng dụng mua hàng kiểm tra trạng thái đơn; lỡ nghi bị lừa hãy ngừng giao dịch ngay, gọi tổng đài chính thức in mặt sau thẻ khóa tài khoản, lưu tin nhắn – lịch sử giao dịch và trình báo cơ quan công an gần nhất!\n"
                "(Lưu ý: không bình luận tên thật, tên sàn/hãng/ngân hàng, SĐT hay STK; tuyệt đối không tin dịch vụ 'hỗ trợ lấy lại tiền' nhé!)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#canhgiac"],
            "tags": [
                "lừa đảo mua hàng online",
                "gọi thu hồi sản phẩm hoàn tiền",
                "giả danh nhân viên sàn thương mại điện tử",
                "lừa đảo hoàn tiền bồi thường",
                "quét mã qr link giả hoàn tiền",
                "tèo cảnh giác",
                "vạn chuyện",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s5b_start + 0.55),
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
