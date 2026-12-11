# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP26` (`BayAoTrangSapCa` · V1).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V1: Hư cấu hóa 100%, tập độc lập không kết mở vũ trụ; bối cảnh Ba Mẹ bán cá ngoài chợ truyền thống bị đánh vào 4 tầng tâm lý thực tế: sợ hãi luật pháp khi nghe siết kê khai thuế + không rành công nghệ + thấy người mặc áo trắng đóng thùng đeo thẻ tưởng người ngân hàng/cơ quan nên sợ đưa hết chỉ mong yên thân + lời hứa "làm xong là bán bình thường"; tối về mâm cơm kể hồn nhiên cho con trai Anh Ba biết — may tài khoản chưa có tiền và chưa qua đêm nên Anh Ba kịp ngắt mạng phát hiện ứng dụng lạ + quyền Trợ năng, dùng máy sạch gọi khóa thẻ rồi đặt lại máy!).
  - 6 voice độc lập tách biệt 100% (`Gacrux` Mẹ · `Algenib` Ba · `Orus` Anh Ba · `Aoede` Cô áo trắng · `Achird` Kẻ phòng tối · `Charon` Người Bóc Trần).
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
        "l1a": 4.85,
        "l1b": 3.85,
        "l2a": 4.45,
        "l2b": 4.25,
        "l3": 4.25,
        "l4a": 4.85,
        "l4b": 4.35,
        "l5a": 4.45,
        "l5b": 4.10,
        "l6": 4.45,
        "l7": 5.10,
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
        "s1_me_eye": [0.180, 0.400, 0.340, 0.450],
        "s1_me_mouth": [0.200, 0.458, 0.315, 0.502],
        "s1_anhba_eye": [0.600, 0.370, 0.760, 0.420],
        "s1_anhba_mouth": [0.620, 0.430, 0.735, 0.478],
        "s1_phone_circle": [0.350, 0.650, 0.570, 0.780],
        "s2_coat_eye": [0.190, 0.370, 0.340, 0.420],
        "s2_coat_mouth": [0.210, 0.428, 0.320, 0.472],
        "s2_ba_eye": [0.580, 0.380, 0.730, 0.430],
        "s2_ba_mouth": [0.600, 0.438, 0.710, 0.482],
        "s3_coat_eye": [0.210, 0.350, 0.370, 0.405],
        "s3_coat_mouth": [0.230, 0.415, 0.350, 0.462],
        "s3_phone_circle": [0.340, 0.540, 0.640, 0.720],
        "s4_top_me_eye": [0.350, 0.300, 0.580, 0.390],
        "s4_top_me_mouth": [0.380, 0.415, 0.550, 0.495],
        "s4_bot_ctrl_circle": [0.240, 0.540, 0.760, 0.780],
        "s5_toggle_circle": [0.260, 0.420, 0.740, 0.670],
        "s6_anhba_eye": [0.200, 0.365, 0.365, 0.418],
        "s6_anhba_mouth": [0.220, 0.428, 0.345, 0.475],
        "s6_ba_eye": [0.585, 0.370, 0.745, 0.425],
        "s6_ba_mouth": [0.605, 0.435, 0.725, 0.482],
        "s6_phone_highlight": [0.340, 0.550, 0.580, 0.680],
        "s7_anhba_eye": [0.560, 0.355, 0.720, 0.410],
        "s7_anhba_mouth": [0.580, 0.420, 0.700, 0.468],
        "s7_card_highlight": [0.460, 0.580, 0.800, 0.730],
        "s8_trap_circle": [0.150, 0.100, 0.850, 0.630],
        "s8_shield_highlight": [0.120, 0.685, 0.880, 0.725],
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

    # Scene 1: HOOK — Mâm cơm chiều ở nhà: Mẹ kể hồn nhiên chuyện cô áo trắng tới sạp cá + Anh Ba chết đứng
    s1_start = 0.0
    l1a_start = 0.32
    l1b_start = r2(l1a_start + durs["l1a"] + 0.18)
    s1_circle_at = r2(l1b_start + 0.35)
    s1_end = r2(l1b_start + durs["l1b"] + 0.34)

    # Scene 2: Hồi tưởng 1 (2.5D #1) — Sạp cá ngoài chợ: Cô áo trắng dọa siết kê khai thuế + Ba sợ luật mong yên thân
    s2_start = s1_end
    l2a_start = r2(s2_start + 0.34)
    l2b_start = r2(l2a_start + durs["l2a"] + 0.18)
    s2_end = r2(l2b_start + durs["l2b"] + 0.34)

    # Scene 3: Hồi tưởng 2 — Lời hứa "bán bình thường" + 1.5s nhịp câm detail_reveal bấm cài app ngoài kho & bật quyền Trợ năng
    s3_start = s2_end
    l3_start = r2(s3_start + 0.30)
    s3_reveal_at = r2(l3_start + durs["l3"] + 0.08)
    s3_circle_at = r2(s3_reveal_at + 0.30)
    s3_end = r2(s3_reveal_at + 1.55)

    # Scene 4: Split-screen trên–dưới — Mẹ giải thích nỗi sợ áo trắng đóng thùng ↔ Phòng tối thấy TK trống chờ qua đêm
    s4_start = s3_end
    l4a_start = r2(s4_start + 0.32)
    l4b_start = r2(l4a_start + durs["l4a"] + 0.20)
    s4_circle_at = r2(l4b_start + 0.45)
    s4_end = r2(l4b_start + durs["l4b"] + 0.36)

    # Scene 5: Cảnh câm điện ảnh (2.5s không thoại · film_burn) — Anh Ba ngắt mạng phát hiện app lạ + quyền Trợ năng ON
    s5_start = s4_end
    s5_reveal_at = r2(s5_start + 0.85)
    s5_circle_at = r2(s5_reveal_at + 0.22)
    s5_end = r2(s5_start + 2.55)

    # Scene 6: Hú hồn trước khi qua đêm (2.5D #2) — Anh Ba chỉ app điều khiển + Ba hú hồn may chưa qua đêm
    s6_start = s5_end
    l5a_start = r2(s6_start + 0.32)
    l5b_start = r2(l5a_start + durs["l5a"] + 0.18)
    s6_hl_at = r2(l5a_start + 0.45)
    s6_end = r2(l5b_start + durs["l5b"] + 0.34)

    # Scene 7: Phản xạ phút vàng — Đặt úp máy Mẹ, dùng máy sạch gọi số sau thẻ khóa tài khoản & đặt lại máy
    s7_start = s6_end
    l6_start = r2(s7_start + 0.32)
    s7_reveal_at = r2(l6_start + max(1.10, durs["l6"] * 0.42))
    s7_hl_at = r2(s7_reveal_at + 0.25)
    s7_end = r2(l6_start + durs["l6"] + 0.38)

    # Scene 8: Bóc trần 1 câu duy nhất (l7 Người Bóc Trần)
    s8_start = s7_end
    l7_start = r2(s8_start + 0.34)
    s8_reveal_at = r2(l7_start + max(0.75, durs["l7"] * 0.24))
    s8_circle_at = r2(s8_reveal_at + 0.26)
    s8_hl_at = r2(l7_start + max(1.95, durs["l7"] * 0.55))
    s8_end = r2(l7_start + durs["l7"] + 0.40)

    # Scene 9: Thẻ NHỚ KỸ (5.0s không thoại trên nền sáng dịu gia đình sáng hôm sau)
    s9_start = s8_end
    s9_end = r2(s9_start + 5.00)

    # Scene 10: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.7s không thoại)
    s10_start = s9_end
    s10_end = r2(s10_start + 2.70)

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
        "episode_id": "EP26",
        "slug": "BayAoTrangSapCa",
        "title": "Áo Trắng Đóng Thùng Tới Sạp Cá: Đưa Máy Làm Giùm Cho Yên Thân, May Chưa Qua Đêm!",
        "version": "v1-level3-teo-canh-giac-real-tts" if has_real_tts else "v1-level3-teo-canh-giac-draft",
        "scam_family": "VAR-OFF-06",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "ÁO TRẮNG ĐÓNG THÙNG TỚI SẠP CÁ",
            "title": "Đưa máy làm giùm cho yên thân: May chưa qua đêm!",
            "start": 0.25,
            "end": r2(min(5.00, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_bua_com_sap_ca",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook mâm cơm chiều: Mẹ bán cá về kể hồn nhiên cô áo trắng đóng thùng tới sạp làm hết thuế với tài khoản giùm ↔ Anh Ba khựng đũa giật mình + red_circle_draw điện thoại Mẹ + Living-Char Mẹ & Anh Ba",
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
                        "image": "assets/s1_me_blink.jpg",
                        "region": rois["s1_me_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.05, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "co_tu",
                        "line_ids": ["l1a"],
                        "region": rois["s1_me_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_me_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_me_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_anhba_blink.jpg",
                        "region": rois["s1_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.65, 2.85),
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
                        "mood": "warm_daily",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.004,
                    },
                ],
            },
            {
                "id": "s2_hoi_tuong_sap_ca_so_luat",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng buổi trưa tại sạp cá chợ truyền thống: Cô áo trắng đóng thùng đeo thẻ trơn dọa sắp siết kê khai thuế phạt nặng ↔ Ba Mẹ lau vội tay ướt chỉ mong yên thân bán buôn + Rack Focus + Breathing + Head Micro-Tilt + Living-Char Cô áo trắng & Ba",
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
                            "blur_at": r2(s2_start + 0.9),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.5,
                            "breathe_period": 3.6,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.72],
                            "tilt_speaker": "ke_ngot_ngao_nu",
                            "tilt_line_ids": ["l2a"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_coat_blink.jpg",
                        "region": rois["s2_coat_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.10, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l2a"],
                        "region": rois["s2_coat_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_coat_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_coat_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_ba_blink.jpg",
                        "region": rois["s2_ba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.75, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l2b"],
                        "region": rois["s2_ba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_ba_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_ba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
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
                "id": "s3_hua_ban_binh_thuong_giao_may",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Lời hứa 'xong là bán bình thường' đón máy mở khóa → 1.5s nhịp câm detail_reveal đôi tay bấm cài app ngoài kho & gạt bật quyền Trợ năng + red_circle_draw + screen_glow + Living-Char Cô áo trắng",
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
                        "image": "assets/s3_coat_blink.jpg",
                        "region": rois["s3_coat_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.05, 2.75),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l3"],
                        "region": rois["s3_coat_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_coat_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_coat_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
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
                        "pos": [0.49, 0.63],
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
                "id": "s4_split_so_rac_roi_va_phong_toi",
                "image": "assets/s4_bot.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới: Panel trên Mẹ thật thà giải thích thấy áo trắng đóng thùng như ngân hàng cơ quan nên sợ rắc rối đưa hết + 4-state Mẹ #1 ↔ Panel dưới phòng tối đôi tay thấy tài khoản trống 0đ nên để ngâm chờ qua đêm lục máy + waveform + red_circle_draw",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.50,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s4_top.jpg",
                            "speaker": "co_tu",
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
                                    "image": "assets/s4_top_me_blink.jpg",
                                    "region": rois["s4_top_me_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s4_start, s4_end, 1.20, 2.85),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "co_tu",
                                    "line_ids": ["l4a"],
                                    "region": rois["s4_top_me_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s4_top.jpg",
                                    "mid_image": "assets/s4_top_me_mouth_mid.jpg",
                                    "open_image": "assets/s4_top_me_mouth_open.jpg",
                                    "round_image": "assets/s4_top_me_mouth_round.jpg",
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
                        "region": rois["s4_bot_ctrl_circle"],
                        "at": s4_circle_at,
                        "dur": 0.48,
                        "end": r2(s4_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s5_cam_ngat_mang_phat_hien_tro_nang",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cảnh câm điện ảnh 2.55s (film_burn): tay Anh Ba gạt tắt Wi-Fi/mạng → detail_reveal hiện ứng dụng lạ đỏ rực & công tắc quyền Trợ năng đang bật ON + red_circle_draw + chromatic_pulse + shakes khớp impact",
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
                        "at": s5_reveal_at,
                        "dur": 0.26,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s5_toggle_circle"],
                        "at": s5_circle_at,
                        "dur": 0.44,
                        "end": r2(s5_end - 0.10),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s5_reveal_at,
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
                "shakes": [{"at": s5_reveal_at, "amp": 11}],
                "transition_in": {"type": "film_burn", "dur": 0.38},
            },
            {
                "id": "s6_hu_hon_chua_qua_dem",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 phòng ăn sáng đèn: Anh Ba chỉ ứng dụng điều khiển từ xa trên máy Mẹ, nhấn may tài khoản trống & chưa qua đêm ↔ Ba toát mồ hôi hú hồn + Rack Focus + Breathing + Head Micro-Tilt + 4-state Anh Ba #2 + Ba + highlighter_sweep",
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
                            "head_pivot": [0.45, 0.72],
                            "tilt_speaker": "anh_ba",
                            "tilt_line_ids": ["l5a"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhba_blink.jpg",
                        "region": rois["s6_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.05, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l5a"],
                        "region": rois["s6_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6.jpg",
                        "mid_image": "assets/s6_anhba_mouth_mid.jpg",
                        "open_image": "assets/s6_anhba_mouth_open.jpg",
                        "round_image": "assets/s6_anhba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_ba_blink.jpg",
                        "region": rois["s6_ba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.70, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ong_bay",
                        "line_ids": ["l5b"],
                        "region": rois["s6_ba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_ba_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_ba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s6_phone_highlight"],
                        "at": s6_hl_at,
                        "dur": 0.50,
                        "end": r2(s6_end - 0.15),
                        "color": [238, 65, 65],
                        "opacity": 0.34,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s7_phut_vang_may_sach_khoa_the",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "information",
                "motion_level": "C",
                "motion_intent": "Phản xạ phút vàng Lớp 3: đặt úp máy Mẹ đã ngắt mạng, dùng máy sạch gọi tổng đài sau thẻ khóa tài khoản rồi đặt lại máy + detail_reveal ổ khóa xanh + highlighter_sweep + Living-Char Anh Ba",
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
                        "dur": 0.34,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s7_anhba_blink.jpg",
                        "region": rois["s7_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 1.05, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l6"],
                        "region": rois["s7_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s7_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s7.jpg",
                        "open_image": "assets/s7_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "highlighter_sweep",
                        "region": rois["s7_card_highlight"],
                        "at": s7_hl_at,
                        "dur": 0.48,
                        "end": r2(s7_end - 0.15),
                        "color": [45, 220, 150],
                        "opacity": 0.36,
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
                "id": "s8_boc_tran_ao_trang_deo_the",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi Áo trắng đeo thẻ + Tờ phạt đỏ + Công tắc quyền điều khiển chờ đêm vs khiên xanh ngọc điện thoại khóa kín & trụ sở chính thức + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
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
                        "region": rois["s8_trap_circle"],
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
                "motion_intent": "Nền sáng dịu gia đình Ba Mẹ và Anh Ba bình an sáng hôm sau hiển thị Thẻ NHỚ KỸ (5.0s, không thoại, không rung)",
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
                "motion_intent": "Cắt đen hiển thị bảng LƯU Ý hư cấu hóa cuối video (2.7s, không thoại)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1a",
                "speaker": "co_tu",
                "voice": "Gacrux",
                "af": "default",
                "label_short": "MẸ",
                "speaker_label": "Mẹ – tiểu thương bán cá ngoài chợ (~58 tuổi)",
                "start": l1a_start,
                "window": r2(l1b_start - l1a_start - 0.05),
                "text": "Hồi trưa cô áo trắng đóng thùng tới sạp cá, làm hết thuế với tài khoản giùm rồi!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn ngoài 58 tuổi, trầm ấm, hiền hậu, rõ chữ và chân chất như mẹ bán cá ngoài chợ về kể chuyện hồn nhiên nhẹ nhõm với con trai bên mâm cơm chiều; tuyệt đối không giả giọng bà già run rẩy.",
            },
            {
                "id": "l1b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "speaker_label": "Anh Ba – con trai (35 tuổi)",
                "start": l1b_start,
                "window": r2(s1_end - l1b_start - 0.05),
                "text": "Hả?! Ba mẹ đưa điện thoại mở khóa cho người lạ cầm bấm luôn hả?!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc rõ chữ; lúc này khựng lại giật mình sửng sốt hỏi gấp ba mẹ.",
            },
            {
                "id": "l2a",
                "speaker": "ke_ngot_ngao_nu",
                "af": "default",
                "label_short": "ÁO TRẮNG",
                "speaker_label": "Người mặc áo trắng đóng thùng đeo thẻ ngoài chợ (~30 tuổi)",
                "start": l2a_start,
                "window": r2(l2b_start - l2a_start - 0.05),
                "text": "Sắp siết kê khai thuế đó cô chú! Không cập nhật liền là bị phạt nặng!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 30 tuổi, lịch sự, trơn tru kiểu dân văn phòng nhưng nhấn mạnh nghiêm nghị để đánh trúng nỗi sợ bị phạt của tiểu thương ngoài chợ.",
            },
            {
                "id": "l2b",
                "speaker": "ong_bay",
                "af": "default",
                "label_short": "BA",
                "speaker_label": "Ba – tiểu thương bán cá ngoài chợ (~60 tuổi)",
                "start": l2b_start,
                "window": r2(s2_end - l2b_start - 0.05),
                "text": "Tụi tui bán cá đâu rành máy… cứ làm sao cho yên thân là được!",
                "style": "Giọng ông chú miền Nam Sài Gòn khoảng 60 tuổi, hơi khàn ấm áp, chân chất mộc mạc kiểu người lao động bán cá; lộ rõ vẻ lo âu ngại rắc rối với luật pháp, chỉ mong làm gọn cho yên thân buôn bán.",
            },
            {
                "id": "l3",
                "speaker": "ke_ngot_ngao_nu",
                "af": "default",
                "label_short": "ÁO TRẮNG",
                "start": l3_start,
                "window": r2(s3_reveal_at - l3_start - 0.02),
                "text": "Cô đưa máy con bấm làm hết giùm, xong là bán bình thường, khỏi lo!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 30 tuổi, giữ cố định đúng âm sắc lịch sự trơn tru như câu trước; chuyển sang dịu ngọt trấn an khiến tiểu thương hạ hết phòng vệ.",
            },
            {
                "id": "l4a",
                "speaker": "co_tu",
                "voice": "Gacrux",
                "af": "default",
                "label_short": "MẸ",
                "start": l4a_start,
                "window": r2(l4b_start - l4a_start - 0.05),
                "text": "Thấy áo trắng đóng thùng như ngân hàng, cơ quan… ba mẹ sợ rắc rối nên đưa hết!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn ngoài 58 tuổi, giữ cố định đúng âm sắc trầm ấm chân chất như câu đầu; giọng thật thà hơi phân trần áy náy giải thích với con trai vì sao ba mẹ nể sợ mà đưa hết.",
            },
            {
                "id": "l4b",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "PHÒNG TỐI",
                "speaker_label": "Kẻ phòng tối kiểm tra máy chiếm quyền (ẩn mặt)",
                "start": l4b_start,
                "window": r2(s4_end - l4b_start - 0.05),
                "text": "Tài khoản chưa có tiền… cứ để ngâm đó, qua đêm lục máy hốt sau!",
                "style": "Giọng nam miền Nam Sài Gòn 28 tuổi, trầm lạnh, điềm tĩnh và toan tính trong phòng tối; nói chậm rãi lạnh băng khi nhìn thấy tài khoản trống nên quyết định để ngâm chờ qua đêm.",
            },
            {
                "id": "l5a",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l5a_start,
                "window": r2(l5b_start - l5a_start - 0.05),
                "text": "Nó cài ứng dụng điều khiển máy rồi! May tài khoản trống, chưa qua đêm đó!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm chắc; giọng khẩn trương nhưng nhẹ nhõm thở phào khi phát hiện kịp trước đêm.",
            },
            {
                "id": "l5b",
                "speaker": "ong_bay",
                "af": "default",
                "label_short": "BA",
                "start": l5b_start,
                "window": r2(s6_end - l5b_start - 0.05),
                "text": "Trời đất ơi! Không về kể kịp, mai bỏ tiền cá vô là mất trắng!",
                "style": "Giọng ông chú miền Nam Sài Gòn khoảng 60 tuổi, giữ cố định âm sắc khàn ấm mộc mạc như câu trước; giọng tá hỏa hú hồn khi hiểu mình vừa thoát nạn trong gang tấc.",
            },
            {
                "id": "l6",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l6_start,
                "window": r2(s7_end - l6_start - 0.05),
                "text": "Đừng mở ngân hàng trên máy này! Con lấy máy sạch khóa thẻ, đặt lại máy!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm chắc; điềm tĩnh, dứt khoát và rõ ràng khi hướng dẫn ba mẹ xử lý an toàn bằng máy sạch.",
            },
            {
                "id": "l7",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l7_start,
                "window": r2(s8_end - l7_start - 0.05),
                "text": "Áo trắng đeo thẻ không chứng minh cơ quan thật: đừng đưa điện thoại cho người lạ bấm!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn mạnh áo trắng đeo thẻ không chứng minh là cơ quan thật và tuyệt đối không đưa điện thoại cho người lạ bấm.",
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
                "Tiểu thương sợ phạt thuế, thấy áo trắng đóng thùng đeo thẻ tới sạp dễ nể sợ đưa máy mong yên thân",
                "Lời hứa 'đưa máy làm giùm cho yên thân' có thể bị lợi dụng cài app ngoài kho, bật quyền Trợ năng",
                "Tài khoản đang trống vẫn nguy hiểm: kẻ gian để ngâm chờ qua đêm lục máy hoặc chờ tiền mới vô",
            ],
            "action": "Không đưa điện thoại mở khóa cho người lạ bấm · Làm thủ tục thuế, ngân hàng tại trụ sở hoặc kênh chính thức · Lỡ đưa máy: ngắt mạng kiểm tra app mới & quyền Trợ năng, dùng máy sạch gọi khóa thẻ rồi đặt lại máy!",
        },
        "disclaimer": {
            "start": s10_start,
            "end": s10_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo rủi ro khi giao điện thoại mở khóa cho người lạ tự bấm cài đặt.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, cơ quan hay tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "room_tone", "start": s1_start, "end": s2_start, "gain_db": -8.0},
                {"preset": "crowd", "start": s2_start, "end": s4_start, "gain_db": -10.0},
                {"preset": "night_room", "start": s4_start, "end": s8_start, "gain_db": -8.0},
                {"preset": "room_tone", "start": s8_start, "end": s10_start, "gain_db": -9.0},
            ],
            "foley": [
                # s1: Hook mâm cơm chiều
                {"preset": "low_accent", "at": 0.35, "dur": 0.72, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s1_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s2: Hồi tưởng sạp cá ngoài chợ
                {"preset": "footsteps", "at": r2(s2_start + 0.08), "dur": 0.65, "gain_db": -2.0},
                # s3: Hứa bán bình thường → 1.5s nhịp câm cài app & bật Trợ năng
                {"preset": "click", "at": r2(s3_reveal_at - 0.04), "gain_db": 0.4},
                {"preset": "low_accent", "at": s3_reveal_at, "dur": 0.78, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s4: Split-screen Mẹ kể ↔ Phòng tối chờ qua đêm
                {"preset": "keyboard", "at": r2(l4b_start - 0.08), "dur": 0.55, "gain_db": -0.5},
                {"preset": "marker_draw", "at": s4_circle_at, "dur": 0.46, "gain_db": 0.4},
                # s5: Cảnh câm ngắt mạng & lộ quyền Trợ năng ON
                {"preset": "click", "at": r2(s5_start + 0.32), "gain_db": 0.5},
                {"preset": "impact", "at": s5_reveal_at, "dur": 0.68, "gain_db": 0.8},
                {"preset": "marker_draw", "at": s5_circle_at, "dur": 0.42, "gain_db": 0.5},
                # s6: Hú hồn trước khi qua đêm
                {"preset": "marker_draw", "at": s6_hl_at, "dur": 0.46, "gain_db": 0.3},
                # s7: Phút vàng dùng máy sạch gọi khóa thẻ
                {"preset": "click", "at": r2(s7_start + 0.25), "gain_db": 0.2},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.68, "gain_db": 0.2},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.44, "gain_db": 0.3},
                # s8: Bóc trần 1 câu
                {"preset": "glitch", "at": r2(s8_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s8_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s8_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s8_hl_at, "dur": 0.46, "gain_db": 0.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -1.0},
                {"preset": "investigative_story", "start": s2_start, "end": s4_start, "gain_db": -1.4},
                {"preset": "action_climax", "start": s4_start, "end": s6_start, "gain_db": -0.9},
                {"preset": "investigative_story", "start": s6_start, "end": s8_start, "gain_db": -1.2},
                {"preset": "tension_drone", "start": s8_start, "end": s9_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s9_start, "end": s10_start, "gain_db": -0.2},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Áo trắng đóng thùng tới sạp cá làm thuế giùm: May chưa qua đêm! #shorts #tèocảnhgiác",
                "Đưa điện thoại cho người áo trắng ngoài chợ bấm hết: Con kiểm tra hú hồn! #shorts",
                "Ba mẹ bán chợ sợ phạt thuế đưa máy làm giùm: Kiểm tra ngay 2 chỗ này! #shorts",
            ],
            "description": (
                "Ba mẹ bán cá ngoài chợ tối về hồn nhiên kể trưa nay có cô áo trắng đóng thùng đeo thẻ tới sạp làm hết thủ tục thuế với tài khoản giùm — nghe xong con trai khựng đũa kiểm tra ngay trong tối!\n\n"
                "Đánh trúng tâm lý tiểu thương lớn tuổi sợ rắc rối luật pháp, không rành công nghệ và cứ thấy người mặc áo sơ mi trắng đóng thùng đeo thẻ là tưởng nhân viên ngân hàng hay cơ quan thật, đối tượng dọa sắp siết kê khai thuế phạt nặng rồi hứa 'đưa máy bấm làm hết giùm, xong là bán bình thường'. "
                "Cũng may tài khoản mới trống và ba mẹ về kể kịp cho con ngay buổi chiều chưa qua đêm: vừa ngắt mạng kiểm tra, con trai phát hiện ngay ứng dụng lạ cùng quyền Trợ năng điều khiển từ xa đang bật sẵn chờ khuya.\n\n"
                "🔎 3 điều con cái nhớ dặn cha mẹ bán hàng ngoài chợ ngay hôm nay:\n"
                "- Áo trắng đóng thùng đeo thẻ không chứng minh là người cơ quan hay ngân hàng thật: tuyệt đối không đưa điện thoại đang mở khóa cho người lạ cầm tự bấm cài đặt.\n"
                "- Thủ tục kê khai thuế, hộ kinh doanh và mở tài khoản chỉ thực hiện trực tiếp tại trụ sở hoặc kênh chính thức.\n"
                "- Nghe cha mẹ kể vừa đưa máy cho người lạ thao tác (dù tài khoản chưa có tiền): lập tức ngắt Wi-Fi/mạng, kiểm tra ứng dụng mới cài & mục quyền Trợ năng, tuyệt đối không đăng nhập ngân hàng trên máy nghi nhiễm mà dùng máy sạch gọi tổng đài sau thẻ khóa tài khoản rồi đặt lại gốc máy.\n\n"
                "👉 Gửi ngay cho cha mẹ và người thân bán hàng ngoài chợ để phòng thân! "
                "Khi bình luận, vui lòng không đăng tên thật, tên chợ/ngân hàng, số điện thoại hay số tài khoản; cảnh giác mọi dịch vụ 'hỗ trợ lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Nếu cha mẹ hoặc người thân của bạn đang bán hàng ngoài chợ và lo lắng chuyện kê khai thuế, mở tài khoản kinh doanh — nhớ dặn kỹ 3 câu này nhé!\n"
                "1️⃣ Áo trắng đóng thùng đeo thẻ tới tận sạp không chứng minh là người cơ quan thật: TUYỆT ĐỐI không đưa điện thoại đang mở khóa cho người lạ tự bấm cài ứng dụng.\n"
                "2️⃣ Tài khoản đang trống vẫn cực nguy hiểm nếu máy đã bị cài ứng dụng ngoài kho và bật quyền Trợ năng chờ qua đêm hoặc chờ tiền bán hàng vừa chuyển vô.\n"
                "3️⃣ Nếu cha mẹ về kể vừa đưa máy cho ai cầm bấm giùm: ngắt Wi-Fi/4G ngay, kiểm tra app mới cài và mục quyền Trợ năng, KHÔNG đăng nhập ngân hàng trên máy đó — lấy máy sạch gọi tổng đài in sau thẻ khóa tạm thời rồi đặt lại cài đặt gốc máy!\n"
                "(Lưu ý: không bình luận tên thật, tên chợ/ngân hàng, SĐT hay STK; tuyệt đối không tin dịch vụ 'hỗ trợ lấy lại tiền' nhé!)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#canhgiac"],
            "tags": [
                "cảnh giác tiểu thương ngoài chợ",
                "lừa đảo kê khai thuế hộ kinh doanh",
                "đưa điện thoại cho người lạ bấm",
                "ứng dụng lạ bật quyền trợ năng",
                "chiếm quyền điều khiển điện thoại",
                "ba mẹ bán cá ngoài chợ",
                "tèo cảnh giác",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s5_reveal_at + 0.15),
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
