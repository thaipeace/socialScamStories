# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory196/materialAndDraft/EP14` (`BaMuaGioLa` · V1 · Level 3 Full · M5 Max Showcase).

Định hướng nghệ thuật & kỹ thuật:
  - Phim dài 16:9 (~4p50s–5p15s): Liên kết 3 cơn sóng thu mua ảo qua 10 năm trên cùng một mảnh vườn thuần nông
    (Lá điều khô -> Trái bưởi non đang ra trái -> Giống ốc sên ngoại bao tiêu 2026 & họa ngoại lai xâm hại).
  - Hư cấu hóa 100%, tuyệt đối không gắn quốc tịch/vùng miền/vụ án thật (`L1`–`L8`), không dạy đời.
  - 8 nhân vật = 8 voice độc lập 100% (`Algenib`, `Orus`, `Sulafat`, `Despina`, `Puck`, `Fenrir`, `Aoede`, `Charon`).
  - Khai thác toàn lực Profile `apple_silicon_max` (M5 Max · 10 workers · `h264_videotoolbox` · Rack Focus 8.5–11.5px ·
    5 cảnh 2.5D Parallax + 2 cảnh Split-Screen 16:9 + 6 detail_reveal + Living-Character 2.5 gồm 4-state `round_image`),
    đồng thời tự hạ cấp sạch & tương thích 100% khi chạy trên `dual16gb_cpu_l480`.
  - Tự động căn lại timeline, mốc foley & YouTube Chapters theo thời lượng WAV thật (`audio/tts/*.wav`)
    và nạp tọa độ khuôn mặt đã đo chính xác từ `source/face_rois.json`.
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
GAP = 0.42
SCENE_LEAD = 0.50
SCENE_TAIL = 0.72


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
    # Initial placeholders — automatically overwritten with exact calibrated coordinates in source/face_rois.json
    defaults = {
        "s00_anhhai_eye": [0.675, 0.195, 0.745, 0.245],
        "s00_anhhai_mouth": [0.682, 0.262, 0.735, 0.305],
        "s01_ongbay_eye": [0.395, 0.195, 0.488, 0.258],
        "s01_ongbay_mouth": [0.405, 0.295, 0.472, 0.352],
        "s02_daumoi_eye": [0.235, 0.215, 0.290, 0.255],
        "s02_daumoi_mouth": [0.245, 0.275, 0.285, 0.315],
        "s02_cohanh_eye": [0.530, 0.295, 0.592, 0.340],
        "s02_cohanh_mouth": [0.535, 0.358, 0.585, 0.402],
        "s02_ongbay_eye": [0.720, 0.265, 0.785, 0.312],
        "s02_ongbay_mouth": [0.725, 0.335, 0.780, 0.382],
        "s03_tung_eye": [0.7292, 0.238, 0.8104, 0.2972],
        "s03_tung_mouth": [0.7464, 0.3176, 0.8036, 0.3694],
        "s04_ongbay_eye": [0.5823, 0.1815, 0.6771, 0.2704],
        "s04_ongbay_mouth": [0.5943, 0.2981, 0.6609, 0.3759],
        "s05_daumoi_eye": [0.2177, 0.162, 0.2917, 0.2324],
        "s05_daumoi_mouth": [0.2229, 0.2546, 0.275, 0.3157],
        "s05_cohanh_eye": [0.6589, 0.2713, 0.7401, 0.338],
        "s05_cohanh_mouth": [0.6693, 0.3778, 0.7266, 0.4352],
        "s06_cohanh_eye": [0.1875, 0.2269, 0.2615, 0.2843],
        "s06_cohanh_mouth": [0.2042, 0.3019, 0.2562, 0.3519],
        "s06_anhhai_eye": [0.599, 0.188, 0.6802, 0.2472],
        "s06_anhhai_mouth": [0.6161, 0.2676, 0.6734, 0.3194],
        "s06_ongbay_eye": [0.7391, 0.1815, 0.8203, 0.2481],
        "s07r_cohanh_eye": [0.500, 0.2454, 0.642, 0.3111],
        "s07r_cohanh_mouth": [0.545, 0.3389, 0.622, 0.4019],
        "s08_anhhai_eye": [0.199, 0.1769, 0.2802, 0.2565],
        "s08_ongbay_eye": [0.3974, 0.1556, 0.512, 0.2537],
        "s08_ongbay_mouth": [0.4078, 0.2861, 0.4891, 0.3713],
        "s09_anhhai_eye": [0.6068, 0.1972, 0.7224, 0.2991],
        "s09_anhhai_mouth": [0.6333, 0.3315, 0.7146, 0.4204],
        "s10_nusale_eye": [0.248, 0.240, 0.318, 0.292],
        "s10_nusale_mouth": [0.258, 0.312, 0.308, 0.358],
        "s10_anhhai_eye": [0.652, 0.270, 0.722, 0.325],
        "s10_anhhai_mouth": [0.665, 0.342, 0.718, 0.395],
        "s11_chihai_eye": [0.345, 0.235, 0.408, 0.288],
        "s11_chihai_mouth": [0.355, 0.315, 0.400, 0.362],
        "s11_anhhai_eye": [0.600, 0.215, 0.675, 0.275],
        "s11_anhhai_mouth": [0.610, 0.310, 0.665, 0.365],
        "s12_tung_eye": [0.3641, 0.2787, 0.4318, 0.338],
        "s12_tung_mouth": [0.3688, 0.3583, 0.4167, 0.4102],
        "s12_anhhai_eye": [0.6974, 0.1694, 0.7714, 0.2324],
        "s12_anhhai_mouth": [0.7036, 0.2537, 0.7557, 0.3093],
        "s13r_anhhai_eye": [0.631, 0.2731, 0.789, 0.3546],
        "s13r_anhhai_mouth": [0.646, 0.3667, 0.738, 0.4185],
        "s14_chihai_eye": [0.335, 0.240, 0.390, 0.288],
        "s14_chihai_mouth": [0.348, 0.310, 0.388, 0.355],
        "s14_anhhai_eye": [0.518, 0.195, 0.585, 0.245],
        "s14_ongbay_eye": [0.790, 0.382, 0.858, 0.435],
        "s14_ongbay_mouth": [0.795, 0.448, 0.848, 0.492],
        "s15_tung_eye": [0.188, 0.250, 0.248, 0.295],
        "s15_tung_mouth": [0.200, 0.308, 0.248, 0.348],
        "s15_anhhai_eye": [0.468, 0.228, 0.525, 0.275],
        "s15_anhhai_mouth": [0.475, 0.288, 0.518, 0.332],
        "s15_chihai_eye": [0.768, 0.280, 0.822, 0.326],
        "s15_chihai_mouth": [0.778, 0.338, 0.818, 0.380],
        "s16_ongbay_eye": [0.255, 0.312, 0.312, 0.358],
        "s16_ongbay_mouth": [0.262, 0.382, 0.308, 0.425],
        "s16_anhhai_eye": [0.638, 0.335, 0.695, 0.382],
        "s16_anhhai_mouth": [0.650, 0.402, 0.695, 0.445],
        "s16_chihai_eye": [0.795, 0.355, 0.850, 0.402],
        # Graphic highlight / circle regions
        "s00_crates_circle": [0.26, 0.44, 0.60, 0.84],
        "s01_objects_hl": [0.27, 0.75, 0.72, 0.94],
        "s03_truck_circle": [0.44, 0.34, 0.66, 0.68],
        "s04_warehouse_hl": [0.02, 0.45, 0.48, 0.92],
        "s06_baskets_circle": [0.29, 0.65, 0.61, 0.95],
        "s11_book_hl": [0.49, 0.76, 0.68, 0.89],
        "s14_snails_circle": [0.68, 0.71, 0.99, 0.98],
        "s15_folder_hl": [0.78, 0.66, 0.98, 0.89],
        "s17_trap_circle": [0.03, 0.05, 0.45, 0.88],
        "s17_checks_hl": [0.55, 0.08, 0.95, 0.88],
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
    "ong_bay_grave": (
        "Giọng bác nông dân miền Nam ngoài 65 tuổi, trầm hơi khàn, chậm rãi, thấm thía và nặng lòng khi nhìn mảnh vườn trải qua ba cơn sóng, "
        + NO_DRAMA
    ),
    "ong_bay_skeptic": (
        "Giọng bác nông dân miền Nam ngoài 65 tuổi, trầm hơi khàn, chậm chắc, nheo mắt nghi ngờ cẩn thận hỏi lại chuyện lạ, "
        + NO_DRAMA
    ),
    "ong_bay_alarm": (
        "Giọng bác nông dân miền Nam ngoài 65 tuổi, trầm khàn nhưng hốt hoảng và gấp gáp khi phát hiện loài ốc ngoại lai xâm hại bò tràn ra luống rau, "
        + NO_DRAMA
    ),
    "ong_bay_warm": (
        "Giọng bác nông dân miền Nam ngoài 65 tuổi, trầm ấm, điềm đạm, bao dung và sâu lắng khi tâm sự cùng con trai dưới nắng sớm, "
        + NO_DRAMA
    ),
    "anh_hai_shock": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, thẳng tính; bàng hoàng và vỡ òa cay đắng khi phát hiện mất chín chục triệu và kéo hàng xóm theo, "
        + NO_DRAMA
    ),
    "anh_hai_eager": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, nhiệt huyết và tự tin háo hức khi tin vào cơ hội làm ăn mới, "
        + NO_DRAMA
    ),
    "anh_hai_frustrated": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc; dồn nén uất ức và bức xúc rất thật của người làm nông quanh năm mất mùa rớt giá, "
        + NO_DRAMA
    ),
    "anh_hai_firm": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, dứt khoát và có trách nhiệm khi chặn tay hàng xóm không cho đổ ốc ra mương ruộng, "
        + NO_DRAMA
    ),
    "anh_hai_calm": (
        "Giọng nam miền Nam Sài Gòn 35 tuổi, trầm chắc, khiêm tốn và thấm thía tỉnh táo sau bài học đắt giá, "
        + NO_DRAMA
    ),
    "chi_hai_sharp": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, trầm ấm vừa phải, ít lời, hỏi gọn sắc và tỉnh táo thực tế, "
        + NO_DRAMA
    ),
    "chi_hai_urgent": (
        "Giọng phụ nữ miền Nam Sài Gòn 34 tuổi, trầm ấm rõ chữ; khẩn trương, rành rọt và bình tĩnh dẫn dắt cả xóm gom chứng cứ trình báo, "
        + NO_DRAMA
    ),
    "co_hanh_eager": (
        "Giọng phụ nữ miền Nam khoảng 45 tuổi làm vựa thu gom trong xóm, nhanh nhẹn, mượt mà, hồ hởi thân tình đầy phấn khích, "
        + NO_DRAMA
    ),
    "co_hanh_collapse": (
        "Giọng phụ nữ miền Nam khoảng 45 tuổi, vỡ òa nghẹn ngào và hoảng loạn thanh minh giữa vòng bà con khi bị đầu mối bỏ cọc trắng tay, "
        + NO_DRAMA
    ),
    "tung_eager": (
        "Giọng nam thanh niên miền Nam 25 tuổi, tông sáng, nhịp nhanh, sôi nổi háo hức cuốn theo cơn sốt đám đông, "
        + NO_DRAMA
    ),
    "tung_bitter": (
        "Giọng nam thanh niên miền Nam 25 tuổi, tông sáng nhưng bức xúc cay đắng muốn đổ bỏ hết thùng ốc cho khuất mắt, "
        + NO_DRAMA
    ),
    "dau_moi_cold": (
        "Giọng nam miền Nam khoảng 42 tuổi, trầm đều, lịch sự, gọn chắc kiểu đầu mối làm ăn lớn đầy tự tin và lạnh tĩnh, "
        + NO_DRAMA
    ),
    "nu_sale_smooth": (
        "Giọng nữ miền Nam Sài Gòn 30 tuổi, mượt mà, chuyên nghiệp, duyên dáng tự tin kiểu nhân viên tư vấn mô hình cao cấp, "
        + NO_DRAMA
    ),
    "nguoi_boc_tran": (
        "Giọng nam trung niên miền Nam, điềm tĩnh, rõ ràng, ấm và đáng tin như người anh lớn đúc kết bài học cốt lõi; nhịp chắc gọn, nhấn chữ quan trọng."
    ),
}

SCENE_LINES: list[tuple[str, list[tuple[str, str, str, str, dict]]]] = [
    ("s00_hook_vuon_oc", [
        ("l01", "anh_hai", "Chín chục triệu tiền giống ngoại… hóa ra ốc bờ rào! Chưa kể mấy nhà trong xóm cũng mua theo tôi!", "anh_hai_shock", {}),
    ]),
    ("s01_hook_ba_mon_do", [
        ("l02", "ong_bay", "Mười năm nay rồi con… từ lá điều khô, bưởi non tới con ốc sên, vẫn đúng một cơn xoáy, chỉ đổi vỏ!", "ong_bay_grave", {}),
    ]),
    ("s02_song1_la_dieu", [
        ("l03", "chu_no", "Mối xuất ngoại đặt không giới hạn. Lá điều khô cứ gom sạch, có bao nhiêu bên tôi cân tiền mặt hết!", "dau_moi_cold", {}),
        ("l04", "co_hanh", "Thấy chưa chú Bảy! Lá rụng bỏ không mà cầm tiền tươi liền tay, khỏe hơn chờ mùa trái nhiều!", "co_hanh_eager", {}),
        ("l05", "ong_bay", "Ủa mà họ gom lá khô về làm gì? Cào sạch lá dưới gốc, đất lấy đâu giữ ẩm?", "ong_bay_skeptic", {}),
    ]),
    ("s03_song1_ca_xom_cao_la", [
        ("l06", "thang_tun", "Bên xóm trên trả giá gấp đôi rồi chú ơi! Không gom sớm là người ta hốt hết đó!", "tung_eager", {}),
    ]),
    ("s04_song1_cat_song_mat_mua", [
        ("l07", "ong_bay", "Đợt đầu họ chở sạch lá làm rẫy trọc đất, mất luôn vụ trái. Đợt sau ai bỏ vốn gom thì ôm lá mất trắng!", "ong_bay_grave", {}),
    ]),
    ("s05_song2_coc_buoi_non", [
        ("l08", "chu_no", "Đợt này bên kia hút bưởi non làm tinh dầu dược liệu, giá gấp ba bưởi chín. Chị gom hết đi, tôi cọc trước!", "dau_moi_cold", {}),
        ("l09", "co_hanh", "Chuyến đầu anh cân trả đủ rồi, đợt này tôi gom sạch bưởi non cả ấp cho anh!", "co_hanh_eager", {}),
    ]),
    ("s06_song2_vat_sach_buoi_non", [
        ("l10", "co_hanh", "Chờ bưởi Tết vừa lâu vừa sợ rớt giá! Vặt bưởi non cân luôn cho tôi, mấy nhà đầu xóm hái sạch rồi!", "co_hanh_eager", {}),
        ("l11", "anh_hai", "Cô Hạnh người trong xóm, có cửa nhà đàng hoàng, đâu gạt mình được. Thôi vặt bán gỡ vốn rẫy điều ba ơi!", "anh_hai_eager", {}),
    ]),
    ("s07_song2_bo_coc_om_bom", [
        ("l12", "co_hanh", "Họ bỏ cọc khóa số rồi! Tui đâu có lừa bà con… tui cũng vay nợ gom bưởi non, giờ tui trắng tay rồi!", "co_hanh_collapse", {}),
    ]),
    ("s08_song2_vuon_buoi_trui_canh", [
        ("l13", "ong_bay", "Kẻ tạo sóng bỏ chút cọc mồi rồi rút êm. Còn hàng xóm mình tự đẩy nhau vô nợ, vặt trụi sạch mùa bưởi Tết!", "ong_bay_grave", {}),
    ]),
    ("s09_song3_vo_moi_tren_mang", [
        ("l14", "anh_hai", "Hồi xưa dính thương lái miệng mới sợ. Giờ người ta quay cả trăm clip, có công ty với hợp đồng bao tiêu luôn!", "anh_hai_eager", {}),
    ]),
    ("s10_song3_showroom_oc_ngoai", [
        ("l15", "ke_ngot_ngao_nu", "Giống ốc ngoại này tám chục ngàn một con, trong nước chưa ai nuôi. Bên em ký bao tiêu xuất khẩu, anh đi đầu ăn trọn!", "nu_sale_smooth", {}),
        ("l16", "anh_hai", "Cứ làm mấy món nông sản cũ thì hoài bị ép giá. Lần này tôi chơi lớn!", "anh_hai_eager", {}),
    ]),
    ("s11_song3_xung_dot_vo_chong", [
        ("l17", "chi_hai", "Ngon vậy sao công ty không tự nuôi xuất khẩu luôn? Đối tác nước ngoài tên gì, có giấy tờ chứng minh không?", "chi_hai_sharp", {}),
        ("l18", "anh_hai", "Còng lưng làm điều, làm bưởi quanh năm toàn mất mùa rớt giá! Cái gì mới cũng sợ thì bao giờ ngóc đầu nổi?!", "anh_hai_frustrated", {}),
    ]),
    ("s12_song3_keo_xom_theo", [
        ("l19", "thang_tun", "Anh Hai ký hợp đồng đàng hoàng rồi hả? Vậy để em gom vốn đặt giống theo anh luôn!", "tung_eager", {}),
        ("l20", "anh_hai", "Ừ, anh em trong xóm chỉ nhau làm ăn. Mấy tháng nữa họ về cân hết!", "anh_hai_eager", {}),
    ]),
    ("s13_ngay_thu_hoach_sup_bay", [
        ("l21", "anh_hai", "Tới ngày giao hàng bao tiêu thì khóa số, clip xóa sạch, chạy tới văn phòng đã dọn trống trơn!", "anh_hai_shock", {}),
    ]),
    ("s14_boc_tran_gia_va_hoa_sinh_thai", [
        ("l22", "chi_hai", "Tin cảnh báo ghi rõ nè anh: họ gom ốc tự nhiên mười lăm ngàn ký, rồi thổi lên tám chục ngàn một con!", "chi_hai_urgent", {}),
        ("l23", "chi_hai", "Chẳng có đối tác nước ngoài nào hết. Tiền bán giống của bà con chính là lợi nhuận!", "chi_hai_sharp", {}),
        ("l24", "ong_bay", "Nguy to rồi! Thứ ốc này ăn trụi hoa màu, thuộc loài ngoại lai xâm hại! Tràn ra đồng là hại sạch cả xóm!", "ong_bay_alarm", {}),
    ]),
    ("s15_chan_hoa_kep_trinh_bao", [
        ("l25", "thang_tun", "Coi như mất trắng rồi anh ơi! Đem đổ sạch ra mương cho khuất mắt đi!", "tung_bitter", {}),
        ("l26", "anh_hai", "Khoan! Tuyệt đối không đổ ra mương ruộng! Mất tiền một lần rồi, đừng tự thả họa phá luôn đất của mình!", "anh_hai_firm", {}),
        ("l27", "chi_hai", "Bà con gom hết hợp đồng, biên lai chuyển tiền lại. Mình trình báo công an và báo xã tiêu hủy ốc đúng cách, đừng giấu!", "chi_hai_urgent", {}),
    ]),
    ("s16_nang_som_ba_mon_do", [
        ("l28", "ong_bay", "Dân làm nông mình không xấu… chỉ vì cực quanh năm nên dễ tin mấy giấc mơ nghe lạ, nghe ngon.", "ong_bay_warm", {}),
        ("l29", "anh_hai", "Con hiểu rồi ba. Muốn đi trước thị trường mà không kiểm tra… hóa ra đi trước vô bẫy.", "anh_hai_calm", {}),
    ]),
    ("s17_do_hoa_boc_tran", [
        ("l30", "nguoi_boc_tran", "Đi trước không sai. Nhưng gặp mối lạ hứa bao tiêu, chưa kiểm chứng rõ giá trị và đầu ra thật thì đừng xuống tiền!", "nguoi_boc_tran", {}),
    ]),
]

EXTRA_LEAD = {
    "s00_hook_vuon_oc": 1.05,
    "s01_hook_ba_mon_do": 0.90,
    "s02_song1_la_dieu": 0.65,
    "s04_song1_cat_song_mat_mua": 2.10,   # Nhịp câm gió khô & rẫy điều nứt nẻ trước khi Ông Bảy cất tiếng!
    "s07_song2_bo_coc_om_bom": 1.65,      # Nhịp câm đổ chuông khóa số + tháo sim rời bến!
    "s08_song2_vuon_buoi_trui_canh": 1.90, # Nhịp câm chiều tà nhìn vườn bưởi vặt trụi cành!
    "s13_ngay_thu_hoach_sup_bay": 2.20,   # Nhịp câm gọi khóa máy + cửa cuốn sập kín!
    "s16_nang_som_ba_mon_do": 1.00,
    "s17_do_hoa_boc_tran": 0.65,
}
EXTRA_TAIL = {
    "s00_hook_vuon_oc": 0.85,
    "s01_hook_ba_mon_do": 1.15,
    "s04_song1_cat_song_mat_mua": 1.25,
    "s07_song2_bo_coc_om_bom": 1.05,
    "s08_song2_vuon_buoi_trui_canh": 1.10,
    "s11_song3_xung_dot_vo_chong": 1.05,
    "s13_ngay_thu_hoach_sup_bay": 1.10,
    "s14_boc_tran_gia_va_hoa_sinh_thai": 0.95,
    "s15_chan_hoa_kep_trinh_bao": 1.05,
    "s16_nang_som_ba_mon_do": 1.35,
    "s17_do_hoa_boc_tran": 1.25,
}


def blink_times(start: float, end: float, offset: float = 1.3, step: float = 3.2) -> list[float]:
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
    has_real_tts = len(real_durs) >= 30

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
                "window": r2(dur + (0.32 if has_real_tts else 1.60)),
                "text": txt,
                "style": STYLES[st_key],
            }
            item.update(extra)
            dialogue.append(item)
            t_cur = l_end + (GAP if i < len(lines) - 1 else 0.0)
        t_cur += EXTRA_TAIL.get(sc_id, SCENE_TAIL)
        sc_end = r2(t_cur)
        sc_bounds[sc_id] = (sc_start, sc_end)

    s18a_start = r2(t_cur)
    s18a_end = r2(s18a_start + 5.50)
    sc_bounds["s18a_the_nho_ky"] = (s18a_start, s18a_end)

    s18b_start = s18a_end
    s18b_end = r2(s18b_start + 3.50)
    sc_bounds["s18b_cat_den_luu_y"] = (s18b_start, s18b_end)
    total_dur = s18b_end

    def sb(sid: str) -> tuple[float, float]:
        return sc_bounds[sid]

    def lb(lid: str) -> tuple[float, float]:
        return ln_bounds[lid]

    def make_blink(img: str, roi_key: str, s: float, e: float, off: float = 1.3, step: float = 3.2,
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

    s00_s, s00_e = sb("s00_hook_vuon_oc")
    s01_s, s01_e = sb("s01_hook_ba_mon_do")
    s02_s, s02_e = sb("s02_song1_la_dieu")
    s03_s, s03_e = sb("s03_song1_ca_xom_cao_la")
    s04_s, s04_e = sb("s04_song1_cat_song_mat_mua")
    s05_s, s05_e = sb("s05_song2_coc_buoi_non")
    s06_s, s06_e = sb("s06_song2_vat_sach_buoi_non")
    s07_s, s07_e = sb("s07_song2_bo_coc_om_bom")
    s08_s, s08_e = sb("s08_song2_vuon_buoi_trui_canh")
    s09_s, s09_e = sb("s09_song3_vo_moi_tren_mang")
    s10_s, s10_e = sb("s10_song3_showroom_oc_ngoai")
    s11_s, s11_e = sb("s11_song3_xung_dot_vo_chong")
    s12_s, s12_e = sb("s12_song3_keo_xom_theo")
    s13_s, s13_e = sb("s13_ngay_thu_hoach_sup_bay")
    s14_s, s14_e = sb("s14_boc_tran_gia_va_hoa_sinh_thai")
    s15_s, s15_e = sb("s15_chan_hoa_kep_trinh_bao")
    s16_s, s16_e = sb("s16_nang_som_ba_mon_do")
    s17_s, s17_e = sb("s17_do_hoa_boc_tran")

    # Key synced SFX/visual trigger timings
    s04_reveal_at = r2(lb("l07")[0] + (lb("l07")[1] - lb("l07")[0]) * 0.52)
    s07_block_at = r2(s07_s + 1.25)
    s09_reveal_at = r2(lb("l14")[0] + 1.80)
    s13_block_at = r2(s13_s + 1.55)
    s14_counter_at = r2(lb("l22")[0] + 1.20)
    s14_reveal_at = r2(lb("l24")[0] + 0.45)
    s15_reveal_at = r2(lb("l27")[0] + 0.60)
    s17_reveal_at = r2(lb("l30")[0] + 2.20)

    # Anti-repetition camera motion sequence (0 consecutive >=3 push_in!):
    # s00:parallax_push_in -> s01:parallax_pull_out -> s02:parallax_pan_right -> s03:pan_left -> s04:slow_push_in
    # -> s05:pan_right -> s06:slow_pull_out -> s07:split_vertical -> s08:pan_left -> s09:slow_push_in
    # -> s10:parallax_pan_right -> s11:slow_pull_out -> s12:pan_left -> s13:split_vertical -> s14:pan_right
    # -> s15:slow_pull_out -> s16:parallax_pan_left -> s17:slow_push_in -> s18a:hold -> s18b:hold
    scenes = [
        {
            "id": "s00_hook_vuon_oc",
            "image": "assets/s00.jpg",
            "start": s00_s,
            "end": s00_e,
            "beat_type": "climax",
            "motion_level": "B",
            "motion_intent": "Hook 2.5D #1 (M5 Max deep Rack Focus 0.8->10.5px): Chiều mưa thùng ốc sên bò tràn bờ rào, Anh Hai thất thần + rain_layer + Living-Char",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.52, 0.50], [0.56, 0.48]], "wobble": "none", "easing": "ease_out"},
            "parallax": {
                "camera": "push_in",
                "dolly": [1.02, 1.08],
                "shift_x": [6.0, -8.0],
                "shift_y": [2.0, -2.0],
                "focus": [0.55, 0.48],
                "strength": 0.90,
                "easing": "ease_out",
                "layers": [
                    {"role": "bg", "image": "assets/s00_bg.jpg", "depth": 0.34, "blur_from": 0.8, "blur_to": 10.5, "blur_at": r2(s00_s + 0.8), "blur_dur": 3.4},
                    {"role": "fg", "image": "assets/s00_fg.png", "depth": 1.24, "breathe_y": 2.2, "breathe_period": 3.6, "head_tilt_deg": 0.8, "head_pivot": [0.71, 0.40]},
                ],
            },
            "detail_fx": [
                {"type": "rain_layer", "density": 58, "speed": 1.15, "angle_deg": 10.0, "opacity": 0.28},
                {"type": "animated_counter", "from_val": 0, "to_val": 90000000, "fmt": "vnd", "suffix": "đ", "label": "TIỀN GIỐNG ỐC NGOẠI", "start": r2(s00_s + 0.55), "count_dur": 1.65, "end": r2(s00_e - 0.15), "pos": [0.16, 0.22], "style": "danger"},
                {"type": "red_circle_draw", "region": rois["s00_crates_circle"], "at": r2(lb("l01")[0] + 1.60), "dur": 0.55, "end": r2(s00_e - 0.15), "style": "circle"},
                make_blink("assets/s00_anhhai_blink.jpg", "s00_anhhai_eye", s00_s, s00_e, 1.2, 3.0, layer="fg"),
                make_mouth("anh_hai", ["l01"], "s00_anhhai_mouth", "assets/s00.jpg", "assets/s00_anhhai_mouth_closed.jpg", "assets/s00_anhhai_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.24, "vignette": 0.20, "grain": 0.008},
            ],
        },
        {
            "id": "s01_hook_ba_mon_do",
            "image": "assets/s01.jpg",
            "start": s01_s,
            "end": s01_e,
            "beat_type": "anomaly",
            "motion_level": "B",
            "motion_intent": "Hook 2.5D #2 (M5 Max Reverse Rack Focus 11.0px->0.5px từ 3 vật chứng kéo nét lên Ông Bảy) + rain_layer + Living-Char",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.54], [0.48, 0.48]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pull_out",
                "dolly": [1.08, 1.02],
                "shift_x": [-8.0, 8.0],
                "shift_y": [3.0, -2.0],
                "focus": [0.48, 0.52],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s01_bg.jpg", "depth": 0.48, "blur_from": 11.0, "blur_to": 0.5, "blur_at": r2(s01_s + 0.5), "blur_dur": 2.4},
                    {"role": "fg", "image": "assets/s01_fg.png", "depth": 1.30, "breathe_y": 0.8, "breathe_period": 4.2},
                ],
            },
            "detail_fx": [
                {"type": "rain_layer", "density": 36, "speed": 1.0, "angle_deg": 8.0, "opacity": 0.20},
                {"type": "highlighter_sweep", "region": rois["s01_objects_hl"], "at": r2(lb("l02")[0] + 1.50), "dur": 0.65, "end": r2(s01_e - 0.20), "color": [255, 205, 85], "opacity": 0.20},
                {"type": "chromatic_pulse", "at": r2(s01_s + 0.10), "dur": 0.42, "strength": 0.48},
                make_blink("assets/s01_ongbay_blink.jpg", "s01_ongbay_eye", s01_s, s01_e, 1.4, 3.1, layer="bg"),
                make_mouth("ong_bay", ["l02"], "s01_ongbay_mouth", "assets/s01_bg.jpg", "assets/s01_ongbay_mouth_closed.jpg", "assets/s01_ongbay_mouth_open.jpg", layer="bg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.20, "vignette": 0.18, "grain": 0.008},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.28},
        },
        {
            "id": "s02_song1_la_dieu",
            "image": "assets/s02.jpg",
            "start": s02_s,
            "end": s02_e,
            "beat_type": "establishing",
            "motion_level": "B",
            "motion_intent": "Hồi 1 · 2.5D #3 rẫy điều nắng sáng cân lá điều khô trả tiền mặt tươi (Rack Focus 0.8->8.5px) + Living-Char 3 người",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.07],
                "shift_x": [-14.0, 14.0],
                "shift_y": [1.0, -2.0],
                "focus": [0.50, 0.49],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s02_bg.jpg", "depth": 0.36, "blur_from": 0.8, "blur_to": 8.5, "blur_at": r2(s02_s + 1.4), "blur_dur": 3.8},
                    {"role": "fg", "image": "assets/s02_fg.png", "depth": 1.24, "breathe_y": 1.9, "breathe_period": 3.8, "head_tilt_deg": 0.65, "head_pivot": [0.55, 0.55]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 22, "opacity": 0.26, "color": [255, 228, 165], "drift_dir": "float"},
                make_blink("assets/s02_daumoi_blink.jpg", "s02_daumoi_eye", s02_s, s02_e, 1.1, 3.2, layer="fg"),
                make_mouth("chu_no", ["l03"], "s02_daumoi_mouth", "assets/s02.jpg", "assets/s02_daumoi_mouth_closed.jpg", "assets/s02_daumoi_mouth_open.jpg", layer="fg"),
                make_blink("assets/s02_cohanh_blink.jpg", "s02_cohanh_eye", s02_s, s02_e, 1.8, 3.0, layer="fg"),
                make_mouth("co_hanh", ["l04"], "s02_cohanh_mouth", "assets/s02.jpg", "assets/s02_cohanh_mouth_closed.jpg", "assets/s02_cohanh_mouth_open.jpg", layer="fg"),
                make_blink("assets/s02_ongbay_blink.jpg", "s02_ongbay_eye", s02_s, s02_e, 2.5, 3.3, layer="fg"),
                make_mouth("ong_bay", ["l05"], "s02_ongbay_mouth", "assets/s02.jpg", "assets/s02_ongbay_mouth_closed.jpg", "assets/s02_ongbay_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "flashback", "strength": 0.16, "vignette": 0.10, "grain": 0.008},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s03_song1_ca_xom_cao_la",
            "image": "assets/s03.jpg",
            "start": s03_s,
            "end": s03_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Cả xóm cào trọc lá dưới gốc điều, xe tải chở sạch lá đợt đầu rời rẫy + Tùng chạy xe gom lá đẩy giá",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.54, 0.50], [0.46, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s03_truck_circle"], "at": r2(s03_s + 1.00), "dur": 0.52, "end": r2(s03_e - 0.15), "style": "circle", "color": [245, 175, 45]},
                {"type": "ambient_particles", "count": 18, "opacity": 0.22, "color": [245, 210, 140], "drift_dir": "float"},
                make_blink("assets/s03_tung_blink.jpg", "s03_tung_eye", s03_s, s03_e, 1.1, 3.0),
                make_mouth("thang_tun", ["l06"], "s03_tung_mouth", "assets/s03.jpg", "assets/s03_tung_mouth_closed.jpg", "assets/s03_tung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.20, "vignette": 0.08, "grain": 0.006},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        {
            "id": "s04_song1_cat_song_mat_mua",
            "image": "assets/s04.jpg",
            "start": s04_s,
            "end": s04_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Mùa nắng gắt: 2.1s nhịp câm rẫy điều trọc đất nứt nẻ mất vụ trái -> detail_reveal kho gom đợt sau ôm đống bao lá mất trắng + Living-Char Ông Bảy",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.52, 0.50], [0.48, 0.52]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.20, "repeat": 1},
                {"type": "detail_reveal", "image": "assets/s04_reveal.jpg", "region": [0.0, 0.0, 0.535, 1.0], "feather": 0.016, "at": s04_reveal_at, "dur": 0.55},
                {"type": "highlighter_sweep", "region": rois["s04_warehouse_hl"], "at": r2(s04_reveal_at + 0.35), "dur": 0.55, "end": r2(s04_e - 0.15), "color": [245, 95, 75], "opacity": 0.28},
                make_blink("assets/s04_ongbay_blink.jpg", "s04_ongbay_eye", s04_s, s04_e, 1.4, 3.2),
                make_mouth("ong_bay", ["l07"], "s04_ongbay_mouth", "assets/s04.jpg", "assets/s04_ongbay_mouth_closed.jpg", "assets/s04_ongbay_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.18, "vignette": 0.18, "grain": 0.008},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.40},
        },
        {
            "id": "s05_song2_coc_buoi_non",
            "image": "assets/s05.jpg",
            "start": s05_s,
            "end": s05_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Hồi 2 · Sóng 2 bưởi non: Đầu Mối Lạ đặt cọc mỏng hứa giá gấp ba bưởi chín tại vựa Cô Hạnh + Living-Char 2 người",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "focus_highlight", "region": [0.36, 0.54, 0.56, 0.72], "at": r2(lb("l08")[0] + 2.0), "dur": 2.4, "strength": 0.32},
                {"type": "ambient_particles", "count": 16, "opacity": 0.20, "color": [255, 240, 195], "drift_dir": "float"},
                make_blink("assets/s05_daumoi_blink.jpg", "s05_daumoi_eye", s05_s, s05_e, 1.2, 3.1),
                make_mouth("chu_no", ["l08"], "s05_daumoi_mouth", "assets/s05.jpg", "assets/s05_daumoi_mouth_closed.jpg", "assets/s05_daumoi_mouth_open.jpg"),
                make_blink("assets/s05_cohanh_blink.jpg", "s05_cohanh_eye", s05_s, s05_e, 2.0, 3.0),
                make_mouth("co_hanh", ["l09"], "s05_cohanh_mouth", "assets/s05.jpg", "assets/s05_cohanh_mouth_closed.jpg", "assets/s05_cohanh_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.08, "grain": 0.004},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.38},
        },
        {
            "id": "s06_song2_vat_sach_buoi_non",
            "image": "assets/s06.jpg",
            "start": s06_s,
            "end": s06_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Cô Hạnh thúc vặt sạch bưởi non; Anh Hai tin người trong xóm nôn nóng bán gỡ vốn rẫy điều + Living-Char 3 người",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s06_baskets_circle"], "at": r2(lb("l10")[0] + 1.80), "dur": 0.55, "end": r2(s06_e - 0.15), "style": "circle", "color": [245, 155, 50]},
                make_blink("assets/s06_cohanh_blink.jpg", "s06_cohanh_eye", s06_s, s06_e, 1.1, 3.0),
                make_mouth("co_hanh", ["l10"], "s06_cohanh_mouth", "assets/s06.jpg", "assets/s06_cohanh_mouth_closed.jpg", "assets/s06_cohanh_mouth_open.jpg"),
                make_blink("assets/s06_anhhai_blink.jpg", "s06_anhhai_eye", s06_s, s06_e, 1.8, 3.2),
                make_mouth("anh_hai", ["l11"], "s06_anhhai_mouth", "assets/s06.jpg", "assets/s06_anhhai_mouth_closed.jpg", "assets/s06_anhhai_mouth_open.jpg"),
                make_blink("assets/s06_ongbay_blink.jpg", "s06_ongbay_eye", s06_s, s06_e, 2.5, 3.3),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.14, "vignette": 0.10, "grain": 0.004},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s07_song2_bo_coc_om_bom",
            "image": "assets/s07_right.jpg",
            "start": s07_s,
            "end": s07_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #1: Đầu Mối Lạ tháo sim bỏ cọc rời bến tối vs. Cô Hạnh sụp khóc giữa núi bưởi non héo quắt & bà con đòi nợ",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "shakes": [{"at": s07_block_at, "amp": 10, "decay": 9.0}],
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.46,
                "divider_width": 6,
                "inactive_dim": 0.18,
                "slide_in_dur": 0.35,
                "panels": [
                    {
                        "image": "assets/s07_left.jpg",
                        "speaker": "chu_no",
                        "line_ids": [],
                        "label": "ĐẦU MỐI THÁO SIM RÚT ÊM",
                        "label_rgb": [230, 50, 55],
                        "waveform": False,
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07]},
                        "detail_fx": [
                            {"type": "light_sweep", "mode": "light", "intensity": 0.22, "repeat": 1},
                        ],
                    },
                    {
                        "image": "assets/s07_right.jpg",
                        "speaker": "co_hanh",
                        "line_ids": ["l12"],
                        "label": "XÓM LÀNG ÔM NỢ BƯỞI NON",
                        "label_rgb": [245, 150, 45],
                        "waveform": True,
                        "waveform_rgb": [255, 185, 95],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s07r_cohanh_blink.jpg", "s07r_cohanh_eye", s07_s, s07_e, 1.3, 3.0, region_space="source"),
                            make_mouth("co_hanh", ["l12"], "s07r_cohanh_mouth", "assets/s07_right.jpg", "assets/s07r_cohanh_mouth_closed.jpg", "assets/s07r_cohanh_mouth_open.jpg", region_space="source", feather=0.003),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "chromatic_pulse", "at": s07_block_at, "dur": 0.45, "strength": 0.55},
                {"type": "color_mood", "mood": "high_tension", "strength": 0.20, "vignette": 0.16, "grain": 0.008},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.26},
        },
        {
            "id": "s08_song2_vuon_buoi_trui_canh",
            "image": "assets/s08.jpg",
            "start": s08_s,
            "end": s08_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Chiều tà 1.9s nhịp câm: vườn bưởi vặt trụi cành mất mùa Tết, Ông Bảy & Anh Hai đứng lặng + Living-Char 2 người",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.54, 0.50], [0.46, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "light_sweep", "mode": "light", "intensity": 0.18, "repeat": 1},
                make_blink("assets/s08_anhhai_blink.jpg", "s08_anhhai_eye", s08_s, s08_e, 1.3, 3.2),
                make_blink("assets/s08_ongbay_blink.jpg", "s08_ongbay_eye", s08_s, s08_e, 2.0, 3.1),
                make_mouth("ong_bay", ["l13"], "s08_ongbay_mouth", "assets/s08.jpg", "assets/s08_ongbay_mouth_closed.jpg", "assets/s08_ongbay_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s09_song3_vo_moi_tren_mang",
            "image": "assets/s09.jpg",
            "start": s09_s,
            "end": s09_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Hồi 3 · Sóng 3 (2026): Tối trong nhà Anh Hai xem cả trăm clip trại ốc & hợp đồng bao tiêu trên mạng + detail_reveal + screen_glow + Living-Char",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.48, 0.50], [0.44, 0.48]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "screen_glow", "region": [0.04, 0.08, 0.46, 0.90], "color": [105, 195, 255], "intensity": 0.22},
                {"type": "detail_reveal", "image": "assets/s09_reveal.jpg", "region": [0.01, 0.03, 0.48, 0.94], "feather": 0.018, "at": s09_reveal_at, "dur": 0.48},
                make_blink("assets/s09_anhhai_blink.jpg", "s09_anhhai_eye", s09_s, s09_e, 1.3, 3.0),
                make_mouth("anh_hai", ["l14"], "s09_anhhai_mouth", "assets/s09.jpg", "assets/s09_anhhai_mouth_closed.jpg", "assets/s09_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.14, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s10_song3_showroom_oc_ngoai",
            "image": "assets/s10.jpg",
            "start": s10_s,
            "end": s10_e,
            "beat_type": "suspicion",
            "motion_level": "B",
            "motion_intent": "2.5D #4 Showroom ốc ngoại (M5 Max Rack Focus 1.0->9.5px): Nữ Sale Hệ B chào giống 80k/con bao tiêu xuất khẩu + Living-Char 2 người",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.46, 0.50], [0.54, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.07],
                "shift_x": [-12.0, 12.0],
                "shift_y": [1.0, -2.0],
                "focus": [0.50, 0.48],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s10_bg.jpg", "depth": 0.36, "blur_from": 1.0, "blur_to": 9.5, "blur_at": r2(s10_s + 1.2), "blur_dur": 3.6},
                    {"role": "fg", "image": "assets/s10_fg.png", "depth": 1.24, "breathe_y": 1.9, "breathe_period": 3.7, "head_tilt_deg": 0.7, "head_pivot": [0.28, 0.44]},
                ],
            },
            "detail_fx": [
                {"type": "animated_counter", "from_val": 15000, "to_val": 80000, "fmt": "vnd", "suffix": "đ/con", "label": "GIÁ GIỐNG THỔI PHỒNG", "start": r2(lb("l15")[0] + 0.90), "count_dur": 1.60, "end": r2(s10_e - 0.15), "pos": [0.46, 0.15], "style": "warn"},
                make_blink("assets/s10_nusale_blink.jpg", "s10_nusale_eye", s10_s, s10_e, 1.2, 3.1, layer="fg"),
                make_mouth("ke_ngot_ngao_nu", ["l15"], "s10_nusale_mouth", "assets/s10.jpg", "assets/s10_nusale_mouth_closed.jpg", "assets/s10_nusale_mouth_open.jpg", layer="fg"),
                make_blink("assets/s10_anhhai_blink.jpg", "s10_anhhai_eye", s10_s, s10_e, 2.0, 3.2, layer="fg"),
                make_mouth("anh_hai", ["l16"], "s10_anhhai_mouth", "assets/s10.jpg", "assets/s10_anhhai_mouth_closed.jpg", "assets/s10_anhhai_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.14, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s11_song3_xung_dot_vo_chong",
            "image": "assets/s11.jpg",
            "start": s11_s,
            "end": s11_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Cao trào đối thoại vợ chồng bên sổ đỏ 90tr & hợp đồng: 4-state mouth_sync Chị Hai & Anh Hai + focus_highlight",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.48], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "highlighter_sweep", "region": rois["s11_book_hl"], "at": r2(lb("l17")[0] + 1.40), "dur": 0.55, "end": r2(s11_e - 0.15), "color": [255, 95, 95], "opacity": 0.30},
                make_blink("assets/s11_chihai_blink.jpg", "s11_chihai_eye", s11_s, s11_e, 1.2, 3.0),
                make_mouth("chi_hai", ["l17"], "s11_chihai_mouth", "assets/s11.jpg", "assets/s11_chihai_mouth_closed.jpg", "assets/s11_chihai_mouth_open.jpg", round_img="assets/s11_chihai_mouth_round.jpg"),
                make_blink("assets/s11_anhhai_blink.jpg", "s11_anhhai_eye", s11_s, s11_e, 2.1, 3.2),
                make_mouth("anh_hai", ["l18"], "s11_anhhai_mouth", "assets/s11.jpg", "assets/s11_anhhai_mouth_closed.jpg", "assets/s11_anhhai_mouth_open.jpg", round_img="assets/s11_anhhai_mouth_round.jpg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.18, "vignette": 0.22, "grain": 0.008},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.35},
        },
        {
            "id": "s12_song3_keo_xom_theo",
            "image": "assets/s12.jpg",
            "start": s12_s,
            "end": s12_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Chòi giống nắng ấm: Tùng và bà con trong xóm thấy hợp đồng đóng khung liền góp vốn mua giống theo Anh Hai + Living-Char 2 người",
            "motion": {"preset": "pan_left", "scale": [1.06, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "ambient_particles", "count": 16, "opacity": 0.20, "color": [255, 240, 200], "drift_dir": "float"},
                make_blink("assets/s12_tung_blink.jpg", "s12_tung_eye", s12_s, s12_e, 1.2, 3.1),
                make_mouth("thang_tun", ["l19"], "s12_tung_mouth", "assets/s12.jpg", "assets/s12_tung_mouth_closed.jpg", "assets/s12_tung_mouth_open.jpg"),
                make_blink("assets/s12_anhhai_blink.jpg", "s12_anhhai_eye", s12_s, s12_e, 2.0, 3.0),
                make_mouth("anh_hai", ["l20"], "s12_anhhai_mouth", "assets/s12.jpg", "assets/s12_anhhai_mouth_closed.jpg", "assets/s12_anhhai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s13_ngay_thu_hoach_sup_bay",
            "image": "assets/s13_right.jpg",
            "start": s13_s,
            "end": s13_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #2 (2.2s nhịp câm): Thùng ốc đầy + gọi khóa số/clip xóa sạch vs. Văn phòng cửa cuốn sập kín trống trơn + Living-Char Anh Hai",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "shakes": [{"at": s13_block_at, "amp": 12, "decay": 9.0}],
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.47,
                "divider_width": 6,
                "inactive_dim": 0.16,
                "slide_in_dur": 0.35,
                "panels": [
                    {
                        "image": "assets/s13_left.jpg",
                        "speaker": "chu_no",
                        "line_ids": [],
                        "label": "KHÓA SỐ · XÓA SẠCH CLIP",
                        "label_rgb": [235, 50, 55],
                        "waveform": False,
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07]},
                        "detail_fx": [
                            {"type": "screen_glow", "region": [0.38, 0.56, 0.64, 0.94], "color": [255, 75, 75], "intensity": 0.28},
                        ],
                    },
                    {
                        "image": "assets/s13_right.jpg",
                        "speaker": "anh_hai",
                        "line_ids": ["l21"],
                        "label": "VĂN PHÒNG DỌN TRỐNG TRƠN",
                        "label_rgb": [245, 165, 50],
                        "waveform": True,
                        "waveform_rgb": [255, 200, 110],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s13r_anhhai_blink.jpg", "s13r_anhhai_eye", s13_s, s13_e, 1.5, 3.0, region_space="source"),
                            make_mouth("anh_hai", ["l21"], "s13r_anhhai_mouth", "assets/s13_right.jpg", "assets/s13r_anhhai_mouth_closed.jpg", "assets/s13r_anhhai_mouth_open.jpg", region_space="source", feather=0.003),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "chromatic_pulse", "at": s13_block_at, "dur": 0.50, "strength": 0.62},
                {"type": "color_mood", "mood": "high_tension", "strength": 0.18, "vignette": 0.16, "grain": 0.008},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.42},
        },
        {
            "id": "s14_boc_tran_gia_va_hoa_sinh_thai",
            "image": "assets/s14.jpg",
            "start": s14_s,
            "end": s14_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "Chiều mưa sân nhà: Chị Hai bóc trần giá 15k/kg->80k/con + Ông Bảy phát hiện ốc ngoại lai xâm hại tràn luống rau + 4-state mouth_sync",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "rain_layer", "density": 48, "speed": 1.1, "angle_deg": 9.0, "opacity": 0.24},
                {"type": "animated_counter", "from_val": 15000, "to_val": 80000, "fmt": "vnd", "suffix": "đ/con", "label": "ỐC 15K/KG THỔI LÊN", "start": s14_counter_at, "count_dur": 1.75, "end": r2(lb("l23")[1]), "pos": [0.15, 0.20], "style": "danger"},
                {"type": "detail_reveal", "image": "assets/s14_reveal.jpg", "region": [0.64, 0.66, 1.00, 1.00], "feather": 0.018, "at": s14_reveal_at, "dur": 0.45},
                {"type": "red_circle_draw", "region": rois["s14_snails_circle"], "at": r2(s14_reveal_at + 0.15), "dur": 0.55, "end": r2(s14_e - 0.15), "style": "circle", "color": [235, 55, 55]},
                make_blink("assets/s14_chihai_blink.jpg", "s14_chihai_eye", s14_s, s14_e, 1.2, 3.1),
                make_mouth("chi_hai", ["l22", "l23"], "s14_chihai_mouth", "assets/s14.jpg", "assets/s14_chihai_mouth_closed.jpg", "assets/s14_chihai_mouth_open.jpg", round_img="assets/s14_chihai_mouth_round.jpg"),
                make_blink("assets/s14_anhhai_blink.jpg", "s14_anhhai_eye", s14_s, s14_e, 2.0, 3.3),
                make_blink("assets/s14_ongbay_blink.jpg", "s14_ongbay_eye", s14_s, s14_e, 2.7, 3.0),
                make_mouth("ong_bay", ["l24"], "s14_ongbay_mouth", "assets/s14.jpg", "assets/s14_ongbay_mouth_closed.jpg", "assets/s14_ongbay_mouth_open.jpg", round_img="assets/s14_ongbay_mouth_round.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.18, "grain": 0.008},
            ],
            "transition_in": {"type": "whip_pan_right", "dur": 0.26},
        },
        {
            "id": "s15_chan_hoa_kep_trinh_bao",
            "image": "assets/s15.jpg",
            "start": s15_s,
            "end": s15_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "Ứng phó thực chiến Lớp 3: Anh Hai chặn Tùng đổ ốc ra mương + Chị Hai gom hợp đồng/biên lai trình báo công an & báo xã + Living-Char 3 người",
            "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "rain_layer", "density": 22, "speed": 0.9, "angle_deg": 7.0, "opacity": 0.14},
                {"type": "detail_reveal", "image": "assets/s15_reveal.jpg", "region": [0.74, 0.60, 1.00, 0.94], "feather": 0.018, "at": s15_reveal_at, "dur": 0.45},
                {"type": "highlighter_sweep", "region": rois["s15_folder_hl"], "at": r2(s15_reveal_at + 0.20), "dur": 0.55, "end": r2(s15_e - 0.15), "color": [55, 215, 145], "opacity": 0.35},
                make_blink("assets/s15_tung_blink.jpg", "s15_tung_eye", s15_s, s15_e, 1.2, 3.1),
                make_mouth("thang_tun", ["l25"], "s15_tung_mouth", "assets/s15.jpg", "assets/s15_tung_mouth_closed.jpg", "assets/s15_tung_mouth_open.jpg"),
                make_blink("assets/s15_anhhai_blink.jpg", "s15_anhhai_eye", s15_s, s15_e, 2.0, 3.0),
                make_mouth("anh_hai", ["l26"], "s15_anhhai_mouth", "assets/s15.jpg", "assets/s15_anhhai_mouth_closed.jpg", "assets/s15_anhhai_mouth_open.jpg"),
                make_blink("assets/s15_chihai_blink.jpg", "s15_chihai_eye", s15_s, s15_e, 2.6, 3.2),
                make_mouth("chi_hai", ["l27"], "s15_chihai_mouth", "assets/s15.jpg", "assets/s15_chihai_mouth_closed.jpg", "assets/s15_chihai_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.12, "vignette": 0.12, "grain": 0.005},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.32},
        },
        {
            "id": "s16_nang_som_ba_mon_do",
            "image": "assets/s16.jpg",
            "start": s16_s,
            "end": s16_e,
            "beat_type": "aftermath",
            "motion_level": "B",
            "motion_intent": "Hồi 5 · 2.5D #5 Nắng sớm sau mưa (M5 Max Rack Focus 9.0px->1.0px) trên hiên nhà & 3 vật chứng + Living-Char 3 người",
            "motion": {"preset": "pan_left", "scale": [1.05, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_left",
                "dolly": [1.03, 1.07],
                "shift_x": [12.0, -12.0],
                "shift_y": [1.5, -1.5],
                "focus": [0.50, 0.50],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s16_bg.jpg", "depth": 0.34, "blur_from": 9.0, "blur_to": 1.0, "blur_at": r2(s16_s + 0.8), "blur_dur": 3.5},
                    {"role": "fg", "image": "assets/s16_fg.png", "depth": 1.24, "breathe_y": 1.8, "breathe_period": 4.0, "head_tilt_deg": 0.6, "head_pivot": [0.28, 0.52]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 26, "opacity": 0.30, "color": [255, 238, 175], "drift_dir": "up"},
                {"type": "light_sweep", "mode": "light", "intensity": 0.22, "repeat": 1},
                make_blink("assets/s16_ongbay_blink.jpg", "s16_ongbay_eye", s16_s, s16_e, 1.2, 3.2, layer="fg"),
                make_mouth("ong_bay", ["l28"], "s16_ongbay_mouth", "assets/s16.jpg", "assets/s16_ongbay_mouth_closed.jpg", "assets/s16_ongbay_mouth_open.jpg", layer="fg"),
                make_blink("assets/s16_anhhai_blink.jpg", "s16_anhhai_eye", s16_s, s16_e, 2.0, 3.1, layer="fg"),
                make_mouth("anh_hai", ["l29"], "s16_anhhai_mouth", "assets/s16.jpg", "assets/s16_anhhai_mouth_closed.jpg", "assets/s16_anhhai_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.24, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.45},
        },
        {
            "id": "s17_do_hoa_boc_tran",
            "image": "assets/s17.jpg",
            "start": s17_s,
            "end": s17_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Đồ họa chốt 3 vòng xoáy (Lá điều khô -> Bưởi non -> Ốc sên) vs 4 ô kiểm chứng xanh ngọc + 1 câu Người Bóc Trần (~8s)",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.50]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "red_circle_draw", "region": rois["s17_trap_circle"], "at": r2(s17_s + 0.55), "dur": 0.55, "end": r2(s17_e - 0.15), "style": "box", "color": [240, 60, 65]},
                {"type": "detail_reveal", "image": "assets/s17_reveal.jpg", "at": s17_reveal_at, "dur": 0.50},
                {"type": "highlighter_sweep", "region": rois["s17_checks_hl"], "at": r2(s17_reveal_at + 0.25), "dur": 0.58, "end": r2(s17_e - 0.15), "color": [45, 225, 145], "opacity": 0.32},
                {"type": "ambient_particles", "count": 20, "opacity": 0.24, "color": [180, 245, 225], "drift_dir": "up"},
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.12, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "glitch", "dur": 0.40},
        },
        {
            "id": "s18a_the_nho_ky",
            "image": "assets/s18a.jpg",
            "start": s18a_start,
            "end": s18a_end,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Nền con đường rẫy điều – vườn bưởi nắng sớm hiển thị Thẻ NHỚ KỸ",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "fade_black", "dur": 0.35},
        },
        {
            "id": "s18b_cat_den_luu_y",
            "image": "assets/s18b_black.jpg",
            "start": s18b_start,
            "end": s18b_end,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Cắt đen sâu hiển thị Bảng LƯU Ý hư cấu hóa",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "cut", "dur": 0.0},
        },
    ]

    chapters = [
        {"kicker": "HỒI 1 · SÓNG LÁ ĐIỀU KHÔ", "title": "Tiền tươi đợt đầu & Mảnh rẫy bạc màu", "start": s02_s, "end": r2(s02_s + 3.2)},
        {"kicker": "HỒI 2 · SÓNG TRÁI BƯỞI NON", "title": "Vặt trụi mùa Tết & Cả xóm ôm nợ cho nhau", "start": s05_s, "end": r2(s05_s + 3.2)},
        {"kicker": "HỒI 3 · SÓNG ỐC SÊN BAO TIÊU", "title": "Vỏ bọc công ty 80 ngàn/con & Cái bẫy đi trước", "start": s09_s, "end": r2(s09_s + 3.2)},
        {"kicker": "HỒI 4 · HỌA KÉP ĐỒNG RUỘNG", "title": "Văn phòng trống trơn & Chặn loài ngoại lai xâm hại", "start": s13_s, "end": r2(s13_s + 3.2)},
        {"kicker": "HỒI 5 · NHÌN THẤU CƠN XOÁY", "title": "Ba vật chứng & 4 câu hỏi trước khi xuống tiền", "start": s16_s, "end": r2(s16_s + 3.2)},
    ]

    yt_chapters = "\n".join([
        f"0:00 Mở màn – Chín chục triệu & Ba vật chứng mười năm trên mảnh vườn",
        f"{fmt_mmss(s02_s)} Hồi 1 – Sóng lá điều khô: Tiền tươi đợt đầu, rẫy trọc đất & kho gom mất trắng",
        f"{fmt_mmss(s05_s)} Hồi 2 – Sóng bưởi non: Vặt trụi mùa Tết & Cú bỏ cọc kéo cả xóm ôm nợ",
        f"{fmt_mmss(s09_s)} Hồi 3 – Sóng ốc sên ngoại 80 ngàn/con & Hợp đồng bao tiêu",
        f"{fmt_mmss(s13_s)} Hồi 4 – Văn phòng trống trơn, họa loài ngoại lai xâm hại & cách xử lý đúng",
        f"{fmt_mmss(s16_s)} Hồi 5 – Ba vật chứng dưới nắng sớm & 5 điều cần nhớ kỹ",
    ])

    ep = {
        "episode_id": "EP14",
        "slug": "BaMuaGioLa",
        "title": "Từ Lá Điều Khô, Bưởi Non Tới Ốc Sên 90 Triệu: Cơn Xoáy Nào Đang Bào Mòn Mảnh Vườn?",
        "version": "v1-m5max-level3-real-tts-staging" if has_real_tts else "v1-m5max-level3-draft",
        "scam_family": "VAR-AGRI-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC · HỒ SƠ CHUYÊN SÂU",
        },
        "hook": {
            "kicker": "BA MÙA GIÓ LẠ",
            "title": "Lá điều, bưởi non & 90 triệu ốc sên!",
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
            "start": s18a_start,
            "end": s18a_end,
            "stagger_sec": 0.25,
            "title": "NHỚ KỸ",
            "items": [
                "Trả tiền tươi vài chuyến đầu hay quay cả trăm clip chỉ là mồi tạo sóng — không chứng minh có đầu ra thật",
                "Tự hỏi đủ 4 câu: Vì sao họ bán cơ hội này? Giá trị thật là gì? Ai mua lại? Bằng chứng đối tác ở đâu?",
                "Cảnh giác cả khi người quen trong xóm rủ gom: họ có thể cũng là nạn nhân bị đẩy thành mắt xích ôm hàng",
                "Không cào sạch lớp mùn, không vặt trụi trái non chạy theo cơn sốt miệng không hợp đồng pháp lý",
                "Lỡ mua phải giống lạ hay loài xâm hại: tuyệt đối không đổ ra mương ruộng — gom giấy tờ báo công an và khuyến nông xã",
            ],
            "action": "Đi trước không sai — nhưng hãy kiểm chứng giá trị thật và đầu ra thật qua cơ quan khuyến nông, hội nông dân và nguồn độc lập trước khi xuống tiền!",
        },
        "disclaimer": {
            "start": s18b_start,
            "end": s18b_end,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng.",
                "Nhân vật, địa điểm, tổ chức và số liệu đều là hư cấu; không cáo buộc cá nhân, quốc gia hay đơn vị cụ thể.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.5,
            "ambience": [
                {"preset": "rain", "start": s00_s, "end": s02_s, "gain_db": -7.8},
                {"preset": "street", "start": s02_s, "end": s05_s, "gain_db": -10.5},
                {"preset": "street", "start": s05_s, "end": s07_s, "gain_db": -10.0},
                {"preset": "crowd", "start": s07_s, "end": s08_s, "gain_db": -9.2},
                {"preset": "street", "start": s08_s, "end": s09_s, "gain_db": -11.5},
                {"preset": "night_room", "start": s09_s, "end": s10_s, "gain_db": -9.5},
                {"preset": "office", "start": s10_s, "end": s11_s, "gain_db": -11.0},
                {"preset": "night_room", "start": s11_s, "end": s12_s, "gain_db": -9.5},
                {"preset": "street", "start": s12_s, "end": s14_s, "gain_db": -10.0},
                {"preset": "rain", "start": s14_s, "end": s16_s, "gain_db": -8.2},
                {"preset": "street", "start": s16_s, "end": s18b_end, "gain_db": -12.5},
            ],
            "foley": [
                {"preset": "low_accent", "at": 0.25, "dur": 0.90, "gain_db": -0.5},
                {"preset": "counter_tick", "at": r2(s00_s + 0.55), "dur": 1.65, "gain_db": -2.5},
                {"preset": "marker_draw", "at": r2(lb("l01")[0] + 1.60), "dur": 0.50, "gain_db": 0.4},
                {"preset": "impact", "at": r2(s01_s + 0.06), "dur": 1.05, "gain_db": -1.2},
                {"preset": "marker_draw", "at": r2(lb("l02")[0] + 1.50), "dur": 0.55, "gain_db": 0.4},
                {"preset": "chapter_sting", "at": r2(s02_s + 0.05), "dur": 1.35, "gain_db": -3.0},
                {"preset": "click", "at": r2(s02_s + 1.30), "dur": 0.20, "gain_db": -1.0},
                {"preset": "marker_draw", "at": r2(s03_s + 1.00), "dur": 0.48, "gain_db": 0.3},
                {"preset": "low_accent", "at": r2(s04_s + 0.40), "dur": 1.00, "gain_db": -1.0},
                {"preset": "low_accent", "at": s04_reveal_at, "dur": 0.95, "gain_db": -0.5},
                {"preset": "marker_draw", "at": r2(s04_reveal_at + 0.35), "dur": 0.50, "gain_db": 0.3},
                {"preset": "chapter_sting", "at": r2(s05_s + 0.05), "dur": 1.30, "gain_db": -3.2},
                {"preset": "marker_draw", "at": r2(lb("l10")[0] + 1.80), "dur": 0.50, "gain_db": 0.3},
                {"preset": "phone_ring", "at": r2(s07_s + 0.15), "dur": 1.05, "gain_db": -1.5},
                {"preset": "call_end", "at": s07_block_at, "dur": 1.25, "gain_db": 0.3},
                {"preset": "impact", "at": r2(s07_block_at + 0.06), "dur": 1.15, "gain_db": 0.2},
                {"preset": "low_accent", "at": r2(s08_s + 0.45), "dur": 1.10, "gain_db": -1.0},
                {"preset": "chapter_sting", "at": r2(s09_s + 0.05), "dur": 1.30, "gain_db": -3.2},
                {"preset": "notification", "at": s09_reveal_at, "dur": 0.60, "gain_db": -1.2},
                {"preset": "counter_tick", "at": r2(lb("l15")[0] + 0.90), "dur": 1.60, "gain_db": -2.8},
                {"preset": "heartbeat", "at": r2(s11_s + 0.40), "dur": r2(max(2.5, s11_e - s11_s - 0.8)), "gain_db": -2.5},
                {"preset": "marker_draw", "at": r2(lb("l17")[0] + 1.40), "dur": 0.50, "gain_db": 0.2},
                {"preset": "chapter_sting", "at": r2(s13_s + 0.05), "dur": 1.30, "gain_db": -2.8},
                {"preset": "phone_ring", "at": r2(s13_s + 0.25), "dur": 1.25, "gain_db": -1.4},
                {"preset": "call_end", "at": s13_block_at, "dur": 1.25, "gain_db": 0.4},
                {"preset": "impact", "at": r2(s13_block_at + 0.08), "dur": 1.25, "gain_db": 0.5},
                {"preset": "counter_tick", "at": s14_counter_at, "dur": 1.75, "gain_db": -2.5},
                {"preset": "low_accent", "at": s14_reveal_at, "dur": 0.95, "gain_db": 0.2},
                {"preset": "marker_draw", "at": r2(s14_reveal_at + 0.15), "dur": 0.50, "gain_db": 0.5},
                {"preset": "impact", "at": r2(lb("l26")[0] - 0.05), "dur": 0.85, "gain_db": -1.2},
                {"preset": "marker_draw", "at": r2(s15_reveal_at + 0.20), "dur": 0.50, "gain_db": 0.3},
                {"preset": "chapter_sting", "at": r2(s16_s + 0.05), "dur": 1.30, "gain_db": -3.5},
                {"preset": "glitch", "at": r2(s17_s + 0.04), "dur": 0.42, "gain_db": -0.8},
                {"preset": "marker_draw", "at": r2(s17_s + 0.55), "dur": 0.50, "gain_db": 0.4},
                {"preset": "low_accent", "at": s17_reveal_at, "dur": 0.85, "gain_db": -0.4},
                {"preset": "marker_draw", "at": r2(s17_reveal_at + 0.25), "dur": 0.50, "gain_db": 0.5},
                {"preset": "bank_ting", "at": r2(s18a_start + 0.12), "dur": 1.20, "gain_db": -0.5},
            ],
            "bgm": [
                {"preset": "tension_drone", "start": s00_s, "end": s02_s, "gain_db": -1.8},
                {"preset": "investigative_story", "start": s02_s, "end": s04_s, "gain_db": -2.2},
                {"preset": "tension_drone", "start": s04_s, "end": s05_s, "gain_db": -1.8},
                {"preset": "investigative_story", "start": s05_s, "end": s07_s, "gain_db": -2.0},
                {"preset": "action_climax", "start": s07_s, "end": s08_s, "gain_db": -2.4},
                {"preset": "tension_drone", "start": s08_s, "end": s09_s, "gain_db": -1.8},
                {"preset": "suspense_pulse", "start": s09_s, "end": s13_s, "gain_db": -2.0},
                {"preset": "action_climax", "start": s13_s, "end": s15_s, "gain_db": -2.2},
                {"preset": "investigative_story", "start": s15_s, "end": s16_s, "gain_db": -2.2},
                {"preset": "warm_outro", "start": s16_s, "end": s17_s, "gain_db": -1.5},
                {"preset": "tension_drone", "start": s17_s, "end": s18a_start, "gain_db": -2.0},
                {"preset": "warm_outro", "start": s18a_start, "end": s18b_start, "gain_db": -1.2},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Từ Lá Điều Khô, Bưởi Non Tới Ốc Sên 90 Triệu: Một Cơn Xoáy Quen Mặt",
                "Ốc Sên 15 Ngàn Một Ký Thổi Thành 80 Ngàn Một Con – Bẫy Bao Tiêu 2026",
                "Vì Sao Bà Con Thuần Nông Dễ Tự Kéo Nhau Vào Bẫy Giống Lạ Bao Tiêu?",
            ],
            "description": (
                "Cầm sổ đỏ vay 90 triệu nuôi giống ốc sên \"nhập khẩu bao tiêu\" giá 80 ngàn một con, vì sao tới ngày thu hoạch cả xóm mới nhận ra mình vừa dẫm lại đúng vết xe của cơn sốt lá điều khô và bưởi non mười năm trước?\n\n"
                "Trên cùng một mảnh vườn thuần nông, hai cha con Ông Bảy và Anh Hai đi qua ba mùa gió lạ: từ đợt đầu chở sạch lá điều khô làm rẫy trọc đất mất mùa còn hộ gom đợt sau ôm lá mất trắng, đến cú đặt cọc mỏng kéo cả ấp vặt trụi vườn bưởi non Tết rồi tự đẩy hàng xóm vào nợ, và gần nhất là chiếc bẫy trăm clip kèm hợp đồng bao tiêu bán giống ốc ngoại lai xâm hại.\n\n"
                "🔎 4 câu hỏi bắt buộc tự kiểm chứng trước khi xuống tiền cho bất kỳ giống lạ hay mô hình bao tiêu nào:\n"
                "- Vì sao họ bán cơ hội làm giàu này cho mình thay vì tự nuôi, tự làm?\n"
                "- Thứ đó thực sự có giá trị gì ngoài cái mác \"hàng ngoại\", \"độc quyền\"?\n"
                "- Ai sẽ là người mua lại sản phẩm sau thu hoạch, có hợp đồng pháp lý ràng buộc rõ ràng không?\n"
                "- Những lời cam kết xuất khẩu, bao tiêu có bằng chứng độc lập nào kiểm chứng qua khuyến nông xã hay hội nông dân không?\n"
                "- Nếu lỡ mua phải giống ốc ngoại lai xâm hại: tuyệt đối không đổ ra mương ruộng, hãy gom hợp đồng, biên lai trình báo công an và báo xã tiêu hủy đúng cách.\n\n"
                f"⏱️ MỐC THỜI GIAN:\n{yt_chapters}\n\n"
                "👉 Gửi ngay tập phim này cho người thân ở quê đang làm vườn, làm rẫy hoặc chuẩn bị góp vốn theo mô hình giống lạ bao tiêu để cùng kiểm tra kỹ con đường đang đi. Khi bình luận chia sẻ, vui lòng không đăng tên thật, địa chỉ hay SĐT của bất kỳ cá nhân, cơ sở nào."
            ),
            "pinned_comment": (
                "📌 Gửi ngay cho người thân ở quê đang làm vườn, làm rẫy hoặc tính góp vốn theo mô hình giống lạ bao tiêu! "
                "Đi trước không sai — nhưng trước khi xuống tiền, hãy tự kiểm chứng đủ 4 câu: Vì sao họ bán cơ hội này? Giá trị thật là gì? Ai mua lại? Có bằng chứng độc lập không? "
                "Và nếu lỡ mua phải giống ốc ngoại lai xâm hại: tuyệt đối không đổ ra mương ruộng, hãy gom hợp đồng, biên lai trình báo công an và báo khuyến nông xã xử lý đúng cách! "
                "(Lưu ý: không bình luận tên thật, địa chỉ, SĐT hay cơ sở cụ thể bên dưới nhé.)"
            ),
            "hashtags": ["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo"],
            "tags": [
                "bẫy giống ốc sên bao tiêu",
                "lừa đảo nông dân",
                "thu mua lá điều khô",
                "thu mua bưởi non bỏ cọc",
                "ốc sên nhập khẩu bao tiêu",
                "ốc ngoại lai xâm hại",
                "đừng để cái lạ đánh lừa mình",
                "tèo cảnh giác",
                "cảnh giác lừa đảo",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Hồ Sơ Chuyên Sâu 16:9",
            "thumbnail_sec": r2(s00_s + 2.5),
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
