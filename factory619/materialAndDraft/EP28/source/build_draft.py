# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory619/materialAndDraft/EP28` (`BayBuaAppTaiXe` · V2).

Nâng cấp V2 theo duyệt trực tiếp của Chủ kênh (18/12/2026):
  1. Đồng phục nhận diện tài xế công nghệ hư cấu (0 chữ/0 logo/0 màu hãng thật): áo khoác 2 tông xanh coban đậm
     phối cầu vai vàng ấm + dải phản quang bạc ngang ngực/cánh tay (áo Chị Lan bạc sờn màu vì chạy 5 năm),
     nón bảo hiểm đồng bộ, giá đỡ điện thoại gắn ghi-đông và thùng giao hàng xám trơn sau yên.
  2. Đẩy cao trào khúc can ngăn & không nghe ở `s1`: Chị Lan chồm tới nắm chặt cổ tay Hùng cảnh báo
     ("thấy mấy đứa khóa vĩnh viễn, bán xe trả nợ rồi!") → Hùng hất mạnh tay chị ra quay lưng bỏ đi (`s1_reveal` + `l1c`).
  3. Nhấn nhá nhịp chuỗi sụp đổ bằng 2 cảnh câm điện ảnh có khoảng thở & tiếng tim đập (`11 scenes`):
     - `s4a` (cảnh câm 2.2s đặt máy lên giá đỡ ghi-đông -> nổ đỏ ổ khóa vĩnh viễn) → `zoom_punch` sang `s4b` (cận mặt sốc + 0.55s lặng).
     - `s5` (split-screen cò mở khóa -> 0.38s ngập ngừng tim đập trước khi cắn răng chuyển + 0.45s chờ).
     - `s6a` (cảnh câm 2.4s vừa chuyển xong nổ dấu CHẶN đỏ + nón đồng phục rơi lăn xuống đường, Hùng gục vai) → `s6b` (Chị Lan chặn kịp mã độc).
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
        "l1a": 4.70,
        "l1b": 4.90,
        "l1c": 3.10,
        "l2a": 3.20,
        "l2b": 3.90,
        "l3": 5.20,
        "l4": 5.30,
        "l5a": 4.10,
        "l5b": 3.80,
        "l6a": 4.10,
        "l6b": 4.70,
        "l7": 7.68,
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
        "s1_hung_eye": [0.240, 0.500, 0.355, 0.540],
        "s1_hung_mouth": [0.265, 0.550, 0.335, 0.580],
        "s1_lan_eye": [0.650, 0.505, 0.765, 0.545],
        "s1_lan_mouth": [0.675, 0.555, 0.745, 0.585],
        "s1_phone_circle": [0.355, 0.655, 0.505, 0.742],
        "s2_hung_eye": [0.280, 0.528, 0.378, 0.560],
        "s2_hung_mouth": [0.298, 0.568, 0.358, 0.594],
        "s2_thodo_eye": [0.665, 0.530, 0.785, 0.566],
        "s2_thodo_mouth": [0.695, 0.570, 0.760, 0.595],
        "s2_phone_circle": [0.310, 0.818, 0.555, 0.892],
        "s3_hung_eye": [0.412, 0.422, 0.522, 0.456],
        "s3_hung_mouth": [0.420, 0.464, 0.482, 0.490],
        "s4a_lock_circle": [0.270, 0.250, 0.730, 0.640],
        "s4b_hung_eye": [0.405, 0.322, 0.580, 0.362],
        "s4b_hung_mouth": [0.440, 0.394, 0.532, 0.422],
        "s4b_lock_circle": [0.460, 0.520, 0.640, 0.635],
        "s5_top_hung_eye": [0.448, 0.278, 0.595, 0.332],
        "s5_top_hung_mouth": [0.500, 0.368, 0.588, 0.412],
        "s5_bot_lock_circle": [0.160, 0.545, 0.840, 0.765],
        "s6a_block_circle": [0.260, 0.220, 0.740, 0.560],
        "s6b_hung_eye": [0.325, 0.306, 0.445, 0.340],
        "s6b_hung_mouth": [0.348, 0.355, 0.412, 0.380],
        "s6b_lan_eye": [0.602, 0.346, 0.728, 0.378],
        "s6b_lan_mouth": [0.638, 0.394, 0.708, 0.418],
        "s6b_phone_circle": [0.385, 0.458, 0.605, 0.642],
        "s7_trap_circle": [0.145, 0.088, 0.865, 0.652],
        "s7_shield_highlight": [0.060, 0.704, 0.940, 0.720],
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

    # Scene 1: HOOK — Can ngăn gay gắt & Hùng hất tay không nghe!
    s1_start = 0.0
    l1a_start = 0.28
    l1b_start = r2(l1a_start + durs["l1a"] + 0.16)
    s1_reveal_at = r2(l1b_start + durs["l1b"] + 0.14)  # Hùng hất mạnh tay chị Lan ra!
    l1c_start = r2(s1_reveal_at + 0.16)
    s1_end = r2(l1c_start + durs["l1c"] + 0.34)

    # Scene 2: Quán cà phê cóc (2.5D #1) — Mặc đồng phục tài xế đưa máy cho Thợ độ cắm cáp
    s2_start = s1_end
    l2a_start = r2(s2_start + 0.30)
    l2b_start = r2(l2a_start + durs["l2a"] + 0.16)
    s2_circle_at = r2(l2a_start + 0.35)
    s2_end = r2(l2b_start + durs["l2b"] + 0.30)

    # Scene 3: Bả ngọt 3 ngày đầu — Ngồi xe đồng phục cười khẩy cà khịa
    s3_start = s2_end
    l3_start = r2(s3_start + 0.28)
    s3_reveal_at = r2(l3_start + max(0.70, durs["l3"] * 0.28))
    s3_end = r2(l3_start + durs["l3"] + 0.38)

    # === CHUỖI SỤP ĐỔ CÓ NHẤN NHÁ NHỊP & KHOẢNG THỞ ===
    # Scene 4A: CẢNH CÂM ĐIỆN ẢNH (2.25s · film_burn) — Đặt máy lên giá đỡ ghi-đông -> 0.75s tĩnh -> BÙM nổ đỏ khóa vĩnh viễn!
    s4a_start = s3_end
    s4a_reveal_at = r2(s4a_start + 0.75)
    s4a_circle_at = r2(s4a_reveal_at + 0.20)
    s4a_end = r2(s4a_start + 2.25)

    # Scene 4B: Cận mặt sốc (zoom_punch) — 0.36s nhịp hụt hơi tim đập rồi vỡ òa + 0.55s khoảng lặng cuối cảnh!
    s4b_start = s4a_end
    l4_start = r2(s4b_start + 0.36)
    s4b_circle_at = r2(l4_start + 0.40)
    s4b_end = r2(l4_start + durs["l4"] + 0.55)

    # Scene 5: Cao trào 2 (split_screen) — Cò mở khóa ép 3 triệu → 0.38s ngập ngừng tim đập → cắn răng chuyển → 0.45s im lặng chờ đợi!
    s5_start = s4b_end
    l5a_start = r2(s5_start + 0.30)
    s5_circle_at = r2(l5a_start + 0.45)
    l5b_start = r2(l5a_start + durs["l5a"] + 0.38)
    s5_end = r2(l5b_start + durs["l5b"] + 0.48)

    # Scene 6A: CẢNH CÂM SỤP ĐỔ (2.40s · flash_red) — Chuyển xong -> BÙM dấu CHẶN đỏ + nón đồng phục rơi lăn xuống đường, Hùng gục vai!
    s6a_start = s5_end
    s6a_reveal_at = r2(s6a_start + 0.65)
    s6a_circle_at = r2(s6a_reveal_at + 0.20)
    s6a_end = r2(s6a_start + 2.40)

    # Scene 6B: Hậu quả & Chị Lan chặn kịp mã độc (2.5D #2) — 0.38s nhịp lặng vỡ giọng + 0.35s Chị Lan giật máy soi thấy công tắc đỏ!
    s6b_start = s6a_end
    l6a_start = r2(s6b_start + 0.36)
    l6b_start = r2(l6a_start + durs["l6a"] + 0.34)
    s6b_circle_at = r2(l6b_start + 0.50)
    s6b_end = r2(l6b_start + durs["l6b"] + 0.38)

    # Scene 7: Bóc trần 4 mũi nguy hiểm (l7 Người Bóc Trần)
    s7_start = s6b_end
    l7_start = r2(s7_start + 0.32)
    s7_reveal_at = r2(l7_start + max(0.70, durs["l7"] * 0.22))
    s7_circle_at = r2(s7_reveal_at + 0.26)
    s7_hl_at = r2(l7_start + max(1.90, durs["l7"] * 0.56))
    s7_end = r2(l7_start + durs["l7"] + 0.38)

    # Scene 8: Thẻ NHỚ KỸ (5.0s không thoại trên nền sáng dịu sáng hôm sau)
    s8_start = s7_end
    s8_end = r2(s8_start + 5.00)

    # Scene 9: Cắt đen + Bảng LƯU Ý hư cấu hóa (2.7s không thoại)
    s9_start = s8_end
    s9_end = r2(s9_start + 2.70)

    total_dur = s9_end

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
        "episode_id": "EP28",
        "slug": "BayBuaAppTaiXe",
        "title": "Bùa Định Vị Kéo Cuốc: Cãi Lời Chị Tài Xế 5 Năm, Mất Nghề & Bay Thêm 3 Triệu!",
        "version": "v2-level3-teo-canh-giac-real-tts" if has_real_tts else "v2-level3-teo-canh-giac-draft",
        "scam_family": "VAR-DEV-05",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC",
        },
        "hook": {
            "kicker": "BÙA ĐỊNH VỊ KÉO CUỐC SÂN BAY",
            "title": "Cãi lời chị tài xế 5 năm: Mất nghề vĩnh viễn, bay thêm 3 triệu!",
            "start": 0.25,
            "end": r2(min(5.00, l1b_start - 0.15)),
        },
        "scenes": [
            {
                "id": "s1_hook_can_ngan_khong_nghe",
                "image": "assets/s1.jpg",
                "start": s1_start,
                "end": s1_end,
                "beat_type": "establishing",
                "motion_level": "C",
                "motion_intent": "Hook quán trà đá vỉa hè đồng phục tài xế phản quang: Hùng đòi qua thợ độ thả ghim sân bay ↔ Chị Lan chồm tới nắm cổ tay cản gắt → detail_reveal Hùng hất tay quay lưng cãi lời bỏ đi + Living-Char Hùng & Chị Lan + shakes khớp cú hất tay",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.50], [0.46, 0.47]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_hung_blink.jpg",
                        "region": rois["s1_hung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_reveal_at, 1.05, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l1a"],
                        "region": rois["s1_hung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_hung_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_hung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s1_lan_blink.jpg",
                        "region": rois["s1_lan_eye"],
                        "feather": 0.008,
                        "times": blink_times(s1_start, s1_reveal_at, 1.70, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l1b"],
                        "region": rois["s1_lan_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s1_lan_mouth_closed.jpg",
                        "mid_image": "assets/s1.jpg",
                        "open_image": "assets/s1_lan_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                    },
                    {
                        "type": "detail_reveal",
                        "image": "assets/s1_reveal.jpg",
                        "at": s1_reveal_at,
                        "dur": 0.24,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.004,
                    },
                ],
                "shakes": [{"at": s1_reveal_at, "amp": 7}],
            },
            {
                "id": "s2_quan_ca_phe_tho_do",
                "image": "assets/s2.jpg",
                "start": s2_start,
                "end": s2_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #1 quán cà phê cóc: Hùng mặc đồng phục tài xế phản quang ngồi đối diện Thợ độ cắm cáp laptop vô điện thoại bật cảnh báo đỏ quyền đọc màn hình + Rack Focus + Breathing + Head Micro-Tilt + Living-Char Hùng & Thợ độ + red_circle_draw + screen_glow",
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
                            "tilt_speaker": "ke_ngot_ngao_nam",
                            "tilt_line_ids": ["l2b"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_hung_blink.jpg",
                        "region": rois["s2_hung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.10, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l2a"],
                        "region": rois["s2_hung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_hung_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_hung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s2_thodo_blink.jpg",
                        "region": rois["s2_thodo_eye"],
                        "feather": 0.008,
                        "times": blink_times(s2_start, s2_end, 1.75, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "ke_ngot_ngao_nam",
                        "line_ids": ["l2b"],
                        "region": rois["s2_thodo_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s2_thodo_mouth_closed.jpg",
                        "mid_image": "assets/s2.jpg",
                        "open_image": "assets/s2_thodo_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s2_phone_circle"],
                        "at": s2_circle_at,
                        "dur": 0.45,
                        "end": r2(s2_end - 0.12),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.435, 0.838],
                        "radius": [0.20, 0.14],
                        "color": [255, 85, 85],
                        "intensity": 0.20,
                        "mode": "pulse",
                        "start": s2_circle_at,
                        "end": r2(s2_end - 0.10),
                        "fade": 0.20,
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
                "id": "s3_ba_ngot_tha_ghim_san_bay",
                "image": "assets/s3.jpg",
                "start": s3_start,
                "end": s3_end,
                "beat_type": "suspicion",
                "motion_level": "C",
                "motion_intent": "Bả ngọt 3 ngày đầu: Hùng mặc đồng phục ngồi xe máy có giá đỡ điện thoại & thùng giao hàng sau yên → detail_reveal chấm ghim nhảy thẳng vô sảnh sân bay & nổ cuốc tiền trăm + Living-Char Hùng + screen_glow",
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
                        "dur": 0.32,
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s3_hung_blink.jpg",
                        "region": rois["s3_hung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s3_start, s3_end, 1.05, 2.75),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l3"],
                        "region": rois["s3_hung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s3_hung_mouth_closed.jpg",
                        "mid_image": "assets/s3.jpg",
                        "open_image": "assets/s3_hung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "screen_glow",
                        "pos": [0.630, 0.665],
                        "radius": [0.22, 0.16],
                        "color": [70, 235, 145],
                        "intensity": 0.24,
                        "mode": "pulse",
                        "start": s3_reveal_at,
                        "end": r2(s3_end - 0.08),
                        "fade": 0.20,
                    },
                    {
                        "type": "color_mood",
                        "mood": "warm_daily",
                        "strength": 0.12,
                        "vignette": 0.10,
                        "grain": 0.004,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.25},
            },
            {
                "id": "s4a_cam_no_khoa_vinh_vien",
                "image": "assets/s4a.jpg",
                "start": s4a_start,
                "end": s4a_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cảnh câm điện ảnh 2.25s (Cú đánh 1 · film_burn): Cận điện thoại kẹp trên giá đỡ ghi-đông xe máy sáng sớm → 0.75s tĩnh → detail_reveal BÙM màn hình nổ đỏ rực ổ khóa vĩnh viễn + ghim gạch chéo + ví treo cứng + red_circle_draw + chromatic_pulse + shakes",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.10],
                    "focus": [[0.50, 0.48], [0.50, 0.44]],
                    "wobble": "none",
                    "easing": "ease_out",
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
                        "region": rois["s4a_lock_circle"],
                        "at": s4a_circle_at,
                        "dur": 0.42,
                        "end": r2(s4a_end - 0.08),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s4a_reveal_at,
                        "dur": 0.28,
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
                "shakes": [{"at": s4a_reveal_at, "amp": 12}],
                "transition_in": {"type": "film_burn", "dur": 0.36},
            },
            {
                "id": "s4b_soc_khoa_nghe_gop_xe",
                "image": "assets/s4b.jpg",
                "start": s4b_start,
                "end": s4b_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Phản ứng cú đánh 1 (zoom_punch + slow_pull_out): Cận mặt Hùng mặc đồng phục tài xế tái mét ánh đỏ hắt lên mặt, 0.36s nhịp hụt hơi rồi vỡ òa + 4-state Hùng #1 + red_circle_draw + 0.55s khoảng lặng tuyệt vọng cuối cảnh",
                "motion": {
                    "preset": "slow_pull_out",
                    "scale": [1.08, 1.02],
                    "focus": [[0.50, 0.44], [0.50, 0.48]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s4b_hung_blink.jpg",
                        "region": rois["s4b_hung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s4b_start, s4b_end, 1.15, 2.85),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l4"],
                        "region": rois["s4b_hung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s4b.jpg",
                        "mid_image": "assets/s4b_hung_mouth_mid.jpg",
                        "open_image": "assets/s4b_hung_mouth_open.jpg",
                        "round_image": "assets/s4b_hung_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.58,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s4b_lock_circle"],
                        "at": s4b_circle_at,
                        "dur": 0.44,
                        "end": r2(s4b_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "color_mood",
                        "mood": "high_tension",
                        "strength": 0.16,
                        "vignette": 0.16,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "zoom_punch", "dur": 0.24},
            },
            {
                "id": "s5_split_co_mo_khoa_noi_bo",
                "image": "assets/s5_bot.jpg",
                "start": s5_start,
                "end": s5_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cú đánh 2 (Level 3 split_screen): Panel trên Hùng mặc đồng phục tài xế ngồi thụp lề đường cạnh bánh xe, ngập ngừng 0.38s tim đập rồi cắn răng chuyển 3 triệu + Living-Char Hùng ↔ Panel dưới Cò mở khóa ẩn mặt phòng tối + waveform + red_circle_draw",
                "split_screen": {
                    "layout": "horizontal",
                    "ratio": 0.50,
                    "divider_width": 6,
                    "inactive_dim": 0.14,
                    "slide_in_dur": 0.26,
                    "panels": [
                        {
                            "image": "assets/s5_top.jpg",
                            "speaker": "anh_ba",
                            "line_ids": ["l5b"],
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
                                    "image": "assets/s5_top_hung_blink.jpg",
                                    "region": rois["s5_top_hung_eye"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "times": blink_times(s5_start, s5_end, 1.15, 2.85),
                                    "close_dur": 0.055,
                                    "hold_dur": 0.045,
                                    "open_dur": 0.085,
                                },
                                {
                                    "type": "mouth_sync",
                                    "speaker": "anh_ba",
                                    "line_ids": ["l5b"],
                                    "region": rois["s5_top_hung_mouth"],
                                    "region_space": "source",
                                    "feather": 0.008,
                                    "closed_image": "assets/s5_top_hung_mouth_closed.jpg",
                                    "mid_image": "assets/s5_top.jpg",
                                    "open_image": "assets/s5_top_hung_mouth_open.jpg",
                                    "fps": 12,
                                    "thresh_mid": 0.14,
                                    "thresh_open": 0.58,
                                },
                            ],
                        },
                        {
                            "image": "assets/s5_bot.jpg",
                            "speaker": "ke_gia_danh",
                            "line_ids": ["l5a"],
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
                        "region": rois["s5_bot_lock_circle"],
                        "at": s5_circle_at,
                        "dur": 0.48,
                        "end": r2(s5_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                ],
                "transition_in": {"type": "whip_pan_left", "dur": 0.25},
            },
            {
                "id": "s6a_cam_bi_chan_guc_nga",
                "image": "assets/s6a.jpg",
                "start": s6a_start,
                "end": s6a_end,
                "beat_type": "climax",
                "motion_level": "C",
                "motion_intent": "Cảnh câm sụp đổ 2.40s (Cú đánh 3 · flash_red): Bàn tay Hùng cầm điện thoại vừa báo trừ tiền → 0.65s im lặng → detail_reveal BÙM dấu CHẶN đỏ rực & nón bảo hiểm đồng phục rơi lăn xuống mặt đường nhựa, Hùng gục vai sụp đổ + chromatic_pulse + shakes",
                "motion": {
                    "preset": "slow_push_in",
                    "scale": [1.02, 1.09],
                    "focus": [[0.50, 0.48], [0.50, 0.52]],
                    "wobble": "none",
                    "easing": "ease_out",
                },
                "detail_fx": [
                    {
                        "type": "detail_reveal",
                        "image": "assets/s6a_reveal.jpg",
                        "at": s6a_reveal_at,
                        "dur": 0.24,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s6a_block_circle"],
                        "at": s6a_circle_at,
                        "dur": 0.42,
                        "end": r2(s6a_end - 0.08),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "chromatic_pulse",
                        "at": s6a_reveal_at,
                        "dur": 0.28,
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
                "shakes": [{"at": s6a_reveal_at, "amp": 11}],
                "transition_in": {"type": "flash_red", "dur": 0.22},
            },
            {
                "id": "s6b_cu_sap_kep_chi_lan_chan_kip",
                "image": "assets/s6b.jpg",
                "start": s6b_start,
                "end": s6b_end,
                "beat_type": "information",
                "motion_level": "B",
                "motion_intent": "2.5D Parallax #2 bên lề đường: Hùng mặc đồng phục tài xế thất thần vỡ giọng (bay 4 triệu & mất nghề) ↔ Chị Lan mặc đồng phục sờn chạy 5 năm tấp tới soi máy phát hiện công tắc quyền đọc màn hình bật đỏ, gạt tắt mạng gấp + RackFocus + Breathing + HeadTilt + 4-state Chị Lan #2 + Living-Char Hùng + red_circle_draw",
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
                            "blur_at": r2(l6b_start),
                            "blur_dur": 1.8,
                        },
                        {
                            "role": "fg",
                            "image": "assets/s6b_fg.png",
                            "depth": 1.22,
                            "breathe_y": 1.5,
                            "breathe_period": 3.8,
                            "head_tilt_deg": 0.8,
                            "head_pivot": [0.55, 0.72],
                            "tilt_speaker": "chi_tu",
                            "tilt_line_ids": ["l6b"],
                        },
                    ],
                },
                "detail_fx": [
                    {
                        "type": "eye_blink",
                        "image": "assets/s6b_hung_blink.jpg",
                        "region": rois["s6b_hung_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6b_start, s6b_end, 1.05, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "anh_ba",
                        "line_ids": ["l6a"],
                        "region": rois["s6b_hung_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6b_hung_mouth_closed.jpg",
                        "mid_image": "assets/s6b.jpg",
                        "open_image": "assets/s6b_hung_mouth_open.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "eye_blink",
                        "image": "assets/s6b_lan_blink.jpg",
                        "region": rois["s6b_lan_eye"],
                        "feather": 0.008,
                        "times": blink_times(s6b_start, s6b_end, 1.70, 2.9),
                        "close_dur": 0.055,
                        "hold_dur": 0.045,
                        "open_dur": 0.085,
                        "layer": "fg",
                    },
                    {
                        "type": "mouth_sync",
                        "speaker": "chi_tu",
                        "line_ids": ["l6b"],
                        "region": rois["s6b_lan_mouth"],
                        "feather": 0.008,
                        "closed_image": "assets/s6b.jpg",
                        "mid_image": "assets/s6b_lan_mouth_mid.jpg",
                        "open_image": "assets/s6b_lan_mouth_open.jpg",
                        "round_image": "assets/s6b_lan_mouth_round.jpg",
                        "fps": 12,
                        "thresh_mid": 0.14,
                        "thresh_open": 0.60,
                        "layer": "fg",
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s6b_phone_circle"],
                        "at": s6b_circle_at,
                        "dur": 0.48,
                        "end": r2(s6b_end - 0.15),
                        "style": "circle",
                        "color": [238, 65, 65],
                    },
                    {
                        "type": "color_mood",
                        "mood": "cold_suspicion",
                        "strength": 0.14,
                        "vignette": 0.12,
                        "grain": 0.005,
                    },
                ],
                "transition_in": {"type": "dissolve", "dur": 0.28},
            },
            {
                "id": "s7_boc_tran_bon_mui_nguy_hiem",
                "image": "assets/s7.jpg",
                "start": s7_start,
                "end": s7_end,
                "beat_type": "anomaly",
                "motion_level": "C",
                "motion_intent": "Đồ họa bóc trần 1 câu duy nhất: kính lúp đỏ soi từ Ghim ảo + Bánh răng bản độ tỏa 4 mũi đỏ vs khiên xanh ngọc điện thoại sạch & ứng dụng chính thức + detail_reveal + red_circle_draw + highlighter_sweep + ambient_particles",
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
                        "dur": 0.42,
                    },
                    {
                        "type": "red_circle_draw",
                        "region": rois["s7_trap_circle"],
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
                        "dur": 0.48,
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
                "motion_intent": "Nền sáng dịu sáng hôm sau bên quán trà đá: cả hai mặc đồng phục tài xế gọn gàng, Hùng đặt lại gốc máy sạch bên cạnh Chị Lan hiển thị Thẻ NHỚ KỸ (5.0s, không thoại)",
                "motion": {"preset": "static_hold", "wobble": "none"},
                "transition_in": {"type": "fade_black", "dur": 0.40},
            },
            {
                "id": "s9_black_disclaimer",
                "image": "assets/s9_black.jpg",
                "start": s9_start,
                "end": s9_end,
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
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "speaker_label": "Hùng – nam tài xế xe công nghệ (29 tuổi)",
                "start": l1a_start,
                "window": r2(l1b_start - l1a_start - 0.05),
                "text": "Nắng muốn xỉu mà ế nhệ! Em qua thợ độ thả ghim sân bay, chớp cuốc luôn!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, khỏe, thẳng tính và đang bực bội nóng máu giữa trưa nắng ế cuốc; nói nhanh, bốc đồng kiểu anh em tài xế ngoài đường đang tính đi đường tắt.",
            },
            {
                "id": "l1b",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ LAN",
                "speaker_label": "Chị Lan – nữ tài xế chạy 5 năm (37 tuổi)",
                "start": l1b_start,
                "window": r2(s1_reveal_at - l1b_start - 0.04),
                "text": "Dừng lại! Chị chạy năm năm thấy mấy đứa khóa vĩnh viễn, bán xe trả nợ rồi!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 37 tuổi, đanh thép, gấp gáp và đầy sức nặng từng trải như người chị chạy xe công nghệ lâu năm đang chồm tới nắm tay cản quyết liệt đàn em.",
            },
            {
                "id": "l1c",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l1c_start,
                "window": r2(s1_end - l1c_start - 0.05),
                "text": "Chị nhát thì chạy lẹt đẹt đi! Em tự lo được!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc như câu đầu; gắt gỏng, kiêu ngạo, tự ái và bướng bỉnh hất tay bỏ đi không nghe lời khuyên.",
            },
            {
                "id": "l2a",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l2a_start,
                "window": r2(l2b_start - l2a_start - 0.05),
                "text": "Ủa, máy báo đỏ quyền đọc màn hình kìa… có sao không ông?",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc; lúc này hơi khựng lại, cảnh giác hỏi thẳng gã thợ độ máy.",
            },
            {
                "id": "l2b",
                "speaker": "ke_ngot_ngao_nam",
                "af": "default",
                "label_short": "THỢ ĐỘ",
                "speaker_label": "Thợ độ máy quán cà phê (~32 tuổi)",
                "start": l2b_start,
                "window": r2(s2_end - l2b_start - 0.05),
                "text": "Bản độ phải đọc màn hình mới chớp cuốc chứ! Một triệu, bao mượt!",
                "style": "Giọng nam miền Nam Sài Gòn 32 tuổi, trơn tru, tỉnh bơ và ranh mãnh kiểu tay thợ chợ đen ngoài quán cà phê; gạt phắt nỗi lo của khách bằng lời giải thích xuôi tai rồi chốt giá gọn lẹ.",
            },
            {
                "id": "l3",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l3_start,
                "window": r2(s3_end - l3_start - 0.05),
                "text": "Bà chị cứ hù! Ngồi vỉa hè ghim nhảy sân bay, hai ngày hồi vốn rồi!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc; hả hê, cười khẩy tự đắc khoái chí khi thấy cuốc sân bay nổ liên tục.",
            },
            {
                "id": "l4",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l4_start,
                "window": r2(s4b_end - l4_start - 0.15),
                "text": "Khóa vĩnh viễn theo căn cước, treo luôn ví?! Tiền góp xe tháng này lấy gì đóng?!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc; hoảng hốt rụng rời, hơi thở gấp và bàng hoàng tột độ khi bị khóa vĩnh viễn, lo sợ tiền trả góp xe.",
            },
            {
                "id": "l5a",
                "speaker": "ke_gia_danh",
                "af": "default",
                "label_short": "CÒ MỞ KHÓA",
                "speaker_label": "Cò mở khóa nội bộ phòng tối (ẩn mặt)",
                "start": l5a_start,
                "window": r2(l5b_start - l5a_start - 0.15),
                "text": "Ca lỗi định vị nặng lắm, chuyển ba triệu lo hồ sơ nội bộ, chiều mở liền!",
                "style": "Giọng nam miền Nam Sài Gòn 40 tuổi, trầm chắc, lạnh và dồn dập; tạo áp lực mức độ nặng rồi hứa hẹn mở lại ngay trong chiều để ép nạn nhân chuyển tiền liền.",
            },
            {
                "id": "l5b",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l5b_start,
                "window": r2(s5_end - l5b_start - 0.15),
                "text": "Xót đứt ruột… cứu được cái nghề thì đành liều!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc; nặng trĩu, ngập ngừng cắn răng xót tiền nhưng đành bấm bụng liều chuyển để cứu nghề.",
            },
            {
                "id": "l6a",
                "speaker": "anh_ba",
                "af": "default",
                "label_short": "HÙNG",
                "start": l6a_start,
                "window": r2(l6b_start - l6a_start - 0.12),
                "text": "Nó chặn rồi… bay bốn triệu, mất trắng luôn cái nghề!",
                "style": "Giọng nam miền Nam Sài Gòn 29 tuổi, giữ cố định âm sắc; vỡ giọng, chậm rãi thất thần, hụt hẫng rã rời hoàn toàn sau khi bị chặn mất hút.",
            },
            {
                "id": "l6b",
                "speaker": "chi_tu",
                "af": "default",
                "label_short": "CHỊ LAN",
                "start": l6b_start,
                "window": r2(s6b_end - l6b_start - 0.05),
                "text": "Chị cản không nghe! Ứng dụng độ đang đọc màn hình, tắt mạng khóa thẻ kẻo bay tiền!",
                "style": "Giọng phụ nữ miền Nam Sài Gòn 37 tuổi, giữ cố định âm sắc sắc sảo đanh thép như câu đầu; vừa trách thẳng vừa gấp gáp dứt khoát giục đàn em tắt mạng, khóa thẻ ngay cứu ngân hàng.",
            },
            {
                "id": "l7",
                "speaker": "nguoi_boc_tran",
                "af": "default",
                "label_short": "BÓC TRẦN",
                "start": l7_start,
                "window": r2(s7_end - l7_start - 0.05),
                "text": "Bùa định vị, cài bản độ: mất nghề, dính cò mở khóa, rước mã độc, dễ vướng án hình sự!",
                "style": "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam, trầm tĩnh, sắc bén và đáng tin như người anh lớn nhắc nhở người nhà; nhấn rành mạch 4 hệ lụy của việc bùa định vị và cài bản độ.",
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
                "Bản độ kéo cuốc, thả ghim ảo: hãng khóa vĩnh viễn & dễ vướng pháp lý",
                "Không có 'cò mở khóa nội bộ' — chuyển tiền xong là bị chặn ngay",
                "Bản độ bật quyền đọc màn hình là cửa sau dễ lộ ví & ngân hàng",
            ],
            "action": "Chỉ dùng ứng dụng chính thức · Lỡ cài bản độ: tắt mạng ngay, dùng máy sạch khóa thẻ rồi đặt lại gốc máy!",
        },
        "disclaimer": {
            "start": s9_start,
            "end": s9_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống được dựng lại để cảnh báo rủi ro khi cài ứng dụng can thiệp định vị và tin dịch vụ mở khóa tài khoản.",
                "Nhân vật, tên, số liệu đều là hư cấu.",
                "Không phản ánh hay cáo buộc cá nhân, hãng xe hay tổ chức cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.0,
            "ambience": [
                {"preset": "street", "start": s1_start, "end": s4a_start, "gain_db": -9.0},
                {"preset": "night_room", "start": s4a_start, "end": s6b_start, "gain_db": -8.0},
                {"preset": "street", "start": s6b_start, "end": s7_start, "gain_db": -9.5},
                {"preset": "room_tone", "start": s7_start, "end": s9_start, "gain_db": -9.0},
            ],
            "foley": [
                # s1: Hook can ngăn & cú hất tay bỏ đi
                {"preset": "low_accent", "at": 0.30, "dur": 0.65, "gain_db": 0.3},
                {"preset": "impact", "at": s1_reveal_at, "dur": 0.50, "gain_db": 0.4},
                # s2: Quán cà phê độ máy
                {"preset": "click", "at": r2(s2_start + 0.20), "gain_db": 0.3},
                {"preset": "marker_draw", "at": s2_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s3: Bả ngọt thả ghim sân bay
                {"preset": "notification", "at": s3_reveal_at, "gain_db": 0.4},
                {"preset": "bank_ting", "at": r2(s3_reveal_at + 0.30), "gain_db": 0.2},
                # s4a: CẢNH CÂM CÚ ĐÁNH 1 — đặt máy ghi-đông -> nổ đỏ khóa vĩnh viễn!
                {"preset": "click", "at": r2(s4a_start + 0.30), "gain_db": 0.3},
                {"preset": "impact", "at": s4a_reveal_at, "dur": 0.75, "gain_db": 1.0},
                {"preset": "marker_draw", "at": s4a_circle_at, "dur": 0.42, "gain_db": 0.5},
                # s4b: Phản ứng cận mặt sốc + nhịp tim đập
                {"preset": "heartbeat", "at": r2(s4b_start + 0.12), "dur": 1.30, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s4b_circle_at, "dur": 0.44, "gain_db": 0.4},
                # s5: Split-screen cò mở khóa + nhịp ngập ngừng tim đập + bấm chuyển
                {"preset": "keyboard", "at": r2(l5a_start - 0.08), "dur": 0.55, "gain_db": -0.4},
                {"preset": "marker_draw", "at": s5_circle_at, "dur": 0.46, "gain_db": 0.4},
                {"preset": "heartbeat", "at": r2(l5b_start - 0.34), "dur": 1.10, "gain_db": 0.5},
                {"preset": "message_send", "at": r2(s5_end - 0.36), "gain_db": 0.4},
                # s6a: CẢNH CÂM CÚ ĐÁNH 3 — dấu CHẶN đỏ + nón rơi, Hùng gục vai!
                {"preset": "glitch", "at": r2(s6a_reveal_at - 0.04), "dur": 0.30, "gain_db": 0.7},
                {"preset": "impact", "at": s6a_reveal_at, "dur": 0.78, "gain_db": 1.0},
                {"preset": "marker_draw", "at": s6a_circle_at, "dur": 0.42, "gain_db": 0.5},
                # s6b: Hùng vỡ giọng & Chị Lan chặn kịp mã độc
                {"preset": "low_accent", "at": r2(s6b_start + 0.20), "dur": 0.68, "gain_db": 0.3},
                {"preset": "marker_draw", "at": s6b_circle_at, "dur": 0.46, "gain_db": 0.5},
                {"preset": "click", "at": r2(s6b_circle_at + 0.35), "gain_db": 0.4},
                # s7: Bóc trần 4 mũi nguy hiểm
                {"preset": "glitch", "at": r2(s7_start + 0.05), "dur": 0.34, "gain_db": 0.8},
                {"preset": "low_accent", "at": s7_reveal_at, "dur": 0.80, "gain_db": 0.4},
                {"preset": "marker_draw", "at": s7_circle_at, "dur": 0.46, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s7_hl_at, "dur": 0.46, "gain_db": 0.6},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s1_start, "end": s2_start, "gain_db": -0.9},
                {"preset": "investigative_story", "start": s2_start, "end": s4a_start, "gain_db": -1.4},
                {"preset": "action_climax", "start": s4a_start, "end": s6b_start, "gain_db": -0.7},
                {"preset": "investigative_story", "start": s6b_start, "end": s7_start, "gain_db": -1.2},
                {"preset": "tension_drone", "start": s7_start, "end": s8_start, "gain_db": 0.2},
                {"preset": "warm_outro", "start": s8_start, "end": s9_start, "gain_db": -0.2},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Độ máy thả ghim sân bay 1 triệu: Mất nghề, bay thêm 3 triệu! #shorts #teocanhgiac",
                "Cãi lời chị tài xế 5 năm đi cài bản độ: Cái kết đắng không ngờ! #shorts #teocanhgiac",
                "Bật quyền đọc màn hình để tự chớp cuốc: Tắt mạng gấp kẻo bay tiền! #shorts #teocanhgiac",
            ],
            "description": (
                "Bỏ 1 triệu cài ứng dụng độ thả ghim sân bay bất chấp chị tài xế 5 năm níu tay can ngăn — vì sao chỉ 3 ngày sau Hùng mất trắng nghề lẫn thêm 3 triệu?\n\n"
                "Trưa nắng ế cuốc, Hùng phớt lờ lời khuyên của Chị Lan để ra quán cà phê cắm cáp cài bản độ kéo cuốc và tự tay bấm cho phép cảnh báo đỏ quyền đọc màn hình. "
                "Vui chưa được 3 hôm thì sáng sớm đầu hẻm màn hình nổ đỏ khóa vĩnh viễn theo căn cước & treo ví; hoảng loạn lo tiền góp xe, Hùng đâm đầu vào 'cò mở khóa hồ sơ nội bộ' mất thêm 3 triệu rồi bị chặn trắng — may có Chị Lan chạy ngang phát hiện ứng dụng độ vẫn đang đọc màn hình và giục tắt mạng, khóa thẻ kịp lúc.\n\n"
                "🔎 3 điều anh em tài xế công nghệ nhớ kỹ để giữ cần câu cơm:\n"
                "- Không cài bản độ ngoài kho, không thả ghim định vị ảo hay đưa máy cho thợ lạ can thiệp: hãng quét ra là khóa vĩnh viễn theo căn cước & thiết bị, lại dễ vướng rủi ro pháp lý.\n"
                "- Không bao giờ có 'cò mở khóa hồ sơ nội bộ trong ngày' — mọi khiếu nại chỉ làm qua kênh hỗ trợ chính thức của hãng.\n"
                "- Lỡ cài ứng dụng độ có bật quyền đọc màn hình: lập tức tắt Wi-Fi/4G, không đăng nhập ngân hàng trên máy đó, dùng máy sạch gọi tổng đài sau thẻ khóa tạm thời rồi đặt lại cài đặt gốc máy.\n\n"
                "👉 Chia sẻ ngay cho anh em chạy xe công nghệ cùng cảnh giác! "
                "Khi bình luận, vui lòng không đăng tên thật, tên hãng xe/ngân hàng, biển số, số điện thoại hay số tài khoản; cảnh giác mọi lời mời 'hỗ trợ mở khóa' hay 'lấy lại tiền'."
            ),
            "pinned_comment": (
                "📌 Anh em chạy xe công nghệ hay thấy quảng cáo 'bản độ thả ghim sân bay' và 'nhận mở khóa tài khoản vĩnh viễn' — nhớ kỹ 3 nguyên tắc giữ nghề này nhé!\n"
                "1️⃣ Không cài bản độ ngoài kho, không thả ghim ảo: hãng quét ra là khóa vĩnh viễn theo căn cước & thiết bị, hành vi can thiệp hệ thống còn có nguy cơ vướng án hình sự.\n"
                "2️⃣ Không có chuyện 'cò lo hồ sơ nội bộ mở khóa trong ngày' — chuyển tiền xong là bị chặn ngay.\n"
                "3️⃣ Lỡ cài ứng dụng độ & bật quyền đọc màn hình: tắt mạng ngay lập tức, KHÔNG đăng nhập ngân hàng trên máy đó, lấy máy sạch khóa thẻ rồi đặt lại gốc máy!\n"
                "(Lưu ý: không bình luận tên thật, tên hãng/ngân hàng, biển số, SĐT hay STK nhé!)"
            ),
            "hashtags": ["#shorts", "#teocanhgiac", "#canhgiac"],
            "tags": [
                "cảnh giác tài xế công nghệ",
                "bùa định vị kéo cuốc",
                "cài bản độ bắt cuốc",
                "lừa đảo mở khóa tài khoản tài xế",
                "quyền đọc màn hình điện thoại",
                "mã độc ứng dụng ngoài kho",
                "tèo cảnh giác",
                "shorts",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Kỹ Năng Cảnh Giác & An Toàn Đời Thực",
            "thumbnail_sec": r2(s4a_reveal_at + 0.15),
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
