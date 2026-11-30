# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory196/materialAndDraft/EP13` (`MuoiGiayDoiCaVuTru` · V2 · Level 3 Full).

Nâng cấp V2 theo phản hồi đạo diễn trực tiếp từ chủ kênh:
  1. Thêm cảnh trên xe 8 chỗ hào hứng hết nấc (`s05b`) đẩy cú rơi cảm xúc từ 100 xuống 0 khi gọi không bắt máy (`s06`).
  2. Sửa chuẩn 100% xưng hô bà–cháu (`ngoại – con`) giữa Cô Tư và Bé Tom ở `s03`.
  3. Thêm cảnh cận khoang lái (`s08b`) khắc họa áp lực nghẹt thở của người trụ cột: mồ hôi trán, tay bấu vô-lăng lái xe đêm đường hẹp đèn pha lóa mắt, sau lưng vợ kêu con khóc mẹ đau lưng.
  4. Thêm cảnh kinh hoàng lục tung gầm ghế/hộc xe (`s10b`): mất sạch tiền mặt cả chuyến + bằng lái + căn cước + thẻ ngân hàng, buộc quay ngược xe lúc 11h đêm soi đèn từng điểm cũ (`s11`).
  5. Cắt ngắn toàn bộ 43 câu thoại (8–18 từ/câu), 100% khẩu ngữ miền Nam đời thật tự nhiên, bỏ sạch lối giải thích.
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

SEC_PER_WORD = 0.34
LINE_BASE = 0.88
GAP = 0.44
SCENE_LEAD = 0.55
SCENE_TAIL = 0.78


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
    defaults = {
        "s01_chihai_eye": [0.485, 0.295, 0.530, 0.328],
        "s01_chihai_mouth": [0.495, 0.330, 0.528, 0.356],
        "s01_anhhai_eye": [0.698, 0.468, 0.744, 0.502],
        "s01_anhhai_mouth": [0.704, 0.512, 0.740, 0.542],
        "s03_cotu_eye": [0.232, 0.232, 0.296, 0.278],
        "s03_cotu_mouth": [0.230, 0.305, 0.285, 0.348],
        "s03_betom_eye": [0.346, 0.560, 0.404, 0.608],
        "s03_betom_mouth": [0.354, 0.618, 0.402, 0.658],
        "s04_anhhai_eye": [0.476, 0.455, 0.532, 0.498],
        "s05_chihai_eye": [0.382, 0.338, 0.452, 0.382],
        "s05_chihai_mouth": [0.384, 0.415, 0.436, 0.458],
        "s05_anhhai_eye": [0.594, 0.282, 0.668, 0.326],
        "s05_anhhai_mouth": [0.606, 0.365, 0.665, 0.412],
        # New V2 scenes (calibrated right after image generation!)
        "s05b_anhhai_eye": [0.22, 0.30, 0.32, 0.37],
        "s05b_anhhai_mouth": [0.23, 0.38, 0.31, 0.44],
        "s05b_chihai_eye": [0.64, 0.30, 0.74, 0.37],
        "s05b_chihai_mouth": [0.65, 0.38, 0.73, 0.44],
        "s05b_betom_eye": [0.44, 0.44, 0.54, 0.51],
        "s05b_betom_mouth": [0.45, 0.52, 0.53, 0.58],
        "s06_anhhai_eye": [0.364, 0.286, 0.456, 0.344],
        "s06_anhhai_mouth": [0.376, 0.398, 0.442, 0.452],
        "s06_chihai_eye": [0.662, 0.422, 0.742, 0.475],
        "s06_chihai_mouth": [0.680, 0.520, 0.735, 0.568],
        "s07_letan_eye": [0.314, 0.312, 0.362, 0.348],
        "s07_letan_mouth": [0.324, 0.372, 0.358, 0.402],
        "s07_anhhai_eye": [0.574, 0.245, 0.618, 0.278],
        "s07_anhhai_mouth": [0.578, 0.304, 0.614, 0.336],
        "s08_cotu_eye": [0.132, 0.395, 0.205, 0.445],
        "s08_cotu_mouth": [0.148, 0.468, 0.204, 0.510],
        "s08_chihai_eye": [0.692, 0.365, 0.768, 0.415],
        "s08_chihai_mouth": [0.706, 0.442, 0.762, 0.490],
        "s08_betom_eye": [0.635, 0.712, 0.698, 0.762],
        "s08_betom_mouth": [0.645, 0.774, 0.694, 0.812],
        "s08b_anhhai_eye": [0.52, 0.30, 0.64, 0.38],
        "s08b_anhhai_mouth": [0.54, 0.42, 0.63, 0.49],
        "s09_anhhai_eye": [0.598, 0.295, 0.632, 0.324],
        "s09_anhhai_mouth": [0.602, 0.332, 0.632, 0.358],
        "s10_anhhai_eye": [0.436, 0.255, 0.482, 0.288],
        "s10_anhhai_mouth": [0.440, 0.304, 0.478, 0.336],
        "s10_chihai_eye": [0.762, 0.306, 0.818, 0.348],
        "s10_chihai_mouth": [0.770, 0.358, 0.806, 0.390],
        "s10b_anhhai_eye": [0.28, 0.32, 0.40, 0.40],
        "s10b_anhhai_mouth": [0.30, 0.42, 0.39, 0.49],
        "s10b_chihai_eye": [0.68, 0.28, 0.78, 0.36],
        "s10b_chihai_mouth": [0.70, 0.38, 0.78, 0.45],
        "s11_chihai_eye": [0.220, 0.228, 0.288, 0.274],
        "s11_chihai_mouth": [0.228, 0.305, 0.278, 0.346],
        "s11_cotu_eye": [0.455, 0.388, 0.512, 0.428],
        "s11_cotu_mouth": [0.460, 0.445, 0.506, 0.482],
        "s13_chihai_eye": [0.354, 0.348, 0.422, 0.394],
        "s13_anhhai_eye": [0.634, 0.308, 0.702, 0.352],
        "s13_anhhai_mouth": [0.642, 0.384, 0.696, 0.428],
        "s14r_chihai_eye": [0.210, 0.440, 0.355, 0.486],
        "s14r_chihai_mouth": [0.255, 0.505, 0.340, 0.542],
        "s14r_anhhai_eye": [0.672, 0.382, 0.822, 0.428],
        "s14r_anhhai_mouth": [0.700, 0.452, 0.798, 0.492],
        "s15l_anhhai_eye": [0.340, 0.378, 0.535, 0.428],
        "s15l_anhhai_mouth": [0.382, 0.462, 0.512, 0.508],
        "s15r_chuthat_eye": [0.432, 0.455, 0.598, 0.502],
        "s15r_chuthat_mouth": [0.458, 0.525, 0.578, 0.566],
        "s16_chihai_eye": [0.272, 0.402, 0.334, 0.444],
        "s16_chihai_mouth": [0.282, 0.468, 0.330, 0.510],
        "s16_cotu_eye": [0.718, 0.482, 0.778, 0.524],
        "s16_cotu_mouth": [0.720, 0.546, 0.768, 0.588],
        "s17_anhhai_eye": [0.218, 0.414, 0.252, 0.443],
        "s17_betom_eye": [0.376, 0.566, 0.440, 0.606],
        "s17_betom_mouth": [0.382, 0.616, 0.432, 0.656],
        "s02_left_danger": [0.06, 0.14, 0.46, 0.92],
        "s06_blocked_circle": [0.485, 0.575, 0.615, 0.875],
        "s09_wallet_circle": [0.505, 0.860, 0.625, 0.965],
        "s14_red_box": [0.03, 0.12, 0.46, 0.88],
        "s18_shield_hl": [0.44, 0.34, 0.56, 0.64],
        "s18_left_circle": [0.08, 0.46, 0.43, 0.95],
    }
    if FACE_ROIS_FILE.is_file():
        try:
            saved = json.loads(FACE_ROIS_FILE.read_text(encoding="utf-8"))
            defaults.update(saved)
        except Exception:
            pass
    return defaults


NOT_OLD = "tuyệt đối không giả giọng ông già hay bà già run rẩy, không kéo dài chữ, không cải lương"

STYLES = {
    "anh_hai_confident": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm chắc, thẳng tính, hào hứng vui vẻ đời thường, " + NOT_OLD
    ),
    "anh_hai_stressed": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định cùng một âm sắc trầm chắc, thẳng tính; "
        "căng thẳng, thấm mệt, gấp gáp và nghẹt áp lực khi vừa lái xe đêm vừa rối bời vì mất ví giấy tờ, " + NOT_OLD
    ),
    "anh_hai_panic": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định cùng một âm sắc trầm chắc; "
        "hoảng loạn thật sự, giọng hơi run và gấp gáp khi phát hiện mất sạch tiền mặt và toàn bộ giấy tờ giữa đêm, " + NOT_OLD
    ),
    "anh_hai_calm": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, giữ cố định cùng một âm sắc trầm chắc, thẳng tính; "
        "nói lịch sự, thân thiện, gọn tự nhiên và điềm tĩnh khi nhờ gọi video kiểm chứng, " + NOT_OLD
    ),
    "chi_hai_tired": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc ấm, trầm vừa, thực tế; giọng thấm mệt, bức bối, gấp và nghẹn lo giữa đêm, " + NOT_OLD
    ),
    "chi_hai_panic": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, giữ cố định cùng một âm sắc trầm vừa; "
        "hốt hoảng, lo sợ thật sự khi chồng mất sạch tiền và giấy tờ lúc nửa đêm, " + NOT_OLD
    ),
    "chi_hai_sharp": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, giữ cố định cùng một âm sắc ấm, trầm vừa, sắc sảo dứt khoát; "
        "nói ngắn gọn, rõ chữ, tự nhiên như đời thực, " + NOT_OLD
    ),
    "chi_hai_happy": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, giữ cố định cùng một âm sắc ấm, trầm vừa; "
        "tươi tắn, nhẹ nhõm, vui vẻ rạng rỡ đời thường, " + NOT_OLD
    ),
    "co_tu_warm": (
        "Giọng bà ngoại miền Nam khoảng 55 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc ấm áp, hiền hậu, vui mừng trò chuyện với cháu trai, " + NOT_OLD
    ),
    "co_tu_tired": (
        "Giọng người mẹ miền Nam khoảng 55 tuổi, giữ cố định cùng một âm sắc ấm áp, hiền hậu; "
        "thấm mệt vì đi xe đường dài đau lưng nhưng vẫn dịu giọng khuyên con bình tĩnh, " + NOT_OLD
    ),
    "be_tom_happy": (
        "Giọng cậu bé trai 8 tuổi miền Nam, trong sáng, lễ phép, hồn nhiên reo vui háo hức đi chơi lễ, "
        "tốc độ vừa phải, rõ chữ, giữ đúng một tông giọng duy nhất."
    ),
    "be_tom_tired": (
        "Giọng cậu bé trai 8 tuổi miền Nam, giữ đúng cùng một tông giọng trong sáng; "
        "buồn ngủ, mệt lả, mè nheo nhẹ tự nhiên của trẻ con ngồi xe đêm."
    ),
    "ke_gia_sweet": (
        "Giọng nữ miền Nam Sài Gòn 30 tuổi, phát âm chuẩn phương ngữ miền Nam rõ chữ, giữ cố định một âm sắc ngọt ngào, "
        "nhiệt tình thúc khách cọc nhanh giữ căn cuối, " + NOT_OLD
    ),
    "ke_gia_evade": (
        "Giọng nữ miền Nam Sài Gòn 30 tuổi, giữ cố định cùng một âm sắc; "
        "hơi chột dạ, nói nhanh tìm cớ né tránh gọi video và thúc chuyển cọc, " + NOT_OLD
    ),
    "chi_tu_reception": (
        "Giọng phụ nữ miền Nam khoảng 30 tuổi làm lễ tân nhà nghỉ địa phương, phát âm chuẩn miền Nam, "
        "âm sắc dịu nhẹ, lễ phép ái ngại báo cháy phòng, " + NOT_OLD
    ),
    "chu_that_friendly": (
        "Giọng bác trai miền Nam khoảng 60 tuổi chủ nhà nghỉ bình dân, hơi khàn ấm, hào sảng, thật thà thân thiện, "
        "vui vẻ quay sân đậu xe và phòng cho khách xem, " + NOT_OLD
    ),
    "nguoi_boc_tran": (
        "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm ấm, điềm tĩnh, sắc gọn, không giảng đạo."
    ),
}

# 23 scenes · 43 ultra-short natural dialogue lines (8–18 words/line!)
SCENE_LINES: list[tuple[str, list[tuple[str, str, str, str, dict]]]] = [
    ("s01_hook_tim_vi", [
        ("l01", "chi_hai", "Mười một giờ rồi... kiếm tới sáng hả anh?! Rã rời hết rồi!", "chi_hai_tired", {}),
        ("l02", "anh_hai", "Mất sạch tiền với giấy tờ trong đó, bỏ sao được em!", "anh_hai_stressed", {}),
    ]),
    ("s02_hook_freeze", [
        ("l03", "chi_hai", "Chỉ tại hồi chiều anh không chậm lại mười giây!", "chi_hai_tired", {}),
    ]),
    ("s03_khoi_hanh_hao_huc", [
        ("l04", "co_tu", "Cả năm mới đủ tám người đi chơi lễ, ngoại mừng quá chừng luôn!", "co_tu_warm", {}),
        ("l05", "be_tom", "Ngoại ơi, tối tới phòng con nhảy lên giường trước nha!", "be_tom_happy", {}),
    ]),
    ("s04_moi_nhu_cau_lon", [
        ("l06", "ke_ngot_ngao_nu", "Còn đúng căn cuối cho tám người, sân rộng đậu xe tám chỗ luôn anh!", "ke_gia_sweet", {"af": "phone"}),
        ("l07", "ke_ngot_ngao_nu", "Hai đoàn đang hỏi rồi, anh cọc hai triệu vô tài khoản em giữ liền!", "ke_gia_sweet", {"af": "phone"}),
    ]),
    ("s05_tac_luoi_chuyen_coc", [
        ("l08", "chi_hai", "Chuyển vô tài khoản cá nhân hả anh? Hay hỏi kỹ chút?", "chi_hai_sharp", {}),
        ("l09", "anh_hai", "Đi bao năm có sao đâu em! Hỏi nhiều kỳ lắm, mất căn đẹp!", "anh_hai_confident", {}),
        ("l10", "anh_hai", "Có hai triệu, chuyển đại cho kịp lễ!", "anh_hai_confident", {}),
    ]),
    ("s05b_tren_xe_hao_hung", [
        ("l10b", "anh_hai", "Sắp tới rồi nha! Phòng đẹp, đậu xe vô sân cái rẹt!", "anh_hai_confident", {}),
        ("l10c", "be_tom", "Hoan hô! Tới tắm xong đi ăn liền nha ba!", "be_tom_happy", {}),
        ("l10d", "chi_hai", "Chốt sớm vậy mới khỏe, đỡ lo hết phòng!", "chi_hai_happy", {}),
    ]),
    ("s06_tam_gio_toi_chan_lien_lac", [
        ("l11", "anh_hai", "Ủa... đổ chuông không bắt máy, giờ nhắn hiện chấm than đỏ luôn!", "anh_hai_stressed", {}),
        ("l12", "chi_hai", "Tám giờ rồi! Bị lừa rồi anh ơi! Giờ tám người ngủ đâu?!", "chi_hai_panic", {}),
    ]),
    ("s07_nha_nghi_nho_chay_phong", [
        ("l13", "chi_tu", "Dạ đêm lễ cháy sạch phòng từ chiều rồi anh ơi!", "chi_tu_reception", {}),
        ("l14", "anh_hai", "Dạ cảm ơn chị! Chắc phải chạy qua cầu sang khu kia kiếm thử!", "anh_hai_stressed", {}),
    ]),
    ("s08_noi_kho_phu_nu_trong_xe", [
        ("l15", "co_tu", "Chạy vòng gần hai tiếng rồi con, lưng mẹ mỏi nhừ...", "co_tu_tired", {}),
        ("l16", "chi_hai", "Đàn ông sao cũng được, chớ phụ nữ đi cả ngày, chỗ vệ sinh còn không có!", "chi_hai_tired", {}),
        ("l17", "be_tom", "Ba ơi con buồn ngủ quá, con mắc đi vệ sinh...", "be_tom_tired", {}),
    ]),
    ("s08b_ap_luc_lai_xe_dem", [
        ("l17b", "chi_hai", "Hơn chín giờ rồi anh... chạy tới đâu nữa?", "chi_hai_tired", {}),
        ("l17c", "co_tu", "Kiếm đại nhà nghỉ nhỏ nào đi con ơi...", "co_tu_tired", {}),
        ("l17d", "anh_hai", "Để anh ráng chạy thêm đoạn nữa... đừng rối, anh đang lái...", "anh_hai_stressed", {}),
    ]),
    ("s09_tai_nan_rot_vi", [
        ("l18", "anh_hai", "Chỗ này cũng hết! Lên xe lẹ đi, chạy tiếp coi!", "anh_hai_stressed", {}),
    ]),
    ("s10_phat_hien_mat_vi", [
        ("l19", "anh_hai", "Khoan... túi quần trống trơn! Cái ví đâu rồi?!", "anh_hai_panic", {}),
        ("l20", "chi_hai", "Trời đất ơi! Hồi nãy anh bỏ đâu? Coi trong xe!", "chi_hai_panic", {}),
    ]),
    ("s10b_kinh_hoang_luc_xe", [
        ("l21", "anh_hai", "Không có! Tiền mặt cả chuyến, bằng lái, căn cước, thẻ... mất sạch rồi!", "anh_hai_panic", {}),
        ("l21b", "chi_hai", "Mất sạch lấy gì trả phòng, lấy gì chạy xe về anh?!", "chi_hai_panic", {}),
        ("l21c", "anh_hai", "Rớt chỗ nào trong mấy chỗ hỏi phòng hồi nãy?! Quay xe kiếm liền!", "anh_hai_panic", {}),
    ]),
    ("s11_dia_nguc_quay_vong_tim_vi", [
        ("l22", "chi_hai", "Mười một giờ đêm bò ngoài đường kiếm ví... không nổi chỗ vệ sinh!", "chi_hai_tired", {}),
        ("l23", "co_tu", "Thôi hai đứa đừng cãi nữa, càng rối thêm đó con...", "co_tu_tired", {}),
        ("l24", "anh_hai", "Anh xin lỗi... lái cả đêm, mất ví, anh rối quá rồi...", "anh_hai_stressed", {}),
    ]),
    ("s12_tua_nguoc_thoi_gian", [
        ("l25", "nguoi_boc_tran", "Tua ngược đúng mười giây trước lúc bấm chuyển. Đổi một câu thôi!", "nguoi_boc_tran", {}),
    ]),
    ("s13_cau_hoi_muoi_giay", [
        ("l26", "anh_hai", "Em bật gọi video mười giây quay sân với phòng cho dễ tìm đường, xong anh cọc liền!", "anh_hai_calm", {}),
    ]),
    ("s14_ke_gian_ne_cam_lo_duoi", [
        ("l27", "ke_ngot_ngao_nu", "Dạ em đang bận, sóng yếu lắm! Em gửi clip sẵn nha, anh cọc sớm đi!", "ke_gia_evade", {"af": "phone"}),
        ("l28", "chi_hai", "Nhận cọc mà sợ quay mười giây? Đòi gửi clip sẵn là lừa! Tắt liền!", "chi_hai_sharp", {}),
        ("l29", "anh_hai", "Chủ thật ai chê tiền cọc! Tắt máy gọi chỗ khác!", "anh_hai_calm", {}),
    ]),
    ("s15_chu_that_vay_tay_quay_phong", [
        ("l30", "ong_bay", "Đây nè con, chú vẫy tay ngay sân đậu xe tám chỗ đây! Phòng sạch rồi, tới chú đón!", "chu_that_friendly", {"af": "phone"}),
        ("l31", "anh_hai", "Dạ thấy rõ chú với sân rồi, con cọc liền nha!", "anh_hai_calm", {}),
    ]),
    ("s16_phong_mat_ruoi_tam_rua", [
        ("l32", "chi_hai", "Tắm xong nằm máy lạnh mát rượi... sướng thiệt anh ơi!", "chi_hai_happy", {}),
        ("l33", "co_tu", "Nhờ chậm mười giây mà cả nhà ngủ ngon tới sáng!", "co_tu_warm", {}),
    ]),
    ("s17_nang_som_an_dac_san", [
        ("l34", "be_tom", "Vui quá ba ơi! Ăn xong mình đi chơi lễ nha!", "be_tom_happy", {}),
    ]),
    ("s18_do_hoa_chot_hai_vu_tru", [
        ("l35", "nguoi_boc_tran", "Ngoài đời không có nút tua lại. Đừng đánh cược chuyến đi cả nhà để tiết kiệm mười giây!", "nguoi_boc_tran", {}),
    ]),
]

EXTRA_LEAD = {
    "s01_hook_tim_vi": 1.15,
    "s05b_tren_xe_hao_hung": 0.75,
    "s06_tam_gio_toi_chan_lien_lac": 2.15,   # Đổ chuông phone_ring không ai nghe rồi mới cất thoại!
    "s08b_ap_luc_lai_xe_dem": 1.25,          # Hít nhịp tim + đèn pha lóa mắt trước khi thoại dồn dập
    "s09_tai_nan_rot_vi": 0.65,
    "s10b_kinh_hoang_luc_xe": 0.85,
    "s12_tua_nguoc_thoi_gian": 1.65,         # Nhường 1.65s tiếng tape_rewind cực rõ!
    "s16_phong_mat_ruoi_tam_rua": 0.95,
    "s17_nang_som_an_dac_san": 0.95,
}
EXTRA_TAIL = {
    "s02_hook_freeze": 1.25,
    "s05_tac_luoi_chuyen_coc": 1.35,
    "s05b_tren_xe_hao_hung": 1.10,
    "s08b_ap_luc_lai_xe_dem": 1.15,
    "s09_tai_nan_rot_vi": 2.35,              # Khoanh đỏ chiếc ví rớt lại trên vỉa hè tối
    "s10b_kinh_hoang_luc_xe": 1.15,
    "s11_dia_nguc_quay_vong_tim_vi": 1.95,   # Kéo riser căng nghẹt trước cú tape_rewind!
    "s12_tua_nguoc_thoi_gian": 0.90,
    "s15_chu_that_vay_tay_quay_phong": 1.45,
    "s16_phong_mat_ruoi_tam_rua": 1.25,
    "s17_nang_som_an_dac_san": 1.55,
    "s18_do_hoa_chot_hai_vu_tru": 1.25,
}


def blink_times(start: float, end: float, offset: float = 1.4, step: float = 3.2) -> list[float]:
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
    has_real_tts = len(real_durs) >= 40

    t_cur = 0.0
    sc_bounds: dict[str, tuple[float, float]] = {}
    ln_bounds: dict[str, tuple[float, float]] = {}
    dialogue: list[dict] = []

    for sc_id, lines in SCENE_LINES:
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
                "window": r2(dur + (0.30 if has_real_tts else 1.45)),
                "text": txt,
                "style": STYLES[st_key],
            }
            item.update(extra)
            dialogue.append(item)
            t_cur = l_end + (GAP if i < len(lines) - 1 else 0.0)
        t_cur += EXTRA_TAIL.get(sc_id, SCENE_TAIL)
        sc_end = r2(t_cur)
        sc_bounds[sc_id] = (sc_start, sc_end)

    # Ensure total duration comfortably >= 240s for factory196
    s19_start = r2(t_cur)
    s19_end = r2(s19_start + 5.00)
    sc_bounds["s19_the_nho_ky"] = (s19_start, s19_end)

    s20_start = s19_end
    s20_end = r2(s20_start + 3.40)
    sc_bounds["s20_cat_den_luu_y"] = (s20_start, s20_end)
    total_dur = s20_end

    def sb(sid: str) -> tuple[float, float]:
        return sc_bounds[sid]

    def lb(lid: str) -> tuple[float, float]:
        return ln_bounds[lid]

    def make_blink(img: str, roi_key: str, s: float, e: float, off: float = 1.4, step: float = 3.2,
                   layer: str | None = None, region_space: str | None = None, feather: float = 0.008) -> dict:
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
                   feather: float = 0.008) -> dict:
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
            "thresh_open": 0.64,
        }
        if round_img:
            fx["round_image"] = round_img
        if layer:
            fx["layer"] = layer
        if region_space:
            fx["region_space"] = region_space
        return fx

    s01_s, s01_e = sb("s01_hook_tim_vi")
    s02_s, s02_e = sb("s02_hook_freeze")
    s03_s, s03_e = sb("s03_khoi_hanh_hao_huc")
    s04_s, s04_e = sb("s04_moi_nhu_cau_lon")
    s05_s, s05_e = sb("s05_tac_luoi_chuyen_coc")
    s05b_s, s05b_e = sb("s05b_tren_xe_hao_hung")
    s06_s, s06_e = sb("s06_tam_gio_toi_chan_lien_lac")
    s07_s, s07_e = sb("s07_nha_nghi_nho_chay_phong")
    s08_s, s08_e = sb("s08_noi_kho_phu_nu_trong_xe")
    s08b_s, s08b_e = sb("s08b_ap_luc_lai_xe_dem")
    s09_s, s09_e = sb("s09_tai_nan_rot_vi")
    s10_s, s10_e = sb("s10_phat_hien_mat_vi")
    s10b_s, s10b_e = sb("s10b_kinh_hoang_luc_xe")
    s11_s, s11_e = sb("s11_dia_nguc_quay_vong_tim_vi")
    s12_s, s12_e = sb("s12_tua_nguoc_thoi_gian")
    s13_s, s13_e = sb("s13_cau_hoi_muoi_giay")
    s14_s, s14_e = sb("s14_ke_gian_ne_cam_lo_duoi")
    s15_s, s15_e = sb("s15_chu_that_vay_tay_quay_phong")
    s16_s, s16_e = sb("s16_phong_mat_ruoi_tam_rua")
    s17_s, s17_e = sb("s17_nang_som_an_dac_san")
    s18_s, s18_e = sb("s18_do_hoa_chot_hai_vu_tru")

    s05_tap_at = r2(lb("l10")[1] + 0.12)
    s06_block_at = r2(lb("l11")[0] + 1.15)
    s09_drop_at = r2(lb("l18")[1] + 0.25)
    s10_shock_at = r2(lb("l19")[0] + 0.30)
    s10b_panic_at = r2(lb("l21")[0] + 0.25)
    s11_riser_at = r2(max(s11_s + 1.0, s11_e - 2.5))
    s14_cut_at = r2(lb("l28")[1] + 0.08)
    s15_reveal_at = r2(lb("l30")[0] + 2.00)
    s15_pay_at = r2(lb("l31")[1] + 0.12)
    s18_reveal_at = r2(lb("l35")[0] + 1.50)

    # Motion sequence check (ZERO consecutive >=3 push_in!):
    # s01:push_in -> s02:pull_out -> s03:pan_right -> s04:parallax_pan_right -> s05:push_in -> s05b:pan_left
    # -> s06:pull_out -> s07:pan_right -> s08:tense_push -> s08b:slow_pull_out -> s09:pan_right -> s10:push_in
    # -> s10b:pan_left -> s11:parallax_pull_out -> s12:pull_out -> s13:pan_left -> s14:split_vertical
    # -> s15:split_vertical -> s16:parallax_push_in -> s17:parallax_pan_right -> s18:push_in -> s19:hold -> s20:hold
    scenes = [
        {
            "id": "s01_hook_tim_vi",
            "image": "assets/s01.jpg",
            "start": s01_s,
            "end": s01_e,
            "beat_type": "establishing",
            "motion_level": "C",
            "motion_intent": "Hook 11h đêm đường hẹp ven kênh miền Tây: Anh Hai soi đèn pin kiếm ví + Chị Hai tựa xe 8 chỗ bật hazard + Living-Char",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.08], "focus": [[0.48, 0.50], [0.51, 0.48]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.20, "repeat": 2},
                make_blink("assets/s01_chihai_blink.jpg", "s01_chihai_eye", s01_s, s01_e, 1.2, 3.1),
                make_mouth("chi_hai", ["l01"], "s01_chihai_mouth", "assets/s01.jpg", "assets/s01_chihai_mouth_closed.jpg", "assets/s01_chihai_mouth_open.jpg"),
                make_blink("assets/s01_anhhai_blink.jpg", "s01_anhhai_eye", s01_s, s01_e, 2.0, 3.3),
                make_mouth("anh_hai", ["l02"], "s01_anhhai_mouth", "assets/s01.jpg", "assets/s01_anhhai_mouth_closed.jpg", "assets/s01_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.24, "vignette": 0.20, "grain": 0.008},
            ],
        },
        {
            "id": "s02_hook_freeze",
            "image": "assets/s02.jpg",
            "start": s02_s,
            "end": s02_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Chia đôi đối lập hậu quả vs cú bấm 10 giây + detail_reveal + red_circle_draw + chromatic_pulse",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s02_reveal.jpg", "at": r2(s02_s + 0.85), "dur": 0.45},
                {"type": "red_circle_draw", "region": rois["s02_left_danger"], "at": r2(s02_s + 1.20), "dur": 0.52, "end": r2(s02_e - 0.15), "style": "box"},
                {"type": "chromatic_pulse", "at": r2(s02_s + 0.12), "dur": 0.45, "strength": 0.55},
                {"type": "color_mood", "mood": "high_tension", "strength": 0.20, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.28},
        },
        {
            "id": "s03_khoi_hanh_hao_huc",
            "image": "assets/s03.jpg",
            "start": s03_s,
            "end": s03_e,
            "beat_type": "normal",
            "motion_level": "C",
            "motion_intent": "Hồi 1 sân nhà nắng sáng: bà ngoại Cô Tư và cháu Bé Tom chuẩn bị cùng đại gia đình 8 người lên xe MPV 8 chỗ + Living-Char",
            "motion": {"preset": "pan_right", "scale": [1.06, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "ambient_particles", "count": 18, "opacity": 0.24, "color": [255, 240, 200], "drift_dir": "float"},
                make_blink("assets/s03_cotu_blink.jpg", "s03_cotu_eye", s03_s, s03_e, 1.2, 3.0),
                make_mouth("co_tu", ["l04"], "s03_cotu_mouth", "assets/s03.jpg", "assets/s03_cotu_mouth_closed.jpg", "assets/s03_cotu_mouth_open.jpg"),
                make_blink("assets/s03_betom_blink.jpg", "s03_betom_eye", s03_s, s03_e, 2.0, 2.9),
                make_mouth("be_tom", ["l05"], "s03_betom_mouth", "assets/s03.jpg", "assets/s03_betom_mouth_closed.jpg", "assets/s03_betom_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.18, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.35},
        },
        {
            "id": "s04_moi_nhu_cau_lon",
            "image": "assets/s04.jpg",
            "start": s04_s,
            "end": s04_e,
            "beat_type": "information",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #1 quán nước dừng chân ven cầu lớn sông rộng miền Tây: Rack Focus + Breathing Anh Hai + phone_waveform + screen_glow",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.04, 1.07],
                "shift_x": [-12.0, 12.0],
                "shift_y": [0.0, -2.0],
                "focus": [0.50, 0.48],
                "strength": 0.86,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s04_bg.jpg", "depth": 0.38, "blur_from": 0.6, "blur_to": 3.8, "blur_at": r2(s04_s + 1.0), "blur_dur": 2.8},
                    {"role": "fg", "image": "assets/s04_fg.png", "depth": 1.24, "breathe_y": 2.0, "breathe_period": 3.6, "head_tilt_deg": 0.7, "head_pivot": [0.52, 0.68]},
                ],
            },
            "detail_fx": [
                {"type": "phone_waveform", "speaker": "ke_ngot_ngao_nu", "line_ids": ["l06", "l07"], "pos": [0.18, 0.24], "size": [0.22, 0.08], "color": [255, 130, 165], "label": "TƯ VẤN ĐẶT PHÒNG"},
                {"type": "screen_glow", "region": [0.37, 0.51, 0.44, 0.69], "color": [125, 200, 255], "intensity": 0.22},
                make_blink("assets/s04_anhhai_blink.jpg", "s04_anhhai_eye", s04_s, s04_e, 1.4, 3.2, layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s05_tac_luoi_chuyen_coc",
            "image": "assets/s05.jpg",
            "start": s05_s,
            "end": s05_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Quán nước cầu lớn: Chị Hai nhắc nhẹ, Anh Hai cậy kinh nghiệm bấm chuyển cọc 2 triệu + detail_reveal + Living-Char",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.08], "focus": [[0.50, 0.49], [0.54, 0.47]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s05_reveal.jpg", "at": s05_tap_at, "dur": 0.35},
                make_blink("assets/s05_chihai_blink.jpg", "s05_chihai_eye", s05_s, s05_e, 1.2, 3.1),
                make_mouth("chi_hai", ["l08"], "s05_chihai_mouth", "assets/s05.jpg", "assets/s05_chihai_mouth_closed.jpg", "assets/s05_chihai_mouth_open.jpg"),
                make_blink("assets/s05_anhhai_blink.jpg", "s05_anhhai_eye", s05_s, s05_e, 2.0, 3.2),
                make_mouth("anh_hai", ["l09", "l10"], "s05_anhhai_mouth", "assets/s05.jpg", "assets/s05_anhhai_mouth_closed.jpg", "assets/s05_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.14, "vignette": 0.10, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        # MỚI V2: Khúc trên xe hào hứng hết nấc đẩy cú rơi cảm xúc vào s06!
        {
            "id": "s05b_tren_xe_hao_hung",
            "image": "assets/s05b.jpg",
            "start": s05b_s,
            "end": s05b_e,
            "beat_type": "normal",
            "motion_level": "C",
            "motion_intent": "Đẩy đỉnh hào hứng trong xe 8 chỗ chiều muộn miền Tây: cả nhà cười nói rộn ràng trước khi cắt gắt sang 8h tối gọi không ai bắt máy + Living-Char 3 nhân vật",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "ambient_particles", "count": 16, "opacity": 0.22, "color": [255, 232, 185], "drift_dir": "float"},
                make_blink("assets/s05b_anhhai_blink.jpg", "s05b_anhhai_eye", s05b_s, s05b_e, 1.2, 3.0),
                make_mouth("anh_hai", ["l10b"], "s05b_anhhai_mouth", "assets/s05b_anhhai_mouth_mid.jpg", "assets/s05b_anhhai_mouth_closed.jpg", "assets/s05b_anhhai_mouth_open.jpg", feather=0.003),
                make_blink("assets/s05b_betom_blink.jpg", "s05b_betom_eye", s05b_s, s05b_e, 1.8, 2.9),
                make_mouth("be_tom", ["l10c"], "s05b_betom_mouth", "assets/s05b_betom_mouth_mid.jpg", "assets/s05b_betom_mouth_closed.jpg", "assets/s05b_betom_mouth_open.jpg", feather=0.0025),
                make_blink("assets/s05b_chihai_blink.jpg", "s05b_chihai_eye", s05b_s, s05b_e, 2.4, 3.1),
                make_mouth("chi_hai", ["l10d"], "s05b_chihai_mouth", "assets/s05b_chihai_mouth_mid.jpg", "assets/s05b_chihai_mouth_closed.jpg", "assets/s05b_chihai_mouth_open.jpg", feather=0.003),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.22, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        {
            "id": "s06_tam_gio_toi_chan_lien_lac",
            "image": "assets/s06.jpg",
            "start": s06_s,
            "end": s06_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Cắt gắt từ đỉnh vui sang 8h tối lạnh buốt: đổ chuông không bắt máy rồi hiện chấm than đỏ chặn liên lạc + detail_reveal + red_circle_draw + Living-Char",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.49], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "shakes": [{"at": s06_block_at, "amp": 12, "decay": 9.0}],
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s06_reveal.jpg", "at": s06_block_at, "dur": 0.35},
                {"type": "red_circle_draw", "region": rois["s06_blocked_circle"], "at": r2(s06_block_at + 0.15), "dur": 0.48, "end": r2(s06_e - 0.15), "style": "circle"},
                {"type": "chromatic_pulse", "at": s06_block_at, "dur": 0.40, "strength": 0.52},
                make_blink("assets/s06_anhhai_blink.jpg", "s06_anhhai_eye", s06_s, s06_e, 1.3, 3.2),
                make_mouth("anh_hai", ["l11"], "s06_anhhai_mouth", "assets/s06.jpg", "assets/s06_anhhai_mouth_closed.jpg", "assets/s06_anhhai_mouth_open.jpg"),
                make_blink("assets/s06_chihai_blink.jpg", "s06_chihai_eye", s06_s, s06_e, 2.2, 3.1),
                make_mouth("chi_hai", ["l12"], "s06_chihai_mouth", "assets/s06.jpg", "assets/s06_chihai_mouth_closed.jpg", "assets/s06_chihai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.26, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.26},
        },
        {
            "id": "s07_nha_nghi_nho_chay_phong",
            "image": "assets/s07.jpg",
            "start": s07_s,
            "end": s07_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Quầy lễ tân bình dân nhà nghỉ 2-3 tầng miền Tây báo cháy sạch phòng + Living-Char",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.49], [0.53, 0.49]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                make_blink("assets/s07_letan_blink.jpg", "s07_letan_eye", s07_s, s07_e, 1.2, 3.1),
                make_mouth("chi_tu", ["l13"], "s07_letan_mouth", "assets/s07.jpg", "assets/s07_letan_mouth_closed.jpg", "assets/s07_letan_mouth_open.jpg"),
                make_blink("assets/s07_anhhai_blink.jpg", "s07_anhhai_eye", s07_s, s07_e, 2.1, 3.2),
                make_mouth("anh_hai", ["l14"], "s07_anhhai_mouth", "assets/s07.jpg", "assets/s07_anhhai_mouth_closed.jpg", "assets/s07_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.18, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.28},
        },
        {
            "id": "s08_noi_kho_phu_nu_trong_xe",
            "image": "assets/s08.jpg",
            "start": s08_s,
            "end": s08_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Bên trong xe 8 chỗ đêm tối: Cô Tư mỏi lưng, Chị Hai bật nỗi khổ vệ sinh của phụ nữ, Bé Tom buồn ngủ mè nheo + Living-Char 3 nhân vật",
            "motion": {"preset": "tense_push", "scale": [1.02, 1.09], "focus": [[0.49, 0.50], [0.53, 0.47]], "wobble": "breathe", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.14, "repeat": 2},
                make_blink("assets/s08_cotu_blink.jpg", "s08_cotu_eye", s08_s, s08_e, 1.2, 3.3),
                make_mouth("co_tu", ["l15"], "s08_cotu_mouth", "assets/s08.jpg", "assets/s08_cotu_mouth_closed.jpg", "assets/s08_cotu_mouth_open.jpg"),
                make_blink("assets/s08_chihai_blink.jpg", "s08_chihai_eye", s08_s, s08_e, 2.0, 3.1),
                make_mouth("chi_hai", ["l16"], "s08_chihai_mouth", "assets/s08.jpg", "assets/s08_chihai_mouth_closed.jpg", "assets/s08_chihai_mouth_open.jpg"),
                make_blink("assets/s08_betom_blink.jpg", "s08_betom_eye", s08_s, s08_e, 2.8, 3.4),
                make_mouth("be_tom", ["l17"], "s08_betom_mouth", "assets/s08.jpg", "assets/s08_betom_mouth_closed.jpg", "assets/s08_betom_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.24, "vignette": 0.22, "grain": 0.008},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.34},
        },
        # MỚI V2: Áp lực nghẹt thở của người trụ cột lái xe đêm!
        {
            "id": "s08b_ap_luc_lai_xe_dem",
            "image": "assets/s08b.jpg",
            "start": s08b_s,
            "end": s08b_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Cận khoang lái đêm tối: Anh Hai bấu chặt vô-lăng mồ hôi trán, đèn pha lóa mắt đường hẹp miền Tây, dồn áp lực vợ kêu mẹ nhắc con khóc + light_sweep + Living-Char",
            "motion": {"preset": "slow_pull_out", "scale": [1.08, 1.02], "focus": [[0.54, 0.45], [0.50, 0.49]], "wobble": "tense", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.28, "repeat": 3},
                {"type": "chromatic_pulse", "at": r2(s08b_s + 0.45), "dur": 0.50, "strength": 0.42},
                make_blink("assets/s08b_chihai_blink.jpg", "s08b_chihai_eye", s08b_s, s08b_e, 1.1, 3.1),
                make_mouth("chi_hai", ["l17b"], "s08b_chihai_mouth", "assets/s08b.jpg", "assets/s08b_chihai_mouth_closed.jpg", "assets/s08b_chihai_mouth_open.jpg"),
                make_blink("assets/s08b_cotu_blink.jpg", "s08b_cotu_eye", s08b_s, s08b_e, 1.8, 3.2),
                make_mouth("co_tu", ["l17c"], "s08b_cotu_mouth", "assets/s08b.jpg", "assets/s08b_cotu_mouth_closed.jpg", "assets/s08b_cotu_mouth_open.jpg"),
                make_blink("assets/s08b_anhhai_blink.jpg", "s08b_anhhai_eye", s08b_s, s08b_e, 2.3, 3.0),
                make_mouth("anh_hai", ["l17d"], "s08b_anhhai_mouth", "assets/s08b.jpg", "assets/s08b_anhhai_mouth_closed.jpg", "assets/s08b_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.28, "vignette": 0.24, "grain": 0.009},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        {
            "id": "s09_tai_nan_rot_vi",
            "image": "assets/s09.jpg",
            "start": s09_s,
            "end": s09_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "10h đêm trước nhà nghỉ nhỏ đóng cổng đường hẹp miền Tây: rối trí nhảy lên xe làm rớt ví dưới mép lề tối + detail_reveal + red_circle_draw",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.52]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s09_reveal.jpg", "at": s09_drop_at, "dur": 0.45},
                {"type": "red_circle_draw", "region": rois["s09_wallet_circle"], "at": r2(s09_drop_at + 0.18), "dur": 0.55, "end": r2(s09_e - 0.12), "style": "circle"},
                make_blink("assets/s09_anhhai_blink.jpg", "s09_anhhai_eye", s09_s, s09_e, 1.2, 3.1),
                make_mouth("anh_hai", ["l18"], "s09_anhhai_mouth", "assets/s09.jpg", "assets/s09_anhhai_mouth_closed.jpg", "assets/s09_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.22, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        {
            "id": "s10_phat_hien_mat_vi",
            "image": "assets/s10.jpg",
            "start": s10_s,
            "end": s10_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Trước quán nước nhỏ ven đường đêm: Anh Hai lật túi quần trống trơn mặt tái mét + shakes + chromatic_pulse + Living-Char",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.08], "focus": [[0.50, 0.49], [0.47, 0.47]], "wobble": "none", "easing": "ease_out"},
            "shakes": [{"at": s10_shock_at, "amp": 15, "decay": 8.5}],
            "detail_fx": [
                {"type": "chromatic_pulse", "at": s10_shock_at, "dur": 0.42, "strength": 0.55},
                make_blink("assets/s10_anhhai_blink.jpg", "s10_anhhai_eye", s10_s, s10_e, 1.2, 3.0),
                make_mouth("anh_hai", ["l19"], "s10_anhhai_mouth", "assets/s10.jpg", "assets/s10_anhhai_mouth_closed.jpg", "assets/s10_anhhai_mouth_open.jpg"),
                make_blink("assets/s10_chihai_blink.jpg", "s10_chihai_eye", s10_s, s10_e, 2.0, 3.1),
                make_mouth("chi_hai", ["l20"], "s10_chihai_mouth", "assets/s10.jpg", "assets/s10_chihai_mouth_closed.jpg", "assets/s10_chihai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.24, "vignette": 0.22, "grain": 0.008},
            ],
            "transition_in": {"type": "zoom_punch", "dur": 0.26},
        },
        # MỚI V2: Nỗi kinh hoàng lục tung xe — mất sạch tiền mặt cả chuyến, bằng lái, căn cước, thẻ!
        {
            "id": "s10b_kinh_hoang_luc_xe",
            "image": "assets/s10b.jpg",
            "start": s10b_s,
            "end": s10b_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Cận khoang xe đèn trần lạnh: Anh Hai tay run lục tung hộc đồ & gầm ghế kinh hoàng mất sạch tiền mặt, bằng lái, căn cước, thẻ + Chị Hai hoảng loạn + shakes + Living-Char",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.07], "focus": [[0.53, 0.49], [0.47, 0.48]], "wobble": "tense", "easing": "smoothstep"},
            "shakes": [{"at": s10b_panic_at, "amp": 16, "decay": 8.0}],
            "detail_fx": [
                {"type": "chromatic_pulse", "at": s10b_panic_at, "dur": 0.48, "strength": 0.60},
                make_blink("assets/s10b_anhhai_blink.jpg", "s10b_anhhai_eye", s10b_s, s10b_e, 1.3, 3.0),
                make_mouth("anh_hai", ["l21", "l21c"], "s10b_anhhai_mouth", "assets/s10b.jpg", "assets/s10b_anhhai_mouth_closed.jpg", "assets/s10b_anhhai_mouth_open.jpg"),
                make_blink("assets/s10b_chihai_blink.jpg", "s10b_chihai_eye", s10b_s, s10b_e, 2.2, 3.1),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.28, "vignette": 0.24, "grain": 0.009},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.24},
        },
        {
            "id": "s11_dia_nguc_quay_vong_tim_vi",
            "image": "assets/s11.jpg",
            "start": s11_s,
            "end": s11_e,
            "beat_type": "climax",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #2 đỉnh điểm địa ngục 11h đêm quay ngược từng điểm soi đèn kiếm ví: hậu cảnh Anh Hai soi đèn (Rack Focus + light_sweep); tiền cảnh Chị Hai 4-state mouth_sync & Cô Tư rã rời",
            "motion": {"preset": "slow_pull_out", "scale": [1.08, 1.02], "focus": [[0.48, 0.49], [0.51, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pull_out",
                "dolly": [1.08, 1.02],
                "shift_x": [8.0, -8.0],
                "shift_y": [-2.0, 2.0],
                "focus": [0.50, 0.49],
                "strength": 0.90,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s11_bg.jpg", "depth": 0.36, "blur_from": 4.6, "blur_to": 0.8, "blur_at": r2(s11_s + 2.0), "blur_dur": 3.2},
                    {"role": "fg", "image": "assets/s11_fg.png", "depth": 1.25, "breathe_y": 2.2, "breathe_period": 3.5, "head_tilt_deg": 0.85, "head_pivot": [0.30, 0.65]},
                ],
            },
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.22, "repeat": 3},
                make_blink("assets/s11_chihai_blink.jpg", "s11_chihai_eye", s11_s, s11_e, 1.2, 3.0, layer="fg"),
                make_mouth("chi_hai", ["l22"], "s11_chihai_mouth", "assets/s11.jpg", "assets/s11_chihai_mouth_closed.jpg", "assets/s11_chihai_mouth_open.jpg", round_img="assets/s11_chihai_mouth_round.jpg", layer="fg"),
                make_blink("assets/s11_cotu_blink.jpg", "s11_cotu_eye", s11_s, s11_e, 2.2, 3.2, layer="fg"),
                make_mouth("co_tu", ["l23"], "s11_cotu_mouth", "assets/s11.jpg", "assets/s11_cotu_mouth_closed.jpg", "assets/s11_cotu_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.28, "vignette": 0.24, "grain": 0.009},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s12_tua_nguoc_thoi_gian",
            "image": "assets/s12.jpg",
            "start": s12_s,
            "end": s12_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "CÚ TUA NGƯỢC 10 GIÂY (tape_rewind SFX + glitch + chromatic_pulse + detail_reveal)",
            "motion": {"preset": "slow_pull_out", "scale": [1.09, 1.02], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "chromatic_pulse", "at": r2(s12_s + 0.15), "dur": 0.85, "strength": 0.72},
                {"type": "detail_reveal", "image": "assets/s12_reveal.jpg", "at": r2(s12_s + 1.20), "dur": 0.45},
                {"type": "light_sweep", "mode": "light", "intensity": 0.28, "repeat": 1},
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.10, "grain": 0.0},
            ],
            "transition_in": {"type": "glitch", "dur": 0.55},
        },
        {
            "id": "s13_cau_hoi_muoi_giay",
            "image": "assets/s13.jpg",
            "start": s13_s,
            "end": s13_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Vũ trụ 2 trạm dừng chân cầu lớn nắng ấm: Anh Hai hạ ngón tay hỏi câu gọi video 10 giây + Living-Char",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.53, 0.49], [0.47, 0.49]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                make_blink("assets/s13_chihai_blink.jpg", "s13_chihai_eye", s13_s, s13_e, 1.4, 3.2),
                make_blink("assets/s13_anhhai_blink.jpg", "s13_anhhai_eye", s13_s, s13_e, 2.0, 3.1),
                make_mouth("anh_hai", ["l26"], "s13_anhhai_mouth", "assets/s13.jpg", "assets/s13_anhhai_mouth_closed.jpg", "assets/s13_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.18, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s14_ke_gian_ne_cam_lo_duoi",
            "image": "assets/s14_right.jpg",
            "start": s14_s,
            "end": s14_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #1: Kẻ gian phòng tối né cam đòi gửi clip sẵn vs. Chị Hai & Anh Hai tỉnh táo tắt máy",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.48,
                "divider_width": 6,
                "inactive_dim": 0.18,
                "slide_in_dur": 0.35,
                "panels": [
                    {
                        "image": "assets/s14_left.jpg",
                        "speaker": "ke_ngot_ngao_nu",
                        "line_ids": ["l27"],
                        "label": "ĐẦU DÂY NÉ GỌI VIDEO",
                        "label_rgb": [230, 50, 55],
                        "waveform": True,
                        "waveform_rgb": [255, 110, 100],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07]},
                        "detail_fx": [
                            {"type": "screen_glow", "region": [0.20, 0.35, 0.80, 0.80], "color": [90, 165, 255], "intensity": 0.24},
                        ],
                    },
                    {
                        "image": "assets/s14_right.jpg",
                        "speaker": "chi_hai",
                        "line_ids": ["l28", "l29"],
                        "label": "PHẢN XẠ TỈNH TÁO",
                        "label_rgb": [45, 195, 125],
                        "waveform": True,
                        "waveform_rgb": [105, 235, 175],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s14r_chihai_blink.jpg", "s14r_chihai_eye", s14_s, s14_e, 1.2, 3.1, region_space="source"),
                            make_mouth("chi_hai", ["l28"], "s14r_chihai_mouth", "assets/s14_right.jpg", "assets/s14r_chihai_mouth_closed.jpg", "assets/s14r_chihai_mouth_open.jpg", region_space="source"),
                            make_blink("assets/s14r_anhhai_blink.jpg", "s14r_anhhai_eye", s14_s, s14_e, 2.2, 3.2, region_space="source"),
                            make_mouth("anh_hai", ["l29"], "s14r_anhhai_mouth", "assets/s14_right.jpg", "assets/s14r_anhhai_mouth_closed.jpg", "assets/s14r_anhhai_mouth_open.jpg", region_space="source"),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s14_red_box"], "at": s14_cut_at, "dur": 0.48, "end": r2(s14_e - 0.15), "style": "box", "color": [235, 55, 55]},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.25},
        },
        {
            "id": "s15_chu_that_vay_tay_quay_phong",
            "image": "assets/s15_right.jpg",
            "start": s15_s,
            "end": s15_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #2: Bác Chủ Nhà Nghỉ bình dân miền Tây vẫy tay quay sân & phòng sạch + detail_reveal + Living-Char",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.45,
                "divider_width": 6,
                "inactive_dim": 0.12,
                "slide_in_dur": 0.32,
                "panels": [
                    {
                        "image": "assets/s15_left.jpg",
                        "speaker": "anh_hai",
                        "line_ids": ["l31"],
                        "label": "KIỂM CHỨNG 10 GIÂY",
                        "label_rgb": [55, 190, 235],
                        "waveform": True,
                        "waveform_rgb": [125, 225, 255],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.06]},
                        "detail_fx": [
                            make_blink("assets/s15l_anhhai_blink.jpg", "s15l_anhhai_eye", s15_s, s15_e, 1.3, 3.0, region_space="source"),
                            make_mouth("anh_hai", ["l31"], "s15l_anhhai_mouth", "assets/s15_left.jpg", "assets/s15l_anhhai_mouth_closed.jpg", "assets/s15l_anhhai_mouth_open.jpg", region_space="source"),
                        ],
                    },
                    {
                        "image": "assets/s15_right.jpg",
                        "speaker": "ong_bay",
                        "line_ids": ["l30"],
                        "label": "CHỦ NHÀ NGHỈ QUAY TRỰC TIẾP",
                        "label_rgb": [45, 200, 120],
                        "waveform": True,
                        "waveform_rgb": [110, 245, 165],
                        "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02]},
                        "detail_fx": [
                            {"type": "detail_reveal", "image": "assets/s15_right_reveal.jpg", "at": s15_reveal_at, "dur": 0.50},
                            make_blink("assets/s15r_chuthat_blink.jpg", "s15r_chuthat_eye", s15_s, s15_e, 1.5, 3.1, region_space="source"),
                            make_mouth("ong_bay", ["l30"], "s15r_chuthat_mouth", "assets/s15_right.jpg", "assets/s15r_chuthat_mouth_closed.jpg", "assets/s15r_chuthat_mouth_open.jpg", region_space="source"),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "whip_pan_right", "dur": 0.26},
        },
        {
            "id": "s16_phong_mat_ruoi_tam_rua",
            "image": "assets/s16.jpg",
            "start": s16_s,
            "end": s16_e,
            "beat_type": "normal",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #3 đối xứng 180°: phòng nhà nghỉ sạch mát rượi, thoáng cửa nhà tắm sáng, Bé Tom & Bé Bông cười trên giường (Rack Focus) + Chị Hai 4-state & Cô Tư",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.49, 0.48]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "push_in",
                "dolly": [1.02, 1.07],
                "shift_x": [-8.0, 8.0],
                "shift_y": [2.0, -2.0],
                "focus": [0.50, 0.49],
                "strength": 0.86,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s16_bg.jpg", "depth": 0.38, "blur_from": 3.8, "blur_to": 0.6, "blur_at": r2(s16_s + 1.0), "blur_dur": 2.8},
                    {"role": "fg", "image": "assets/s16_fg.png", "depth": 1.22, "breathe_y": 1.8, "breathe_period": 3.8, "head_tilt_deg": 0.65, "head_pivot": [0.30, 0.68]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 16, "opacity": 0.22, "color": [255, 244, 210], "drift_dir": "float"},
                make_blink("assets/s16_chihai_blink.jpg", "s16_chihai_eye", s16_s, s16_e, 1.2, 3.2, layer="fg", feather=0.004),
                make_mouth("chi_hai", ["l32"], "s16_chihai_mouth", "assets/s16.jpg", "assets/s16_chihai_mouth_closed.jpg", "assets/s16_chihai_mouth_open.jpg", round_img="assets/s16_chihai_mouth_round.jpg", layer="fg", feather=0.0025),
                make_blink("assets/s16_cotu_blink.jpg", "s16_cotu_eye", s16_s, s16_e, 2.2, 3.3, layer="fg", feather=0.005),
                make_mouth("co_tu", ["l33"], "s16_cotu_mouth", "assets/s16.jpg", "assets/s16_cotu_mouth_closed.jpg", "assets/s16_cotu_mouth_open.jpg", layer="fg", feather=0.003),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.22, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.40},
        },
        {
            "id": "s17_nang_som_an_dac_san",
            "image": "assets/s17.jpg",
            "start": s17_s,
            "end": s17_e,
            "beat_type": "aftermath",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #4 sáng sớm nắng vàng miền Tây ăn sáng hủ tiếu ven sông + ambient_particles + light_sweep + Living-Char",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.06],
                "shift_x": [-12.0, 12.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.50, 0.49],
                "strength": 0.84,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s17_bg.jpg", "depth": 0.36, "blur_from": 0.5, "blur_to": 2.4, "blur_at": r2(s17_s + 0.8), "blur_dur": 2.6},
                    {"role": "fg", "image": "assets/s17_fg.png", "depth": 1.20, "breathe_y": 1.6, "breathe_period": 3.8},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 24, "opacity": 0.30, "color": [255, 236, 175], "drift_dir": "up"},
                {"type": "light_sweep", "mode": "light", "intensity": 0.22, "repeat": 1},
                make_blink("assets/s17_betom_blink.jpg", "s17_betom_eye", s17_s, s17_e, 1.2, 2.9, layer="fg"),
                make_mouth("be_tom", ["l34"], "s17_betom_mouth", "assets/s17.jpg", "assets/s17_betom_mouth_closed.jpg", "assets/s17_betom_mouth_open.jpg", layer="fg"),
                make_blink("assets/s17_anhhai_blink.jpg", "s17_anhhai_eye", s17_s, s17_e, 2.0, 3.2, layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.24, "vignette": 0.05, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.38},
        },
        {
            "id": "s18_do_hoa_chot_hai_vu_tru",
            "image": "assets/s18.jpg",
            "start": s18_s,
            "end": s18_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Đồ họa chốt 2 vũ trụ + detail_reveal + red_circle_draw + highlighter_sweep khiên xanh ngọc",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s18_left_circle"], "at": r2(s18_s + 0.50), "dur": 0.52, "end": r2(s18_e - 0.15), "style": "circle"},
                {"type": "detail_reveal", "image": "assets/s18_reveal.jpg", "at": s18_reveal_at, "dur": 0.50},
                {"type": "highlighter_sweep", "region": rois["s18_shield_hl"], "at": r2(s18_reveal_at + 0.25), "dur": 0.52, "end": r2(s18_e - 0.15), "color": [55, 225, 145], "opacity": 0.42},
                {"type": "ambient_particles", "count": 20, "opacity": 0.25, "color": [210, 245, 230], "drift_dir": "up"},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s19_the_nho_ky",
            "image": "assets/s19.jpg",
            "start": s19_start,
            "end": s19_end,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Nền sông nước miền Tây nắng sớm hiển thị thẻ NHỚ KỸ",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "fade_black", "dur": 0.35},
        },
        {
            "id": "s20_cat_den_luu_y",
            "image": "assets/s20_black.jpg",
            "start": s20_start,
            "end": s20_end,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Cắt đen sâu hiển thị bảng LƯU Ý hư cấu hóa",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "cut", "dur": 0.0},
        },
    ]

    chapters = [
        {"kicker": "HỒI 1 · VŨ TRỤ 1", "title": "Chuyến đi cả năm & Cú tặc lưỡi 2 triệu", "start": s03_s, "end": r2(s03_s + 3.2)},
        {"kicker": "HỒI 2 · VŨ TRỤ 1", "title": "8 giờ tối không bắt máy & Áp lực lái xe đêm", "start": s06_s, "end": r2(s06_s + 3.2)},
        {"kicker": "HỒI 3 · VŨ TRỤ 1", "title": "Rớt ví mất sạch giấy tờ & Đêm quay vòng tìm kiếm", "start": s09_s, "end": r2(s09_s + 3.2)},
        {"kicker": "HỒI 4 · VŨ TRỤ 2", "title": "Tua ngược 10 giây: Phép thử lọc kẻ gian", "start": s13_s, "end": r2(s13_s + 3.2)},
        {"kicker": "HỒI 5 · VŨ TRỤ 2", "title": "Phòng mát rượi & An toàn cả chuyến đi", "start": s16_s, "end": r2(s16_s + 3.2)},
    ]

    yt_chapters = "\n".join([
        f"0:00 Mở màn – 11 giờ đêm quay ngược tìm ví",
        f"{fmt_mmss(s03_s)} Hồi 1 – Khởi hành 8 người, cú tặc lưỡi 2 triệu & trên xe hào hứng",
        f"{fmt_mmss(s06_s)} Hồi 2 – 8 giờ tối không bắt máy, nỗi khổ phụ nữ & áp lực lái xe đêm",
        f"{fmt_mmss(s09_s)} Hồi 3 – Tai nạn rớt ví, mất sạch giấy tờ & địa ngục 11 giờ đêm",
        f"{fmt_mmss(s12_s)} Tua ngược 10 giây – Đổi một câu thôi!",
        f"{fmt_mmss(s13_s)} Hồi 4 – Phép thử gọi video 10 giây: Kẻ gian né cam vs. Chủ thật quay ngay",
        f"{fmt_mmss(s16_s)} Hồi 5 – Phòng mát rượi, nắng sớm bình yên & 5 dấu hiệu nhớ kỹ",
    ])

    ep = {
        "episode_id": "EP13",
        "slug": "MuoiGiayDoiCaVuTru",
        "title": "10 giây đổi cả vũ trụ: Cú tặc lưỡi đặt cọc mùa lễ & đêm ác mộng đứng đường",
        "version": "v3-level3-real-tts-staging" if has_real_tts else "v3-level3-draft",
        "scam_family": "VAR-COM-02b",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC · HỒ SƠ CHUYÊN SÂU",
        },
        "hook": {
            "kicker": "ĐẶT CỌC PHÒNG MÙA LỄ",
            "title": "Mất 2 triệu cọc chưa phải đau nhất!",
            "start": 0.45,
            "end": r2(min(5.00, s01_e - 0.30)),
        },
        "chapters": chapters,
        "scenes": scenes,
        "dialogue": dialogue,
        "chat_bubbles": [],
        "notifications": [],
        "callouts": [],
        "red_flags": {
            "start": s19_start,
            "end": s19_end,
            "stagger_sec": 0.25,
            "title": "NHỚ KỸ",
            "items": [
                "Mùa lễ kẻ gian dùng ảnh đẹp, hối \"căn cuối cho đoàn đông\" để ép cọc gấp vào tài khoản cá nhân",
                "Hễ né gọi video trực tiếp (lấy cớ bận, sóng yếu hoặc đòi gửi clip quay sẵn) là dấu hiệu đỏ — dừng ngay",
                "Mất cọc chỉ là phần nhỏ; tới nơi tối muộn cháy phòng mới gây áp lực lái đêm, rối trí rớt ví mất sạch giấy tờ",
                "Phụ nữ, người lớn tuổi và trẻ nhỏ đi xa cần nhất chỗ vệ sinh sạch sẽ, kín đáo và ngả lưng ngay khi tới nơi",
                "Chủ nhà nghỉ thật nghe sắp nhận cọc sẽ sẵn sàng bật gọi video 10 giây vẫy tay quay sân và phòng trực tiếp",
            ],
            "action": "Chậm lại 10 giây nhờ gọi video trực tiếp quay sân đậu xe và phòng cho dễ tìm đường (với khách sạn lớn, đặt qua kênh chính thức hoặc đối chiếu tài khoản doanh nghiệp trước khi chuyển)!",
        },
        "disclaimer": {
            "start": s20_start,
            "end": s20_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng.",
                "Nhân vật, địa điểm, số điện thoại, tài khoản và số liệu đều là hư cấu.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.5,
            "ambience": [
                {"preset": "street", "start": s01_s, "end": s03_s, "gain_db": -8.5},
                {"preset": "room_tone", "start": s03_s, "end": s04_s, "gain_db": -10.5},
                {"preset": "street", "start": s04_s, "end": s06_s, "gain_db": -11.0},
                {"preset": "street", "start": s06_s, "end": s07_s, "gain_db": -7.5},
                {"preset": "crowd", "start": s07_s, "end": s08_s, "gain_db": -11.0},
                {"preset": "night_room", "start": s08_s, "end": s08b_s, "gain_db": -8.5},
                {"preset": "street", "start": s08b_s, "end": s12_s, "gain_db": -7.2},
                {"preset": "street", "start": s12_s, "end": s16_s, "gain_db": -11.5},
                {"preset": "room_tone", "start": s16_s, "end": s17_s, "gain_db": -10.0},
                {"preset": "crowd", "start": s17_s, "end": s20_end, "gain_db": -12.0},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.25, "dur": 0.90, "gain_db": -0.5},
                {"preset": "impact", "at": r2(s02_s + 0.05), "dur": 1.10, "gain_db": -1.0},
                {"preset": "marker_draw", "at": r2(s02_s + 1.20), "dur": 0.48, "gain_db": 0.5},
                {"preset": "chapter_sting", "at": r2(s03_s + 0.05), "dur": 1.40, "gain_db": -3.0},
                {"preset": "notification", "at": r2(s04_s + 0.20), "dur": 0.65, "gain_db": -1.5},
                {"preset": "click", "at": r2(s05_tap_at - 0.08), "dur": 0.18, "gain_db": 0.5},
                {"preset": "bank_ting", "at": s05_tap_at, "dur": 1.25, "gain_db": 0.2},
                # Cú rơi cảm xúc s05b -> s06: đổ chuông không bắt máy -> call_end -> chấm than đỏ!
                {"preset": "phone_ring", "at": r2(s06_s + 0.12), "dur": 2.00, "gain_db": -1.5},
                {"preset": "call_end", "at": r2(s06_block_at - 0.15), "dur": 1.35, "gain_db": 0.2},
                {"preset": "marker_draw", "at": r2(s06_block_at + 0.15), "dur": 0.48, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(s08_s + 0.20), "dur": 0.95, "gain_db": -1.0},
                # Áp lực lái xe đêm s08b: nhịp tim dồn dập + low_accent đèn pha!
                {"preset": "low_accent", "at": r2(s08b_s + 0.40), "dur": 1.00, "gain_db": 0.2},
                {"preset": "heartbeat", "at": r2(s08b_s + 0.20), "dur": r2(max(2.5, s08b_e - s08b_s - 0.4)), "gain_db": -1.5},
                {"preset": "chapter_sting", "at": r2(s09_s + 0.05), "dur": 1.30, "gain_db": -2.5},
                {"preset": "low_accent", "at": s09_drop_at, "dur": 1.10, "gain_db": 0.5},
                {"preset": "marker_draw", "at": r2(s09_drop_at + 0.18), "dur": 0.50, "gain_db": 0.8},
                {"preset": "impact", "at": s10_shock_at, "dur": 1.20, "gain_db": 0.3},
                # Kinh hoàng lục xe s10b!
                {"preset": "impact", "at": s10b_panic_at, "dur": 1.35, "gain_db": 0.6},
                {"preset": "heartbeat", "at": r2(s10b_s + 0.30), "dur": r2(max(2.5, s10b_e - s10b_s - 0.4)), "gain_db": -1.0},
                {"preset": "heartbeat", "at": r2(s11_s + 0.20), "dur": r2(max(2.5, s11_e - s11_s - 2.2)), "gain_db": -2.0},
                {"preset": "riser", "at": s11_riser_at, "dur": 2.45, "gain_db": -0.5},
                {"preset": "tape_rewind", "at": r2(s12_s + 0.04), "dur": 1.45, "gain_db": 1.6},
                {"preset": "low_accent", "at": r2(s12_s + 1.38), "dur": 0.75, "gain_db": -0.5},
                {"preset": "chapter_sting", "at": r2(s13_s + 0.05), "dur": 1.35, "gain_db": -3.0},
                {"preset": "low_accent", "at": r2(s14_s + 0.12), "dur": 0.80, "gain_db": -1.5},
                {"preset": "marker_draw", "at": s14_cut_at, "dur": 0.48, "gain_db": 0.6},
                {"preset": "call_end", "at": r2(lb("l29")[1] + 0.05), "dur": 0.95, "gain_db": -0.5},
                {"preset": "notification", "at": r2(s15_s + 0.20), "dur": 0.60, "gain_db": -1.2},
                {"preset": "low_accent", "at": s15_reveal_at, "dur": 0.75, "gain_db": -1.8},
                {"preset": "click", "at": r2(s15_pay_at - 0.08), "dur": 0.18, "gain_db": 0.3},
                {"preset": "bank_ting", "at": s15_pay_at, "dur": 1.25, "gain_db": 0.2},
                {"preset": "chapter_sting", "at": r2(s16_s + 0.05), "dur": 1.25, "gain_db": -3.5},
                {"preset": "marker_draw", "at": r2(s18_s + 0.50), "dur": 0.48, "gain_db": 0.4},
                {"preset": "low_accent", "at": s18_reveal_at, "dur": 0.85, "gain_db": -0.2},
                {"preset": "marker_draw", "at": r2(s18_reveal_at + 0.25), "dur": 0.48, "gain_db": 0.5},
            ],
            "bgm": [
                {"preset": "tension_drone", "start": s01_s, "end": s03_s, "gain_db": -1.8},
                {"preset": "warm_outro", "start": s03_s, "end": s04_s, "gain_db": -2.2},
                {"preset": "investigative_story", "start": s04_s, "end": s05b_s, "gain_db": -2.0},
                {"preset": "warm_outro", "start": s05b_s, "end": s06_s, "gain_db": -1.2},
                {"preset": "suspense_pulse", "start": s06_s, "end": s08b_s, "gain_db": -1.5},
                {"preset": "action_climax", "start": s08b_s, "end": s09_s, "gain_db": -2.5},
                {"preset": "suspense_pulse", "start": s09_s, "end": s10b_s, "gain_db": -1.4},
                {"preset": "tension_drone", "start": s10b_s, "end": s12_s, "gain_db": -0.8},
                {"preset": "investigative_story", "start": s12_s, "end": s15_s, "gain_db": -1.8},
                {"preset": "warm_outro", "start": s15_s, "end": s20_start, "gain_db": -1.0},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "10 giây đổi cả vũ trụ: Cú tặc lưỡi đặt cọc mùa lễ & đêm ác mộng đứng đường | Tèo Cảnh Giác",
                "Mất 2 triệu cọc chưa phải đau nhất — 8h tối không bắt máy, lái xe đêm, rớt sạch ví giấy tờ!",
                "Chỉ 1 câu gọi video 10 giây lọc sạch bẫy đặt cọc nhà nghỉ mùa lễ hội",
            ],
            "description": (
                "🎬 ĐÂY LÀ PHIM HOẠT HÌNH DỰNG LẠI TÌNH HUỐNG ĐỂ CẢNH BÁO · 🤖 Hình ảnh và âm thanh được hỗ trợ sản xuất bởi công cụ AI.\n\n"
                "Đặt phòng đi chơi lễ cho cả gia đình 8 người, trên xe ai cũng hào hứng hết nấc — cho tới 8 giờ tối gọi không ai bắt máy, "
                "nhắn tin hiện chấm than đỏ chặn liên lạc giữa đêm cháy phòng. Mất 2 triệu cọc chỉ là phần nhỏ: nỗi khổ phụ nữ không có chỗ vệ sinh ngả lưng, "
                "áp lực một mình lái xe đêm đường hẹp giữa tiếng vợ kêu con khóc, rồi rối trí rớt mất cả ví tiền mặt, bằng lái, căn cước, thẻ ngân hàng "
                "phải quay ngược xe lúc 11 giờ đêm soi đèn tìm từng điểm cũ...\n\n"
                "Nhưng tua ngược đúng 10 giây trước lúc bấm chuyển — đổi một câu hỏi lịch sự, cả chuyến đi sang hẳn vũ trụ khác!\n\n"
                f"⏱️ MỐC THỜI GIAN:\n{yt_chapters}\n\n"
                "Lưu ý: Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng. Nhân vật, địa điểm, số điện thoại, tài khoản và số liệu đều là hư cấu."
            ),
            "pinned_comment": (
                "📌 Ai chuẩn bị đưa đại gia đình đi chơi dịp lễ nhớ lưu lại và gửi vào nhóm nhà mình nha! "
                "Trước khi chuyển cọc nhà nghỉ hay homestay nhận qua tài khoản cá nhân, hãy nhờ bật gọi video 10 giây có tương tác trực tiếp "
                "(vẫy tay, quay cái sân đậu xe với cái phòng cho dễ tìm đường). Hễ ai lấy cớ bận, sóng yếu hoặc đòi gửi clip quay sẵn là dừng ngay! "
                "(Lưu ý: không bình luận tên cá nhân, tên cơ sở, SĐT hay STK thật bên dưới nhé.)"
            ),
            "hashtags": ["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo", "#vạnchuyện"],
            "tags": [
                "lừa đảo đặt cọc phòng nghỉ",
                "đặt phòng mùa lễ hội",
                "10 giây đổi cả vũ trụ",
                "gọi video kiểm chứng đặt phòng",
                "tèo cảnh giác",
                "vạn chuyện",
                "cảnh giác lừa đảo",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Hồ Sơ Chuyên Sâu 16:9",
            "thumbnail_sec": r2(s10b_s + 2.0),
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
