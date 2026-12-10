# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP24` (`BayBangThuongTet` · V2).

Chức năng:
  - Biên dịch đầy đủ `episode.json` chuẩn Visual Motion Level 3 (`HRN-MOTION-L3.0`, CHECK 1 → 2 → 3).
  - Nhãn góc: `TÈO CẢNH GIÁC` (V2: Vợ chồng Anh Ba – Chị Ba ngủ chung đối thoại tự nhiên ở `s2–s3`, leo thang từ bấm tải tệp đại → trắng màn hình → quá buồn ngủ nên tự an ủi mai tính; hai vợ chồng ngủ chung ở `s4_top`; khép vòng Domino công sở + tách máy sạch Chị Tư vs máy nhiễm Anh Ba & Tùng; Kết mở Vũ trụ `s10_coda` với Anh IT áo hoodie xám đậm từ `EP08`/`EP20` săn thưởng thêm, hiện hình nghĩ đến sếp Bà Cô Mắt Mờ (`EP05`/`EP18`) và bóng ẩn mờ Chị Hai trong màn sương xanh ngọc).
  - 6 voice độc lập tách biệt 100% (`Orus` Anh Ba · `Kore` Chị Ba · `Zephyr` Chị Tư · `Puck` Tùng · `Achird` Anh IT phòng tối · `Charon` Người Bóc Trần).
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
        "l1a": 4.49,
        "l1b": 3.92,
        "l2a": 2.30,
        "l2b": 4.00,
        "l3a": 3.60,
        "l3b": 2.10,
        "l3c": 3.50,
        "l4": 4.90,
        "l5": 4.20,
        "l6": 4.10,
        "l7": 3.50,
        "l8a": 4.20,
        "l8b": 4.90,
        "l9": 5.00,
        "l10": 4.60,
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
        "s1_chitu_eye": [0.270, 0.409, 0.402, 0.454],
        "s1_chitu_mouth": [0.298, 0.449, 0.396, 0.494],
        "s1_anhba_eye": [0.611, 0.377, 0.750, 0.423],
        "s1_anhba_mouth": [0.626, 0.425, 0.728, 0.470],
        "s1_phone_circle": [0.460, 0.480, 0.590, 0.590],
        "s2_chiba_eye": [0.285, 0.430, 0.495, 0.485],
        "s2_chiba_mouth": [0.325, 0.488, 0.450, 0.534],
        "s2_anhba_eye": [0.530, 0.410, 0.735, 0.465],
        "s2_anhba_mouth": [0.558, 0.475, 0.685, 0.525],
        "s3_chiba_eye": [0.285, 0.415, 0.520, 0.483],
        "s3_chiba_mouth": [0.325, 0.488, 0.465, 0.540],
        "s3_anhba_eye": [0.520, 0.390, 0.780, 0.453],
        "s3_anhba_mouth": [0.555, 0.467, 0.725, 0.525],
        "s3_download_circle": [0.270, 0.720, 0.480, 0.805],
        "s4_bot_chat_circle": [0.480, 0.610, 0.920, 0.820],
        "s6_chitu_eye": [0.211, 0.416, 0.339, 0.459],
        "s6_chitu_mouth": [0.228, 0.454, 0.328, 0.495],
        "s6_anhba_eye": [0.450, 0.385, 0.587, 0.429],
        "s6_anhba_mouth": [0.467, 0.427, 0.574, 0.470],
        "s6_tung_eye": [0.680, 0.401, 0.817, 0.445],
        "s6_tung_mouth": [0.694, 0.441, 0.796, 0.482],
        "s7_chitu_eye": [0.437, 0.278, 0.683, 0.340],
        "s7_chitu_mouth": [0.487, 0.352, 0.644, 0.410],
        "s7_news_highlight": [0.160, 0.510, 0.400, 0.710],
        "s8_lock_circle": [0.150, 0.100, 0.850, 0.660],
        "s8_shield_highlight": [0.080, 0.682, 0.920, 0.712],
        "s10_targets_circle": [0.440, 0.295, 0.960, 0.530],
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

    # Scene 1: HOOK — Văn phòng sáng: Chị Tư hỏi thăm con trai cấp cứu + Anh Ba chết đứng
    s1_start = 0.0
    l1a_start = 0.34
    l1b_start = r2(l1a_start + durs["l1a"] + 0.20)
    s1_circle_at = r2(l1a_start + max(1.05, durs["l1a"] * 0.42))
    s1_end = r2(l1b_start + durs["l1b"] + 0.36)

    # Scene 2: Hồi tưởng đêm qua 22h30 (2.5D #1 · Vợ chồng Anh Ba – Chị Ba đối thoại trên giường)
    s2_start = s1_end
    l2a_start = r2(s2_start + 0.34)
    l2b_start = r2(l2a_start + durs["l2a"] + 0.18)
    s2_end = r2(l2b_start + durs["l2b"] + 0.36)

    # Scene 3: Bẫy tệp cài → Màn hình trắng → Quá buồn ngủ tự an ủi mai tính (Lv C · 4-state Anh Ba #1 + Chị Ba)
    s3_start = s2_end
    l3a_start = r2(s3_start + 0.32)
    s3_circle_at = r2(l3a_start + max(0.55, durs["l3a"] * 0.22))
    s3_reveal_at = r2(l3a_start + max(2.15, durs["l3a"] * 0.68))
    l3b_start = r2(l3a_start + durs["l3a"] + 0.18)
    l3c_start = r2(l3b_start + durs["l3b"] + 0.18)
    s3_end = r2(l3c_start + durs["l3c"] + 0.40)

    # Scene 4: Split-screen trên–dưới nửa đêm — Vợ chồng ngủ chung cạnh điện thoại Không làm phiền ↔ Phòng tối IT (l4)
    s4_start = s3_end
    l4_start = r2(s4_start + 0.42)
    s4_circle_at = r2(l4_start + max(1.15, durs["l4"] * 0.36))
    s4_end = r2(l4_start + durs["l4"] + 0.40)

    # Scene 5: CẢNH CÂM ĐIỆN ẢNH (2.8s · 0 thoại · film_burn) — Mở máy sáng hôm sau nổ 4 biên lai 15 triệu
    s5_start = s4_end
    s5_reveal_at = r2(s5_start + 0.85)
    s5_end = r2(s5_start + 2.80)

    # Scene 6: 2.5D #2 — Văn phòng sáng vỡ lẽ vòng Domino công sở (l5 Chị Tư, l6 Anh Ba, l7 Tùng)
    s6_start = s5_end
    l5_start = r2(s6_start + 0.32)
    l6_start = r2(l5_start + durs["l5"] + 0.20)
    l7_start = r2(l6_start + durs["l6"] + 0.20)
    s6_end = r2(l7_start + durs["l7"] + 0.38)

    # Scene 7: Cận trung Chị Tư máy sạch chỉ bài báo mới đăng + Anh Ba tháo SIM (l8a, l8b · 4-state Chị Tư #2)
    s7_start = s6_end
    l8a_start = r2(s7_start + 0.32)
    l8b_start = r2(l8a_start + durs["l8a"] + 0.20)
    s7_hl_at = r2(l8a_start + 0.55)
    s7_reveal_at = r2(l8b_start + 0.22)
    s7_end = r2(l8b_start + durs["l8b"] + 0.40)

    # Scene 8: Bóc trần 1 câu duy nhất (l9 Người Bóc Trần)
    s8_start = s7_end
    l9_start = r2(s8_start + 0.34)
    s8_reveal_at = r2(l9_start + max(0.80, durs["l9"] * 0.24))
    s8_circle_at = r2(s8_reveal_at + 0.26)
    s8_hl_at = r2(l9_start + max(2.00, durs["l9"] * 0.55))
    s8_end = r2(l9_start + durs["l9"] + 0.42)

    # Scene 9: Thẻ NHỚ KỸ (5.0s không thoại trên nền văn phòng sáng dịu)
    s9_start = s8_end
    s9_end = r2(s9_start + 5.00)

    # Scene 10: KẾT MỞ VŨ TRỤ — Anh IT áo hoodie xám đậm (`EP08`/`EP20` · `Achird`) cày KPI săn thưởng, nghĩ đến sếp Bà Cô Mắt Mờ & bóng ẩn mờ Chị Hai
    s10_start = s9_end
    l10_start = r2(s10_start + 0.42)
    s10_reveal_at = r2(l10_start + max(1.30, durs["l10"] * 0.42))
    s10_end = r2(l10_start + durs["l10"] + 0.85)

    # Scene 11: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.6s không thoại)
    s11_start = s10_end
    s11_end = r2(s11_start + 2.60)

    total_dur = s11_end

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
        "episode_id": "EP24",
        "slug": "BayBangThuongTet",
        "title": "Tối bấm xem thưởng Tết, sáng đồng nghiệp hỏi con cấp cứu? Bẫy tệp cài & màn hình trắng!",
        "version": "v2-level3-teo-canh-giac-real-tts" if has_real_tts else "v2-level3-teo-canh-giac-draft",
        "scam_family": "VAR-DEV-03",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "CẢNH BÁO BẪY THƯỞNG TẾT!",
            "title": "Tối bấm xem bảng thưởng, sáng cả phòng bị mượn tiền!",
            "start": 0.25,
            "end": r2(min(5.00, s1_end - 0.25)),
        },
        "scenes": [
            {
                "id": "s1_hook_sang_hoi_con_cap_cuu",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook sáng ở văn phòng: Chị Tư hốt hoảng hỏi thăm con trai Anh Ba cấp cứu & báo đã chuyển đỡ 3 triệu, Anh Ba chết đứng ngơ ngác + red_circle_draw + Living-Char Chị Tư & Anh Ba",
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
                        "image": "assets/s1_chitu_blink.jpg",
                        "region": rois["s1_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.05, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l1a"],
                        "region": rois["s1_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_anhba_blink.jpg",
                        "region": rois["s1_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_end, 1.65, 2.8),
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
                        "thresh_open": 0.62,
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
                        "mood": "cold_suspicion",
                        "strength": 0.16,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
            },
            {
                "id": "s2_hoi_tuong_vo_chong_doi_thoai_dem_qua",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 hồi tưởng đêm qua trong phòng ngủ ấm: Chị Ba nằm bên hỏi chồng sao khuya chưa ngủ → Anh Ba kể Tùng gửi bảng thưởng Tết theo hiệu suất than ít quá nên mở coi liền + Rack Focus + Breathing + Head Micro-Tilt + screen_glow + Living-Char Chị Ba & Anh Ba",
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
                    "strength": 0.85,
                    "easing": "smoothstep",
                    "layers": [
                        {
                            "role": "bg",
                            "image": "assets/s2_bg.jpg",
                            "depth": 0.40,
                            "blur_from": 0.6,
                            "blur_to": 3.8,
                            "blur_at": r2(s2_start + 0.9),
                            "blur_dur": 2.0,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s2_fg.png",
                            "depth": 1.24,
                            "breathe_y": 1.6,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.52, 0.72],
                            "tilt_speaker": "anh_ba",
                            "tilt_line_ids": ["l2b"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_chiba_blink.jpg",
                        "region": rois["s2_chiba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 0.95, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l2a"],
                        "region": rois["s2_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2.jpg",
                        "mid_image": "assets/s2_chiba_mouth_mid.jpg",
                        "open_image": "assets/s2_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_anhba_blink.jpg",
                        "region": rois["s2_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.60, 2.8),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l2b"],
                        "region": rois["s2_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_anhba_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_anhba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.62,
                        "layer": "fg",
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.46, 0.66],
                        "radius": [0.22, 0.16],
                        "color": [125, 195, 255],
                        "intensity": 0.22,
                        "mode": "pulse",
                        "start": r2(s2_start + 0.20),
                        "end": r2(s2_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.14,
                        "vignette": 0.18,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s3_bam_dai_trang_man_hinh_buon_ngu_mai_tinh",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Cao trào phòng ngủ đêm: Anh Ba bấm tải tệp đại → detail_reveal bật màn hình trắng trơn hụt hẫng → Chị Ba ngái ngủ giục ngủ → Anh Ba quá buồn ngủ tự an ủi chắc đông người sập web mai tính + 4-state mouth_sync Anh Ba #1 + Chị Ba + red_circle_draw",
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
                        "times": blink_times(s3_start, s3_end, 1.35, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_ba",
                        "line_ids": ["l3b"],
                        "region": rois["s3_chiba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3.jpg",
                        "mid_image": "assets/s3_chiba_mouth_mid.jpg",
                        "open_image": "assets/s3_chiba_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_anhba_blink.jpg",
                        "region": rois["s3_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 0.95, 2.7),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l3a", "l3c"],
                        "region": rois["s3_anhba_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3.jpg",
                        "mid_image": "assets/s3_anhba_mouth_mid.jpg",
                        "open_image": "assets/s3_anhba_mouth_open.jpg",
                        "round_image": "assets/s3_anhba_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.62,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s3_download_circle"],
                        "at": s3_circle_at,
                        "dur": 0.42,
                        "end": r2(s3_reveal_at - 0.06),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.36, 0.74],
                        "radius": [0.26, 0.20],
                        "color": [225, 240, 255],
                        "intensity": 0.26,
                        "mode": "steady",
                        "start": s3_reveal_at,
                        "end": r2(s3_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.18,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s4_split_vo_chong_ngu_va_phong_toi_it",
                "image": "assets/s4_bot.jpg",
                "start": s4_start,
                "end": s4_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Level 3 split_screen trên–dưới lúc nửa đêm: Panel trên vợ chồng Anh Ba – Chị Ba ngủ chung bên điện thoại tự hẹn Không làm phiền ↔ Panel dưới phòng tối đôi bàn tay Anh IT thấy tài khoản cạn nên lấy nick nhắn đồng nghiệp mượn vài triệu lo con cấp cứu + red_circle_draw + typing_indicator",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.48,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s4_top.jpg",
                            "speaker": "none",
                            "line_ids": [],
                            "label": "",
                            "label_rgb": [220, 210, 255],
                            "waveform": False,
                            "crop_x": 0.5,
                            "crop_y": 0.92,
                            "motion": {
                                "preset": "slow_pull_out",
                                "scale": [1.04, 1.00],
                                "focus": [[0.50, 0.66], [0.50, 0.70]],
                            },
                            "detail_fx": [],
                        },
                        {
                            "image": "assets/s4_bot.jpg",
                            "speaker": "ke_ngot_ngao_nam",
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
                        "region": rois["s4_bot_chat_circle"],
                        "at": s4_circle_at,
                        "dur": 0.46,
                        "end": r2(s4_end - 0.14),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "typing_indicator",
                        "start": r2(s4_start + 0.30),
                        "end": r2(s4_circle_at + 0.16),
                        "pos": [0.24, 0.58],
                        "side": "left",
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s5_cam_sang_mo_may_no_bien_lai",
                "image": "assets/s5.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cảnh câm 2.8s (film_burn): bàn tay Anh Ba mở điện thoại sáng hôm sau → detail_reveal bùng nổ cuộc gọi nhỡ đỏ & 4 biên lai đồng nghiệp chuyển vội + animated_counter 15.000.000đ + chromatic_pulse + shakes + light_sweep",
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
                        "image": "assets/s5_reveal.jpg",
                        "at": s5_reveal_at,
                        "dur": 0.28,
                    },
                    {
                        "type": "animated_counter",
                        "start": s5_reveal_at,
                        "end": r2(s5_end - 0.12),
                        "from_val": 0,
                        "to_val": 15000000,
                        "count_dur": 1.20,
                        "fmt": "vnd",
                        "style": "danger",
                        "prefix": "",
                        "suffix": "",
                        "label": "4 ĐỒNG NGHIỆP ĐÃ CHUYỂN",
                        "pos": [0.50, 0.185],
                        "easing": "ease_out",
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s5_reveal_at,
                        "dur": 0.30,
                        "shift_px": 7,
                        "zoom_blur": 0.018,
                    },
                    {
                        "type": "light_sweep",
                        "mode": "light",
                        "intensity": 0.20,
                        "repeat": 1,
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.22,
                        "vignette": 0.18,
                        "grain": 0.006,
                    },
                ],
                "shakes": [{"at": s5_reveal_at, "amp": 12}],
                "transition_in": {"type": "film_burn", "dur": 0.38},
            },
            {
                "id": "s6_vo_le_vong_domino_cong_so",
                "image": "assets/s6.jpg",
                "start": s6_start,
                "end": s6_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 văn phòng sáng: Chị Tư báo 4 anh em chuyển 15 triệu, Anh Ba nhắc tối qua Tùng gửi bảng thưởng Tết, Tùng tái mặt thú nhận tối qua cũng trắng trơn bị chiếm máy + Rack Focus + Breathing + Head Micro-Tilt + Living-Char cả 3 nhân vật",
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
                            "blur_at": r2(l6_start),
                            "blur_dur": 2.0,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.5,
                            "breathe_period": 3.9,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.50, 0.72],
                            "tilt_speaker": "thang_tun",
                            "tilt_line_ids": ["l7"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_chitu_blink.jpg",
                        "region": rois["s6_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.0, 3.1),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l5"],
                        "region": rois["s6_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_chitu_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_chitu_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_anhba_blink.jpg",
                        "region": rois["s6_anhba_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 1.8, 3.0),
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
                        "thresh_open": 0.62,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6_tung_blink.jpg",
                        "region": rois["s6_tung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6_start, s6_end, 2.3, 3.0),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "thang_tun",
                        "line_ids": ["l7"],
                        "region": rois["s6_tung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6_tung_mouth_closed.jpg",
                        "mid_image": "assets/s6.jpg",
                        "open_image": "assets/s6_tung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.56,
                        "layer": "fg",
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.14,
                        "vignette": 0.10,
                        "grain": 0.0,
                    },
                ],
                "transition_in": {"type": "luma_wipe", "dur": 0.35},
            },
            {
                "id": "s7_chi_tu_may_sach_bao_moi_dang_thao_sim",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cận trung Chị Tư máy sạch chỉ màn hình bài báo cảnh báo trừu tượng giải thích chiêu tệp cài giả thưởng Tết chiếm máy ban đêm + detail_reveal Anh Ba tháo khay SIM ngắt Wi-Fi + 4-state mouth_sync Chị Tư #2 + highlighter_sweep",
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
                        "image": "assets/s7_chitu_blink.jpg",
                        "region": rois["s7_chitu_eye"],
                        "feather": 0.008,
                        "times": blink_times(s7_start, s7_end, 1.20, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l8a", "l8b"],
                        "region": rois["s7_chitu_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s7.jpg",
                        "mid_image": "assets/s7_chitu_mouth_mid.jpg",
                        "open_image": "assets/s7_chitu_mouth_open.jpg",
                        "round_image": "assets/s7_chitu_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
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
                        "strength": 0.15,
                        "vignette": 0.14,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s8_boc_tran_tep_la_man_hinh_trang",
                "image": "assets/s8.jpg",
                "start": s8_start,
                "end": s8_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi chuỗi 3 mắt xích (tin thưởng Tết → tệp cài ngoài kho → màn hình trắng & mặt trăng đêm) nối ổ khóa đỏ vs khiên xanh ngọc ngắt mạng/tháo SIM & gọi số thường + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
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
                "motion_intent": "Nền sáng dịu văn phòng ban ngày hiển thị Thẻ NHỚ KỸ (5.0s, không thoại, không rung)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.40},
            },
            {
                "id": "s10_coda_anh_it_vu_tru_san_thuong_sep",
                "image": "assets/s10_coda.jpg",
                "start": s10_start,
                "end": s10_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Kết mở Vũ trụ EP08/EP20: Cắt lạnh tắt warm_outro — Anh IT áo hoodie xám đậm đeo tai nghe chụp tai (ẩn mặt) bật bản đồ 6 công ty mục tiêu mới, buông câu săn thưởng thêm từ sếp → detail_reveal hiện hình suy nghĩ trong đầu Anh IT: sếp Bà Cô Mắt Mờ (Cô Lành · EP05/EP18) cầm mắt kính rõ nét phía trên-trái và bóng dáng ẩn mờ quay lưng của Chị Hai cầm máy tính bảng xanh ngọc (#18C48E) chìm trong làn sương phía sau + screen_glow xanh ngọc + ambient_particles",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.06, 1.01],
                    "focus": [[0.54, 0.49], [0.50, 0.47]],
                    "wobble": "none",
                    "easing": "smoothstep",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s10_coda_reveal.jpg",
                        "at": s10_reveal_at,
                        "dur": 0.70,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.49, 0.65],
                        "radius": [0.22, 0.14],
                        "color": [24, 196, 142],
                        "intensity": 0.30,
                        "mode": "pulse",
                        "start": s10_reveal_at,
                        "end": r2(s10_end - 0.10),
                        "fade": 0.25,
                    },
                    {
                        "type": "ambient_particles",
                        "count": 16,
                        "opacity": 0.24,
                    },
                    {
                        "type": "color_mood",
                        "mood": "noir_evidence",
                        "strength": 0.24,
                        "vignette": 0.22,
                        "grain": 0.007,
                    },
                ],
                "transition_in": {"type": "fade_black", "dur": 0.38},
            },
            {
                "id": "s11_black_disclaimer",
                "image": "assets/s10_black.jpg",
                "start": s11_start,
                "end": s11_end,
                "beat_type": "ending",
                "motion_level": "A",
                "motion_intent": "Cắt đen đột ngột sau câu kết mở của Anh IT hiển thị bảng LƯU Ý hư cấu hóa cuối video",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "cut", "dur": 0.0},
            },
        ],
        "dialogue": [
            {
                "id": "l1a",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "speaker_label": "Chị Tư – đồng nghiệp cùng phòng (36 tuổi)",
                "start": l1a_start,
                "window": r2(l1b_start - l1a_start - 0.05),
                "text": "Anh Ba, con trai anh cấp cứu sao rồi? Đêm qua em chuyển đỡ ba triệu!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc ấm áp rõ chữ; đang lo lắng gấp gáp hỏi thăm đồng nghiệp buổi sáng.",
            },
            {
                "id": "l1b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "speaker_label": "Anh Ba – nhân viên văn phòng, chồng Chị Ba (35 tuổi)",
                "start": l1b_start,
                "window": r2(s1_end - l1b_start - 0.05),
                "text": "Hả?! Con anh khỏe re ở nhà… ai mượn tiền em?!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc rõ chữ; sửng sốt, ngỡ ngàng và hốt hoảng tột độ.",
            },
            {
                "id": "l2a",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "speaker_label": "Chị Ba – vợ Anh Ba (35 tuổi)",
                "start": l2a_start,
                "window": r2(l2b_start - l2a_start - 0.05),
                "text": "Khuya rồi, coi gì chưa ngủ anh?",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, giữ cố định một âm sắc ấm áp dịu dàng; hơi ngái ngủ hỏi nhỏ chồng bên cạnh trong phòng tối.",
            },
            {
                "id": "l2b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l2b_start,
                "window": r2(s2_end - l2b_start - 0.05),
                "text": "Tùng gửi thưởng Tết theo hiệu suất, than ít quá… coi liền!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ như câu trước; nói tự nhiên với vợ trong phòng ngủ tối, vừa tò mò vừa hơi sốt ruột muốn mở coi liền.",
            },
            {
                "id": "l3a",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l3a_start,
                "window": r2(l3b_start - l3a_start - 0.05),
                "text": "Nhập xong bắt tải tệp cài, bấm đại… Ủa, trắng trơn!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ; vội vàng tặc lưỡi bấm đại rồi khựng lại ngơ ngác hụt hẫng khi màn hình bật trắng trơn.",
            },
            {
                "id": "l3b",
                "speaker": "chi_ba",
                "af": "default",
                "label_short": "CHỊ BA",
                "start": l3b_start,
                "window": r2(l3c_start - l3b_start - 0.05),
                "text": "Lỗi rồi, thôi ngủ đi anh!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc ấm dịu như câu trước; giọng lơ mơ rất buồn ngủ giục chồng tắt máy ngủ.",
            },
            {
                "id": "l3c",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l3c_start,
                "window": r2(s3_end - l3c_start - 0.05),
                "text": "Chắc đông người sập web… buồn ngủ quá, mai tính!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ; mệt lả buồn ngủ tự an ủi rồi chép miệng cho qua, nhịp gọn không kéo lê thê.",
            },
            {
                "id": "l4",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "IT PHÒNG TỐI",
                "speaker_label": "Chuyên gia IT–AI phòng tối (EP08/EP20 · hoodie xám đậm)",
                "start": l4_start,
                "window": r2(s4_end - l4_start - 0.05),
                "text": "Tài khoản cạn. Lấy nick nhắn đồng nghiệp mượn vài triệu lo con cấp cứu!",
                "style": "Giọng nam miền Nam Sài Gòn 28 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, giữ cố định một âm sắc trầm mượt, điềm tĩnh, tỉnh rụi và lạnh tính của dân kỹ thuật IT trong phòng tối.",
            },
            {
                "id": "l5",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "start": l5_start,
                "window": r2(l6_start - l5_start - 0.05),
                "text": "Bốn anh em chuyển mười lăm triệu rồi! Tin từ máy anh!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, giữ cố định đúng âm sắc rõ chữ như câu đầu; căng thẳng, lo lắng báo tình hình cho đồng nghiệp.",
            },
            {
                "id": "l6",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "ANH BA",
                "start": l6_start,
                "window": r2(l7_start - l6_start - 0.05),
                "text": "Tối qua Tùng gửi bảng thưởng Tết, máy hẹn không làm phiền!",
                "style": "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định đúng âm sắc trầm rõ; bàng hoàng, vỡ lẽ quay phắt sang hỏi Tùng.",
            },
            {
                "id": "l7",
                "speaker": "thang_tun",
                "af": "default",
                "label_short": "TÙNG",
                "speaker_label": "Tùng – đồng nghiệp trẻ (~25 tuổi)",
                "start": l7_start,
                "window": r2(s6_end - l7_start - 0.05),
                "text": "Em đâu gửi! Tối qua em cũng trắng trơn, bị chiếm máy!",
                "style": "Giọng nam thanh niên miền Nam Sài Gòn 25 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, trẻ sáng tự nhiên; hốt hoảng phân trần khi nhận ra mình cũng là nạn nhân.",
            },
            {
                "id": "l8a",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "start": l8a_start,
                "window": r2(l8b_start - l8a_start - 0.05),
                "text": "Báo mới đăng tệp cài giả thưởng Tết chiếm máy ban đêm!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, giữ cố định đúng âm sắc rõ chữ; nghiêm túc, rành mạch kể lại đúng bài báo cảnh báo vừa đọc cho cả hai hiểu.",
            },
            {
                "id": "l8b",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ TƯ",
                "start": l8b_start,
                "window": r2(s7_end - l8b_start - 0.05),
                "text": "Ngắt mạng, tháo SIM! Em báo phòng, khóa ngân hàng, đặt lại máy, báo công an!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 36 tuổi, giữ cố định đúng âm sắc rõ chữ; dứt khoát, tỉnh táo thúc giục xử lý phút vàng ngay tại chỗ.",
            },
            {
                "id": "l9",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l9_start,
                "window": r2(s8_end - l9_start - 0.05),
                "text": "Thưởng Tết không cài tệp lạ: trắng màn hình, ngắt mạng, báo cả phòng ngay!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn rõ không cài tệp lạ, ngắt mạng và báo cả phòng ngay.",
            },
            {
                "id": "l10",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "IT PHÒNG TỐI",
                "start": l10_start,
                "window": r2(s10_end - l10_start - 0.05),
                "text": "Xong một phòng rồi. Làm thêm mấy vụ, coi sếp có thưởng thêm không!",
                "style": "Giọng nam miền Nam Sài Gòn 28 tuổi, giữ cố định đúng âm sắc trầm mượt lạnh tĩnh của tay kỹ thuật IT như ở câu l4; nhếch nhẹ giọng mỉa mai đầy toan tính trong phòng tối.",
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
                "Thưởng Tết chỉ kiểm tra qua kênh chính thức hoặc hỏi thẳng nhân sự, kế toán — không tải tệp cài đặt ngoài kho ứng dụng",
                "Cài tệp lạ rồi thấy màn hình trắng bất thường đừng tưởng sập web bỏ đi ngủ — đó là dấu hiệu máy có thể đang bị chiếm quyền",
                "Đồng nghiệp, người quen nhắn mượn tiền gấp ban đêm: luôn gọi điện thoại số thường xác minh trước khi chuyển khoản",
            ],
            "action": "Lỡ cài tệp lạ: ngắt Wi-Fi, tháo SIM ngay lập tức; mượn máy sạch báo cả phòng ngừng chuyển tiền, khóa ngân hàng, đặt lại gốc máy rồi trình báo cơ quan công an gần nhất!",
        },
        "disclaimer": {
            "start": s11_start,
            "end": s11_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo thủ đoạn gửi tệp cài đặt giả mạo tra cứu thưởng Tết.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "office", "start": s1_start, "end": s2_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s2_start, "end": s5_start, "gain_db": -8.5},
                {"preset": "office", "start": s5_start, "end": s10_start, "gain_db": -8.0},
                {"preset": "night_room", "start": s10_start, "end": s11_start, "gain_db": -8.0},
            ],
            "foley": [
                # s1: Hook sáng ở văn phòng
                {"preset": "footsteps", "at": 0.20, "gain_db": -1.5},
                {"preset": "low_accent", "at": 0.34, "dur": 0.78, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s1_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s2: Đêm qua vợ chồng đối thoại trên giường
                {"preset": "notification", "at": r2(s2_start + 0.24), "gain_db": 0.3},
                {"preset": "click", "at": r2(l2b_start + max(1.60, durs["l2b"] * 0.65)), "gain_db": -0.4},
                # s3: Tải tệp cài + bấm đại + bật màn hình trắng + buồn ngủ mai tính
                {"preset": "marker_draw", "at": s3_circle_at, "dur": 0.42, "gain_db": 0.4},
                {"preset": "click", "at": r2(s3_reveal_at - 0.38), "gain_db": 0.2},
                {"preset": "click", "at": r2(s3_reveal_at - 0.18), "gain_db": 0.2},
                {"preset": "low_accent", "at": s3_reveal_at, "dur": 0.78, "gain_db": 0.4},
                # s4: Split-screen phòng tối IT nhắn mượn tiền
                {"preset": "keyboard", "at": r2(s4_start + 0.28), "dur": 0.75, "gain_db": -0.5},
                {"preset": "message_send", "at": r2(s4_circle_at - 0.18), "gain_db": 0.3},
                {"preset": "marker_draw", "at": s4_circle_at, "dur": 0.46, "gain_db": 0.4},
                {"preset": "message_send", "at": r2(s4_circle_at + 0.50), "gain_db": 0.3},
                # s5: Cảnh câm điện ảnh mở máy sáng hôm sau nổ biên lai
                {"preset": "click", "at": r2(s5_start + 0.28), "gain_db": 0.1},
                {"preset": "notification", "at": r2(s5_reveal_at - 0.10), "gain_db": 0.4},
                {"preset": "bank_ting", "at": s5_reveal_at, "gain_db": 0.8},
                {"preset": "impact", "at": r2(s5_reveal_at + 0.08), "dur": 0.76, "gain_db": 0.9},
                {"preset": "notification", "at": r2(s5_reveal_at + 0.50), "gain_db": 0.4},
                {"preset": "notification", "at": r2(s5_reveal_at + 0.88), "gain_db": 0.3},
                # s6: Vỡ lẽ vòng Domino công sở
                {"preset": "low_accent", "at": r2(l7_start - 0.10), "dur": 0.75, "gain_db": 0.2},
                # s7: Chị Tư chỉ bài báo & Anh Ba tháo SIM
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.46, "gain_db": 0.4},
                {"preset": "click", "at": s7_reveal_at, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(s7_reveal_at + 0.12), "dur": 0.78, "gain_db": 0.2},
                # s8: Bóc trần
                {"preset": "glitch", "at": r2(s8_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s8_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s8_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s8_hl_at, "dur": 0.46, "gain_db": 0.6},
                # s10: Kết mở Anh IT phòng tối
                {"preset": "keyboard", "at": r2(s10_start + 0.22), "dur": 0.65, "gain_db": -0.4},
                {"preset": "click", "at": s10_reveal_at, "gain_db": 0.4},
                {"preset": "low_accent", "at": r2(s10_reveal_at + 0.10), "dur": 0.82, "gain_db": 0.5},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s2_start, "end": s3_start, "gain_db": -1.6},
                {"preset": "suspense_pulse", "start": s3_start, "end": s5_start, "gain_db": -0.7},
                {"preset": "action_climax", "start": s5_start, "end": s6_start, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s6_start, "end": s7_start, "gain_db": -1.4},
                {"preset": "suspense_pulse", "start": s7_start, "end": s8_start, "gain_db": -0.6},
                {"preset": "tension_drone", "start": s8_start, "end": s9_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s9_start, "end": s10_start, "gain_db": -0.2},
                {"preset": "tension_drone", "start": s10_start, "end": s11_start, "gain_db": 0.4},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Tối bấm xem thưởng Tết, sáng đồng nghiệp hỏi con cấp cứu? #shorts #tèocảnhgiác",
                "Tải tệp thưởng Tết ra màn hình trắng: Sáng cả phòng chuyển 15 triệu! #shorts",
                "Đồng nghiệp than thưởng Tết ít gửi link: Coi chừng sập cả phòng! #shorts #cảnhgiác",
            ],
            "description": (
                "Tối nhận link tra cứu thưởng Tết từ đúng đồng nghiệp thân, tải tệp cài đặt xong thấy màn hình trắng trơn nhưng quá buồn ngủ nên tặc lưỡi để mai tính — vì sao sáng lên công ty cả 4 anh em trong phòng đã chuyển vội 15 triệu?\n\n"
                "Trong tình huống cảnh giác mùa cuối năm này, Anh Ba đang nằm cùng vợ (Chị Ba) thì thấy tài khoản đồng nghiệp Tùng gửi bảng thưởng Tết theo hiệu suất kèm câu than ít quá. "
                "Vô trang giả đăng nhập không thấy bảng mà bắt tải tệp cài đặt, Anh Ba bấm đại rồi gặp màn hình trắng trơn; cả hai vợ chồng đều quá buồn ngủ nên tự an ủi chắc đông người sập web rồi ngủ quên dưới chế độ Không làm phiền tự hẹn giờ. "
                "Suốt đêm, tay kỹ thuật phòng tối đã chiếm quyền máy nhắn mượn tiền con cấp cứu khắp phòng, và sáng hôm sau cả hai mới vỡ lẽ chính Tùng cũng là nạn nhân bị chiếm máy trước đó.\n\n"
                "🔎 3 nguyên tắc cảnh giác mùa thưởng Tết cần nhớ kỹ:\n"
                "- Mọi thông tin lương thưởng chỉ kiểm tra qua kênh chính thức hoặc hỏi thẳng bộ phận nhân sự, kế toán — tuyệt đối không cài tệp ứng dụng ngoài kho chính thống.\n"
                "- Nếu lỡ cài tệp lạ thấy màn hình trắng hoặc đơ bất thường: ngắt Wi-Fi, tháo SIM ngay, mượn máy sạch báo cả phòng ngừng chuyển tiền, kiểm tra/khóa ngân hàng, khôi phục cài đặt gốc máy rồi trình báo cơ quan công an gần nhất.\n"
                "- Gặp người quen hay đồng nghiệp nhắn tin mượn tiền gấp ban đêm, luôn gọi điện thoại số thường để xác nhận trước khi chuyển khoản.\n\n"
                "👉 Chia sẻ ngay vào nhóm công ty và gia đình dịp cuối năm để không ai chủ quan trước những đường dẫn bảng thưởng lạ! "
                "Khi bình luận, vui lòng không đăng tên thật, tên công ty, số điện thoại hay số tài khoản; cảnh giác với mọi lời mời 'hỗ trợ lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Mùa cuối năm ai cũng ngóng thưởng Tết — đặc biệt khi tin nhắn lại đến từ đúng tài khoản đồng nghiệp thân kèm câu 'than ít quá'! "
                "(1) Tuyệt đối không cài tệp lạ ngoài kho ứng dụng để tra cứu lương thưởng hay quà Tết. "
                "(2) Lỡ bấm đại rồi thấy màn hình trắng/treo: đừng tự an ủi sập web rồi bỏ đi ngủ — hãy tắt Wi-Fi, tháo SIM ngay, mượn máy sạch báo cả phòng ngừng chuyển tiền, gọi số in mặt sau thẻ kiểm tra/khóa ngân hàng, đặt lại gốc máy rồi trình báo cơ quan công an gần nhất. "
                "(3) Thấy đồng nghiệp/người thân nhắn mượn tiền gấp ban đêm: luôn bấm gọi số điện thoại thường xác minh trước khi chuyển! "
                "(Lưu ý: không bình luận tên thật, tên công ty/ngân hàng, SĐT hay STK; tuyệt đối không tin các dịch vụ 'hỗ trợ lấy lại tiền' trên mạng nhé!)"
            ),
            "hashtags": ["#shorts", "#tèocảnhgiác", "#canhgiac"],
            "tags": [
                "bẫy thưởng Tết tệp cài đặt",
                "lừa đảo tra cứu thưởng Tết",
                "tải tệp lạ màn hình trắng",
                "chiếm quyền điện thoại ban đêm",
                "hack nick mượn tiền đồng nghiệp",
                "tèo cảnh giác",
                "vạn chuyện",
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
