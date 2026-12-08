# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory196/materialAndDraft/EP15` (`DungMatConTrenMay` · V2 · Level 3 Full · M5 Max Showcase).

Định hướng nghệ thuật & kỹ thuật:
  - Phim dài 16:9 (~4p55s–5p15s): Lấp khoảng trống `ON-14` (`VAR-ACC-02`) — Không cài ứng dụng ngân hàng,
    người mẹ lớn tuổi vẫn tự ra quầy chuyển 180 triệu (3 đợt: 30tr -> 60tr -> 90tr) từ chính tài khoản nhắn tin
    của con gái bị chiếm quyền sau cú bấm "bình chọn".
  - Khắc họa sâu 5 tầng tâm lý: (1) Đúng khung chat cũ = đúng con · (2) Đã chủ động gọi video nhưng bị khóa miệng
    bằng cớ "ngồi phòng kế toán có sếp, chuông reo sếp la dữ lắm" · (3) Mượn tên đồng nghiệp vượt chốt giao dịch viên ·
    (4) Leo thang 3 đợt + câu nhắn áy náy "Mẹ đang bận à mẹ?" · (5) Khoảng lặng bao dung hai mẹ con & thực hành Lớp 3.
  - Cài Cô Tư (áo bà ba xanh ngọc hoa nhí, khớp Short EP15) cực tự nhiên 100% câm thoại ở `s08` & `s17`,
    trả ở Kết mở siêu gọn `~12s` sau Thẻ `NHỚ KỸ`: `s20a` Ông Tám (`Algieba`) + bóng lưng Chị Hai (`Kore`, `#18C48E`)
    & `s20b` 4s câm thoại Cô Tư sau sạp chợ.
  - 8 tuyến có thoại = 8 voice độc lập 100% (`Gacrux`, `Leda`, `Orus`, `Zephyr`, `Achird`, `Charon`, `Algieba`, `Kore`).
  - Tự động căn timeline, mốc foley & YouTube Chapters theo thời lượng WAV thật (`audio/tts/*.wav`)
    và nạp tọa độ khuôn mặt chính xác từ `source/face_rois.json`.
"""
from __future__ import annotations

import json
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP_DIR = HERE.parent
OUT_JSON = EP_DIR / "episode.json"
TTS_DIR = EP_DIR / "audio" / "tts"
FACE_ROIS_FILE = HERE / "face_rois.json"

SEC_PER_WORD = 0.31
LINE_BASE = 0.85
GAP = 0.40
SCENE_LEAD = 0.48
SCENE_TAIL = 0.70


def r2(x: float) -> float:
    return round(float(x), 2)


def fmt_mmss(sec: float) -> str:
    s = max(0, int(round(sec)))
    return f"{s // 60}:{s % 60:02d}"


def load_wav_durations() -> dict[str, float]:
    out: dict[str, float] = {}
    if not TTS_DIR.is_dir():
        return out
    for p in sorted(TTS_DIR.glob("*.wav")):
        try:
            with wave.open(str(p), "rb") as wf:
                dur = wf.getnframes() / max(1, wf.getframerate())
                if dur > 0.4:
                    out[p.stem] = round(dur, 3)
        except Exception:
            pass
    return out


def load_face_rois() -> dict:
    # Initial placeholders — automatically overwritten with calibrated exact coordinates in source/face_rois.json
    defaults = {
        "s00_gdv_eye": [0.640, 0.240, 0.720, 0.300],
        "s00_gdv_mouth": [0.650, 0.320, 0.710, 0.370],
        "s00_malan_eye": [0.240, 0.230, 0.330, 0.295],
        "s00_malan_mouth": [0.250, 0.315, 0.320, 0.370],
        "s01_malan_eye": [0.430, 0.200, 0.530, 0.270],
        "s01_malan_mouth": [0.440, 0.295, 0.520, 0.355],
        "s02_malan_eye": [0.330, 0.240, 0.430, 0.310],
        "s02_malan_mouth": [0.340, 0.330, 0.420, 0.390],
        "s03_bena_eye": [0.560, 0.210, 0.650, 0.275],
        "s03_bena_mouth": [0.570, 0.295, 0.640, 0.350],
        "s04_bena_eye": [0.440, 0.200, 0.540, 0.270],
        "s04_bena_mouth": [0.450, 0.295, 0.530, 0.355],
        "s06_malan_eye": [0.540, 0.210, 0.640, 0.280],
        "s06_malan_mouth": [0.550, 0.300, 0.630, 0.360],
        "s07_malan_eye": [0.520, 0.200, 0.630, 0.275],
        "s07_malan_mouth": [0.530, 0.295, 0.620, 0.360],
        "s08_malan_eye": [0.640, 0.220, 0.730, 0.285],
        "s08_malan_mouth": [0.650, 0.305, 0.720, 0.360],
        "s09_gdv_eye": [0.240, 0.230, 0.320, 0.290],
        "s09_gdv_mouth": [0.250, 0.310, 0.310, 0.360],
        "s09_malan_eye": [0.630, 0.220, 0.720, 0.285],
        "s09_malan_mouth": [0.640, 0.305, 0.710, 0.360],
        "s10_malan_eye": [0.460, 0.210, 0.560, 0.280],
        "s10_malan_mouth": [0.470, 0.300, 0.550, 0.360],
        "s11l_malan_eye": [0.400, 0.220, 0.560, 0.300],
        "s11l_malan_mouth": [0.420, 0.320, 0.540, 0.390],
        "s12_malan_eye": [0.450, 0.210, 0.550, 0.280],
        "s12_malan_mouth": [0.460, 0.300, 0.540, 0.360],
        "s13_anhhai_eye": [0.520, 0.200, 0.620, 0.270],
        "s13_anhhai_mouth": [0.530, 0.290, 0.610, 0.350],
        "s14l_bena_eye": [0.400, 0.220, 0.580, 0.300],
        "s14l_bena_mouth": [0.420, 0.320, 0.560, 0.390],
        "s14r_malan_eye": [0.440, 0.220, 0.600, 0.300],
        "s14r_malan_mouth": [0.460, 0.320, 0.580, 0.390],
        "s15_bena_eye": [0.340, 0.220, 0.430, 0.285],
        "s15_bena_mouth": [0.350, 0.305, 0.420, 0.360],
        "s16_malan_eye": [0.290, 0.220, 0.380, 0.285],
        "s16_malan_mouth": [0.300, 0.305, 0.370, 0.360],
        "s16_bena_eye": [0.620, 0.240, 0.710, 0.305],
        "s17_anhhai_eye": [0.460, 0.200, 0.540, 0.265],
        "s17_anhhai_mouth": [0.470, 0.285, 0.530, 0.340],
        "s17_malan_eye": [0.270, 0.240, 0.350, 0.300],
        "s17_cotu_eye": [0.100, 0.240, 0.190, 0.305],
        "s20a_ongtam_eye": [0.240, 0.260, 0.330, 0.325],
        "s20a_ongtam_mouth": [0.250, 0.345, 0.320, 0.400],
        "s20b_cotu_eye": [0.440, 0.220, 0.560, 0.295],
        # Graphic highlight / circle regions
        "s01_receipts_circle": [0.24, 0.62, 0.76, 0.94],
        "s03_phone_circle": [0.28, 0.46, 0.52, 0.82],
        "s05_chat_hl": [0.25, 0.22, 0.75, 0.72],
        "s07_missed_circle": [0.16, 0.48, 0.44, 0.84],
        "s13_sim_circle": [0.18, 0.44, 0.44, 0.82],
        "s17_icons_hl": [0.36, 0.54, 0.64, 0.84],
        "s18_house_circle": [0.04, 0.08, 0.45, 0.88],
        "s18_checks_hl": [0.55, 0.08, 0.95, 0.88],
    }
    if FACE_ROIS_FILE.is_file():
        try:
            saved = json.loads(FACE_ROIS_FILE.read_text(encoding="utf-8"))
            defaults.update(saved)
        except Exception:
            pass
    return defaults


NO_DRAMA = "tuyệt đối không kịch tính hóa cải lương, không kéo dài chữ lê thê, giữ âm sắc đồng nhất tự nhiên như đời thực"

STYLES = {
    "malan_warm": (
        "Giọng phụ nữ miền Tây Nam Bộ 60 tuổi, chất giọng nữ hiền hậu ấm áp, chậm rãi, dịu dàng thương con gái, "
        + NO_DRAMA
    ),
    "malan_anxious": (
        "Giọng phụ nữ miền Tây Nam Bộ 60 tuổi, chất giọng nữ hiền hậu nhưng lo lắng sốt ruột, vội vã muốn giúp con gỡ khó ở chỗ làm, "
        + NO_DRAMA
    ),
    "malan_quiet_shock": (
        "Giọng phụ nữ miền Tây Nam Bộ 60 tuổi, chất giọng nữ nghẹn lại thẫn thờ bàng hoàng khi phát hiện sự thật, nói chậm hụt hơi không gào khóc, "
        + NO_DRAMA
    ),
    "malan_forgive": (
        "Giọng phụ nữ miền Tây Nam Bộ 60 tuổi, chất giọng nữ hiền hậu ấm áp, bao dung và dịu dàng an ủi con gái, không một chút trách móc, "
        + NO_DRAMA
    ),
    "bena_warm": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 24 tuổi, trong trẻo, hồn nhiên, thân tình vui vẻ kể chuyện chỗ làm với mẹ, "
        + NO_DRAMA
    ),
    "bena_hurry": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 24 tuổi, trong trẻo, nhịp hơi nhanh vội vã sát giờ họp văn phòng, "
        + NO_DRAMA
    ),
    "bena_cheerful": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 24 tuổi, trong trẻo, tươi tắn rạng rỡ phấn khởi vì vừa họp xong được sếp khen, "
        + NO_DRAMA
    ),
    "bena_remorse": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 24 tuổi, trong trẻo nhưng rưng rưng nghẹn ngào tự trách hối hận trước mẹ, "
        + NO_DRAMA
    ),
    "anhhai_alert": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, thẳng tính, lập tức nghi hoặc dứt khoát phanh gấp để bảo vệ mẹ, "
        + NO_DRAMA
    ),
    "anhhai_calm": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, bình tĩnh ân cần hướng dẫn mẹ từng bước rõ ràng, "
        + NO_DRAMA
    ),
    "gdv_polite": (
        "Giọng nữ giao dịch viên miền Nam Sài Gòn 28 tuổi, lịch sự, chuẩn mực, ân cần nhưng thận trọng xác minh với khách lớn tuổi, "
        + NO_DRAMA
    ),
    "scammer_cold": (
        "Giọng nam miền Nam khoảng 28 tuổi trong phòng tối, trầm đều, lạnh tĩnh tính toán khi đọc lén lịch sử trò chuyện, "
        + NO_DRAMA
    ),
    "scammer_msg": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 24 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trong trẻo giống giọng Bé Na, nhịp gấp gáp cuống quýt cầu cứu mẹ rõ chữ từng tiếng, "
        "tuyệt đối giữ giọng nữ trẻ tự nhiên, " + NO_DRAMA
    ),
    "nguoi_boc_tran": (
        "Giọng nam trung niên miền Nam, điềm tĩnh, rõ ràng, ấm và đáng tin như người anh lớn đúc kết bài học cốt lõi; nhịp chắc gọn, nhấn chữ quan trọng."
    ),
    "ong_tam_soft": (
        "Giọng nam miền Nam Sài Gòn khoảng 58 đến 60 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ từng tiếng, "
        "trầm mượt, điềm đạm, trí thức và thong thả như quân sư tâm lý nhấp trà trong bóng tối; tuyệt đối không gắt gỏng."
    ),
    "chi_hai_boss": (
        "Giọng phụ nữ miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc sắc lạnh, trầm tĩnh, kiệm lời đầy uy quyền, nói ngắn cắt gọn không chút cảm xúc, "
        "tuyệt đối giữ giọng nữ thanh gọn."
    ),
}

MALAN_OVR = {"voice": "Gacrux"}
FAKE_NA_OVR = {"voice": "Leda", "af": "phone"}
CHIHAI_OVR = {"voice": "Kore", "af": "default"}

SCENE_LINES: list[tuple[str, list[tuple[str, str, str, str, dict]]]] = [
    ("s00_hook_quay_ngan_hang", [
        ("l01", "chi_tu", "Bác ơi, số tiền này lớn mà tên người nhận lại khác tên con bác… bác chắc quen không ạ?", "gdv_polite", {}),
        ("l02", "co_tu", "Quen cô ơi! Chị kế toán chỗ con tôi đó, cháu đang ngồi với sếp không nghe máy được, chuyển lẹ giùm!", "malan_anxious", MALAN_OVR),
    ]),
    ("s01_hook_nghich_ly", [
        ("l03", "co_tu", "Tui đâu có cài ứng dụng ngân hàng… thấy đúng mặt con nhắn mới tự ra quầy chuyển!", "malan_quiet_shock", MALAN_OVR),
    ]),
    ("s02_toi_qua_khung_chat_am", [
        ("l04", "co_tu", "Con ăn tối chưa Na? Mẹ mới tập nhắn, gõ chậm rì con đừng cười nha!", "malan_warm", MALAN_OVR),
        ("l05", "be_na", "Con mới ăn cơm xong nè mẹ! Nay chị Hằng phòng kế toán chỉ làm báo cáo muốn xỉu, ông sếp khó lắm!", "bena_warm", {"af": "phone"}),
        ("l06", "co_tu", "Ráng giữ sức khỏe nghe con. Tối nào nhìn hình con gửi là mẹ yên tâm rồi!", "malan_warm", MALAN_OVR),
    ]),
    ("s03_trua_hom_sau_binh_chon", [
        ("l07", "be_na", "Ủa, bạn cũ nhờ bấm bình chọn cho cháu hả? Sát giờ họp rồi… bấm xác nhận lẹ cho xong!", "bena_hurry", {}),
    ]),
    ("s04_gat_may_im_lang_vao_hop", [
        ("l08", "be_na", "Gạt im lặng bỏ giỏ luôn, vô họp ba tiếng mà chuông reo ông sếp rầy dữ lắm!", "bena_hurry", {}),
    ]),
    ("s05_phong_toi_doc_lich_su", [
        ("l09", "ke_ngot_ngao_nam", "Mẹ lớn tuổi mới xài máy… phòng kế toán, chị Hằng, ông sếp khó. Nói đúng chuyện này là tin liền!", "scammer_cold", {"af": "default"}),
    ]),
    ("s06_tin_nhan_duoi_anh_hop_com", [
        ("l10", "ke_ngot_ngao_nam", "Mẹ ơi con lo quá… ở phòng kế toán con làm lệch số liệu, phải ứng bù ba chục triệu trước bốn rưỡi!", "scammer_msg", FAKE_NA_OVR),
        ("l11", "ke_ngot_ngao_nam", "Không kịp là sếp phạt nặng, mất việc luôn mẹ ơi… chiều xong việc con trả mẹ liền!", "scammer_msg", FAKE_NA_OVR),
        ("l12", "co_tu", "Trời đất ơi… ngay dưới tấm hình hộp cơm tối qua, đúng con Na rồi! Sao bị lệch sổ vậy con?!", "malan_anxious", MALAN_OVR),
    ]),
    ("s07_cuoc_goi_video_nho_khoa_mieng", [
        ("l13", "co_tu", "Khoan để mẹ bấm gọi thấy mặt con hỏi cho rõ đã!", "malan_anxious", MALAN_OVR),
        ("l14", "ke_ngot_ngao_nam", "Mẹ nhắn tin đi mẹ! Con đang ngồi phòng kế toán có sếp kế bên, chuông reo sếp la dữ lắm!", "scammer_msg", FAKE_NA_OVR),
        ("l15", "ke_ngot_ngao_nam", "Đừng nói anh Hai biết nha mẹ, con ngại lắm! Nhắn lại để con báo chị Hằng một tiếng!", "scammer_msg", FAKE_NA_OVR),
        ("l16", "co_tu", "Tội nghiệp con tôi… đang ngồi với sếp sao dám gọi làm phiền. Thôi mẹ lo đỡ, giấu anh Hai luôn!", "malan_anxious", MALAN_OVR),
    ]),
    ("s08_lay_so_ra_ngan_hang", [
        ("l17", "ke_ngot_ngao_nam", "Thẻ con đang khóa đối chiếu, mẹ chuyển vô tài khoản chị Hằng phòng kế toán giùm, xong nhắn liền nha!", "scammer_msg", FAKE_NA_OVR),
        ("l18", "co_tu", "Tiền dành dụm cũng để phòng lúc tụi con kẹt. Ra quầy ngân hàng chuyển cho chắc ăn!", "malan_anxious", MALAN_OVR),
    ]),
    ("s09_quay_ngan_hang_dot1", [
        ("l19", "chi_tu", "Bác ơi, chủ tài khoản nhận là người khác, bác đã gọi xác nhận trực tiếp với con chưa ạ?", "gdv_polite", {}),
        ("l20", "co_tu", "Con tôi đang kẹt phòng kế toán với sếp, dặn chuyển qua chị đồng nghiệp. Cô chuyển lẹ giùm tôi nha!", "malan_anxious", MALAN_OVR),
    ]),
    ("s10_leo_thang_ap_luc_ay_nay", [
        ("l21", "ke_ngot_ngao_nam", "Mẹ ơi kiểm toán báo thiếu khoản chốt sổ! Không đủ là mất luôn tiền hồi nãy mà con vẫn bị phạt!", "scammer_msg", FAKE_NA_OVR),
        ("l22", "ke_ngot_ngao_nam", "Mẹ đang bận à mẹ? Nhắn hoài không thấy mẹ trả lời… con rối quá rồi!", "scammer_msg", FAKE_NA_OVR),
        ("l23", "co_tu", "Mẹ đâu có bận, đang vô quầy lại đây con ơi! Lỡ cứu con rồi sao bỏ nửa chừng được!", "malan_anxious", MALAN_OVR),
    ]),
    ("s11_split_hai_the_gioi", [
        ("l24", "co_tu", "Tất toán sạch sổ một trăm tám chục triệu rồi… cầu trời con giải quyết êm chuyện!", "malan_anxious", MALAN_OVR),
    ]),
    ("s12_can_sach_cam_bong_tai", [
        ("l25", "ke_ngot_ngao_nam", "Còn thiếu bốn chục triệu cuối thôi mẹ! Cầm đỡ đôi bông tai hay mượn ai trước năm giờ đi mẹ!", "scammer_msg", FAKE_NA_OVR),
        ("l26", "co_tu", "Hai ơi… cho mẹ mượn đỡ bốn chục triệu gửi em Na, mà giữ kín đừng hỏi em kẻo nó ngại nha!", "malan_quiet_shock", MALAN_OVR),
    ]),
    ("s13_anh_hai_phanh_gap", [
        ("l27", "anh_hai", "Khoan đã mẹ! Chỗ làm nào bắt đóng gần hai trăm triệu vô số lạ? Để con gọi thẳng số di động Na!", "anhhai_alert", {}),
    ]),
    ("s14_split_vo_le", [
        ("l28", "be_na", "Alo anh Hai! Em mới ra khỏi phòng họp, sếp mới khen báo cáo luôn! Nhà mình có chuyện gì hả anh?", "bena_cheerful", {"af": "phone"}),
        ("l29", "co_tu", "Na ơi… con không bị phạt hả?! Vậy hồi chiều ai lấy tài khoản con nhắn mẹ đây?!", "malan_quiet_shock", MALAN_OVR),
    ]),
    ("s15_con_gai_tu_trach", [
        ("l30", "be_na", "Tại con vội bấm đường dẫn bình chọn giùm bạn nên mất tài khoản… mà mua máy cho mẹ lại không dặn kỹ!", "bena_remorse", {}),
    ]),
    ("s16_khoang_lang_hai_me_con", [
        ("l31", "co_tu", "Tiền dành dụm mẹ cũng để lo lúc tụi con cần. Nghe con bình an, không sao ở chỗ làm là mẹ nhẹ lòng rồi…", "malan_forgive", MALAN_OVR),
    ]),
    ("s17_thuc_hanh_lop3_nut_goi_sim", [
        ("l32", "anh_hai", "Mình gom biên lai với đoạn chat báo ngân hàng và công an ngay, đừng tin dịch vụ lấy lại tiền trên mạng!", "anhhai_calm", {}),
        ("l33", "anh_hai", "Mẹ nhớ nút gọi thường này nha! Đụng tiền cứ thoát khung chat gọi số di động, rồi hỏi câu mật khẩu nhà mình!", "anhhai_calm", {}),
    ]),
    ("s18_do_hoa_boc_tran", [
        ("l34", "nguoi_boc_tran", "Tài khoản như ngôi nhà: mất chìa khóa, người lạ vô ở dù ngoài cổng vẫn treo hình con. Đụng tiền, luôn gọi số thường!", "nguoi_boc_tran", {}),
    ]),
]

CODA_LINES: list[tuple[str, list[tuple[str, str, str, str, dict]]]] = [
    ("s20a_coda_ong_tam_chi_hai", [
        ("l35", "ong_tam", "Khóa đúng nỗi sợ làm phiền con, người mẹ tự ra quầy. Trăm tám gọn gàng, khỏi cần cài ứng dụng.", "ong_tam_soft", {"af": "default"}),
        ("l36", "chi_ba", "Cho nhân rộng xuống các tỉnh. Tách xa địa bàn cũ.", "chi_hai_boss", CHIHAI_OVR),
    ]),
]

EXTRA_LEAD = {
    "s00_hook_quay_ngan_hang": 0.75,
    "s01_hook_nghich_ly": 0.65,
    "s02_toi_qua_khung_chat_am": 0.65,
    "s04_gat_may_im_lang_vao_hop": 1.65,   # Nhịp câm gạt im lặng bỏ giỏ trước cửa phòng họp
    "s05_phong_toi_doc_lich_su": 0.65,
    "s07_cuoc_goi_video_nho_khoa_mieng": 0.55,
    "s11_split_hai_the_gioi": 2.15,        # Nhịp câm nghẹt thở: mẹ ký tất toán 180tr vs con họp yên bình
    "s14_split_vo_le": 1.10,               # Đổ chuông số SIM thường trước khi Bé Na bắt máy
    "s16_khoang_lang_hai_me_con": 1.95,    # Khoảng lặng sâu lắng hai mẹ con nắm tay trước câu thoại đắt nhất
    "s18_do_hoa_boc_tran": 0.60,
    "s20a_coda_ong_tam_chi_hai": 0.75,
}
EXTRA_TAIL = {
    "s00_hook_quay_ngan_hang": 0.75,
    "s01_hook_nghich_ly": 0.95,
    "s04_gat_may_im_lang_vao_hop": 0.85,
    "s07_cuoc_goi_video_nho_khoa_mieng": 0.95,
    "s11_split_hai_the_gioi": 1.05,
    "s12_can_sach_cam_bong_tai": 0.85,
    "s14_split_vo_le": 1.25,
    "s16_khoang_lang_hai_me_con": 1.45,
    "s17_thuc_hanh_lop3_nut_goi_sim": 1.05,
    "s18_do_hoa_boc_tran": 1.05,
    "s20a_coda_ong_tam_chi_hai": 0.85,
}
# Extra dramatic pauses BETWEEN two lines inside a scene (e.g. s07 missed video call, s14 2.0s shock pause)
INTER_LINE_GAP = {
    "l13": 1.35,  # Sau l13 Má Lan bấm gọi video -> đổ chuông -> báo nhỡ -> l14 tin nhắn bật lên!
    "l28": 1.85,  # Sau l28 Bé Na khoe sếp khen -> khoảng lặng sốc 1.85s trước khi Má Lan nghẹn hỏi l29!
}


def blink_times(start: float, end: float, offset: float = 1.25, step: float = 3.2) -> list[float]:
    pts: list[float] = []
    t = start + offset
    while t < end - 0.55:
        pts.append(r2(t))
        t += step
    if not pts and (end - start) > 1.2:
        pts.append(r2((start + end) * 0.5))
    return pts


def build() -> dict:
    real_durs = load_wav_durations()
    rois = load_face_rois()
    has_real_tts = len(real_durs) >= 36

    t_cur = 0.0
    sc_bounds: dict[str, tuple[float, float]] = {}
    ln_bounds: dict[str, tuple[float, float]] = {}
    dialogue: list[dict] = []

    def append_scene_lines(entries):
        nonlocal t_cur
        for sc_id, lines in entries:
            sc_start = r2(t_cur)
            t_cur += EXTRA_LEAD.get(sc_id, SCENE_LEAD)
            for i, (lid, spk, txt, st_key, extra) in enumerate(lines):
                est = r2(LINE_BASE + len(txt.split()) * SEC_PER_WORD)
                dur = real_durs.get(lid, est)
                l_start = r2(t_cur)
                l_end = r2(l_start + dur)
                ln_bounds[lid] = (l_start, l_end)
                item = {
                    "id": lid,
                    "speaker": spk,
                    "start": l_start,
                    "window": r2(dur + (0.32 if has_real_tts else 1.60)),
                    "text": txt,
                    "style": STYLES[st_key],
                }
                item.update(extra)
                dialogue.append(item)
                if i < len(lines) - 1:
                    t_cur = l_end + INTER_LINE_GAP.get(lid, GAP)
                else:
                    t_cur = l_end
            t_cur += EXTRA_TAIL.get(sc_id, SCENE_TAIL)
            sc_end = r2(t_cur)
            sc_bounds[sc_id] = (sc_start, sc_end)

    append_scene_lines(SCENE_LINES)

    # Thẻ NHỚ KỸ (5.5s, không thoại — khép trọn 100% mạch gia đình độc lập)
    s19_s = r2(t_cur)
    s19_e = r2(s19_s + 5.50)
    sc_bounds["s19_the_nho_ky"] = (s19_s, s19_e)
    t_cur = s19_e

    # Kết mở đường dây siêu gọn (~12s): s20a (Ông Tám + Chị Hai) -> s20b (Cô Tư 4.0s câm thoại)
    append_scene_lines(CODA_LINES)

    s20b_s = r2(t_cur)
    s20b_e = r2(s20b_s + 4.10)
    sc_bounds["s20b_coda_co_tu_cam_thoai"] = (s20b_s, s20b_e)
    t_cur = s20b_e

    # Cắt đen đột ngột (1.2s) + Bảng LƯU Ý (3.5s) = 4.7s
    s21_s = r2(t_cur)
    s21_disc_s = r2(s21_s + 1.20)
    s21_e = r2(s21_disc_s + 3.50)
    sc_bounds["s21_cat_den_luu_y"] = (s21_s, s21_e)
    total_dur = s21_e

    def sb(sid: str) -> tuple[float, float]:
        return sc_bounds[sid]

    def lb(lid: str) -> tuple[float, float]:
        return ln_bounds[lid]

    def make_blink(img: str, roi_key: str, s: float, e: float, off: float = 1.25, step: float = 3.2,
                   layer: str | None = None, region_space: str | None = None, feather: float = 0.006) -> dict:
        fx = {
            "type": "eye_blink",
            "image": img,
            "region": rois[roi_key],
            "feather": feather,
            "times": blink_times(s, e, off, step),
            "close_dur": 0.055,
            "hold_dur": 0.045,
            "open_dur": 0.085,
        }
        if layer:
            fx["layer"] = layer
        if region_space:
            fx["region_space"] = region_space
        return fx

    def make_mouth(speaker: str, line_ids: list[str], roi_key: str, base_img: str, closed_img: str, open_img: str,
                   round_img: str | None = None, layer: str | None = None, region_space: str | None = None,
                   feather: float = 0.005) -> dict:
        fx = {
            "type": "mouth_sync",
            "speaker": speaker,
            "line_ids": line_ids,
            "region": rois[roi_key],
            "feather": feather,
            "closed_image": closed_img,
            "mid_image": base_img,
            "open_image": open_img,
            "fps": 12,
            "thresh_mid": 0.14,
            "thresh_open": 0.62,
        }
        if round_img:
            fx["round_image"] = round_img
        if layer:
            fx["layer"] = layer
        if region_space:
            fx["region_space"] = region_space
        return fx

    s00_s, s00_e = sb("s00_hook_quay_ngan_hang")
    s01_s, s01_e = sb("s01_hook_nghich_ly")
    s02_s, s02_e = sb("s02_toi_qua_khung_chat_am")
    s03_s, s03_e = sb("s03_trua_hom_sau_binh_chon")
    s04_s, s04_e = sb("s04_gat_may_im_lang_vao_hop")
    s05_s, s05_e = sb("s05_phong_toi_doc_lich_su")
    s06_s, s06_e = sb("s06_tin_nhan_duoi_anh_hop_com")
    s07_s, s07_e = sb("s07_cuoc_goi_video_nho_khoa_mieng")
    s08_s, s08_e = sb("s08_lay_so_ra_ngan_hang")
    s09_s, s09_e = sb("s09_quay_ngan_hang_dot1")
    s10_s, s10_e = sb("s10_leo_thang_ap_luc_ay_nay")
    s11_s, s11_e = sb("s11_split_hai_the_gioi")
    s12_s, s12_e = sb("s12_can_sach_cam_bong_tai")
    s13_s, s13_e = sb("s13_anh_hai_phanh_gap")
    s14_s, s14_e = sb("s14_split_vo_le")
    s15_s, s15_e = sb("s15_con_gai_tu_trach")
    s16_s, s16_e = sb("s16_khoang_lang_hai_me_con")
    s17_s, s17_e = sb("s17_thuc_hanh_lop3_nut_goi_sim")
    s18_s, s18_e = sb("s18_do_hoa_boc_tran")
    s20a_s, s20a_e = sb("s20a_coda_ong_tam_chi_hai")

    # Synced trigger timings
    s01_reveal_at = r2(s01_s + 0.55)
    s03_reveal_at = r2(lb("l07")[0] + 1.80)
    s06_reveal_at = r2(lb("l10")[0] + 0.30)
    s07_missed_at = r2(lb("l13")[1] + 0.65)
    s10_reveal_at = r2(lb("l21")[0] + 0.40)
    s12_reveal_at = r2(lb("l25")[1] + 0.15)
    s14_shock_at = r2(lb("l28")[1] + 0.20)
    s15_reveal_at = r2(lb("l30")[0] + 1.20)
    s17_reveal_at = r2(lb("l33")[0] + 0.25)
    s17_gaze_at = r2(lb("l32")[0] + 1.35)
    s18_reveal_at = r2(lb("l34")[0] + 3.20)
    s20b_off_at = r2(s20b_s + 2.75)

    # Anti-repetition camera motion sequence (0 consecutive >=3 push_in!):
    # s00:parallax_push_in -> s01:slow_pull_out -> s02:parallax_pan_right -> s03:pan_left -> s04:slow_push_in
    # -> s05:pan_right -> s06:slow_pull_out -> s07:pan_left -> s08:parallax_pan_right -> s09:slow_push_in
    # -> s10:slow_pull_out -> s11:split_vertical -> s12:slow_push_in -> s13:pan_left -> s14:split_vertical
    # -> s15:pan_right -> s16:parallax_pull_out -> s17:pan_left -> s18:slow_push_in -> s19:hold
    # -> s20a:parallax_push_in -> s20b:slow_pull_out -> s21:hold
    scenes = [
        {
            "id": "s00_hook_quay_ngan_hang",
            "image": "assets/s00.jpg",
            "start": s00_s,
            "end": s00_e,
            "beat_type": "suspicion",
            "motion_level": "B",
            "motion_intent": "Hook 2.5D #1 (M5 Max Rack Focus 1.0->9.0px): Cuối chiều quầy giao dịch trung tính, Giao dịch viên hỏi tên nhận lạ, Má Lan giơ ảnh con giục chuyển lẹ + Living-Char 2 người",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.48, 0.50], [0.44, 0.48]], "wobble": "none", "easing": "ease_out"},
            "parallax": {
                "camera": "push_in",
                "dolly": [1.02, 1.07],
                "shift_x": [6.0, -6.0],
                "shift_y": [1.5, -1.5],
                "focus": [0.46, 0.48],
                "strength": 0.88,
                "easing": "ease_out",
                "layers": [
                    {"role": "bg", "image": "assets/s00_bg.jpg", "depth": 0.36, "blur_from": 1.0, "blur_to": 9.0, "blur_at": r2(s00_s + 0.9), "blur_dur": 3.4},
                    {"role": "fg", "image": "assets/s00_fg.png", "depth": 1.24, "breathe_y": 1.9, "breathe_period": 3.8, "head_tilt_deg": 0.7, "head_pivot": [0.28, 0.45]},
                ],
            },
            "detail_fx": [
                make_blink("assets/s00_gdv_blink.jpg", "s00_gdv_eye", s00_s, s00_e, 1.1, 3.1, layer="fg"),
                make_mouth("chi_tu", ["l01"], "s00_gdv_mouth", "assets/s00.jpg", "assets/s00_gdv_mouth_closed.jpg", "assets/s00_gdv_mouth_open.jpg", layer="fg"),
                make_blink("assets/s00_malan_blink.jpg", "s00_malan_eye", s00_s, s00_e, 1.9, 3.0, layer="fg"),
                make_mouth("co_tu", ["l02"], "s00_malan_mouth", "assets/s00.jpg", "assets/s00_malan_mouth_closed.jpg", "assets/s00_malan_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.16, "vignette": 0.14, "grain": 0.005},
            ],
        },
        {
            "id": "s01_hook_nghich_ly",
            "image": "assets/s01.jpg",
            "start": s01_s,
            "end": s01_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Hook nghịch lý: Sổ tiết kiệm tất toán + 3 tờ biên lai quầy ngân hàng + animated_counter 0->180tr + Living-Char Má Lan",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.54], [0.50, 0.48]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s01_reveal.jpg", "region": [0.28, 0.65, 0.78, 0.98], "feather": 0.018, "at": s01_reveal_at, "dur": 0.45},
                {"type": "animated_counter", "from_val": 0, "to_val": 180000000, "fmt": "vnd", "suffix": "đ", "label": "3 ĐỢT TẠI QUẦY NGÂN HÀNG", "start": r2(s01_s + 0.45), "count_dur": 1.85, "end": r2(s01_e - 0.15), "pos": [0.20, 0.22], "style": "danger"},
                {"type": "red_circle_draw", "region": rois["s01_receipts_circle"], "at": r2(s01_s + 1.15), "dur": 0.55, "end": r2(s01_e - 0.15), "style": "box", "color": [238, 60, 65]},
                {"type": "chromatic_pulse", "at": r2(s01_s + 0.08), "dur": 0.36, "strength": 0.44},
                make_blink("assets/s01_malan_blink.jpg", "s01_malan_eye", s01_s, s01_e, 1.2, 3.1),
                make_mouth("co_tu", ["l03"], "s01_malan_mouth", "assets/s01.jpg", "assets/s01_malan_mouth_closed.jpg", "assets/s01_malan_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.18, "grain": 0.008},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.26},
        },
        {
            "id": "s02_toi_qua_khung_chat_am",
            "image": "assets/s02.jpg",
            "start": s02_s,
            "end": s02_e,
            "beat_type": "establishing",
            "motion_level": "B",
            "motion_intent": "Hồi 1 · 2.5D #2 Tối hôm trước ấm áp (Rack Focus 0.8->8.0px): Má Lan đeo kính lão gõ chậm nhắn Bé Na + ảnh hộp cơm + sóng âm con gái",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.07],
                "shift_x": [-12.0, 12.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.46, 0.48],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s02_bg.jpg", "depth": 0.36, "blur_from": 0.8, "blur_to": 8.0, "blur_at": r2(s02_s + 1.4), "blur_dur": 3.5},
                    {"role": "fg", "image": "assets/s02_fg.png", "depth": 1.24, "breathe_y": 1.8, "breathe_period": 4.0, "head_tilt_deg": 0.65, "head_pivot": [0.30, 0.45]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 22, "opacity": 0.26, "color": [255, 226, 165], "drift_dir": "float"},
                {"type": "phone_waveform", "speaker": "be_na", "line_ids": ["l05"], "start": r2(lb("l05")[0]), "end": r2(lb("l05")[1]), "pos": [0.76, 0.18], "label": "BÉ NA · NHẮN TỐI QUA", "color": [95, 225, 180]},
                make_blink("assets/s02_malan_blink.jpg", "s02_malan_eye", s02_s, s02_e, 1.3, 3.2, layer="fg"),
                make_mouth("co_tu", ["l04", "l06"], "s02_malan_mouth", "assets/s02.jpg", "assets/s02_malan_mouth_closed.jpg", "assets/s02_malan_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.24, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s03_trua_hom_sau_binh_chon",
            "image": "assets/s03.jpg",
            "start": s03_s,
            "end": s03_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Trưa hôm sau văn phòng: Bé Na vội bấm đường dẫn bình chọn từ bạn cũ + detail_reveal + red_circle_draw + Living-Char Bé Na",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.54, 0.50], [0.46, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s03_reveal.jpg", "region": [0.17, 0.14, 0.41, 0.85], "feather": 0.016, "at": s03_reveal_at, "dur": 0.40},
                {"type": "red_circle_draw", "region": rois["s03_phone_circle"], "at": r2(s03_reveal_at + 0.15), "dur": 0.50, "end": r2(s03_e - 0.15), "style": "circle", "color": [240, 75, 65]},
                {"type": "screen_glow", "region": [0.19, 0.18, 0.39, 0.82], "color": [95, 195, 255], "intensity": 0.22},
                make_blink("assets/s03_bena_blink.jpg", "s03_bena_eye", s03_s, s03_e, 1.1, 3.0),
                make_mouth("be_na", ["l07"], "s03_bena_mouth", "assets/s03.jpg", "assets/s03_bena_mouth_closed.jpg", "assets/s03_bena_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.12, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.36},
        },
        {
            "id": "s04_gat_may_im_lang_vao_hop",
            "image": "assets/s04.jpg",
            "start": s04_s,
            "end": s04_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "1.65s nhịp câm trước cửa phòng họp: Bé Na gạt im lặng bỏ giỏ xách bước vô họp 3 tiếng + focus_highlight + Living-Char Bé Na",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.48, 0.52]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "focus_highlight", "region": [0.63, 0.56, 0.82, 0.88], "at": r2(s04_s + 0.35), "dur": 1.60, "strength": 0.34},
                {"type": "light_shift", "brightness": 0.90, "tint_rgb": [190, 212, 238], "tint_strength": 0.08, "at": r2(s04_s + 1.35), "dur": 0.45},
                make_blink("assets/s04_bena_blink.jpg", "s04_bena_eye", s04_s, s04_e, 1.1, 3.1),
                make_mouth("be_na", ["l08"], "s04_bena_mouth", "assets/s04.jpg", "assets/s04_bena_mouth_closed.jpg", "assets/s04_bena_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.14, "vignette": 0.14, "grain": 0.004},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s05_phong_toi_doc_lich_su",
            "image": "assets/s05.jpg",
            "start": s05_s,
            "end": s05_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Hồi 2 · Phòng tối lạnh (0 lộ mặt): Bóng tay lướt đoạn chat tối qua dưới ảnh hộp cơm chấm 3 dữ kiện thật + highlighter_sweep + screen_glow",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "screen_glow", "region": [0.10, 0.08, 0.84, 0.66], "color": [80, 210, 245], "intensity": 0.24},
                {"type": "highlighter_sweep", "region": rois["s05_chat_hl"], "at": r2(lb("l09")[0] + 1.40), "dur": 0.65, "end": r2(s05_e - 0.15), "color": [75, 225, 250], "opacity": 0.26},
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l09"], "start": r2(lb("l09")[0]), "end": r2(lb("l09")[1]), "pos": [0.81, 0.24], "label": "PHÒNG TỐI · ĐỌC LỊCH SỬ CHAT", "color": [85, 215, 245]},
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.36, "vignette": 0.24, "grain": 0.010},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.26},
        },
        {
            "id": "s06_tin_nhan_duoi_anh_hop_com",
            "image": "assets/s06.jpg",
            "start": s06_s,
            "end": s06_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Đầu chiều nhà quê: Tin nhắn nhảy ngay dưới bức ảnh hộp cơm tối qua báo lệch sổ 30tr + typing_indicator + phone_waveform + Living-Char Má Lan",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.52, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "typing_indicator", "start": r2(s06_s + 0.15), "end": r2(lb("l10")[0]), "pos": [0.47, 0.16]},
                {"type": "detail_reveal", "image": "assets/s06_reveal.jpg", "region": [0.06, 0.13, 0.44, 0.94], "feather": 0.018, "at": s06_reveal_at, "dur": 0.40},
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l10", "l11"], "start": r2(lb("l10")[0]), "end": r2(lb("l11")[1]), "pos": [0.84, 0.14], "label": "TIN NHẮN TỪ TÀI KHOẢN CON", "color": [245, 115, 85]},
                make_blink("assets/s06_malan_blink.jpg", "s06_malan_eye", s06_s, s06_e, 1.3, 3.1),
                make_mouth("co_tu", ["l12"], "s06_malan_mouth", "assets/s06.jpg", "assets/s06_malan_mouth_closed.jpg", "assets/s06_malan_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.16, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s07_cuoc_goi_video_nho_khoa_mieng",
            "image": "assets/s07.jpg",
            "start": s07_s,
            "end": s07_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Đòn khóa miệng xác minh: Má Lan bấm gọi video báo nhỡ -> tin nhắn có sếp kế bên + giấu Anh Hai -> mẹ tự bỏ máy xuống + Living-Char Má Lan",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.54, 0.50], [0.46, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s07_reveal.jpg", "region": [0.12, 0.54, 0.38, 0.88], "feather": 0.016, "at": s07_missed_at, "dur": 0.35},
                {"type": "red_circle_draw", "region": rois["s07_missed_circle"], "at": r2(s07_missed_at + 0.12), "dur": 0.48, "end": r2(s07_e - 0.15), "style": "circle", "color": [240, 60, 65]},
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l14", "l15"], "start": r2(lb("l14")[0]), "end": r2(lb("l15")[1]), "pos": [0.24, 0.18], "label": "CUỘC GỌI NHỠ · ÉP NHẮN TIN", "color": [245, 80, 80]},
                make_blink("assets/s07_malan_blink.jpg", "s07_malan_eye", s07_s, s07_e, 1.2, 3.0),
                make_mouth("co_tu", ["l13", "l16"], "s07_malan_mouth", "assets/s07.jpg", "assets/s07_malan_mouth_closed.jpg", "assets/s07_malan_mouth_open.jpg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.18, "vignette": 0.18, "grain": 0.006},
            ],
            "transition_in": {"type": "zoom_punch", "dur": 0.26},
        },
        {
            "id": "s08_lay_so_ra_ngan_hang",
            "image": "assets/s08.jpg",
            "start": s08_s,
            "end": s08_e,
            "beat_type": "information",
            "motion_level": "B",
            "motion_intent": "Hồi 3 · 2.5D #3 (Rack Focus 1.0->8.0px): Má Lan ôm túi sổ tiết kiệm vội ra ngân hàng ngang sạp chợ đầu xóm Cô Tư (cài siêu nhẹ câm thoại) + Living-Char Má Lan",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.07],
                "shift_x": [-12.0, 12.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.52, 0.48],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s08_bg.jpg", "depth": 0.36, "blur_from": 1.0, "blur_to": 8.0, "blur_at": r2(s08_s + 2.2), "blur_dur": 3.4},
                    {"role": "fg", "image": "assets/s08_fg.png", "depth": 1.24, "breathe_y": 1.8, "breathe_period": 3.6, "head_tilt_deg": 0.65, "head_pivot": [0.76, 0.45]},
                ],
            },
            "detail_fx": [
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l17"], "start": r2(lb("l17")[0]), "end": r2(lb("l17")[1]), "pos": [0.22, 0.16], "label": "GÀI TÊN TÀI KHOẢN ĐỒNG NGHIỆP", "color": [245, 145, 70]},
                make_blink("assets/s08_malan_blink.jpg", "s08_malan_eye", s08_s, s08_e, 1.3, 3.1, layer="fg"),
                make_mouth("co_tu", ["l18"], "s08_malan_mouth", "assets/s08.jpg", "assets/s08_malan_mouth_closed.jpg", "assets/s08_malan_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.14, "vignette": 0.10, "grain": 0.004},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.38},
        },
        {
            "id": "s09_quay_ngan_hang_dot1",
            "image": "assets/s09.jpg",
            "start": s09_s,
            "end": s09_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Quầy ngân hàng đợt 1 (30tr): Giao dịch viên hỏi kỹ tên chủ TK lạ, Má Lan tự tin giải thích + 4-state mouth_sync 2 người",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.54, 0.48]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "focus_highlight", "region": [0.46, 0.72, 0.66, 0.96], "at": r2(lb("l19")[0] + 1.2), "dur": 2.4, "strength": 0.28},
                make_blink("assets/s09_gdv_blink.jpg", "s09_gdv_eye", s09_s, s09_e, 1.2, 3.0),
                make_mouth("chi_tu", ["l19"], "s09_gdv_mouth", "assets/s09.jpg", "assets/s09_gdv_mouth_closed.jpg", "assets/s09_gdv_mouth_open.jpg", round_img="assets/s09_gdv_mouth_round.jpg"),
                make_blink("assets/s09_malan_blink.jpg", "s09_malan_eye", s09_s, s09_e, 2.0, 3.1),
                make_mouth("co_tu", ["l20"], "s09_malan_mouth", "assets/s09.jpg", "assets/s09_malan_mouth_closed.jpg", "assets/s09_malan_mouth_open.jpg", round_img="assets/s09_malan_mouth_round.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.14, "vignette": 0.12, "grain": 0.004},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s10_leo_thang_ap_luc_ay_nay",
            "image": "assets/s10.jpg",
            "start": s10_s,
            "end": s10_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Hiên nắng ngoài ngân hàng: Leo thang đợt 2 (60tr) & đợt 3 (90tr) + câu nhắn áy náy 'Mẹ đang bận à mẹ?' + animated_counter 30tr->180tr + Living-Char Má Lan",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.48], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s10_reveal.jpg", "region": [0.78, 0.39, 0.94, 0.70], "feather": 0.018, "at": s10_reveal_at, "dur": 0.40},
                {"type": "animated_counter", "from_val": 30000000, "to_val": 180000000, "fmt": "vnd", "suffix": "đ", "label": "ĐỢT 1 → ĐỢT 2 → ĐỢT 3", "start": r2(lb("l21")[0] + 0.5), "count_dur": 3.40, "end": r2(s10_e - 0.15), "pos": [0.22, 0.30], "style": "danger"},
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l21", "l22"], "start": r2(lb("l21")[0]), "end": r2(lb("l22")[1]), "pos": [0.22, 0.16], "label": "THÚC ÉP LIÊN HỒI", "color": [245, 75, 75]},
                {"type": "chromatic_pulse", "at": r2(lb("l22")[0]), "dur": 0.36, "strength": 0.45},
                make_blink("assets/s10_malan_blink.jpg", "s10_malan_eye", s10_s, s10_e, 1.2, 3.0),
                make_mouth("co_tu", ["l23"], "s10_malan_mouth", "assets/s10.jpg", "assets/s10_malan_mouth_closed.jpg", "assets/s10_malan_mouth_open.jpg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.22, "vignette": 0.18, "grain": 0.008},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.26},
        },
        {
            "id": "s11_split_hai_the_gioi",
            "image": "assets/s11_left.jpg",
            "start": s11_s,
            "end": s11_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #1 (2.15s nhịp câm): Nắng gắt Má Lan ký tất toán sạch 180tr vs. Phòng họp máy lạnh Bé Na bình tĩnh bên điện thoại úp sấp tối đen",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.50,
                "divider_width": 6,
                "inactive_dim": 0.14,
                "slide_in_dur": 0.35,
                "panels": [
                    {
                        "image": "assets/s11_left.jpg",
                        "speaker": "co_tu",
                        "line_ids": ["l24"],
                        "label": "QUẦY NGÂN HÀNG · TẤT TOÁN 180 TRIỆU",
                        "label_rgb": [240, 85, 75],
                        "waveform": True,
                        "waveform_rgb": [255, 190, 120],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07]},
                        "detail_fx": [
                            make_blink("assets/s11l_malan_blink.jpg", "s11l_malan_eye", s11_s, s11_e, 1.3, 3.1, region_space="source"),
                            make_mouth("co_tu", ["l24"], "s11l_malan_mouth", "assets/s11_left.jpg", "assets/s11l_malan_mouth_closed.jpg", "assets/s11l_malan_mouth_open.jpg", region_space="source", feather=0.003),
                        ],
                    },
                    {
                        "image": "assets/s11_right.jpg",
                        "speaker": "be_na",
                        "line_ids": [],
                        "label": "PHÒNG HỌP · ĐIỆN THOẠI ÚP SẤP IM LẶNG",
                        "label_rgb": [110, 195, 245],
                        "waveform": False,
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            {"type": "light_sweep", "mode": "light", "intensity": 0.16, "repeat": 1},
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.18, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.38},
        },
        {
            "id": "s12_can_sach_cam_bong_tai",
            "image": "assets/s12.jpg",
            "start": s12_s,
            "end": s12_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Hồi 4 · Chiều muộn cạn sổ: Ép thêm 40tr cầm đôi bông tai cũ -> Má Lan đành gọi mượn Anh Hai + detail_reveal đôi bông tai + Living-Char Má Lan",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.54]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s12_reveal.jpg", "region": [0.30, 0.66, 0.70, 0.96], "feather": 0.018, "at": s12_reveal_at, "dur": 0.45},
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nam", "line_ids": ["l25"], "start": r2(lb("l25")[0]), "end": r2(lb("l25")[1]), "pos": [0.24, 0.18], "label": "ÉP THÊM 40 TRIỆU CUỐI", "color": [240, 75, 75]},
                make_blink("assets/s12_malan_blink.jpg", "s12_malan_eye", s12_s, s12_e, 1.3, 3.1),
                make_mouth("co_tu", ["l26"], "s12_malan_mouth", "assets/s12.jpg", "assets/s12_malan_mouth_closed.jpg", "assets/s12_malan_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.36},
        },
        {
            "id": "s13_anh_hai_phanh_gap",
            "image": "assets/s13.jpg",
            "start": s13_s,
            "end": s13_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Cú phanh gấp: Anh Hai nghi lập tức, thoát khung chat bấm gọi thẳng số di động thường (SIM) + red_circle_draw + Living-Char Anh Hai",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.54, 0.50], [0.46, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s13_sim_circle"], "at": r2(lb("l27")[0] + 1.80), "dur": 0.50, "end": r2(s13_e - 0.15), "style": "circle", "color": [45, 220, 130]},
                make_blink("assets/s13_anhhai_blink.jpg", "s13_anhhai_eye", s13_s, s13_e, 1.1, 3.0),
                make_mouth("anh_hai", ["l27"], "s13_anhhai_mouth", "assets/s13.jpg", "assets/s13_anhhai_mouth_closed.jpg", "assets/s13_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.14, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "whip_pan_right", "dur": 0.26},
        },
        {
            "id": "s14_split_vo_le",
            "image": "assets/s14_right.jpg",
            "start": s14_s,
            "end": s14_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #2 (1.85s khoảng lặng sốc): Bé Na vừa tan họp tươi cười bắt máy SIM thường vs. Má Lan đứng hình trước 3 tờ biên lai quầy",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "shakes": [{"at": s14_shock_at, "amp": 10, "decay": 9.0}],
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.48,
                "divider_width": 6,
                "inactive_dim": 0.18,
                "slide_in_dur": 0.32,
                "panels": [
                    {
                        "image": "assets/s14_left.jpg",
                        "speaker": "be_na",
                        "line_ids": ["l28"],
                        "label": "GỌI SỐ DI ĐỘNG THƯỜNG (SIM)",
                        "label_rgb": [55, 215, 145],
                        "waveform": True,
                        "waveform_rgb": [110, 235, 175],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.06]},
                        "detail_fx": [
                            make_blink("assets/s14l_bena_blink.jpg", "s14l_bena_eye", s14_s, s14_e, 1.2, 3.0, region_space="source"),
                            make_mouth("be_na", ["l28"], "s14l_bena_mouth", "assets/s14_left.jpg", "assets/s14l_bena_mouth_closed.jpg", "assets/s14l_bena_mouth_open.jpg", region_space="source", feather=0.003),
                        ],
                    },
                    {
                        "image": "assets/s14_right.jpg",
                        "speaker": "co_tu",
                        "line_ids": ["l29"],
                        "label": "BÀN ĂN NHÀ QUÊ · 3 TỜ BIÊN LAI QUẦY",
                        "label_rgb": [240, 75, 75],
                        "waveform": True,
                        "waveform_rgb": [255, 185, 120],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s14r_malan_blink.jpg", "s14r_malan_eye", s14_s, s14_e, 1.5, 3.2, region_space="source"),
                            make_mouth("co_tu", ["l29"], "s14r_malan_mouth", "assets/s14_right.jpg", "assets/s14r_malan_mouth_closed.jpg", "assets/s14r_malan_mouth_open.jpg", region_space="source", feather=0.003),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "chromatic_pulse", "at": s14_shock_at, "dur": 0.45, "strength": 0.56},
                {"type": "color_mood", "mood": "high_tension", "strength": 0.16, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "zoom_punch", "dur": 0.26},
        },
        {
            "id": "s15_con_gai_tu_trach",
            "image": "assets/s15.jpg",
            "start": s15_s,
            "end": s15_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Tối đèn vàng ấm: Bé Na chạy về nhìn nick bị đá văng từ trưa, mắt đỏ hoe tự trách + detail_reveal + 4-state mouth_sync Bé Na",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s15_reveal.jpg", "region": [0.44, 0.43, 0.57, 0.68], "feather": 0.016, "at": s15_reveal_at, "dur": 0.45},
                make_blink("assets/s15_bena_blink.jpg", "s15_bena_eye", s15_s, s15_e, 1.2, 3.0),
                make_mouth("be_na", ["l30"], "s15_bena_mouth", "assets/s15.jpg", "assets/s15_bena_mouth_closed.jpg", "assets/s15_bena_mouth_open.jpg", round_img="assets/s15_bena_mouth_round.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.18, "vignette": 0.14, "grain": 0.004},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s16_khoang_lang_hai_me_con",
            "image": "assets/s16.jpg",
            "start": s16_s,
            "end": s16_e,
            "beat_type": "aftermath",
            "motion_level": "B",
            "motion_intent": "2.5D #4 Khoảng lặng sâu lắng (1.95s nhịp lặng + Rack Focus 9.0->1.0px): Má Lan nắm chặt tay con gái bên 3 tờ biên lai & đôi bông tai cũ + 4-state mouth_sync Má Lan",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.48, 0.52], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pull_out",
                "dolly": [1.07, 1.02],
                "shift_x": [-8.0, 8.0],
                "shift_y": [1.5, -1.5],
                "focus": [0.48, 0.50],
                "strength": 0.86,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s16_bg.jpg", "depth": 0.36, "blur_from": 9.0, "blur_to": 1.0, "blur_at": r2(s16_s + 1.0), "blur_dur": 3.5},
                    {"role": "fg", "image": "assets/s16_fg.png", "depth": 1.24, "breathe_y": 1.7, "breathe_period": 4.2, "head_tilt_deg": 0.6, "head_pivot": [0.34, 0.48]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 20, "opacity": 0.24, "color": [255, 232, 170], "drift_dir": "up"},
                make_blink("assets/s16_malan_blink.jpg", "s16_malan_eye", s16_s, s16_e, 1.4, 3.2, layer="fg"),
                make_mouth("co_tu", ["l31"], "s16_malan_mouth", "assets/s16.jpg", "assets/s16_malan_mouth_closed.jpg", "assets/s16_malan_mouth_open.jpg", round_img="assets/s16_malan_mouth_round.jpg", layer="fg"),
                make_blink("assets/s16_bena_blink.jpg", "s16_bena_eye", s16_s, s16_e, 2.2, 3.3, layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.24, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.40},
        },
        {
            "id": "s17_thuc_hanh_lop3_nut_goi_sim",
            "image": "assets/s17.jpg",
            "start": s17_s,
            "end": s17_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Nhúng Lớp 3 + Cài siêu nhẹ Cô Tư: Anh Hai gom biên lai báo ngân hàng/công an & chỉ tận tay 2 nút gọi + Cô Tư hàng xóm khẽ liếc tờ biên lai 0.7s (eye_gaze) + 4-state mouth_sync Anh Hai",
            "motion": {"preset": "pan_left", "scale": [1.05, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s17_reveal.jpg", "region": [0.47, 0.48, 0.56, 0.67], "feather": 0.016, "at": s17_reveal_at, "dur": 0.45},
                {"type": "highlighter_sweep", "region": rois["s17_icons_hl"], "at": r2(s17_reveal_at + 0.25), "dur": 0.55, "end": r2(s17_e - 0.15), "color": [55, 225, 145], "opacity": 0.30},
                {"type": "eye_gaze", "image": "assets/s17_cotu_gaze.jpg", "region": rois["s17_cotu_eye"], "feather": 0.008, "events": [{"at": s17_gaze_at, "dur": 0.16, "hold_dur": 0.75, "revert_dur": 0.18}]},
                make_blink("assets/s17_anhhai_blink.jpg", "s17_anhhai_eye", s17_s, s17_e, 1.2, 3.1),
                make_mouth("anh_hai", ["l32", "l33"], "s17_anhhai_mouth", "assets/s17.jpg", "assets/s17_anhhai_mouth_closed.jpg", "assets/s17_anhhai_mouth_open.jpg", round_img="assets/s17_anhhai_mouth_round.jpg"),
                make_blink("assets/s17_malan_blink.jpg", "s17_malan_eye", s17_s, s17_e, 2.0, 3.2),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.18, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s18_do_hoa_boc_tran",
            "image": "assets/s18.jpg",
            "start": s18_s,
            "end": s18_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Hồi 5 · Đồ họa điều tra: Ẩn dụ ngôi nhà treo hình con nhưng mất chìa khóa vs 3 chốt chặn xanh ngọc + 1 câu Người Bóc Trần (~8s)",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s18_house_circle"], "at": r2(s18_s + 0.50), "dur": 0.55, "end": r2(s18_e - 0.15), "style": "box", "color": [240, 60, 65]},
                {"type": "detail_reveal", "image": "assets/s18_reveal.jpg", "at": s18_reveal_at, "dur": 0.50},
                {"type": "highlighter_sweep", "region": rois["s18_checks_hl"], "at": r2(s18_reveal_at + 0.25), "dur": 0.55, "end": r2(s18_e - 0.15), "color": [45, 225, 145], "opacity": 0.30},
                {"type": "ambient_particles", "count": 20, "opacity": 0.24, "color": [180, 245, 225], "drift_dir": "up"},
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.14, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "glitch", "dur": 0.38},
        },
        {
            "id": "s19_the_nho_ky",
            "image": "assets/s19.jpg",
            "start": s19_s,
            "end": s19_e,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Nền bàn trà sáng ấm hiển thị Thẻ NHỚ KỸ (5.5s, không thoại, khép mạch gia đình độc lập)",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s20a_coda_ong_tam_chi_hai",
            "image": "assets/s20a.jpg",
            "start": s20a_s,
            "end": s20a_e,
            "beat_type": "anomaly",
            "motion_level": "B",
            "motion_intent": "Kết mở 1 · 2.5D #5 Đêm mưa ánh xanh ngọc #18C48E: Ông Tám báo cáo gọn kèo 180tr trước bóng lưng Chị Hai chốt nhân rộng xuống các tỉnh + rain_layer + Living-Char Ông Tám",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.48, 0.50], [0.54, 0.48]], "wobble": "none", "easing": "ease_out"},
            "parallax": {
                "camera": "push_in",
                "dolly": [1.02, 1.07],
                "shift_x": [6.0, -6.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.52, 0.48],
                "strength": 0.88,
                "easing": "ease_out",
                "layers": [
                    {"role": "bg", "image": "assets/s20a_bg.jpg", "depth": 0.34, "blur_from": 1.2, "blur_to": 7.5, "blur_at": r2(s20a_s + 0.8), "blur_dur": 3.2},
                    {"role": "fg", "image": "assets/s20a_fg.png", "depth": 1.26, "breathe_y": 1.6, "breathe_period": 4.0, "head_tilt_deg": 0.65, "head_pivot": [0.20, 0.45]},
                ],
            },
            "detail_fx": [
                {"type": "rain_layer", "density": 46, "speed": 1.05, "angle_deg": 8.0, "opacity": 0.24},
                {"type": "screen_glow", "region": [0.78, 0.30, 0.94, 0.56], "color": [24, 196, 142], "intensity": 0.26},
                {"type": "ambient_particles", "count": 16, "opacity": 0.20, "color": [120, 240, 200], "drift_dir": "float"},
                make_blink("assets/s20a_ongtam_blink.jpg", "s20a_ongtam_eye", s20a_s, s20a_e, 1.2, 3.2, layer="fg"),
                make_mouth("ong_tam", ["l35"], "s20a_ongtam_mouth", "assets/s20a.jpg", "assets/s20a_ongtam_mouth_closed.jpg", "assets/s20a_ongtam_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.32, "vignette": 0.22, "grain": 0.010},
            ],
            "transition_in": {"type": "fade_black", "dur": 0.40},
        },
        {
            "id": "s20b_coda_co_tu_cam_thoai",
            "image": "assets/s20b.jpg",
            "start": s20b_s,
            "end": s20b_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Kết mở 2 (4.1s · 100% câm thoại): Góc sạp chợ tối — Cô Tư ánh mắt sắc lạnh bấm gửi ảnh mờ biên lai cạnh tệp ánh xanh ngọc rồi tắt phụt máy",
            "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02], "focus": [[0.50, 0.46], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "screen_glow", "region": [0.16, 0.56, 0.49, 0.98], "color": [24, 196, 142], "intensity": 0.22},
                {"type": "eye_blink", "image": "assets/s20b_cotu_blink.jpg", "region": rois["s20b_cotu_eye"], "feather": 0.007, "times": [r2(s20b_s + 1.45)], "close_dur": 0.08, "hold_dur": 0.09, "open_dur": 0.11},
                {"type": "detail_reveal", "image": "assets/s20b_reveal.jpg", "at": s20b_off_at, "dur": 0.22},
                {"type": "light_sweep", "mode": "light", "intensity": 0.16, "repeat": 1},
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.34, "vignette": 0.24, "grain": 0.010},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.24},
        },
        {
            "id": "s21_cat_den_luu_y",
            "image": "assets/s21_black.jpg",
            "start": s21_s,
            "end": s21_e,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Cắt đen đột ngột 1.2s giữ dư âm lạnh -> Bảng LƯU Ý hư cấu hóa 3.5s",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "cut", "dur": 0.0},
        },
    ]

    chapters = [
        {"kicker": "HỒI 1 · TỐI HÔM TRƯỚC & CÚ BẤM LÚC TRƯA", "title": "Bức ảnh hộp cơm & Đường dẫn bình chọn trước giờ họp", "start": s02_s, "end": r2(s02_s + 3.2)},
        {"kicker": "HỒI 2 · KHUNG CHAT CŨ & ĐÒN KHÓA MIỆNG", "title": "Đọc lén lịch sử chat & Nỗi sợ làm phiền con bị sếp la", "start": s05_s, "end": r2(s05_s + 3.2)},
        {"kicker": "HỒI 3 · BA ĐỢT TẠI QUẦY NGÂN HÀNG", "title": "Mượn tên đồng nghiệp vượt chốt & Tất toán sạch 180 triệu", "start": s08_s, "end": r2(s08_s + 3.2)},
        {"kicker": "HỒI 4 · ĐÔI BÔNG TAI CŨ & CUỘC GỌI SỐ THƯỜNG", "title": "Cú phanh gấp của Anh Hai & Khoảng lặng hai mẹ con", "start": s12_s, "end": r2(s12_s + 3.2)},
        {"kicker": "HỒI 5 · NGÔI NHÀ MẤT CHÌA KHÓA", "title": "5 điều cần nhớ kỹ để bảo vệ cha mẹ lớn tuổi", "start": s18_s, "end": r2(s18_s + 3.0)},
    ]

    yt_chapters = "\n".join([
        "0:00 Mở màn – Không cài app ngân hàng, sao vẫn mất 180 triệu tại quầy?",
        f"{fmt_mmss(s02_s)} Hồi 1 – Bức ảnh hộp cơm tối qua & cú bấm bình chọn trước giờ họp",
        f"{fmt_mmss(s05_s)} Hồi 2 – Kẻ phòng tối đọc lịch sử chat & đòn khóa miệng xác minh",
        f"{fmt_mmss(s08_s)} Hồi 3 – Vượt chốt quầy ngân hàng & 3 đợt tất toán sạch 180 triệu",
        f"{fmt_mmss(s12_s)} Hồi 4 – Đôi bông tai cũ, cuộc gọi số thường & khoảng lặng hai mẹ con",
        f"{fmt_mmss(s18_s)} Hồi 5 – Ngôi nhà mất chìa khóa & 5 điều cần nhớ kỹ",
    ])

    ep = {
        "episode_id": "EP15",
        "slug": "DungMatConTrenMay",
        "title": "Không Cài App Ngân Hàng, Mẹ Vẫn Tự Ra Quầy Chuyển 180 Triệu Vì Đúng Mặt Con",
        "version": "v2-m5max-level3-real-tts-staging" if has_real_tts else "v2-m5max-level3-draft",
        "scam_family": "VAR-ACC-02",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC · HỒ SƠ CHUYÊN SÂU",
        },
        "hook": {
            "kicker": "KHÔNG CÀI APP · ĐÚNG TÀI KHOẢN CON",
            "title": "Tự ra quầy chuyển 180 triệu... mà con không hay biết!",
            "start": 0.45,
            "end": r2(min(5.20, s00_e - 0.30)),
        },
        "chapters": chapters,
        "scenes": scenes,
        "dialogue": dialogue,
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s19_s,
            "end": s19_e,
            "stagger_sec": 0.25,
            "title": "NHỚ KỸ",
            "items": [
                "Đúng tên, đúng hình, nhắn nối ngay trong khung chat cũ vẫn có thể là người lạ sau khi tài khoản của con bị chiếm quyền",
                "Lý do \"đang ngồi trước mặt sếp không nghe máy được\" đánh trúng nỗi ngại làm phiền của cha mẹ — càng né nghe máy càng phải nghi",
                "Tuyệt đối không bấm gọi lại ngay trong ứng dụng nhắn tin: hãy thoát hẳn ra ngoài, gọi trực tiếp số điện thoại di động thường (SIM)",
                "Hễ chuyển vô tên chủ tài khoản người lạ hoặc dặn \"đừng nói ai biết\": dừng ngay lập tức, hỏi thêm một người thân khác trong nhà",
                "Con cái nhớ không bấm đường dẫn bình chọn lạ, thống nhất 1 câu mật khẩu gia đình; lỡ mất tiền báo ngân hàng, công an ngay và tránh dịch vụ thu hồi vốn",
            ],
            "action": "Tài khoản như ngôi nhà có thể bị mất chìa khóa — hễ người thân nhắn kẹt tiền, thoát khung chat gọi thẳng số điện thoại thường và hỏi câu mật khẩu nhà mình!",
        },
        "disclaimer": {
            "start": s21_disc_s,
            "end": s21_e,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng.",
                "Nhân vật, địa điểm, tổ chức và số liệu đều là hư cấu; không cáo buộc cá nhân hay đơn vị cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.5,
            "ambience": [
                {"preset": "office", "start": s00_s, "end": s01_s, "gain_db": -10.5},
                {"preset": "room_tone", "start": s01_s, "end": s02_s, "gain_db": -10.0},
                {"preset": "night_room", "start": s02_s, "end": s03_s, "gain_db": -9.5},
                {"preset": "office", "start": s03_s, "end": s05_s, "gain_db": -10.5},
                {"preset": "night_room", "start": s05_s, "end": s06_s, "gain_db": -9.5},
                {"preset": "room_tone", "start": s06_s, "end": s08_s, "gain_db": -10.0},
                {"preset": "street", "start": s08_s, "end": s09_s, "gain_db": -10.5},
                {"preset": "office", "start": s09_s, "end": s10_s, "gain_db": -10.8},
                {"preset": "street", "start": s10_s, "end": s11_s, "gain_db": -10.2},
                {"preset": "office", "start": s11_s, "end": s12_s, "gain_db": -11.0},
                {"preset": "room_tone", "start": s12_s, "end": s15_s, "gain_db": -10.0},
                {"preset": "night_room", "start": s15_s, "end": s19_s, "gain_db": -9.5},
                {"preset": "room_tone", "start": s19_s, "end": s20a_s, "gain_db": -11.5},
                {"preset": "rain", "start": s20a_s, "end": s20b_s, "gain_db": -8.4},
                {"preset": "night_room", "start": s20b_s, "end": s21_s, "gain_db": -10.2},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.25, "dur": 0.90, "gain_db": -0.5},
                {"preset": "impact", "at": r2(s01_s + 0.06), "dur": 1.00, "gain_db": -1.0},
                {"preset": "counter_tick", "at": r2(s01_s + 0.45), "dur": 1.85, "gain_db": -2.5},
                {"preset": "marker_draw", "at": r2(s01_s + 1.15), "dur": 0.50, "gain_db": 0.3},
                {"preset": "chapter_sting", "at": r2(s02_s + 0.05), "dur": 1.30, "gain_db": -3.2},
                {"preset": "typing", "at": r2(s02_s + 0.35), "dur": 0.85, "gain_db": -2.5},
                {"preset": "notification", "at": r2(lb("l05")[0] - 0.22), "dur": 0.55, "gain_db": -1.5},
                {"preset": "notification", "at": r2(s03_s + 0.30), "dur": 0.55, "gain_db": -1.5},
                {"preset": "click", "at": s03_reveal_at, "dur": 0.22, "gain_db": -0.5},
                {"preset": "marker_draw", "at": r2(s03_reveal_at + 0.15), "dur": 0.48, "gain_db": 0.3},
                {"preset": "click", "at": r2(s04_s + 0.55), "dur": 0.22, "gain_db": -0.8},
                {"preset": "low_accent", "at": r2(s04_s + 1.15), "dur": 0.90, "gain_db": -1.2},
                {"preset": "chapter_sting", "at": r2(s05_s + 0.05), "dur": 1.30, "gain_db": -3.0},
                {"preset": "keyboard", "at": r2(s05_s + 0.40), "dur": 1.10, "gain_db": -2.2},
                {"preset": "marker_draw", "at": r2(lb("l09")[0] + 1.40), "dur": 0.55, "gain_db": 0.3},
                {"preset": "notification", "at": r2(lb("l10")[0] - 0.18), "dur": 0.55, "gain_db": -1.0},
                {"preset": "notification", "at": r2(lb("l11")[0] - 0.18), "dur": 0.55, "gain_db": -1.2},
                {"preset": "phone_ring", "at": r2(lb("l13")[1] + 0.10), "dur": 0.70, "gain_db": -1.4},
                {"preset": "call_end", "at": s07_missed_at, "dur": 0.85, "gain_db": 0.2},
                {"preset": "marker_draw", "at": r2(s07_missed_at + 0.12), "dur": 0.45, "gain_db": 0.4},
                {"preset": "notification", "at": r2(lb("l14")[0] - 0.15), "dur": 0.55, "gain_db": -1.0},
                {"preset": "heartbeat", "at": r2(lb("l16")[0]), "dur": r2(max(2.0, s07_e - lb("l16")[0] - 0.2)), "gain_db": -2.8},
                {"preset": "chapter_sting", "at": r2(s08_s + 0.05), "dur": 1.30, "gain_db": -3.2},
                {"preset": "footsteps", "at": r2(s08_s + 0.55), "dur": 1.80, "gain_db": -3.0},
                {"preset": "bank_ting", "at": r2(s09_e - 0.55), "dur": 0.95, "gain_db": -1.0},
                {"preset": "phone_vibrate", "at": r2(s10_s + 0.20), "dur": 0.75, "gain_db": -1.0},
                {"preset": "counter_tick", "at": r2(lb("l21")[0] + 0.50), "dur": 3.30, "gain_db": -2.6},
                {"preset": "notification", "at": r2(lb("l22")[0] - 0.15), "dur": 0.55, "gain_db": -0.8},
                {"preset": "bank_ting", "at": r2(s11_s + 1.25), "dur": 1.05, "gain_db": -0.6},
                {"preset": "low_accent", "at": r2(s11_s + 0.35), "dur": 1.00, "gain_db": -0.8},
                {"preset": "chapter_sting", "at": r2(s12_s + 0.05), "dur": 1.30, "gain_db": -3.2},
                {"preset": "notification", "at": r2(lb("l25")[0] - 0.18), "dur": 0.55, "gain_db": -1.2},
                {"preset": "low_accent", "at": s12_reveal_at, "dur": 0.90, "gain_db": -3.2},
                {"preset": "click", "at": r2(lb("l27")[0] + 1.80), "dur": 0.22, "gain_db": -0.5},
                {"preset": "marker_draw", "at": r2(lb("l27")[0] + 1.85), "dur": 0.45, "gain_db": 0.3},
                {"preset": "phone_ring", "at": r2(s14_s + 0.15), "dur": 0.85, "gain_db": -1.5},
                {"preset": "impact", "at": s14_shock_at, "dur": 1.15, "gain_db": 0.3},
                {"preset": "low_accent", "at": r2(s14_shock_at + 0.25), "dur": 1.20, "gain_db": -0.2},
                {"preset": "click", "at": s15_reveal_at, "dur": 0.22, "gain_db": -2.0},
                {"preset": "low_accent", "at": r2(s16_s + 0.45), "dur": 1.05, "gain_db": -2.2},
                {"preset": "click", "at": s17_reveal_at, "dur": 0.22, "gain_db": -0.8},
                {"preset": "marker_draw", "at": r2(s17_reveal_at + 0.25), "dur": 0.50, "gain_db": 0.3},
                {"preset": "glitch", "at": r2(s18_s + 0.04), "dur": 0.40, "gain_db": -0.8},
                {"preset": "marker_draw", "at": r2(s18_s + 0.50), "dur": 0.50, "gain_db": 0.4},
                {"preset": "low_accent", "at": s18_reveal_at, "dur": 0.85, "gain_db": -0.4},
                {"preset": "marker_draw", "at": r2(s18_reveal_at + 0.25), "dur": 0.50, "gain_db": 0.5},
                {"preset": "bank_ting", "at": r2(s19_s + 0.12), "dur": 1.15, "gain_db": -0.6},
                {"preset": "low_accent", "at": r2(s20a_s + 0.15), "dur": 1.10, "gain_db": -0.4},
                {"preset": "low_accent", "at": r2(s20b_s + 0.12), "dur": 0.90, "gain_db": -3.2},
                {"preset": "click", "at": r2(s20b_off_at - 0.10), "dur": 0.20, "gain_db": -0.5},
                {"preset": "low_accent", "at": s20b_off_at, "dur": 0.90, "gain_db": -0.6},
            ],
            "bgm": [
                {"preset": "tension_drone", "start": s00_s, "end": s02_s, "gain_db": -1.8},
                {"preset": "warm_outro", "start": s02_s, "end": s03_s, "gain_db": -2.6},
                {"preset": "investigative_story", "start": s03_s, "end": s05_s, "gain_db": -2.2},
                {"preset": "tension_drone", "start": s05_s, "end": s06_s, "gain_db": -1.8},
                {"preset": "suspense_pulse", "start": s06_s, "end": s10_s, "gain_db": -2.0},
                {"preset": "action_climax", "start": s10_s, "end": s12_s, "gain_db": -2.4},
                {"preset": "tension_drone", "start": s12_s, "end": s13_s, "gain_db": -2.0},
                {"preset": "action_climax", "start": s13_s, "end": s15_s, "gain_db": -2.4},
                {"preset": "warm_outro", "start": s15_s, "end": s18_s, "gain_db": -1.8},
                {"preset": "tension_drone", "start": s18_s, "end": s19_s, "gain_db": -2.0},
                {"preset": "warm_outro", "start": s19_s, "end": s20a_s, "gain_db": -1.5},
                {"preset": "tension_drone", "start": s20a_s, "end": s21_s, "gain_db": -1.6},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Không Cài App Ngân Hàng, Mẹ Vẫn Tự Ra Quầy Chuyển 180 Triệu Vì Đúng Mặt Con",
                "Đúng Mặt Con Trên Máy: Cái Cớ \"Đang Ngồi Với Sếp\" Khiến Mẹ Mất 180 Triệu",
                "Mẹ Đã Bấm Gọi Video Kiểm Tra, Sao Vẫn Chuyển 180 Triệu Cho Kẻ Giả Con Gái?",
            ],
            "description": (
                "Mẹ ở quê không hề cài ứng dụng ngân hàng, không chia sẻ màn hình, thậm chí đã bấm gọi video kiểm tra — nhưng vì sao vẫn tự ra quầy chuyển sạch 180 triệu từ chính tài khoản nhắn tin của con gái?\n\n"
                "Từ một cú bấm đường dẫn \"bình chọn cho cháu\" lúc vội vào phòng họp của Bé Na, kẻ gian đã chiếm quyền tài khoản, đọc lén bức ảnh hộp cơm và câu chuyện phòng kế toán tối hôm trước để đóng trọn vai con gái. Đánh trúng tâm lý sợ làm phiền con bị sếp rầy và nỗi lòng muốn giữ thể diện cho con, bức tường cô lập chỉ vỡ ra khi sổ tiết kiệm đã cạn sạch và người mẹ buộc phải tháo đôi bông tai cũ.\n\n"
                "🔎 3 nguyên tắc con cái nên chỉ tận tay cho cha mẹ ngay hôm nay:\n"
                "- Tài khoản mạng xã hội giống như ngôi nhà: mất chìa khóa rồi, người lạ có thể bước vào nhắn nối ngay trên khung chat cũ.\n"
                "- Hễ người thân nhắn kẹt tiền mà viện cớ \"đang họp / trước mặt sếp không nghe máy được\": thoát hẳn khung chat ra, bấm gọi thẳng số điện thoại di động thường (SIM).\n"
                "- Thấy tên chủ tài khoản nhận là người lạ hoặc lời dặn \"đừng nói ai biết\": dừng ngay, hỏi câu mật khẩu riêng của nhà mình hoặc gọi thêm một người thân khác.\n\n"
                f"⏱️ MỐC THỜI GIAN:\n{yt_chapters}\n\n"
                "👉 Gửi ngay tập phim này cho cha mẹ và nhóm gia đình để cùng thống nhất một câu mật khẩu riêng trước khi gặp chuyện gấp! Khi bình luận chia sẻ, vui lòng không đăng tên thật, số điện thoại hay số tài khoản của bất kỳ cá nhân nào."
            ),
            "pinned_comment": (
                "📌 Gửi ngay cho cha mẹ và nhóm gia đình để dặn trước 1 câu: "
                "Tài khoản mạng xã hội giống ngôi nhà — mất chìa khóa rồi, người lạ vô ở dù ngoài cổng vẫn treo hình con bạn! "
                "Hễ thấy tin nhắn mượn tiền mà viện cớ \"đang ngồi với sếp không nghe máy được\", tuyệt đối không gọi lại trong khung chat — hãy thoát app ra gọi thẳng số điện thoại thường (SIM) và hỏi câu mật khẩu riêng của nhà mình! "
                "(Lưu ý: không bình luận tên thật, địa chỉ, SĐT hay STK bên dưới nhé.)"
            ),
            "hashtags": ["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo"],
            "tags": [
                "chiếm tài khoản nhắn mượn tiền",
                "lừa đảo cha mẹ lớn tuổi",
                "đúng mặt con trên máy",
                "chuyển tiền tại quầy ngân hàng",
                "bẫy bình chọn mất tài khoản",
                "đừng gọi lại trong khung chat",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Hồ Sơ Chuyên Sâu 16:9",
            "thumbnail_sec": r2(s00_s + 2.2),
        },
    }
    return ep


def main() -> None:
    ep = build()
    OUT_JSON.write_text(json.dumps(ep, ensure_ascii=False, indent=2), encoding="utf-8")
    total_w = sum(len(ln["text"].split()) for ln in ep["dialogue"])
    max_w = max(len(ln["text"].split()) for ln in ep["dialogue"])
    wpm = total_w / (ep["duration_sec"] / 60.0)
    print(
        f"Built {OUT_JSON.name} ({ep['version']}): {ep['duration_sec']}s ({fmt_mmss(ep['duration_sec'])}) · "
        f"{len(ep['scenes'])} scenes · {len(ep['dialogue'])} lines · {total_w} words (max {max_w}/line, {wpm:.1f} wpm)"
    )


if __name__ == "__main__":
    main()
