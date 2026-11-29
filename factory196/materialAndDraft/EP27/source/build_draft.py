# -*- coding: utf-8 -*-
"""
Trình biên dịch `factory196/materialAndDraft/EP27/episode.json` – Tập EP27:
"Sau khoản nợ cuối cùng" (16:9 Long-form · Tập đặc biệt Đêm Giao Thừa · v5-tet2027-level3-style).

Chuẩn Luật Kế Thừa Cộng Dồn HRN-MOTION-L3.0 (CHECK 1 -> CHECK 2 -> CHECK 3)
& Phong cách Hình ảnh mới (CAST_AND_VISUAL_STYLE.md):
  - Visual Style Focus (tập trung tâm lý gia đình): cập nhật gọn Hệ B (đầm ngắn đỏ đô trầm) cho Cô Hạnh
    ở 3 cảnh dụ vay (`c04`, `c05`, `c06`), giữ nguyên toàn bộ 24 cảnh gia đình còn lại để giữ trọn chiều sâu tâm lý.
  - CHECK 1 (Level 1): Bảo toàn 100% 64 câu thoại TTS thật (449.57s, KHÔNG re-synth Gate 2),
    13 chat bubbles, 8 chapters/epilogue cards, red_flags, disclaimer, ambience, bgm, duck_extra,
    toàn bộ foley gốc (+ foley Level 3 tinh tế khớp bubble & mốc vật chứng).
  - CHECK 2 (Level 2 cốt lõi):
      * 4 cảnh 2.5D Parallax Level B (`s00`, `s08`, `s14b`, và `s23` 3 lớp tách riêng Bé Tom + Má)
        + Breathing + Rack Focus + Head Micro-Tilt
      * 35 rig chớp mắt (`eye_blink`) & 26 rig chép miệng khớp `.wav` thật (`mouth_sync`,
        gồm 13 rig 4 trạng thái `round_image`) khóa pixel qua `03_ENGINE/face_roi_prep.py` trên 18 cảnh thoại/tâm lý
  - CHECK 3 (Level 3 Tâm lý tiết chế):
      * `phone_waveform` (2 cuộc gọi chủ nợ), `red_circle_draw` (2 vật chứng cốt lõi),
        `animated_counter` (hoa hồng 5%, lãi 360%/năm, 84 kỳ trả góp), `typing_indicator`,
        `rain_layer` (khớp mưa thật ngoài cửa `c11` & `c22`), `ambient_particles`, `light_sweep`,
        `screen_glow`, `focus_highlight`, `color_mood`, `chromatic_pulse`, chuyển cảnh L3
        (`luma_wipe`, `zoom_punch`, `film_burn`)
      * Anti-Repetition: 0 chuỗi lặp >= 3 push_in trên toàn bộ 30 cảnh.

Nguồn sự thật duy nhất của timeline:
    python3 factory196/materialAndDraft/EP27/source/build_draft.py
"""
from __future__ import annotations

import json
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
TTS = EP / "audio" / "tts"
OUT = EP / "episode.json"

SEC_PER_WORD = 0.34
LINE_BASE = 0.90
GAP = 0.34
SCENE_LEAD = 0.35          # hình vào trước tiếng 0.25–0.4s
WINDOW_MARGIN = 1.6


def wav_dur(lid: str) -> float | None:
    p = TTS / f"{lid}.wav"
    if not p.is_file():
        return None
    with wave.open(str(p), "rb") as wf:
        return round(wf.getnframes() / wf.getframerate(), 3)


def asset_exists(rel_path: str) -> bool:
    return (EP / rel_path).is_file()


real = {p.stem: wav_dur(p.stem) for p in TTS.glob("*.wav")} if TTS.is_dir() else {}
real = {k: v for k, v in real.items() if v}

# Pixel-locked Living-Character ROI config baked by 03_ENGINE/face_roi_prep.py
ROI_CFG_PATH = HERE / "face_rois.json"
FACE_ROIS: dict = json.loads(ROI_CFG_PATH.read_text(encoding="utf-8")) if ROI_CFG_PATH.is_file() else {}

# ---------------------------------------------------------------- GIỌNG
# Khóa voice theo 02_CAST/cast.json; GIỮ NGUYÊN 100% text/style để không re-synth 64 câu TTS Gate 2.
NOT_OLD = "tuyệt đối không giả giọng người già, không kéo dài chữ, không run rẩy, không cải lương"
SPK = {
    "MA": dict(
        speaker="co_tu", voice="Kore", label_short="MÁ", speaker_label="Má – Cô Tư, góa chồng, ở một mình",
        base=("Giọng phụ nữ miền Nam Sài Gòn, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc rõ chữ, hiền, tự nhiên như đời thực, tốc độ vừa phải, " + NOT_OLD),
    ),
    "AH": dict(
        speaker="anh_hai", voice="Orus", label_short="ANH HAI", speaker_label="Anh Hai – con trai, 36 tuổi",
        base=("Giọng nam miền Nam Sài Gòn 36 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc trầm, thẳng, nói câu nào chắc câu đó, tự nhiên đời thực"),
    ),
    "AH_MEM": dict(
        speaker="anh_hai", voice="Orus", af="memory", label_short="ANH HAI", speaker_label="Anh Hai – tiếng vọng ký ức",
        base=("Giọng nam miền Nam Sài Gòn 36 tuổi, phát âm chuẩn phương ngữ miền Nam, "
              "giữ cố định một âm sắc trầm, thẳng, chắc nịch, không lớn tiếng"),
    ),
    "CH": dict(
        speaker="chi_hai", voice="Sulafat", label_short="CHỊ HAI", speaker_label="Chị Hai – vợ Anh Hai, 34 tuổi",
        base=("Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc ấm, trầm vừa, ít lời; nói gọn, chắc, không ngân dài, không bi lụy"),
    ),
    "HA": dict(
        speaker="co_hanh", voice="Despina", label_short="HẠNH", speaker_label="Cô Hạnh – 'chị em cùng cảnh'",
        base=("Giọng phụ nữ miền Nam Sài Gòn khoảng 45 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc mượt, ngọt, thân tình; nói nhanh, gọn, hơi gấp như người lúc nào cũng đang chạy việc; "
              + NOT_OLD),
    ),
    "LONG_P": dict(
        speaker="chu_no", voice="Fenrir", af="phone", label_short="LONG", speaker_label="Long – chủ nợ (qua điện thoại)",
        base=("Giọng nam miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc trầm, đều, lịch sự mà lạnh; không la hét, không dồn dập"),
    ),
    "LONG": dict(
        speaker="chu_no", voice="Fenrir", label_short="LONG", speaker_label="Long – chủ nợ",
        base=("Giọng nam miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc trầm, đều, lịch sự mà lạnh; không la hét, không dồn dập"),
    ),
    "CB": dict(
        speaker="chi_tu", voice="Zephyr", label_short="CÁN BỘ", speaker_label="Cán bộ trợ giúp pháp lý",
        base=("Giọng phụ nữ miền Nam Sài Gòn 38 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
              "giữ cố định một âm sắc điềm tĩnh, rõ ràng, chậm vừa, thân thiện mà chắc chắn"),
    ),
    "TOM": dict(
        speaker="be_tom", voice="Puck", label_short="TOM", speaker_label="Bé Tom – cháu nội, 8 tuổi",
        base=("Giọng cậu bé trai 8 tuổi người miền Nam Sài Gòn, phát âm chuẩn phương ngữ miền Nam, "
              "trong sáng, lễ phép, nói tốc độ vừa phải, rõ chữ, tự nhiên như đời thực, giữ đúng một tông giọng duy nhất"),
    ),
    "N": dict(speaker="nguoi_boc_tran"),
}


# ---------------------------------------------------------------- MOTION PRESETS (ANTI-REPETITION)
def mo(kind: str) -> dict:
    return {
        "static_hold": {"preset": "static_hold"},
        "push_in": {"preset": "slow_push_in", "scale": [1.02, 1.09], "focus": [[0.50, 0.49], [0.50, 0.46]], "wobble": "none", "easing": "ease_out"},
        "push_breathe": {"preset": "slow_push_in", "scale": [1.02, 1.09], "focus": [[0.50, 0.49], [0.50, 0.46]], "wobble": "breathe", "easing": "ease_out"},
        "pull_out": {"preset": "slow_pull_out", "scale": [1.08, 1.02], "focus": [[0.50, 0.47], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
        "pull_breathe": {"preset": "slow_pull_out", "scale": [1.08, 1.02], "focus": [[0.50, 0.47], [0.50, 0.50]], "wobble": "breathe", "easing": "smoothstep"},
        "pan_right": {"preset": "pan_right", "scale": [1.05, 1.05], "focus": [[0.47, 0.49], [0.53, 0.49]], "wobble": "none", "easing": "smoothstep"},
        "pan_right_breathe": {"preset": "pan_right", "scale": [1.05, 1.05], "focus": [[0.47, 0.49], [0.53, 0.49]], "wobble": "breathe", "easing": "smoothstep"},
        "pan_left": {"preset": "pan_left", "scale": [1.05, 1.05], "focus": [[0.53, 0.49], [0.47, 0.49]], "wobble": "none", "easing": "smoothstep"},
        "pan_left_breathe": {"preset": "pan_left", "scale": [1.05, 1.05], "focus": [[0.53, 0.49], [0.47, 0.49]], "wobble": "breathe", "easing": "smoothstep"},
        "drift_up": {"preset": "drift_up", "scale": [1.05, 1.05], "focus": [[0.50, 0.52], [0.50, 0.46]], "wobble": "none", "easing": "smoothstep"},
        "handheld_pull": {"preset": "slow_pull_out", "scale": [1.08, 1.02], "focus": [[0.44, 0.47], [0.48, 0.49]], "wobble": "handheld", "easing": "smoothstep"},
    }[kind]


def build_char_fx(scene_key: str, specs: list[dict]) -> list[dict]:
    """Build pixel-locked eye_blink and 3/4-state mouth_sync dicts from source/face_rois.json."""
    cfg = FACE_ROIS.get(scene_key) or {}
    out: list[dict] = []
    for sp in specs:
        ch = sp["char"]
        c = cfg.get(ch)
        if not c:
            continue
        if sp.get("blink", True) and "blink" in c and asset_exists(c["blink"]["image"]):
            fx_b: dict = {
                "type": "eye_blink",
                "image": c["blink"]["image"],
                "region": c["blink"]["region"],
                "first_offset": sp.get("first_offset", 1.6),
                "interval": sp.get("interval", 4.1),
                "feather": 0.006,
                "close_dur": 0.055,
                "hold_dur": 0.045,
                "open_dur": 0.085,
            }
            if sp.get("layer"):
                fx_b["layer"] = sp["layer"]
            out.append(fx_b)
        if sp.get("line_ids") and "mouth" in c:
            mc = c["mouth"]
            if all(asset_exists(mc[k]) for k in ("closed_image", "mid_image", "open_image")):
                fx_m: dict = {
                    "type": "mouth_sync",
                    "speaker": sp["speaker"],
                    "line_ids": sp["line_ids"],
                    "region": mc["region"],
                    "default_state": mc.get("default_state", "closed"),
                    "closed_image": mc["closed_image"],
                    "mid_image": mc["mid_image"],
                    "open_image": mc["open_image"],
                    "feather": 0.006,
                    "thresh_mid": 0.11,
                    "thresh_open": 0.52,
                }
                if mc.get("round_image") and asset_exists(mc["round_image"]):
                    fx_m["round_image"] = mc["round_image"]
                if sp.get("layer"):
                    fx_m["layer"] = sp["layer"]
                out.append(fx_m)
    return out


E: list = []


def scene(sid, image, motion="pan_right", beat_type="normal", level="C", intent="",
          tr=None, trd=0.35, shake=None, parallax=None):
    E.append(("scene", dict(
        id=sid, image=image, motion=mo(motion) if isinstance(motion, str) else motion,
        beat_type=beat_type, level=level, intent=intent, tr=tr, trd=trd, shake=shake, parallax=parallax,
    )))


def living(scene_key: str, specs: list[dict]):
    E.append(("living", dict(scene_key=scene_key, specs=specs)))


def fx(fx_dict: dict):
    E.append(("fx", fx_dict))


def line(lid, spk, text, emo="", sub=None, pause=0.0):
    E.append(("line", dict(id=lid, spk=spk, text=text, emo=emo, sub=sub, pause=pause)))


def beat(sec):
    E.append(("beat", sec))


def chapter(kicker, title, offset=0.2, dur=4.6):
    E.append(("chapter", dict(kicker=kicker, title=title, offset=offset, dur=dur)))


def bubble(sender, text, side="left", y=300, stamp="", dur=5.0, offset=0.0):
    E.append(("bubble", dict(sender=sender, text=text, side=side, y=y, stamp=stamp, dur=dur, offset=offset)))


def sfx(preset, offset=0.0, gain=-4, dur=None):
    E.append(("sfx", dict(preset=preset, offset=offset, gain=gain, dur=dur)))


def sfx_abs(preset, at, gain=-5.0, dur=None):
    E.append(("sfx_abs", dict(preset=preset, at=at, gain=gain, dur=dur)))


def amb(preset, gain=-2.0):
    E.append(("amb", dict(preset=preset, gain=gain)))


def bgm(preset, gain=-1.5):
    E.append(("bgm", dict(preset=preset, gain=gain)))


def mark(name):
    E.append(("mark", name))


SILENT = -40.0   # "không có nhạc" – giữ run liên tục cho Gate 3 nhưng gần như tắt hẳn
EP01B = "factory196/materialAndDraft/EP01b/assets/"

# ================================================================ STORY
# ---- HOOK · C1 – CUỘC GỌI LÚC ĐÊM (0.00 – 25.68s) ----
amb("night_room", -1.5); bgm("suspense_pulse", -3.0)
scene(
    "s00_night_call", "assets/c00.jpg", "push_breathe",
    beat_type="climax", level="B",
    intent="2.5D Parallax phòng đêm cô độc + Rack Focus mờ tường + Breathing + Head Micro-Tilt + Má chớp mắt & chép miệng 4 trạng thái (fg) + sóng âm chủ nợ Long + ánh điện thoại xanh",
    parallax={
        "camera": "push_in",
        "dolly": [1.02, 1.09],
        "shift_x": [0.0, 0.0],
        "shift_y": [0.0, -3.5],
        "focus": [0.68, 0.45],
        "strength": 0.88,
        "easing": "ease_out",
        "layers": [
            {"role": "bg", "image": "assets/s00_bg.jpg", "depth": 0.42, "blur_from": 0.4, "blur_to": 3.2, "blur_at": 3.0, "blur_dur": 6.0},
            {"role": "fg", "image": "assets/s00_fg.png", "depth": 1.24, "breathe_y": 1.8, "breathe_period": 3.6,
             "head_tilt_deg": 0.9, "head_pivot": [0.71, 0.84], "tilt_speaker": "co_tu", "tilt_line_ids": ["l02_ma", "l04_ma"]},
        ],
    },
)
living("c00", [dict(char="ma", speaker="co_tu", line_ids=["l02_ma", "l04_ma"], first_offset=1.5, interval=3.9, layer="fg")])
fx({"type": "phone_waveform", "speaker": "chu_no", "line_ids": ["l01_long", "l03_long"],
    "start": 2.4, "end": 17.0, "pos": [0.22, 0.56], "size": [0.24, 0.056],
    "color": [235, 92, 85], "label": "SỐ LẠ · CHỦ NỢ"})
fx({"type": "screen_glow", "space": "frame", "pos": [0.80, 0.76], "radius": [0.15, 0.12],
    "color": [105, 215, 255], "intensity": 0.24, "mode": "pulse", "start": 0.2, "end": 19.8, "fade": 0.3})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.40, "vignette": 0.20, "grain": 0.010})
sfx("phone_vibrate", 0.0, -2, dur=2.4)
bubble("ĐIỆN THOẠI", "14 cuộc gọi nhỡ", side="right", y=260, stamp="SỐ LẠ", dur=4.0, offset=0.3)
beat(2.4)
line("l01_long", "LONG_P", "Chị Tư, hôm nay tới ngày rồi đó.", "đều đều, như nhắc chuyện thường ngày")
line("l02_ma", "MA", "Cho chị thêm ít bữa nữa nghen em.", "nhỏ giọng, ngại ngùng")
line("l03_long", "LONG_P", "Bữa nào chị cũng nói vậy. Không có thì kêu thằng Hai lo. Nó làm ở xưởng gần chợ mà, em biết chỗ.",
     "lạnh, chậm rãi nhấn ba chữ cuối")
line("l04_ma", "MA", "Đừng gọi cho con chị. Để chị tự lo.", "vội vàng, hoảng")
sfx("call_end", 0.0, -4)

scene(
    "s01_finger_hover", "assets/c01.jpg", "pull_out",
    beat_type="suspicion", level="C", tr="dissolve", trd=0.3,
    intent="Lùi máy chậm cận bàn tay sương gió: làm nổi vệt da trắng ngón áp út + ánh điện thoại xanh lơ lửng trước dòng 'Con Hai'",
)
fx({"type": "screen_glow", "pos": [0.50, 0.66], "radius": [0.22, 0.16],
    "color": [105, 220, 255], "intensity": 0.26, "mode": "pulse", "start": 20.1, "end": 25.5, "fade": 0.25})
fx({"type": "focus_highlight", "pos": [0.68, 0.44], "radius": [0.26, 0.26], "dim_outer": 0.22,
    "start": 20.6, "end": 25.4, "fade": 0.4})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.36, "vignette": 0.20, "grain": 0.010})
bubble("DANH BẠ", "Con Hai", side="right", y=300, stamp="GỌI?", dur=4.2, offset=0.2)
beat(4.6)
sfx("impact", 0.0, -8)
beat(0.8)

# ---- HỒI 1 · THỜI ĐIỂM B (SAU ĐỢT TRẢ TIẾT KIỆM A) – "LẦN CUỐI" (25.68 – 51.74s) ----
amb("room_tone", -2.0); bgm("investigative_story", -3.0)
scene(
    "s02_son_visit", "assets/c02.jpg", "pan_right",
    beat_type="establishing", level="C", tr="luma_wipe", trd=0.42,
    intent="Luma Wipe về buổi sáng gian bếp cũ: Anh Hai & Má chớp mắt + chép miệng đối thoại chân thực + bụi nắng dịu",
)
living("c02", [
    dict(char="ah", speaker="anh_hai", line_ids=["l05_ah", "l07_ah"], first_offset=1.6, interval=4.1),
    dict(char="ma", speaker="co_tu", line_ids=["l06_ma", "l08_ma"], first_offset=2.4, interval=4.3),
])
fx({"type": "ambient_particles", "count": 18, "opacity": 0.20, "color": [255, 240, 200], "drift_dir": "float", "seed": 2702})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.34, "vignette": 0.10, "grain": 0.004})
chapter("HỒI 1 · TƯỞNG ĐÃ YÊN", "LẦN CUỐI")
sfx("chapter_sting", -0.1, -5)
beat(0.6)
line("l05_ah", "AH", "Tiền để dành của vợ chồng con vét trả hết đợt trước rồi. Má đừng mượn bên ngoài nữa nghen.",
     "mệt nhưng kìm nén, nói thật lòng")
line("l06_ma", "MA", "Ừ, má biết rồi.", "nhỏ, tránh nhìn con")
line("l07_ah", "AH", "Lần này là lần cuối con trả. Lần sau má tự chịu đó.",
     "không lớn tiếng nhưng chắc nịch, dứt khoát", pause=0.6)
line("l08_ma", "MA", "Má biết mà. Con lo đi làm đi.", "gượng cười, giấu chuyện")
sfx("footsteps", 0.0, -8, dur=1.6)

scene(
    "s03_tet_photo", "assets/c03.jpg", "push_in",
    beat_type="information", level="C", tr="dissolve", trd=0.35,
    intent="Đẩy chậm về tấm ảnh thôi nôi cháu trên tủ lạnh + bong bóng đang gõ & ánh màn hình xanh bật sáng khi tin nhắn Hạnh tới",
)
fx({"type": "typing_indicator", "start": 45.30, "end": 46.45, "side": "left", "y": 500})
fx({"type": "screen_glow", "pos": [0.24, 0.72], "radius": [0.16, 0.12],
    "color": [95, 225, 255], "intensity": 0.32, "mode": "turn_on", "start": 46.50, "end": 51.6, "fade": 0.25})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.28, "vignette": 0.14, "grain": 0.006})
beat(2.6)
sfx("notification", 0.0, -4)
bubble("HẠNH", "Chị Tư cần xoay thì nói em nha. Em có cách.", side="left", y=500, stamp="TIN NHẮN", dur=5.0, offset=0.1)
beat(5.2)

# ---- HỒI 2 · C3 – NGƯỜI CÙNG CẢNH NGỘ (51.74 – 101.67s) ----
amb("street", -4.0); bgm("investigative_story", -3.5)
scene(
    "s04_tea_stall", "assets/c04.jpg", "pan_left",
    beat_type="normal", level="C", tr="fade_black", trd=0.4,
    intent="Quán nước đầu hẻm (Cô Hạnh Hệ B đầm đỏ đô trầm): cả Cô Hạnh & Má chớp mắt + chép miệng 4 trạng thái thuyết phục ngọt ngào + hạt nắng trưa",
)
living("c04", [
    dict(char="hanh", speaker="co_hanh", line_ids=["l09_ha", "l11_ha", "l12_ha", "l14_ha", "l16_ha"], first_offset=1.5, interval=3.8),
    dict(char="ma", speaker="co_tu", line_ids=["l10_ma", "l13_ma", "l15_ma"], first_offset=2.3, interval=4.2),
])
fx({"type": "ambient_particles", "count": 16, "opacity": 0.18, "color": [255, 242, 205], "drift_dir": "float", "seed": 2704})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.30, "vignette": 0.10, "grain": 0.004})
chapter("HỒI 2 · QUÁN NƯỚC ĐẦU HẺM", "NGƯỜI CÙNG CẢNH NGỘ")
sfx("chapter_sting", -0.1, -5)
beat(0.6)
line("l09_ha", "HA", "Chị còn thiếu nhiều hông?", "ân cần, hạ giọng")
line("l10_ma", "MA", "Chỗ này một ít, chỗ kia một ít. Trả chỗ này lại hụt chỗ kia.", "mệt mỏi, thở ra")
line("l11_ha", "HA", "Em cũng từng y chang chị. Có bữa đứng giữa chợ mà muốn khóc.", "đồng cảm, ngọt, nắm tay")
line("l12_ha", "HA", "Chị ký giấy mười triệu, cầm về tám triệu sáu. Chia đôi, em góp mỗi ngày phụ chị.",
     "nhẹ tênh như chuyện thường", sub="Chị ký giấy 10 triệu, cầm về 8 triệu 6. Chia đôi, em góp mỗi ngày phụ chị.")
line("l13_ma", "MA", "Sao mười triệu mà cầm có tám triệu sáu?", "ngập ngừng thắc mắc",
     sub="Sao 10 triệu mà cầm có 8 triệu 6?")
line("l14_ha", "HA", "Phí hồ sơ đó chị. Bên nào cũng trừ, em làm hoài à.", "gạt đi nhanh, bình thường hóa")
line("l15_ma", "MA", "Mà giấy đứng tên ai?", "dè dặt")
line("l16_ha", "HA", "Tên chị. Chị em mình mà, em bỏ chị sao được.", "nhanh, ngọt, đẩy cây bút qua")

scene(
    "s05_signing", "assets/c05.jpg", "push_in",
    beat_type="anomaly", level="C", tr="dissolve", trd=0.3,
    intent="Cận nét ký giấy nợ (đồng bộ tay áo Hệ B): tập trung điểm sáng vào bàn tay run & ngón áp út trống của Má",
)
fx({"type": "focus_highlight", "pos": [0.68, 0.64], "radius": [0.28, 0.28], "dim_outer": 0.20,
    "start": 88.2, "end": 91.6, "fade": 0.35})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.26, "vignette": 0.14, "grain": 0.006})
beat(3.4)

scene(
    "s06_hanh_alone", "assets/c06.jpg", "static_hold",
    beat_type="information", level="C", tr="dissolve", trd=0.3,
    intent="Đứng khung tĩnh lộ bản chất vòng xoay: Cô Hạnh (Hệ B) chớp mắt mệt mỏi + ánh điện thoại lạnh + số nhảy +500.000đ hoa hồng 5%",
)
living("c06", [dict(char="hanh", first_offset=1.4, interval=3.7)])
fx({"type": "screen_glow", "pos": [0.69, 0.58], "radius": [0.14, 0.14],
    "color": [125, 225, 255], "intensity": 0.24, "mode": "pulse", "start": 91.9, "end": 101.5, "fade": 0.25})
fx({"type": "animated_counter", "start": 92.37, "end": 95.85, "count_dur": 1.0,
    "from_val": 0, "to_val": 500000, "fmt": "vnd", "prefix": "+", "label": "HOA HỒNG 5% · CHỊ TƯ",
    "pos": [0.22, 0.74], "style": "warn", "easing": "ease_out"})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.40, "vignette": 0.18, "grain": 0.008})
mark("commission")
sfx("bank_ting", 0.3, -3)
sfx_abs("counter_tick", 92.37, -6.5)
bubble("LONG", "+500.000 · hh khách chị Tư", side="left", y=260, stamp="HOA HỒNG 5%", dur=3.6, offset=0.3)
beat(3.8)
sfx("message_send", 0.0, -5)
sfx("message_send", 0.6, -5)
bubble("HẠNH CHUYỂN ĐI", "–500.000  ·  –4.300.000", side="right", y=320, stamp="10 GIÂY SAU", dur=3.6, offset=0.1)
beat(3.8)
sfx("phone_vibrate", 0.0, -4, dur=1.6)
beat(2.0)

# ---- C4 – MONTAGE 5 NGÀY (101.67 – 115.82s, không thoại) ----
amb("room_tone", -3.0); bgm("suspense_pulse", -5.0)
scene(
    "s07_ledger_days", "assets/c07.jpg", "drift_up",
    beat_type="information", level="C", tr="luma_wipe", trd=0.38,
    intent="Montage 5 ngày trên cuốn sổ góp: khoanh đỏ đúng 3 vạch góp khi sang Ngày 4 mất liên lạc + typing_indicator trước Ngày 5",
)
fx({"type": "red_circle_draw", "region": [0.39, 0.41, 0.47, 0.52], "at": 108.42, "dur": 0.55, "end": 115.4,
    "style": "circle", "width": 5, "color": [235, 62, 58]})
fx({"type": "typing_indicator", "start": 110.55, "end": 111.65, "side": "right", "y": 320})
fx({"type": "color_mood", "mood": "noir_evidence", "strength": 0.34, "vignette": 0.16, "grain": 0.008})
for i in range(3):
    sfx("bank_ting", 0.2 + i * 2.0, -5)
    bubble(f"NGÀY {i + 1}", "Hạnh chuyển +150.000", side="left", y=280, stamp="GÓP", dur=1.9,
           offset=0.2 + i * 2.0)
beat(6.4)
sfx("phone_ring", 0.0, -6, dur=3.0)
sfx_abs("marker_draw", 108.42, -5.5)
bubble("NGÀY 4", "Đang gọi Hạnh…", side="right", y=260, stamp="KHÔNG BẮT MÁY", dur=3.2)
beat(3.4)
sfx("message_send", 0.0, -5)
bubble("NGÀY 5", "Hạnh ơi?", side="right", y=320, stamp="KHÔNG GỬI ĐƯỢC", dur=3.4)
beat(4.0)

# ---- HỒI 3 · C5 – CUỘC GỌI TỚI XƯỞNG (115.82 – 135.28s) ----
amb("office", -3.0); bgm("tension_drone", -4.0)
scene(
    "s08_workshop_call", "assets/c08.jpg", "handheld_pull",
    beat_type="climax", level="B", tr="zoom_punch", trd=0.28,
    intent="2.5D Parallax cú sập tại xưởng cơ khí: Zoom Punch + Rack Focus mờ máy hàn + Breathing + Head Micro-Tilt + Anh Hai chớp mắt & chép miệng 4 trạng thái (fg) + sóng âm Long + tia lửa xưởng",
    parallax={
        "camera": "pull_out",
        "dolly": [1.08, 1.02],
        "shift_x": [0.0, 0.0],
        "shift_y": [-3.0, 0.0],
        "focus": [0.30, 0.42],
        "strength": 0.86,
        "easing": "smoothstep",
        "layers": [
            {"role": "bg", "image": "assets/s08_bg.jpg", "depth": 0.42, "blur_from": 0.5, "blur_to": 3.4, "blur_at": 117.0, "blur_dur": 4.0},
            {"role": "fg", "image": "assets/s08_fg.png", "depth": 1.24, "breathe_y": 2.0, "breathe_period": 3.0,
             "head_tilt_deg": 1.0, "head_pivot": [0.28, 0.86], "tilt_speaker": "anh_hai", "tilt_line_ids": ["l18_ah"]},
        ],
    },
)
living("c08", [dict(char="ah", speaker="anh_hai", line_ids=["l18_ah"], first_offset=1.3, interval=3.8, layer="fg")])
fx({"type": "phone_waveform", "speaker": "chu_no", "line_ids": ["l17_long", "l19_long"],
    "start": 117.1, "end": 130.6, "pos": [0.70, 0.25], "size": [0.24, 0.056],
    "color": [242, 85, 78], "label": "SỐ LẠ · CHỦ NỢ"})
fx({"type": "chromatic_pulse", "at": 115.95, "dur": 0.28, "shift_px": 6, "zoom_blur": 0.020})
fx({"type": "ambient_particles", "count": 20, "opacity": 0.26, "color": [255, 195, 110], "drift_dir": "float", "seed": 2708})
fx({"type": "color_mood", "mood": "high_tension", "strength": 0.46, "vignette": 0.22, "grain": 0.012})
chapter("HỒI 3 · XƯỞNG LÀM VIỆC", "CÚ SẬP")
sfx_abs("impact", 115.95, -5.5)
sfx("phone_ring", 0.0, -5, dur=1.4)
beat(1.2)
line("l17_long", "LONG_P", "Anh Hai phải hông? Má anh nợ bên tôi chín triệu mốt. Trễ ba bữa rồi.", "lịch sự, lạnh tanh",
     sub="Anh Hai phải hông? Má anh nợ bên tôi 9 triệu 1. Trễ ba bữa rồi.")
line("l18_ah", "AH", "Anh là ai?", "sững sờ, gằn giọng")
line("l19_long", "LONG_P", "Anh khỏi cần biết. Chiều nay không có, mai tôi ghé xưởng nói chuyện với quản lý anh.",
     "chậm, đều, không cần to tiếng")
sfx("call_end", 0.0, -4)
beat(1.2)
sfx_abs("notification", 131.88, -5.5)
bubble("CÀI ĐẶT", "Tự động ghi âm cuộc gọi: BẬT", side="right", y=280, stamp="ANH HAI", dur=3.2)
beat(3.4)

# ---- C6 – "MƯỜI TRIỆU, CẦM TÁM TRIỆU SÁU" (135.28 – 156.63s) ----
amb("room_tone", -2.0); bgm("tension_drone", -6.0)
scene(
    "s09_paper_found", "assets/c09.jpg", "pan_right",
    beat_type="suspicion", level="C", tr="fade_black", trd=0.35,
    intent="Phát hiện tờ giấy vay ở nhà Má: Anh Hai & Má chớp mắt + chép miệng đối đáp căng thẳng lạnh người",
)
living("c09", [
    dict(char="ah", speaker="anh_hai", line_ids=["l20_ah", "l22_ah", "l24_ah"], first_offset=1.5, interval=4.0),
    dict(char="ma", speaker="co_tu", line_ids=["l21_ma", "l23_ma"], first_offset=2.3, interval=4.3),
])
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.36, "vignette": 0.16, "grain": 0.008})
beat(0.8)
line("l20_ah", "AH", "Giấy ghi mười triệu. Má cầm về có tám triệu sáu?", "chậm, không tin nổi",
     sub="Giấy ghi 10 triệu. Má cầm về có 8 triệu 6?")
line("l21_ma", "MA", "Hạnh nói phí hồ sơ…", "lí nhí")
line("l22_ah", "AH", "Rồi tiền đâu?", "dồn, gắt nhẹ")
line("l23_ma", "MA", "Má đưa nó một nửa. Nó nói góp mỗi ngày phụ má.", "cúi mặt")
line("l24_ah", "AH", "Nó góp được mấy bữa?", "lạnh đi, biết trước câu trả lời")
beat(3.2)

# ---- C7 – MÁ KHÔNG CÒN NHỚ NỔI (156.63 – 211.25s · TRỌNG TÂM CẢM XÚC 1) ----
amb("night_room", -2.0); bgm("investigative_story", -8.0)
scene(
    "s10_papers_ring", "assets/c10.jpg", "push_breathe",
    beat_type="climax", level="C", tr="fade_black", trd=0.4,
    intent="Trọng tâm tâm lý 46s: Anh Hai & Má chớp mắt + chép miệng 4 trạng thái (giữ môi khép ở tiếng vọng l32_ah_echo) + focus_highlight dịu lúc hỏi 'Nhẫn của ba?'",
)
living("c10", [
    # l32_ah_echo là tiếng vọng ký ức (af=memory), cố ý không gắn vào mouth_sync để Anh Hai im lặng sững sờ khi hồi ức vang lại
    dict(char="ah", speaker="anh_hai", line_ids=["l25_ah", "l27_ah", "l28_ah"], first_offset=1.7, interval=4.2),
    dict(char="ma", speaker="co_tu", line_ids=["l26_ma", "l29_ma", "l30_ma", "l31_ma"], first_offset=2.4, interval=4.4),
])
fx({"type": "focus_highlight", "pos": [0.54, 0.56], "radius": [0.36, 0.34], "dim_outer": 0.22,
    "start": 169.8, "end": 175.8, "fade": 0.55})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.40, "vignette": 0.20, "grain": 0.010})
beat(0.6)
line("l25_ah", "AH", "Khoản này của ai? Còn khoản này?", "cố giữ bình tĩnh")
line("l26_ma", "MA", "Má hông nhớ rõ nữa. Cứ mượn chỗ này đắp chỗ kia, riết rồi hông biết khoản nào còn bao nhiêu.",
     "xấu hổ, nhỏ dần")
beat(2.6)
mark("ring")
line("l27_ah", "AH", "Nhẫn của ba?", "khàn đi, gần như thì thầm", pause=1.2)
line("l28_ah", "AH", "Sao má hông nói với con?", "nghẹn, không trách mà đau")
line("l29_ma", "MA", "Đợt trước con vét hết tiền để dành trả cho má rồi, vợ chồng con còn nuôi thằng Tom nhỏ xíu.",
     "chậm, nước mắt lưng tròng nhưng giọng vẫn rõ")
line("l30_ma", "MA", "Má tưởng ráng xoay thêm một bận là êm, ai dè lãi đẻ ra lãi. Má sợ con biết.",
     "tự trách, nghẹn nhẹ nhưng rõ chữ", pause=1.0)
line("l31_ma", "MA", "Rồi con nói lần đó là lần cuối. Má đâu dám nói nữa.", "bật khóc nhẹ, không gào")
line("l32_ah_echo", "AH_MEM", "Lần này là lần cuối con trả.", "chắc nịch, vang lại như ký ức", pause=0.8)

scene(
    "s11_son_beside", "assets/c11.jpg", "pull_breathe",
    beat_type="aftermath", level="C", tr="dissolve", trd=0.5,
    intent="Lùi máy ấm áp hai mẹ con ngồi cùng một phía: Anh Hai chớp mắt & chép miệng nhận lỗi + Má chớp mắt lệ + mưa đêm dịu ngoài khung cửa",
)
living("c11", [
    dict(char="ah", speaker="anh_hai", line_ids=["l33_ah"], first_offset=1.2, interval=3.9),
    dict(char="ma", first_offset=2.0, interval=4.2),
])
fx({"type": "rain_layer", "opacity": 0.16, "density": 0.7})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.28, "vignette": 0.16, "grain": 0.006})
beat(0.4)
line("l33_ah", "AH", "Tại con nói câu đó, phải hông má?", "rất khẽ, vỡ ra, nhận lỗi")
beat(4.4)

# ---- HỒI 4 · TÍNH TOÁN, TƯ VẤN NGẮN GỌN (D) & CAO TRÀO RA ĐI (E) (211.25 – 300.36s) ----
amb("night_room", -3.0); bgm("investigative_story", -4.0)
scene(
    "s12_couple_night", "assets/c12.jpg", "pan_left",
    beat_type="information", level="C", tr="luma_wipe", trd=0.4,
    intent="Đêm khuya hai vợ chồng rà nợ: Anh Hai & Chị Hai chớp mắt + chép miệng 4 trạng thái + ánh laptop + bộ đếm 360%/năm đúng câu l37_ah",
)
living("c12", [
    dict(char="ah", speaker="anh_hai", line_ids=["l35_ah", "l36_ah", "l37_ah"], first_offset=1.5, interval=4.1),
    dict(char="ch", speaker="chi_hai", line_ids=["l34_ch", "l38_ch", "l39_ch"], first_offset=2.2, interval=4.2),
])
fx({"type": "screen_glow", "pos": [0.25, 0.65], "radius": [0.22, 0.18],
    "color": [110, 195, 255], "intensity": 0.22, "mode": "pulse", "start": 211.5, "end": 244.0, "fade": 0.3})
fx({"type": "animated_counter", "start": 226.76, "end": 230.60, "count_dur": 1.35,
    "from_val": 20, "to_val": 360, "fmt": "pct", "suffix": " / NĂM", "label": "LÃI THỰC TẾ (40 NGÀY)",
    "pos": [0.18, 0.28], "style": "danger", "easing": "ease_out"})
fx({"type": "color_mood", "mood": "noir_evidence", "strength": 0.34, "vignette": 0.16, "grain": 0.008})
chapter("HỒI 4 · LỐI THOÁT DUY NHẤT", "NGÀY MÁ RỜI ĐI")
sfx("chapter_sting", -0.1, -6)
beat(0.6)
line("l34_ch", "CH", "Bao nhiêu anh?", "nhẹ, đặt ly nước xuống")
line("l35_ah", "AH", "Bảy khoản lớn nhỏ. Tiền để dành đợt trước mình vét sạch rồi.", "mệt, thật thà")
line("l36_ah", "AH", "Riêng khoản của Hạnh: cầm tám triệu sáu, phải góp mười hai triệu trong bốn chục ngày.", "đọc từng con số",
     sub="Riêng khoản của Hạnh: cầm 8 triệu 6, phải góp 12 triệu trong 40 ngày.")
sfx("typing", 0.0, -6, dur=1.8)
beat(2.0)
sfx_abs("counter_tick", 226.76, -6.0)
sfx_abs("low_accent", 228.10, -8.5)
line("l37_ah", "AH", "Tính ra hơn ba trăm phần trăm một năm.", "chậm, sững lại trước con số",
     sub="Tính ra hơn 300% một năm.", pause=0.6)
line("l38_ch", "CH", "Vậy mình rà lại từng khoản, rồi vay ngân hàng trả góp dài hạn đi anh.", "tỉnh táo, dứt khoát")
line("l39_ch", "CH", "Tính kéo dài chừng bảy năm, mỗi tháng gói ghém lại vẫn còn đủ nuôi thằng Tom.",
     "nhẹ mà chắc, đã tính kỹ", pause=0.8,
     sub="Tính kéo dài chừng 7 năm, mỗi tháng gói ghém lại vẫn còn đủ nuôi thằng Tom.")
beat(1.4)

# ---- THỜI ĐIỂM D – TƯ VẤN (244.24 – 261.23s) ----
amb("office", -4.0); bgm("investigative_story", -5.0)
scene(
    "s13_legal_aid", "assets/c13.jpg", "static_hold",
    beat_type="information", level="C", tr="fade_black", trd=0.35,
    intent="Khung tĩnh nghiêm túc phòng tư vấn pháp lý: Cán bộ chớp mắt & chép miệng điềm tĩnh, Anh Hai & Má chớp mắt lắng nghe",
)
living("c13", [
    dict(char="cb", speaker="chi_tu", line_ids=["l41_cb", "l42_cb"], first_offset=1.4, interval=4.0),
    dict(char="ah", first_offset=2.5, interval=4.4),
    dict(char="ma", first_offset=3.2, interval=4.6),
])
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.22, "vignette": 0.08, "grain": 0.0})
beat(0.4)
line("l41_cb", "CB", "Khoản có giấy thì chốt số thực cầm, thu lại giấy gốc. Nhưng mấy mối bên ngoài chưa êm ngay đâu.",
     "điềm tĩnh, gọn, thực tế")
line("l42_cb", "CB", "Tạm thời nên đưa cô đi xa ở với người thân, cắt hết số cũ để họ khỏi tìm gặp ép ký tiếp.",
     "rõ ràng, dứt khoát")
beat(1.2)

# ---- THỜI ĐIỂM E – CAO TRÀO RA ĐI (261.23 – 300.36s) ----
amb("room_tone", -3.0); bgm("warm_outro", -5.5)
scene(
    "s14_hand_over", "assets/c19.jpg", "pan_right",
    beat_type="normal", level="C", tr="fade_black", trd=0.45,
    intent="Hiên nhà sớm tinh mơ: Anh Hai & Má chớp mắt + chép miệng dặn dò trao điện thoại cũ và sổ nợ + hạt nắng sớm dịu",
)
living("c19", [
    dict(char="ah", speaker="anh_hai", line_ids=["l58_ah", "l59_ah", "l61_ah"], first_offset=1.5, interval=4.0),
    dict(char="ma", speaker="co_tu", line_ids=["l60_ma"], first_offset=2.4, interval=4.2),
])
fx({"type": "ambient_particles", "count": 18, "opacity": 0.20, "color": [255, 242, 205], "drift_dir": "float", "seed": 2714})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.28, "vignette": 0.12, "grain": 0.004})
beat(0.6)
line("l58_ah", "AH", "Số mới. Con lưu số con, vợ con với dì Ba rồi.", "nhẹ nhàng, kìm nén")
beat(1.4)
line("l59_ah", "AH", "Má đưa con giữ. Trong đó là bằng chứng.", "ngăn lại, ân cần")
beat(1.8)
line("l60_ma", "MA", "Má đi vậy, có phải trốn nợ hông con?", "lo, ngập ngừng")
line("l61_ah", "AH", "Khoản nào đúng thì mình trả đủ. Nhưng má ở lại đây, tụi nó hông để má yên đâu.",
     "trầm, xót nhưng dứt khoát", pause=0.6)

scene(
    "s14b_farewell_baby", "assets/c19b.jpg", "push_breathe",
    beat_type="climax", level="B", tr="dissolve", trd=0.45,
    intent="2.5D Parallax Cao trào Ra đi đầu hẻm mờ sương: Rack Focus mở sâu con hẻm + Breathing + Má & Chị Hai chớp mắt chép miệng, Anh Hai chớp mắt (fg) + tia nắng sớm",
    parallax={
        "camera": "push_in",
        "dolly": [1.02, 1.08],
        "shift_x": [0.0, 0.0],
        "shift_y": [0.0, -2.5],
        "focus": [0.50, 0.48],
        "strength": 0.82,
        "easing": "smoothstep",
        "layers": [
            {"role": "bg", "image": "assets/s14b_bg.jpg", "depth": 0.42, "blur_from": 0.4, "blur_to": 2.8, "blur_at": 284.5, "blur_dur": 5.0},
            {"role": "fg", "image": "assets/s14b_fg.png", "depth": 1.22, "breathe_y": 1.5, "breathe_period": 3.8},
        ],
    },
)
living("c19b", [
    dict(char="ma", speaker="co_tu", line_ids=["l61b_ma"], first_offset=1.3, interval=4.0, layer="fg"),
    dict(char="ch", speaker="chi_hai", line_ids=["l61c_ch"], first_offset=2.2, interval=4.1, layer="fg"),
    dict(char="ah", first_offset=3.0, interval=4.5, layer="fg"),
])
fx({"type": "ambient_particles", "count": 22, "opacity": 0.22, "color": [235, 242, 255], "drift_dir": "float", "seed": 2715})
fx({"type": "light_sweep", "mode": "light", "color": [255, 232, 195], "intensity": 0.12, "width": 0.22, "angle_deg": -15.0, "repeat": 1})
fx({"type": "color_mood", "mood": "flashback", "strength": 0.24, "vignette": 0.14, "grain": 0.006})
beat(0.8)
line("l61b_ma", "MA", "Má về dưới ít tháng, êm chuyện rồi má lên thăm thằng Tom liền nghen con.",
     "nghẹn nhẹ, khẽ chạm chân cháu đang ngủ, cố mỉm cười", pause=0.6)
line("l61c_ch", "CH", "Dạ, má đi giữ gìn sức khỏe. Ở trên này tụi con lo được.",
     "ấm áp, nén xúc động")

scene(
    "s14c_walk_away", "assets/c19c.jpg", "pull_out",
    beat_type="aftermath", level="C", tr="dissolve", trd=0.5,
    intent="Lùi máy nhẹ nhìn bóng lưng nhỏ thó của Má khuất dần cuối hẻm mờ sương + hạt sương sớm & ánh bình minh loang dịu",
)
fx({"type": "ambient_particles", "count": 24, "opacity": 0.22, "color": [240, 244, 255], "drift_dir": "float", "seed": 2716})
fx({"type": "light_sweep", "mode": "light", "color": [255, 230, 185], "intensity": 0.12, "width": 0.24, "angle_deg": -12.0, "repeat": 1})
fx({"type": "color_mood", "mood": "flashback", "strength": 0.28, "vignette": 0.16, "grain": 0.006})
sfx("footsteps", 0.3, -7, dur=2.2)
beat(3.8)

# ---- ANH HAI Ở LẠI ĐỐI CHẤT HẠNH & LONG (300.36 – 371.17s) ----
amb("street", -5.0); bgm("tension_drone", -7.0)
scene(
    "s15_hanh_door", "assets/c14.jpg", "pan_left",
    beat_type="suspicion", level="C", tr="fade_black", trd=0.4,
    intent="Đối chất dãy trọ cũ lúc chạng vạng: Anh Hai & Cô Hạnh hốc hác chớp mắt + chép miệng 4 trạng thái + ánh điện thoại rung lạnh + bóng hành lang",
)
living("c14", [
    dict(char="ah", speaker="anh_hai", line_ids=["l45_ah", "l46_ah", "l49_ah", "l50_ah"], first_offset=1.6, interval=4.1),
    dict(char="hanh", speaker="co_hanh", line_ids=["l47_ha", "l48_ha"], first_offset=2.3, interval=3.8),
])
fx({"type": "screen_glow", "pos": [0.65, 0.68], "radius": [0.14, 0.12],
    "color": [110, 215, 255], "intensity": 0.24, "mode": "pulse", "start": 300.8, "end": 336.4, "fade": 0.3})
fx({"type": "light_sweep", "mode": "shadow", "intensity": 0.12, "width": 0.22, "angle_deg": -10.0, "repeat": 1})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.42, "vignette": 0.20, "grain": 0.010})
sfx("door_knock", 0.0, -5)
beat(1.4)
line("l45_ah", "AH", "Tôi là con trai chị Tư.", "bình tĩnh", pause=0.8)
line("l46_ah", "AH", "Tôi hông tới đòi tiền. Tôi chỉ hỏi: mỗi người cô dắt vô, Long trả cô bao nhiêu?", "bình thản, nhìn thẳng")
beat(2.4)
line("l47_ha", "HA", "Năm phần trăm.", "nhỏ, không nhìn lên", sub="5%.")
line("l48_ha", "HA", "Em mà ngưng xoay một bữa là sập hết. Em cũng nợ ổng. Nợ cả chục chỗ.",
     "nói nhanh, gấp, mệt rã, không bi lụy")
sfx("phone_vibrate", 0.0, -4, dur=1.4)
beat(1.6)
line("l49_ah", "AH", "Cô ghi giùm tôi một tờ: cô đã nhận bốn triệu ba của má tôi.", "điềm tĩnh, rõ chữ",
     sub="Cô ghi giùm tôi một tờ: cô đã nhận 4 triệu 3 của má tôi.")
beat(2.6)
line("l50_ah", "AH", "Cô đừng dắt thêm ai nữa.", "nhẹ, không trách")
sfx("phone_vibrate", 0.6, -5, dur=2.0)
beat(3.0)

# ---- PHẢN ĐÒN CHỦ NỢ (336.67 – 371.17s · KHÔNG NHẠC) ----
amb("room_tone", -3.0); bgm("tension_drone", SILENT)
scene(
    "s16_standoff", "assets/c15.jpg", "static_hold",
    beat_type="climax", level="C", tr="luma_wipe", trd=0.4,
    intent="Đấu trí tĩnh không nhạc: Anh Hai & Long chớp mắt + chép miệng 4 trạng thái + khoanh đỏ máy ghi âm & Chromatic Pulse sắc lạnh ở cú chốt",
)
living("c15", [
    dict(char="ah", speaker="anh_hai", line_ids=["l52_ah", "l53_ah", "l55_ah", "l56_ah"], first_offset=1.7, interval=4.2),
    dict(char="long", speaker="chu_no", line_ids=["l51_long", "l54_long"], first_offset=2.5, interval=4.5),
])
fx({"type": "red_circle_draw", "region": [0.35, 0.85, 0.48, 0.94], "at": 358.80, "dur": 0.50, "end": 365.8,
    "style": "circle", "width": 5, "color": [235, 55, 55]})
fx({"type": "chromatic_pulse", "at": 358.80, "dur": 0.24, "shift_px": 5, "zoom_blur": 0.015})
fx({"type": "color_mood", "mood": "noir_evidence", "strength": 0.32, "vignette": 0.16, "grain": 0.008})
beat(0.6)
line("l51_long", "LONG", "Chín triệu mốt. Anh mang đủ chưa?", "lịch sự, lạnh", sub="9 triệu 1. Anh mang đủ chưa?")
line("l52_ah", "AH", "Má tôi cầm về tám triệu sáu, đã góp ba triệu chín. Còn bốn triệu bảy.", "chậm, chắc, từng con số",
     sub="Má tôi cầm về 8 triệu 6, đã góp 3 triệu 9. Còn 4 triệu 7.")
line("l53_ah", "AH", "Tôi tính thêm lãi đúng luật, làm tròn năm triệu.", "bình thản", sub="Tôi tính thêm lãi đúng luật, làm tròn 5 triệu.")
line("l54_long", "LONG", "Anh giỡn hả?", "cười nhạt")
line("l55_ah", "AH", "Anh thấy hông đúng thì mình mang giấy này, với mấy cuộc gọi lên xưởng tôi, ra công an nhờ tính giùm.",
     "không lên giọng, đẩy điện thoại đang ghi âm ra giữa bàn")
mark("climax")
sfx_abs("low_accent", 358.80, -7.5)
beat(3.0)
line("l56_ah", "AH", "Anh ký nhận đủ. Rồi trả tôi tờ giấy nợ.", "dứt khoát, đẩy tờ biên nhận qua")
beat(1.4)
sfx("footsteps", 0.0, -7, dur=2.0)

scene(
    "s17_settled_paper", "assets/c16.jpg", "pull_out",
    beat_type="aftermath", level="A", tr="dissolve", trd=0.35,
    intent="Cận tĩnh thu hồi tờ giấy nợ gốc có Ông Bảy ký làm chứng – giữ sạch Level A tối giản không nhạc",
)
beat(3.8)

# ---- BẢY NĂM RÒNG RÃ · CÁI GIÁ PHẢI TRẢ (371.17 – 392.46s) ----
amb("street", -5.0); bgm("investigative_story", -7.0)
scene(
    "s18_pawnshop", "assets/c17.jpg", "pan_right",
    beat_type="aftermath", level="C", tr="luma_wipe", trd=0.45,
    intent="Tiệm cầm đồ chiếc nhẫn ba đã thanh lý: pan ngang chậm sau song sắt + hạt bụi ánh sáng trĩu nặng",
)
fx({"type": "ambient_particles", "count": 18, "opacity": 0.20, "color": [225, 215, 185], "drift_dir": "float", "seed": 2718})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.36, "vignette": 0.18, "grain": 0.008})
chapter("BẢY NĂM RÒNG RÃ · 84 KỲ TRẢ GÓP", "CÁI GIÁ PHẢI TRẢ")
beat(5.2)

amb("night_room", -3.0); bgm("investigative_story", -8.0)
scene(
    "s19_five_am", "assets/c18.jpg", "pull_out",
    beat_type="aftermath", level="C", tr="fade_black", trd=0.4,
    intent="5 giờ sáng xanh mờ: Chị Hai chớp mắt & chép miệng dịu dàng khoác áo lên vai chồng + Anh Hai chớp mắt kiệt sức + ánh laptop lạnh",
)
living("c18", [
    dict(char="ch", speaker="chi_hai", line_ids=["l57_ch"], first_offset=1.3, interval=4.0),
    dict(char="ah", first_offset=2.2, interval=4.3),
])
fx({"type": "screen_glow", "pos": [0.06, 0.64], "radius": [0.16, 0.16],
    "color": [110, 200, 255], "intensity": 0.22, "mode": "pulse", "start": 376.9, "end": 386.5, "fade": 0.3})
fx({"type": "color_mood", "mood": "cold_suspicion", "strength": 0.34, "vignette": 0.16, "grain": 0.008})
beat(2.4)
line("l57_ch", "CH", "Nợ thì trả dần. Anh mà ngã xuống, mình lấy gì trả.", "nhẹ mà chắc, khoác áo lên vai chồng")
beat(2.8)

scene(
    "s20_ledger_84m", "assets/c22.jpg", "drift_up",
    beat_type="information", level="C", tr="dissolve", trd=0.45,
    intent="Khép sổ 7 năm đêm mưa: mưa rơi ngoài khung cửa kính + số nhảy 1 -> 84/84 kỳ trả góp hoàn tất",
)
fx({"type": "rain_layer", "opacity": 0.22, "density": 0.8})
fx({"type": "animated_counter", "start": 387.36, "end": 392.10, "count_dur": 1.8,
    "from_val": 1, "to_val": 84, "fmt": "int", "suffix": " / 84 KỲ", "label": "BẢY NĂM TRẢ GÓP",
    "pos": [0.76, 0.30], "style": "safe", "easing": "ease_out"})
fx({"type": "color_mood", "mood": "noir_evidence", "strength": 0.28, "vignette": 0.14, "grain": 0.006})
sfx_abs("counter_tick", 387.36, -6.0)
sfx_abs("notification", 388.36, -6.0)
bubble("NGÂN HÀNG GOM NỢ", "Kỳ 84 / 84  (7 NĂM)", side="left", y=250, stamp="HOÀN TẤT", dur=4.8, offset=0.3)
bubble("SỔ CHI TIÊU", "Khoản nợ cuối cùng – ĐÃ TẤT TOÁN", side="left", y=420, stamp="", dur=3.8, offset=1.3)
beat(5.4)

# ---- HỒI 5 · THỜI ĐIỂM F: 7 NĂM SAU – QUAY VỀ NGÀY TẾT BÌNH DỊ (392.46 – 420.08s) ----
amb("room_tone", -2.0); bgm("warm_outro", -4.0)
scene(
    "s21_tet_return", "assets/c20.jpg", "pull_out",
    beat_type="establishing", level="C", tr="film_burn", trd=0.55,
    intent="Chuyển hồi Film Burn ấm áp sang mâm cơm Tết 7 năm sau: Chị Hai chớp mắt & chép miệng gọi cả nhà, Má chớp mắt rạng rỡ + bụi nắng vàng",
)
living("c20", [
    dict(char="ch", speaker="chi_hai", line_ids=["l62_ch"], first_offset=1.4, interval=4.0),
    dict(char="ma", first_offset=2.1, interval=4.2),
])
fx({"type": "ambient_particles", "count": 24, "opacity": 0.26, "color": [255, 238, 182], "drift_dir": "float", "seed": 2721})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.40, "vignette": 0.08, "grain": 0.0})
chapter("HỒI 5 · BẢY NĂM SAU", "NGÀY MÁ QUAY VỀ")
beat(3.2)
line("l62_ch", "CH", "Ăn cơm thôi cả nhà.", "vui vẻ, bình thường")

scene(
    "s22_bare_finger", "assets/c21.jpg", "pan_right",
    beat_type="normal", level="C", tr="dissolve", trd=0.4,
    intent="Cận bàn tay sương gió không nhẫn nâng bát cơm trắng đón miếng thịt kho tàu + nắng Tết ấm áp",
)
fx({"type": "ambient_particles", "count": 20, "opacity": 0.22, "color": [255, 240, 185], "drift_dir": "float", "seed": 2722})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.40, "vignette": 0.08, "grain": 0.0})
mark("finger")
beat(3.6)

scene(
    "s23_tom_asks", "assets/c21b.jpg", "push_breathe",
    beat_type="climax", level="B", tr="dissolve", trd=0.4,
    intent="2.5D Parallax 3 LỚP đỉnh cảm xúc mâm cơm Tết: nền Rack Focus + Má thở & chớp mắt (mid) + Bé Tom thở, nghiêng đầu ngây thơ & chép miệng 4 trạng thái hỏi câu đứt ruột (fg)",
    parallax={
        "camera": "push_in",
        "dolly": [1.02, 1.09],
        "shift_x": [0.0, 0.0],
        "shift_y": [0.0, -2.5],
        "focus": [0.46, 0.48],
        "strength": 0.85,
        "easing": "smoothstep",
        "layers": [
            {"role": "bg", "image": "assets/s23_bg.jpg", "depth": 0.42, "blur_from": 0.4, "blur_to": 2.8, "blur_at": 403.0, "blur_dur": 3.5},
            {"role": "mid", "image": "assets/s23_ma_mid.png", "depth": 1.15, "breathe_y": 1.4, "breathe_period": 3.8},
            {"role": "fg", "image": "assets/s23_tom_fg.png", "depth": 1.26, "breathe_y": 1.6, "breathe_period": 3.2,
             "head_tilt_deg": 1.0, "head_pivot": [0.28, 0.85], "tilt_speaker": "be_tom", "tilt_line_ids": ["l62b_tom"]},
        ],
    },
)
living("c21b", [
    dict(char="tom", speaker="be_tom", line_ids=["l62b_tom"], first_offset=1.1, interval=3.8, layer="fg"),
    dict(char="ma", first_offset=2.0, interval=4.1, layer="mid"),
])
fx({"type": "ambient_particles", "count": 22, "opacity": 0.24, "color": [255, 240, 185], "drift_dir": "float", "seed": 2723})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.36, "vignette": 0.08, "grain": 0.0})
beat(0.5)
mark("tom_q")
line("l62b_tom", "TOM", "Bà nội ơi, sao hồi con còn nhỏ, con hông thấy bà vậy?",
     "ngây thơ, trong trẻo, hỏi khẽ thật thà giữa bữa cơm Tết, không nũng nịu", pause=1.2)

scene(
    "s24_tet_silence", "assets/c21c.jpg", "static_hold",
    beat_type="aftermath", level="C", tr="dissolve", trd=0.45,
    intent="Khung tĩnh lắng đọng cả bàn ăn: Má chớp mắt rưng rưng & chép miệng trả lời dịu dàng + Chị Hai chớp mắt xúc động + nắng Tết dịu",
)
living("c21c", [
    dict(char="ma", speaker="co_tu", line_ids=["l62c_ma"], first_offset=1.3, interval=4.0),
    dict(char="ch", first_offset=2.4, interval=4.3),
])
fx({"type": "ambient_particles", "count": 20, "opacity": 0.22, "color": [255, 240, 185], "drift_dir": "float", "seed": 2724})
fx({"type": "color_mood", "mood": "warm_daily", "strength": 0.34, "vignette": 0.10, "grain": 0.0})
beat(1.2)
line("l62c_ma", "MA", "Tại hồi đó bà ở xa. Giờ bà về ở luôn với Tom rồi.",
     "dịu dàng, nghẹn nhẹ nhưng cố mỉm cười hiền hậu với cháu, nói gọn tự nhiên")
beat(3.6)

# ---- MÀN HÌNH ĐEN (420.08 – 429.83s) ----
amb("room_tone", -8.0); bgm("warm_outro", -10.0)
scene("s23_black_text", "assets/c23.jpg", "static_hold", beat_type="ending", level="A",
      intent="Màn hình đen tĩnh lặng hai câu kết tâm lý", tr="fade_black", trd=0.6)
chapter("", "Có những khoản nợ phải mất nhiều năm mới trả hết.", offset=0.6, dur=3.6)
chapter("", "Và có những thứ, một khi đã mất, không thể lấy lại.", offset=4.4, dur=4.2)
beat(9.4)

# ---- THẺ KẾT · NGƯỜI BÓC TRẦN + NHỚ KỸ (429.83 – 449.57s) ----
amb("room_tone", -5.0); bgm("warm_outro", -4.0)
scene("s24_red_flags", EP01B + "scene18.jpg", "static_hold", beat_type="ending", level="A",
      intent="Thẻ NHỚ KỸ 5 dấu hiệu tín dụng đen – tĩnh sạch không rung", tr="fade_black", trd=0.4)
mark("rf_start")
sfx("bank_ting", 0.0, -5)
line("l63_narr", "N", "Người dắt bạn vào nợ có khi cũng đang chìm. Và tín dụng đen sống được là nhờ sự im lặng trong mỗi nhà.")
beat(5.0)
mark("rf_end")
scene("s25_disclaimer", EP01B + "scene18.jpg", "static_hold", beat_type="ending", level="A",
      intent="Thẻ LƯU Ý pháp lý & hư cấu – tĩnh sạch không rung", tr="fade_black", trd=0.3)
mark("disc_start")
beat(5.0)

# ================================================================ COMPILE
t = 0.0
scenes, dialogue, bubbles, foley, chapters = [], [], [], [], []
amb_runs, bgm_runs, marks = [], [], {}


def est(text):
    return len(text.split()) * SEC_PER_WORD + LINE_BASE


for kind, d in E:
    if kind == "scene":
        if scenes:
            scenes[-1]["end"] = round(t, 2)
        sc = {
            "id": d["id"],
            "image": d["image"],
            "start": round(t, 2),
            "end": None,
            "beat_type": d["beat_type"],
            "motion_level": d["level"],
            "motion_intent": d["intent"],
            "motion": d["motion"],
        }
        if d["parallax"]:
            sc["parallax"] = d["parallax"]
        if d["tr"]:
            sc["transition_in"] = {"type": d["tr"], "dur": d["trd"]}
        if d["shake"] is not None:
            sc["shakes"] = [{"at": round(t + d["shake"], 2), "dur": 0.4, "amp": 18}]
        scenes.append(sc)
        t += SCENE_LEAD
    elif kind == "living":
        cfx = build_char_fx(d["scene_key"], d["specs"])
        if cfx:
            scenes[-1].setdefault("detail_fx", []).extend(cfx)
    elif kind == "fx":
        scenes[-1].setdefault("detail_fx", []).append(d)
    elif kind == "line":
        p = SPK[d["spk"]]
        dur = real.get(d["id"], est(d["text"]))
        ln = {"id": d["id"], "speaker": p["speaker"]}
        for k in ("voice", "label_short", "speaker_label", "af"):
            if k in p:
                ln[k] = p[k]
        if "base" in p:
            ln["style"] = p["base"] + (". Sắc thái câu này: " + d["emo"] if d["emo"] else "") + "."
        ln["start"] = round(t, 2)
        ln["window"] = round(max(dur, est(d["text"])) + WINDOW_MARGIN, 2)
        ln["text"] = d["text"]
        if d["sub"]:
            ln["subtitle"] = [d["sub"]]
        dialogue.append(ln)
        t += dur + GAP + d["pause"]
    elif kind == "beat":
        t += d
    elif kind == "chapter":
        s = scenes[-1]["start"] + d["offset"]
        chapters.append({"kicker": d["kicker"], "title": d["title"], "start": round(s, 2), "end": round(s + d["dur"], 2)})
    elif kind == "bubble":
        s = t + d["offset"]
        bubbles.append({"sender": d["sender"], "text": d["text"], "side": d["side"], "y": d["y"],
                        "stamp": d["stamp"], "start": round(s, 2), "end": round(s + d["dur"], 2)})
    elif kind == "sfx":
        f = {"preset": d["preset"], "at": round(max(0.0, t + d["offset"]), 2), "gain_db": d["gain"]}
        if d["dur"]:
            f["dur"] = d["dur"]
        foley.append(f)
    elif kind == "sfx_abs":
        f = {"preset": d["preset"], "at": round(max(0.0, float(d["at"])), 2), "gain_db": d["gain"]}
        if d["dur"]:
            f["dur"] = d["dur"]
        foley.append(f)
    elif kind == "amb":
        if amb_runs:
            amb_runs[-1]["end"] = round(t, 2)
        amb_runs.append({"preset": d["preset"], "start": round(t, 2), "end": None, "gain_db": d["gain"]})
    elif kind == "bgm":
        if bgm_runs:
            bgm_runs[-1]["end"] = round(t, 2)
        bgm_runs.append({"preset": d["preset"], "start": round(t, 2), "end": None, "gain_db": d["gain"]})
    elif kind == "mark":
        marks[d] = round(t, 2)

total = round(t, 2)
scenes[-1]["end"] = total
amb_runs[-1]["end"] = total
bgm_runs[-1]["end"] = total
foley.sort(key=lambda x: x["at"])


def mmss(x):
    return f"{int(x // 60):02d}:{int(x % 60):02d}"


_desc = [(0.0, "Mở đầu – Cuộc gọi lúc đêm")]
_desc += [(c["start"] - 0.2, f"{c['kicker'].split('·')[0].strip().title()} – {c['title'].capitalize()}")
          for c in chapters if c["kicker"]]
_desc += [(marks["rf_start"], "Nhớ kỹ – Dấu hiệu tín dụng đen & việc nên làm")]
desc_chapters = "\n".join(f"{mmss(s)} {label}" for s, label in sorted(_desc))

episode = {
    "episode_id": "EP27",
    "slug": "SauKhoanNoCuoiCung",
    "title": "Sau khoản nợ cuối cùng",
    "version": "v5-tet2027-level3-style",
    "motion_upgrade": "level3",
    "scam_family": "MIX – Tín dụng đen góp ngày + chim mồi 'chị em cùng cảnh' (hoa hồng 5%)",
    "duration_sec": total,
    "visual_style_lock": (
        "Horizontal 16:9 widescreen (1920x1080), clean-line semi-realistic cinematic 2D anime illustration, "
        "crisp dark ink outlines, natural soft cel-shading, authentic everyday contemporary Southern Vietnam setting, "
        "grounded naturalistic lighting, restrained melancholic family-drama tone, clean bottom 15% for subtitles, "
        "no text, no letters, no numbers, no logos, no real uniforms, no deep cleavage, no revealing outfit, no overly glossy glamour"
    ),
    "hook": {
        "kicker": "TẬP ĐẶC BIỆT ĐÊM GIAO THỪA · MÙA VAY NÓNG",
        "title": "SAU KHOẢN NỢ CUỐI CÙNG",
        "start": 0.4,
        "end": 5.0,
    },
    "chapters": chapters,
    "scenes": scenes,
    "dialogue": dialogue,
    "chat_bubbles": bubbles,
    "callouts": [],
    "red_flags": {
        "title": "NHỚ KỸ – 5 DẤU HIỆU TÍN DỤNG ĐEN",
        "start": marks["rf_start"],
        "end": marks["rf_end"],
        "stagger_sec": 0.8,
        "items": [
            "KÝ MƯỜI, CẦM TÁM: Tiền bị trừ trước khi đưa là lãi trá hình",
            "GÓP NGÀY, PHẠT TRỄ: Quy ra lãi năm có thể lên tới hàng trăm phần trăm",
            "\"CHỊ EM CÙNG CẢNH\" RỦ KÝ VAY CHIA ĐÔI: Giấy đứng tên bạn – nợ là của bạn",
            "GỌI LÊN CHỖ LÀM, NHẮN NGƯỜI THÂN: Giữ ghi âm, tin nhắn và trình báo công an",
            "TRẢ NỢ: Có biên nhận, có người làm chứng, lấy lại giấy nợ gốc",
        ],
        "action": "Trước khi ký bất kỳ giấy vay nào, hãy nói với một người thân – và nếu bạn là người thân ấy, hãy nghe trước khi trách.",
    },
    "disclaimer": {
        "header": "LƯU Ý",
        "start": marks["disc_start"],
        "end": total,
        "lines": [
            "Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng; nhân vật, tên gọi và số liệu đều là hư cấu.",
            "Thông tin pháp lý trong phim chỉ mang tính tham khảo – hãy hỏi trực tiếp trung tâm trợ giúp pháp lý hoặc luật sư cho trường hợp cụ thể.",
        ],
    },
    "audio": {
        "ambience": amb_runs,
        "foley": foley,
        "bgm": bgm_runs,
        "duck_extra": [
            {"start": marks["ring"] - 0.2, "end": marks["ring"] + 3.0, "bgm_db": -14, "amb_db": -8},
            {"start": marks["climax"] - 0.2, "end": marks["climax"] + 3.0, "bgm_db": -14, "amb_db": -10},
            {"start": marks["tom_q"] - 0.2, "end": marks["tom_q"] + 4.8, "bgm_db": -12, "amb_db": -6},
            {"start": marks["disc_start"], "end": total - 0.05},
        ],
    },
    "forbidden_terms": [],
    "publish": {
        "titles": [
            "Ký Giấy 10 Triệu, Cầm Về 8 Triệu 6 – Chuyến Đi Lánh Nợ Bảy Năm Của Má | Bóc Trần Lừa Đảo",
            "Sau Khoản Nợ Cuối Cùng: \"Bà Nội Ơi, Sao Hồi Con Còn Nhỏ Con Hông Thấy Bà?\" | Bóc Trần Lừa Đảo",
            "Tín Dụng Đen Góp Ngày: Lãi Hơn 300% Một Năm Và Cái Giá Bảy Năm Xa Cháu | Bóc Trần Lừa Đảo",
        ],
        "description": (
            "Tập đặc biệt Đêm Giao Thừa Tết Đinh Mùi (05/02/2027). Sau khi con trai vét sạch tiền để dành trả dứt một đợt nợ, "
            "Cô Tư tưởng chỉ ráng xoay thêm một bận là êm — rồi sập bẫy người \"chị em cùng cảnh\" ký giấy mười triệu, "
            "cầm về tám triệu sáu, chia đôi. Để cắt đứt bủa vây, tờ mờ sáng hôm ấy bà xách túi rời thành phố về quê xa lánh tạm, "
            "hẹn vài tháng sẽ lên thăm đứa cháu nội mới đầy năm. Nhưng phải mất ròng rã bảy năm cày trả nợ và chờ sóng gió "
            "bên ngoài lắng hẳn, bà mới có ngày trở về bên mâm cơm Tết bình dị.\n\n"
            "⏱️ Các hồi trong phim:\n" + desc_chapters
        ),
        "pinned_comment": (
            "📌 Nếu bố mẹ bạn đang giấu một khoản nợ, điều gì sẽ khiến họ dám nói ra? Hãy chia sẻ ở bình luận "
            "(đừng đăng số điện thoại, số tài khoản hay tên người thật). Và nếu thấy video có ích, hãy gửi cho người thân trước Tết nhé."
        ),
        "hashtags": ["#bóctrầnlừađảo", "#cảnhgiáclừađảo", "#vạnchuyện", "#tíndụngđen", "#vaynóng"],
        "tags": [
            "tín dụng đen", "vay nóng cuối năm", "góp ngày", "lãi cắt cổ", "chim mồi vay tiền",
            "bóc trần lừa đảo", "cảnh giác lừa đảo", "vạn chuyện",
        ],
        "category": "Education (Giáo dục)",
        "playlist": "Hồ Sơ Bóc Trần Lừa Đảo – Phim Dài Chuyên Sâu",
        "thumbnail_sec": round(marks["ring"] + 0.6, 2),
    },
}

OUT.write_text(json.dumps(episode, ensure_ascii=False, indent=2), encoding="utf-8")
words = sum(len(l["text"].split()) for l in dialogue)
narr = sum(len(l["text"].split()) for l in dialogue if l["speaker"] == "nguoi_boc_tran")
maxw = max(len(l["text"].split()) for l in dialogue)
print(f"episode.json: {total:.1f}s ({mmss(total)}) · {len(scenes)} cảnh · {len(dialogue)} câu · {words} từ "
      f"({words / (total / 60):.0f} từ/phút) · câu dài nhất {maxw} từ · Người Bóc Trần {narr / words:.0%} lời thoại · "
      f"{'TTS thật' if real else 'ước tính'} ({len(real)} câu thật)")
print(desc_chapters)
