# -*- coding: utf-8 -*-
"""
Single Source of Truth cho `factory196/materialAndDraft/EP11` (`NguoiBietQuaNhieu` · V2 · Level 3 Full).

Nâng cấp V2 theo phản hồi đạo diễn trực tiếp từ chủ kênh:
  1. Giữ tiếp tân (Lan) kín kẽ & thông minh: chỉ xuất hiện thoáng ở `s02` (đưa sổ lịch phòng VIP), cắt hoàn toàn khỏi `s03` (Minh là người báo bài đăng cho Hùng).
  2. Không lộ ý phim sớm: bỏ câu giải thích "góc kho bếp khách ngoài sảnh không vô chụp được" ở `s04` và bỏ đoạn Minh kể toẹt "có người tuồn ra ngoài" ở `s09`.
  3. Đổi cảnh `s11` (21:50 báo "sáng mai lập vi bằng") sang góc Lan đã quay lưng đi ra cửa kính, tay khựng nhẹ trên tay nắm cửa ("hơi nhột") — không diễn lộ gian ác.
  4. Coda `s14–s15` tinh tế kiểu A: bỏ sạch khung chat lộ tên "LAN – LỄ TÂN", chỉ giữ câu thoại hàm ý ở sảnh sáng (`s14`) + giọng lạnh Admin lúc `22:15` (`s15`) rồi đập thẳng cận dấu đỏ `VI BẰNG · 16:30 HÔM QUA`.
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
LINE_BASE = 0.85
GAP = 0.45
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
    # Default placeholders — calibrated strictly from generated images into `source/face_rois.json`!
    defaults = {
        "s00_hung_eye": [0.46, 0.30, 0.56, 0.36],
        "s01_hung_eye": [0.64, 0.32, 0.74, 0.38],
        "s01_hung_mouth": [0.65, 0.42, 0.73, 0.48],
        "s02_lan_eye": [0.20, 0.30, 0.28, 0.36],
        "s02_lan_mouth": [0.21, 0.38, 0.27, 0.44],
        "s02_minh_eye": [0.46, 0.28, 0.54, 0.34],
        "s02_minh_mouth": [0.47, 0.36, 0.53, 0.42],
        "s02_hung_eye": [0.70, 0.28, 0.78, 0.34],
        "s02_hung_mouth": [0.71, 0.36, 0.77, 0.42],
        "s03_minh_eye": [0.34, 0.28, 0.42, 0.35],
        "s03_minh_mouth": [0.35, 0.38, 0.41, 0.44],
        "s03_hung_eye": [0.69, 0.33, 0.76, 0.40],
        "s03_hung_mouth": [0.70, 0.42, 0.75, 0.47],
        "s04_minh_eye": [0.26, 0.30, 0.36, 0.36],
        "s04_minh_mouth": [0.27, 0.39, 0.35, 0.45],
        "s04_hung_eye": [0.64, 0.28, 0.74, 0.34],
        "s04_hung_mouth": [0.65, 0.37, 0.73, 0.43],
        "s05r_hung_eye": [0.38, 0.32, 0.58, 0.39],
        "s05r_hung_mouth": [0.40, 0.43, 0.56, 0.50],
        "s06l_trang_eye": [0.38, 0.32, 0.58, 0.39],
        "s06l_trang_mouth": [0.40, 0.43, 0.56, 0.50],
        "s06r_hung_eye": [0.38, 0.32, 0.58, 0.39],
        "s06r_hung_mouth": [0.40, 0.43, 0.56, 0.50],
        "s07_minh_eye": [0.24, 0.28, 0.34, 0.34],
        "s07_minh_mouth": [0.25, 0.37, 0.33, 0.43],
        "s07_hung_eye": [0.62, 0.30, 0.72, 0.36],
        "s07_hung_mouth": [0.63, 0.39, 0.71, 0.45],
        "s08_minh_eye": [0.26, 0.28, 0.36, 0.34],
        "s08_minh_mouth": [0.27, 0.37, 0.35, 0.43],
        "s08_hung_eye": [0.62, 0.28, 0.72, 0.34],
        "s08_hung_mouth": [0.63, 0.37, 0.71, 0.43],
        "s09_hung_eye": [0.20, 0.30, 0.30, 0.36],
        "s09_hung_mouth": [0.21, 0.39, 0.29, 0.45],
        "s09_minh_eye": [0.40, 0.32, 0.50, 0.38],
        "s09_minh_mouth": [0.41, 0.41, 0.49, 0.47],
        "s10_hung_eye": [0.36, 0.28, 0.46, 0.34],
        "s10_hung_mouth": [0.37, 0.37, 0.45, 0.43],
        "s11_hung_eye": [0.20, 0.30, 0.28, 0.36],
        "s11_hung_mouth": [0.21, 0.38, 0.27, 0.44],
        "s11_lan_eye": [0.50, 0.28, 0.58, 0.34],
        "s11_lan_mouth": [0.51, 0.36, 0.57, 0.42],
        "s11_minh_eye": [0.74, 0.28, 0.82, 0.34],
        "s11_minh_mouth": [0.75, 0.36, 0.81, 0.42],
        "s12_minh_eye": [0.26, 0.30, 0.36, 0.36],
        "s12_minh_mouth": [0.27, 0.39, 0.35, 0.45],
        "s12_hung_eye": [0.64, 0.28, 0.74, 0.34],
        "s12_hung_mouth": [0.65, 0.37, 0.73, 0.43],
        "s14_lan_eye": [0.26, 0.30, 0.36, 0.36],
        "s14_lan_mouth": [0.27, 0.39, 0.35, 0.45],
        "s14_hung_eye": [0.64, 0.28, 0.74, 0.34],
        "s14_hung_mouth": [0.65, 0.37, 0.73, 0.43],
        # Evidence & detail regions (calibrated from generated images!)
        "s00_phone_glow": [0.32, 0.52, 0.48, 0.78],
        "s03_phone_glow": [0.38, 0.46, 0.56, 0.74],
        "s03_focus_pt": [0.47, 0.60],
        "s07_click_pt": [0.58, 0.72],
        "s11_lan_back_pt": [0.76, 0.46],
        "s15_phone_glow": [0.55, 0.72, 0.76, 0.90],
        "s09_hl_18min": [0.60, 0.32, 0.86, 0.42],
        "s09_circle_300": [0.58, 0.46, 0.88, 0.62],
    }
    if FACE_ROIS_FILE.is_file():
        try:
            saved = json.loads(FACE_ROIS_FILE.read_text(encoding="utf-8"))
            defaults.update(saved)
        except Exception:
            pass
    return defaults


NOT_OLD = "tuyệt đối không giả giọng ông già hay bà già run rẩy, không kéo dài chữ, không cải lương"

# 6 giọng độc lập 100%, mỗi nhân vật khóa cố định 1 voice + 1 model (`gemini-3.8-flash-tts`) + 1 af!
STYLES = {
    "hung_calm": (
        "Giọng nam miền Nam Sài Gòn 40 tuổi chủ nhà hàng, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm chắc, dày dạn, điềm tĩnh, nói gọn tự nhiên như đời thực, " + NOT_OLD
    ),
    "hung_tense": (
        "Giọng nam miền Nam Sài Gòn 40 tuổi chủ nhà hàng, giữ cố định cùng một âm sắc trầm chắc, dày dạn; "
        "căng thẳng dồn nén, đanh giọng khi phản bác hoặc nặng nề đắn đo dưới áp lực hợp đồng lớn, " + NOT_OLD
    ),
    "hung_sharp": (
        "Giọng nam miền Nam Sài Gòn 40 tuổi chủ nhà hàng, giữ cố định cùng một âm sắc trầm chắc, dày dạn; "
        "tỉnh táo, sắc lạnh, dứt khoát và chủ động hoàn toàn khi lật ngược thế cờ, " + NOT_OLD
    ),
    "minh_bright": (
        "Giọng nam miền Nam Sài Gòn 31 tuổi quản lý nhà hàng, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc sáng trẻ hơn, nhịp nhanh, thẳng tính, hào hứng vui vẻ đời thường, " + NOT_OLD
    ),
    "minh_concerned": (
        "Giọng nam miền Nam Sài Gòn 31 tuổi quản lý nhà hàng, giữ cố định cùng một âm sắc sáng trẻ, nhịp nhanh, thẳng tính; "
        "thực tế khi can ngăn, bức xúc thật sự hoặc hạ giọng bất ngờ khi phát hiện lỗ hổng nội bộ, " + NOT_OLD
    ),
    "lan_polite": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 25 tuổi làm lễ tân nhà hàng, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trong trẻo, lễ phép, tự nhiên, lịch sự hoàn toàn bình thường; tuyệt đối không diễn lộ vẻ gian ác, " + NOT_OLD
    ),
    "lan_worried": (
        "Giọng cô gái trẻ miền Nam Sài Gòn 25 tuổi làm lễ tân nhà hàng, giữ cố định cùng một âm sắc trong trẻo, lễ phép; "
        "tỏ vẻ lo lắng chân thành tự nhiên cho nhà hàng, hoặc khựng nhẹ đúng một nhịp rồi giữ nét bình thường, " + NOT_OLD
    ),
    "admin_smooth": (
        "Giọng nam miền Nam Sài Gòn 38 tuổi nói qua điện thoại, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm mượt, lịch sự bình thản mà lạnh đều kiểu nhân viên làm dịch vụ chuyên nghiệp; "
        "tuyệt đối không la hét, không gằn giọng giang hồ, " + NOT_OLD
    ),
    "trang_cautious": (
        "Giọng phụ nữ miền Nam Sài Gòn 38 tuổi đại diện công ty đối tác nói qua điện thoại, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm vừa, chững chạc, lịch sự nhưng dè dặt e ngại khi hỏi xác minh thông tin, " + NOT_OLD
    ),
    "nguoi_boc_tran": (
        "Giọng nam trung niên miền Nam Sài Gòn 40 tuổi, phát âm chuẩn phương ngữ miền Nam xuyên suốt mọi câu, "
        "giữ cố định một âm sắc trầm ấm, điềm tĩnh, rõ chữ, dứt khoát, không giảng đạo."
    ),
}

ADMIN_EXTRA = {"voice": "Algieba", "model": "gemini-3.8-flash-lite-tts", "af": "phone"}
TRANG_EXTRA = {"model": "gemini-3.8-flash-lite-tts", "af": "phone"}
STD_EXTRA = {"model": "gemini-3.8-flash-lite-tts"}

# 18 scenes · 36 natural Vietnamese lines (760 words · 100% <= 26 words/line, matching SCRIPT.md 100%!)
SCENE_LINES: list[tuple[str, list[tuple[str, str, str, str, dict]]]] = [
    ("s00_hook_night_post", [
        ("l01_admin_p", "chu_no", "Ngày mai quán anh ký tiệc ba trăm khách, để lùm xùm tối nay thì tiếc lắm. Hai chục triệu là êm re.", "admin_smooth", ADMIN_EXTRA),
    ]),
    ("s01_hook_cut_round2", [
        ("l02_hung", "anh_hai", "Mới chuyển hai chục triệu bốn bữa trước cho êm… sao tụi nó lại có hình mới chụp ngay trong quán hồi sáng?!", "hung_tense", STD_EXTRA),
    ]),
    ("s02_restaurant_vip_booking", [
        ("l03_lan", "be_na", "Anh Hùng ơi, bên công ty chị Trang mới xác nhận mười giờ sáng mai tới ký hợp đồng tiệc ba trăm khách đó anh.", "lan_polite", STD_EXTRA),
        ("l04_minh", "thang_tun", "Trúng đơn này là dư sức bù tiền sửa sảnh luôn anh. Hồi nãy em dặn bếp kiểm tra kỹ hết rồi.", "minh_bright", STD_EXTRA),
        ("l05_hung", "anh_hai", "Ừ, giữ lịch phòng kín giúp anh nha Lan. Xong đơn mai là nguyên quý này quán mình nhẹ hẳn.", "hung_calm", STD_EXTRA),
    ]),
    ("s03_minh_brings_post", [
        ("l06_minh", "thang_tun", "Anh Hùng coi cái này giùm em. Có bài ẩn danh mới đăng hình khu bếp, chưa ghi tên nhưng nhìn là nhận ra quán mình liền.", "minh_concerned", STD_EXTRA),
        ("l07_minh", "thang_tun", "Em sợ sáng mai bên chị Trang họ lướt trúng mấy bài kiểu này thì phiền hợp đồng lắm anh.", "minh_concerned", STD_EXTRA),
        ("l08_hung", "anh_hai", "Bình tĩnh đi Minh. Để anh coi kỹ lại đã.", "hung_calm", STD_EXTRA),
    ]),
    ("s04_office_debate", [
        ("l09_minh", "thang_tun", "Mà bài mới lên có mấy lượt coi à anh. Chưa ghi tên mình, chắc cũng không lan nổi đâu ha?", "minh_bright", STD_EXTRA),
        ("l10_hung", "anh_hai", "Chưa chắc đâu Minh. Sát ngày ký hợp đồng lớn, mấy bài kiểu này hiếm khi tự nhiên xuất hiện lắm.", "hung_calm", STD_EXTRA),
    ]),
    ("s05_admin_proactive_call", [
        ("l11_admin_p", "chu_no", "Chào anh Hùng, bên em chuyên hỗ trợ gỡ bài xấu cho nhà hàng. Bài bếp quán anh sắp bị đẩy lên các nhóm lớn đó.", "admin_smooth", ADMIN_EXTRA),
        ("l12_hung", "anh_hai", "Hình đó chỉ là lúc bếp đang dọn cuối ca. Quán tôi làm ăn đàng hoàng, mấy anh dựa vô đâu mà đòi gỡ?", "hung_tense", STD_EXTRA),
        ("l13_admin_p", "chu_no", "Khách trên mạng đâu chờ anh giải thích. Mai quán ký tiệc ba trăm khách bên chị Trang, bỏ hai chục triệu tối nay cho êm.", "admin_smooth", ADMIN_EXTRA),
    ]),
    ("s06_partner_call_pressure", [
        ("l14_trang_p", "chi_hai", "Anh Hùng ơi, có nick lạ gửi link nói chuyện bếp quán mình. Chuyện sao vậy anh, mai chắc bên em cân nhắc lại.", "trang_cautious", TRANG_EXTRA),
        ("l15_hung", "anh_hai", "Dạ hiểu lầm hình dọn bếp cuối ca thôi chị Trang. Sáng mai chị cứ qua coi trực tiếp trước khi ký nha.", "hung_tense", STD_EXTRA),
    ]),
    ("s07_first_payment", [
        ("l16_minh", "thang_tun", "Họ cố tình gửi link cho chị Trang để ép mình đó anh! Trả hai chục triệu rồi tụi nó có dừng thiệt không?", "minh_concerned", STD_EXTRA),
        ("l17_hung", "anh_hai", "Mất hợp đồng mai là đi luôn mấy trăm triệu với uy tín cả quán. Thôi, bỏ hai chục triệu cho qua chuyện tối nay đã.", "hung_tense", STD_EXTRA),
        ("l18_minh", "thang_tun", "Bài biến mất thiệt rồi anh… coi như xong rồi ha?", "minh_concerned", STD_EXTRA),
        ("l19_hung", "anh_hai", "Anh cũng mong vậy.", "hung_calm", STD_EXTRA),
    ]),
    ("s08_second_wave_new_page", [
        ("l20_admin_p", "chu_no", "Anh Hùng, bên khác lại có hình mới rồi. Đợt này căng hơn, gói dọn sạch tháng này là sáu chục triệu nha anh.", "admin_smooth", ADMIN_EXTRA),
        ("l21_minh", "thang_tun", "Trời đất ơi! Bốn bữa trước mới đưa hai chục, giờ tụi nó mọc trang mới đòi vọt lên sáu chục triệu luôn?!", "minh_concerned", STD_EXTRA),
        ("l22_hung", "anh_hai", "Lần trước anh tưởng bỏ tiền là mua sự yên ổn. Hóa ra mình tự gắn bảng biết sợ lên trán cho tụi nó vắt tiếp.", "hung_sharp", STD_EXTRA),
    ]),
    ("s09_timeline_deduction", [
        ("l23_hung", "anh_hai", "Minh coi kỹ đi. Lịch ký ba trăm khách bên chị Trang… cả quán này chỉ có đúng ba người biết.", "hung_sharp", STD_EXTRA),
        ("l24_minh", "thang_tun", "Khoan đã… ý anh là trong quán mình…?", "minh_concerned", STD_EXTRA),
        ("l25_hung", "anh_hai", "Đừng đoán, cũng đừng hỏi ai. Gom hết đường link gốc, tin nhắn với sao kê hai chục triệu đi theo anh liền.", "hung_sharp", STD_EXTRA),
    ]),
    ("s10_notary_and_police", [
        ("l26_hung", "anh_hai", "Lập vi bằng xong rồi, nộp hồ sơ trình báo cũng xong rồi. Tụi nó có xóa bài cũng hết đường chối.", "hung_sharp", STD_EXTRA),
    ]),
    ("s11_intentional_bait_lan", [
        ("l27_hung", "anh_hai", "Minh ơi, anh không chuyển nữa. Giữ nguyên đường link đi, sáng mai mình ra lập vi bằng rồi báo công an.", "hung_calm", STD_EXTRA),
        ("l28_lan", "be_na", "Dạ, em xin phép ra quầy trước nha anh.", "lan_polite", STD_EXTRA),
        ("l29_minh", "thang_tun", "Ủa anh… hồi chiều mình lập vi bằng với trình báo công an xong hết rồi mà, sao anh nói sáng mai mới đi?", "minh_concerned", STD_EXTRA),
        ("l30_hung", "anh_hai", "Để coi tối nay… hai cái bài đăng kia có tự biến mất không.", "hung_sharp", STD_EXTRA),
    ]),
    ("s12_next_morning_vanished", [
        ("l31_minh", "thang_tun", "Y như anh đoán luôn anh Hùng! Hơn mười giờ đêm qua tụi nó xóa sạch hai bài, khóa luôn cả hai trang rồi!", "minh_bright", STD_EXTRA),
        ("l32_hung", "anh_hai", "Bài đăng thì xóa được, chứ vi bằng lập hồi chiều sao xóa. Còn ai báo tin nửa đêm… để công an làm rõ.", "hung_sharp", STD_EXTRA),
    ]),
    ("s13_red_flags", [
        ("l33_narr", "nguoi_boc_tran", "Bị bôi nhọ vòi tiền gỡ bài: càng trả càng bị nâng giá. Giữ chứng cứ, lập vi bằng rồi báo công an ngay!", "nguoi_boc_tran", STD_EXTRA),
    ]),
    ("s14_coda_front_desk", [
        ("l34_hung", "anh_hai", "Sáng nay sảnh đông quá ha Lan. Lịch tiệc tuần này em giữ kỹ giùm anh nha.", "hung_calm", STD_EXTRA),
        ("l35_lan", "be_na", "Dạ anh yên tâm, em xếp gọn hết rồi ạ.", "lan_polite", STD_EXTRA),
    ]),
    ("s15_coda_dark_room_reveal", [
        ("l36_admin_p", "chu_no", "Rõ. Đã xóa sạch hai trang. Tạm ngưng chỗ này, yên tâm không lộ đâu.", "admin_smooth", ADMIN_EXTRA),
    ]),
]

EXTRA_LEAD = {
    "s00_hook_night_post": 1.35,       # Nhịp phone_ring + mở không khí đêm trước khi Admin cất giọng
    "s01_hook_cut_round2": 1.15,       # Chớp trắng + impact + mưa + counter bắt đầu nhảy
    "s02_restaurant_vip_booking": 0.90,
    "s05_admin_proactive_call": 0.95,  # Nhịp phone_vibrate + chia đôi màn hình
    "s06_partner_call_pressure": 1.05, # Nhịp phone_ring đối tác gọi
    "s08_second_wave_new_page": 1.10,  # Nhịp phone_vibrate + trang mới + counter 20->60tr
    "s09_timeline_deduction": 0.95,    # Nhịp gõ phím + mở 3 mảnh ghép trên màn hình
    "s10_notary_and_police": 0.85,
    "s11_intentional_bait_lan": 0.85,
    "s13_red_flags": 0.50,             # Thẻ NHỚ KỸ bật lên + Người Bóc Trần đọc 1 câu < 8s
    "s14_coda_front_desk": 0.90,
    "s15_coda_dark_room_reveal": 1.65, # V2 Kiểu A: 1.65s phòng tối ánh điện thoại sáng thoáng -> giọng lạnh Admin (bỏ sạch khung chat lộ tên!)
}

EXTRA_TAIL = {
    "s00_hook_night_post": 0.85,
    "s01_hook_cut_round2": 1.15,
    "s02_restaurant_vip_booking": 0.95,
    "s04_office_debate": 1.10,
    "s05_admin_proactive_call": 1.10,
    "s06_partner_call_pressure": 0.90,
    "s07_first_payment": 1.15,
    "s08_second_wave_new_page": 1.10,
    "s09_timeline_deduction": 0.95,
    "s10_notary_and_police": 1.55,     # Chuyển sang s10_police.jpg + nhịp chốt dấu đỏ
    "s11_intentional_bait_lan": 1.15,
    "s12_next_morning_vanished": 1.35, # Cận bàn tay đặt lên tập Vi bằng
    "s13_red_flags": 1.45,             # Dừng thêm 1.45s để khán giả đọc hết 4 dấu hiệu + hành động
    "s14_coda_front_desk": 1.75,       # Nhịp Hùng quay đi & ánh mắt lạnh đi đúng 1 nhịp (eye_gaze)
    "s15_coda_dark_room_reveal": 3.20, # Đập cận dấu đỏ VI BẰNG 16:30 + impact rồi giữ 2.5s trước khi cắt đen!
}

# Custom inter-line pause overrides (e.g., 15-minute payment reveal gap between l17 and l18, Lan's pause after l27)
EXTRA_LINE_GAP = {
    "l17_hung": 2.40,    # Khoảng lặng bấm chuyển 20tr (cursor_click + bank_ting) -> 15 phút sau hiện bài biến mất (s07_gone)
    "l27_hung": 1.30,    # Nhịp im lặng Lan quay lưng khựng nhẹ ở tay nắm cửa kính ("hơi nhột") trước khi đáp điềm tĩnh
    "l28_lan": 1.05,     # Lan khép cửa đi ra rồi Minh mới hạ giọng hỏi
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
    has_real_tts = len(real_durs) >= 36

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
            if i < len(lines) - 1:
                t_cur = l_end + EXTRA_LINE_GAP.get(lid, GAP)
            else:
                t_cur = l_end
        t_cur += EXTRA_TAIL.get(sc_id, SCENE_TAIL)
        sc_end = r2(t_cur)
        sc_bounds[sc_id] = (sc_start, sc_end)

    # s16: Black cut 1.2s · s17: Disclaimer 3.5s
    s16_s = r2(t_cur)
    s16_e = r2(s16_s + 1.20)
    sc_bounds["s16_black_cut"] = (s16_s, s16_e)

    s17_s = s16_e
    s17_e = r2(s17_s + 3.50)
    sc_bounds["s17_disclaimer"] = (s17_s, s17_e)
    total_dur = s17_e

    def sb(sid: str) -> tuple[float, float]:
        return sc_bounds[sid]

    def lb(lid: str) -> tuple[float, float]:
        return ln_bounds[lid]

    def make_blink(
        img: str,
        roi_key: str,
        s: float,
        e: float,
        off: float = 1.4,
        step: float = 3.2,
        layer: str | None = None,
        region_space: str | None = None,
    ) -> dict:
        fx = {
            "type": "eye_blink",
            "image": img,
            "region": rois[roi_key],
            "feather": 0.008,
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

    def make_mouth(
        speaker: str,
        line_ids: list[str],
        roi_key: str,
        base_img: str,
        closed_img: str,
        open_img: str,
        round_img: str | None = None,
        layer: str | None = None,
        region_space: str | None = None,
    ) -> dict:
        fx = {
            "type": "mouth_sync",
            "speaker": speaker,
            "line_ids": line_ids,
            "region": rois[roi_key],
            "feather": 0.008,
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

    s00_s, s00_e = sb("s00_hook_night_post")
    s01_s, s01_e = sb("s01_hook_cut_round2")
    s02_s, s02_e = sb("s02_restaurant_vip_booking")
    s03_s, s03_e = sb("s03_minh_brings_post")
    s04_s, s04_e = sb("s04_office_debate")
    s05_s, s05_e = sb("s05_admin_proactive_call")
    s06_s, s06_e = sb("s06_partner_call_pressure")
    s07_s, s07_e = sb("s07_first_payment")
    s08_s, s08_e = sb("s08_second_wave_new_page")
    s09_s, s09_e = sb("s09_timeline_deduction")
    s10_s, s10_e = sb("s10_notary_and_police")
    s11_s, s11_e = sb("s11_intentional_bait_lan")
    s12_s, s12_e = sb("s12_next_morning_vanished")
    s13_s, s13_e = sb("s13_red_flags")
    s14_s, s14_e = sb("s14_coda_front_desk")
    s15_s, s15_e = sb("s15_coda_dark_room_reveal")

    # Key event timestamps synchronized between visual FX and Gate 3 foley!
    s01_impact_at = r2(s01_s + 0.08)
    s04_reveal_at = r2(lb("l10_hung")[0] + 0.35)
    s07_click_at = r2(lb("l17_hung")[1] + 0.45)
    s07_gone_at = r2(lb("l17_hung")[1] + 1.55)
    s08_pulse_at = r2(lb("l21_minh")[0] + 0.20)
    s09_hl_at = r2(lb("l23_hung")[0] + 0.65)
    s09_circle_at = r2(lb("l23_hung")[0] + 2.15)
    s10_police_at = r2(lb("l26_hung")[0] + 2.60)
    s11_pause_at = r2(lb("l27_hung")[1] + 0.14)
    s12_file_at = r2(lb("l32_hung")[0] + 0.35)
    s14_gaze_at = r2(lb("l35_lan")[1] + 0.25)

    # s15 V2 Kiểu A: phòng tối 22:15 (không khung chat lộ tên!) -> giọng lạnh Admin -> đập cận dấu đỏ Vi bằng!
    s15_admin_at = r2(lb("l36_admin_p")[0] - 0.10)
    s15_stamp_at = r2(lb("l36_admin_p")[1] + 0.48)

    # Camera pattern check (ZERO >= 3 consecutive push_in streaks!):
    # s00:push_in -> s01:static_hold -> s02:pan_right -> s03:pan_left -> s04:pull_out
    # -> s05:split_vertical -> s06:split_vertical -> s07:static_hold -> s08:drift_push -> s09:push_in
    # -> s10:pan_right -> s11:static_hold -> s12:pull_out -> s13:static_hold -> s14:pan_left
    # -> s15:push_in -> s16:static_hold -> s17:static_hold
    scenes = [
        {
            "id": "s00_hook_night_post",
            "image": "assets/s00.jpg",
            "start": s00_s,
            "end": s00_e,
            "beat_type": "climax",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #1 Hook đêm trước ngày ký: Rack Focus nền văn phòng tối → Hùng cầm điện thoại ánh xanh lạnh + phone_waveform Admin + screen_glow",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.48]], "wobble": "none", "easing": "ease_out"},
            "parallax": {
                "camera": "push_in",
                "dolly": [1.02, 1.07],
                "shift_x": [-8.0, 8.0],
                "shift_y": [1.5, -1.5],
                "focus": [0.50, 0.48],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s00_bg.jpg", "depth": 0.36, "blur_from": 0.6, "blur_to": 4.4, "blur_at": r2(s00_s + 1.0), "blur_dur": 2.6},
                    {"role": "fg", "image": "assets/s00_fg.png", "depth": 1.24, "breathe_y": 2.0, "breathe_period": 3.6, "head_tilt_deg": 0.75, "head_pivot": [0.52, 0.70]},
                ],
            },
            "detail_fx": [
                {"type": "screen_glow", "region": rois["s00_phone_glow"], "color": [95, 195, 255], "intensity": 0.26},
                {"type": "phone_waveform", "speaker": "chu_no", "line_ids": ["l01_admin_p"], "pos": [0.22, 0.44], "size": [0.22, 0.072], "color": [255, 110, 105], "label": "CUỘC GỌI ẨN SỐ"},
                make_blink("assets/s00_hung_blink.jpg", "s00_hung_eye", s00_s, s00_e, 1.5, 3.2, layer="fg"),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.24, "vignette": 0.20, "grain": 0.008},
            ],
        },
        {
            "id": "s01_hook_cut_round2",
            "image": "assets/s01.jpg",
            "start": s01_s,
            "end": s01_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Chớp trắng 4 ngày sau tối mưa: biên lai 20tr + trang mới đòi 60tr + rain_layer + animated_counter + chromatic_pulse + Living-Char Hùng",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "shakes": [{"at": s01_impact_at, "amp": 15, "decay": 8.5}],
            "detail_fx": [
                {"type": "rain_layer", "opacity": 0.30, "density": 0.95},
                {"type": "chromatic_pulse", "at": s01_impact_at, "dur": 0.42, "shift_px": 6, "zoom_blur": 0.02},
                {"type": "animated_counter", "start": r2(s01_s + 0.45), "end": r2(s01_e - 0.25), "count_dur": 2.2,
                 "from_val": 20000000, "to_val": 60000000, "fmt": "vnd", "label": "GÓI DỌN SẠCH THÁNG NÀY", "pos": [0.22, 0.22], "style": "danger"},
                make_blink("assets/s01_hung_blink.jpg", "s01_hung_eye", s01_s, s01_e, 1.3, 3.1),
                make_mouth("anh_hai", ["l02_hung"], "s01_hung_mouth", "assets/s01.jpg", "assets/s01_hung_mouth_closed.jpg", "assets/s01_hung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.26, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.28},
        },
        {
            "id": "s02_restaurant_vip_booking",
            "image": "assets/s02.jpg",
            "start": s02_s,
            "end": s02_e,
            "beat_type": "establishing",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #2 Hồi 1 bốn tối trước (19:30): sảnh đèn vàng ấm qua vách kính + văn phòng Hùng, Minh, Lan chốt tiệc 300 khách bên chị Trang",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_right",
                "dolly": [1.03, 1.06],
                "shift_x": [-12.0, 12.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.50, 0.49],
                "strength": 0.85,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s02_bg.jpg", "depth": 0.36, "blur_from": 0.6, "blur_to": 3.4, "blur_at": r2(s02_s + 1.2), "blur_dur": 2.8},
                    {"role": "fg", "image": "assets/s02_fg.png", "depth": 1.22, "breathe_y": 1.8, "breathe_period": 3.7, "head_tilt_deg": 0.65, "head_pivot": [0.50, 0.72]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 20, "opacity": 0.24, "color": [255, 236, 185], "drift_dir": "float"},
                make_blink("assets/s02_lan_blink.jpg", "s02_lan_eye", s02_s, s02_e, 1.2, 3.0, layer="fg"),
                make_mouth("be_na", ["l03_lan"], "s02_lan_mouth", "assets/s02.jpg", "assets/s02_lan_mouth_closed.jpg", "assets/s02_lan_mouth_open.jpg", layer="fg"),
                make_blink("assets/s02_minh_blink.jpg", "s02_minh_eye", s02_s, s02_e, 2.0, 3.2, layer="fg"),
                make_mouth("thang_tun", ["l04_minh"], "s02_minh_mouth", "assets/s02.jpg", "assets/s02_minh_mouth_closed.jpg", "assets/s02_minh_mouth_open.jpg", layer="fg"),
                make_blink("assets/s02_hung_blink.jpg", "s02_hung_eye", s02_s, s02_e, 2.6, 3.3, layer="fg"),
                make_mouth("anh_hai", ["l05_hung"], "s02_hung_mouth", "assets/s02.jpg", "assets/s02_hung_mouth_closed.jpg", "assets/s02_hung_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.20, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "flash_white", "dur": 0.34},
        },
        {
            "id": "s03_minh_brings_post",
            "image": "assets/s03.jpg",
            "start": s03_s,
            "end": s03_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "V2 (21:48): Minh báo bài đăng ẩn danh cho Hùng (KHÔNG có tiếp tân) + screen_glow + focus_highlight + Living-Char Minh & Hùng",
            "motion": {"preset": "pan_left", "scale": [1.05, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "screen_glow", "region": rois["s03_phone_glow"], "color": [105, 195, 255], "intensity": 0.24},
                {"type": "focus_highlight", "pos": rois["s03_focus_pt"], "radius": [0.20, 0.24], "darken": 0.20, "start": r2(s03_s + 0.6), "end": r2(s03_s + 5.0)},
                make_blink("assets/s03_minh_blink.jpg", "s03_minh_eye", s03_s, s03_e, 1.2, 3.1),
                make_mouth("thang_tun", ["l06_minh", "l07_minh"], "s03_minh_mouth", "assets/s03.jpg", "assets/s03_minh_mouth_closed.jpg", "assets/s03_minh_mouth_open.jpg"),
                make_blink("assets/s03_hung_blink.jpg", "s03_hung_eye", s03_s, s03_e, 2.2, 3.3),
                make_mouth("anh_hai", ["l08_hung"], "s03_hung_mouth", "assets/s03.jpg", "assets/s03_hung_mouth_closed.jpg", "assets/s03_hung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.16, "vignette": 0.12, "grain": 0.004},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s04_office_debate",
            "image": "assets/s04.jpg",
            "start": s04_s,
            "end": s04_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "V2: Minh thấy ít lượt xem tưởng nhẹ; Hùng thận trọng vì sát ngày ký hợp đồng lớn (không lộ ý nội gián sớm) + detail_reveal + Living-Char",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.49], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s04_reveal.jpg", "at": s04_reveal_at, "dur": 0.42},
                make_blink("assets/s04_minh_blink.jpg", "s04_minh_eye", s04_s, s04_e, 1.3, 3.1),
                make_mouth("thang_tun", ["l09_minh"], "s04_minh_mouth", "assets/s04.jpg", "assets/s04_minh_mouth_closed.jpg", "assets/s04_minh_mouth_open.jpg"),
                make_blink("assets/s04_hung_blink.jpg", "s04_hung_eye", s04_s, s04_e, 2.1, 3.2),
                make_mouth("anh_hai", ["l10_hung"], "s04_hung_mouth", "assets/s04.jpg", "assets/s04_hung_mouth_closed.jpg", "assets/s04_hung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.30},
        },
        {
            "id": "s05_admin_proactive_call",
            "image": "assets/s05_right.jpg",
            "start": s05_s,
            "end": s05_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #1 (21:55): Trái Admin bóng lưng phòng tối chào 'gỡ bài 20tr' nhắc trúng tiệc 300 khách vs. Phải Hùng 4-state mouth_sync",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.48,
                "divider_width": 6,
                "inactive_dim": 0.18,
                "slide_in_dur": 0.32,
                "panels": [
                    {
                        "image": "assets/s05_left.jpg",
                        "speaker": "chu_no",
                        "line_ids": ["l11_admin_p", "l13_admin_p"],
                        "label": "XỬ LÝ TRUYỀN THÔNG · ẨN SỐ",
                        "label_rgb": [230, 50, 55],
                        "waveform": True,
                        "waveform_rgb": [255, 110, 100],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07]},
                        "detail_fx": [
                            {"type": "screen_glow", "region": [0.18, 0.25, 0.84, 0.75], "color": [85, 165, 255], "intensity": 0.24},
                        ],
                    },
                    {
                        "image": "assets/s05_right.jpg",
                        "speaker": "anh_hai",
                        "line_ids": ["l12_hung"],
                        "label": "HÙNG · CHỦ NHÀ HÀNG",
                        "label_rgb": [70, 185, 240],
                        "waveform": True,
                        "waveform_rgb": [125, 225, 255],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s05r_hung_blink.jpg", "s05r_hung_eye", s05_s, s05_e, 1.4, 3.1, region_space="source"),
                            make_mouth(
                                "anh_hai", ["l12_hung"], "s05r_hung_mouth",
                                "assets/s05_right.jpg", "assets/s05r_hung_mouth_closed.jpg",
                                "assets/s05r_hung_mouth_open.jpg", round_img="assets/s05r_hung_mouth_round.jpg",
                                region_space="source",
                            ),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.22, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "whip_pan_left", "dur": 0.26},
        },
        {
            "id": "s06_partner_call_pressure",
            "image": "assets/s06_right.jpg",
            "start": s06_s,
            "end": s06_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "Split-Screen 16:9 #2: Trái Chị Trang (Đối tác) nhận link lạ gọi hỏi dè dặt vs. Phải Hùng căng thẳng thuyết phục",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "split_screen": {
                "layout": "vertical",
                "ratio": 0.48,
                "divider_width": 6,
                "inactive_dim": 0.16,
                "slide_in_dur": 0.30,
                "panels": [
                    {
                        "image": "assets/s06_left.jpg",
                        "speaker": "chi_hai",
                        "line_ids": ["l14_trang_p"],
                        "label": "CHỊ TRANG · ĐỐI TÁC",
                        "label_rgb": [240, 180, 65],
                        "waveform": True,
                        "waveform_rgb": [255, 210, 110],
                        "motion": {"preset": "slow_push_in", "scale": [1.02, 1.06]},
                        "detail_fx": [
                            make_blink("assets/s06l_trang_blink.jpg", "s06l_trang_eye", s06_s, s06_e, 1.2, 3.0, region_space="source"),
                            make_mouth(
                                "chi_hai", ["l14_trang_p"], "s06l_trang_mouth",
                                "assets/s06_left.jpg", "assets/s06l_trang_mouth_closed.jpg",
                                "assets/s06l_trang_mouth_open.jpg", region_space="source",
                            ),
                        ],
                    },
                    {
                        "image": "assets/s06_right.jpg",
                        "speaker": "anh_hai",
                        "line_ids": ["l15_hung"],
                        "label": "HÙNG · CHỦ NHÀ HÀNG",
                        "label_rgb": [70, 185, 240],
                        "waveform": True,
                        "waveform_rgb": [125, 225, 255],
                        "motion": {"preset": "slow_pull_out", "scale": [1.06, 1.02]},
                        "detail_fx": [
                            make_blink("assets/s06r_hung_blink.jpg", "s06r_hung_eye", s06_s, s06_e, 1.8, 3.1, region_space="source"),
                            make_mouth(
                                "anh_hai", ["l15_hung"], "s06r_hung_mouth",
                                "assets/s06_right.jpg", "assets/s06r_hung_mouth_closed.jpg",
                                "assets/s06r_hung_mouth_open.jpg", region_space="source",
                            ),
                        ],
                    },
                ],
            },
            "detail_fx": [
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.18, "vignette": 0.14, "grain": 0.005},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.32},
        },
        {
            "id": "s07_first_payment",
            "image": "assets/s07.jpg",
            "start": s07_s,
            "end": s07_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Nửa đêm Minh can nhưng Hùng bấm chuyển 20tr (cursor_click) -> 15 phút sau bài biến mất (detail_reveal + light_shift) + Living-Char",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "detail_fx": [
                {"type": "cursor_click", "from": [0.68, 0.84], "to": rois["s07_click_pt"], "click_at": s07_click_at, "start": r2(s07_click_at - 0.55), "end": r2(s07_click_at + 0.55), "ripple_rgb": [90, 235, 145]},
                {"type": "detail_reveal", "image": "assets/s07_gone.jpg", "at": s07_gone_at, "dur": 0.45},
                {"type": "light_shift", "at": s07_gone_at, "dur": 0.45, "end": s07_e, "brightness": 1.06, "tint_rgb": [240, 235, 225], "tint_strength": 0.14},
                make_blink("assets/s07_minh_blink.jpg", "s07_minh_eye", s07_s, s07_e, 1.2, 3.2),
                make_mouth("thang_tun", ["l16_minh", "l18_minh"], "s07_minh_mouth", "assets/s07.jpg", "assets/s07_minh_mouth_closed.jpg", "assets/s07_minh_mouth_open.jpg"),
                make_blink("assets/s07_hung_blink.jpg", "s07_hung_eye", s07_s, s07_e, 2.2, 3.3),
                make_mouth("anh_hai", ["l17_hung", "l19_hung"], "s07_hung_mouth", "assets/s07.jpg", "assets/s07_hung_mouth_closed.jpg", "assets/s07_hung_mouth_open.jpg"),
            ],
            "transition_in": {"type": "dissolve", "dur": 0.35},
        },
        {
            "id": "s08_second_wave_new_page",
            "image": "assets/s08.jpg",
            "start": s08_s,
            "end": s08_e,
            "beat_type": "climax",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #3 Bốn ngày sau: trang ẩn danh mới đăng ảnh khu nhập hàng sáng nay + Admin gọi vòi 60tr + Hùng 4-state mouth_sync bừng tỉnh",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.52, 0.48]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "drift_push",
                "dolly": [1.02, 1.07],
                "shift_x": [-10.0, 10.0],
                "shift_y": [1.5, -1.5],
                "focus": [0.50, 0.49],
                "strength": 0.88,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s08_bg.jpg", "depth": 0.36, "blur_from": 0.6, "blur_to": 4.2, "blur_at": r2(s08_s + 1.4), "blur_dur": 2.8},
                    {"role": "fg", "image": "assets/s08_fg.png", "depth": 1.24, "breathe_y": 2.0, "breathe_period": 3.5, "head_tilt_deg": 0.85, "head_pivot": [0.64, 0.70], "tilt_speaker": "anh_hai"},
                ],
            },
            "detail_fx": [
                {"type": "phone_waveform", "speaker": "chu_no", "line_ids": ["l20_admin_p"], "start": s08_s, "end": r2(lb("l20_admin_p")[1] + 0.15), "pos": [0.50, 0.28], "size": [0.22, 0.072], "color": [255, 105, 100], "label": "CUỘC GỌI ẨN SỐ"},
                {"type": "animated_counter", "start": r2(lb("l20_admin_p")[0] + 1.4), "end": r2(s08_e - 0.3), "count_dur": 2.0,
                 "from_val": 20000000, "to_val": 60000000, "fmt": "vnd", "label": "NÂNG GIÁ GẤP BA", "pos": [0.50, 0.15], "style": "danger"},
                {"type": "chromatic_pulse", "at": s08_pulse_at, "dur": 0.40, "shift_px": 5, "zoom_blur": 0.02},
                make_blink("assets/s08_minh_blink.jpg", "s08_minh_eye", s08_s, s08_e, 1.3, 3.1, layer="fg"),
                make_mouth("thang_tun", ["l21_minh"], "s08_minh_mouth", "assets/s08.jpg", "assets/s08_minh_mouth_closed.jpg", "assets/s08_minh_mouth_open.jpg", layer="fg"),
                make_blink("assets/s08_hung_blink.jpg", "s08_hung_eye", s08_s, s08_e, 2.2, 3.2, layer="fg"),
                make_mouth(
                    "anh_hai", ["l22_hung"], "s08_hung_mouth",
                    "assets/s08.jpg", "assets/s08_hung_mouth_closed.jpg", "assets/s08_hung_mouth_open.jpg",
                    round_img="assets/s08_hung_mouth_round.jpg", layer="fg",
                ),
                {"type": "color_mood", "mood": "high_tension", "strength": 0.22, "vignette": 0.18, "grain": 0.007},
            ],
            "transition_in": {"type": "whip_pan_right", "dur": 0.26},
        },
        {
            "id": "s09_timeline_deduction",
            "image": "assets/s09.jpg",
            "start": s09_s,
            "end": s09_e,
            "beat_type": "anomaly",
            "motion_level": "C",
            "motion_intent": "14:15 Hùng xếp 3 chứng cứ trên máy tính + highlighter_sweep mốc 18 phút + red_circle_draw tiệc 300 khách + Living-Char Hùng & Minh",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.54, 0.48]], "wobble": "none", "easing": "ease_out"},
            "detail_fx": [
                {"type": "highlighter_sweep", "region": rois["s09_hl_18min"], "at": s09_hl_at, "dur": 0.48, "end": r2(s09_e - 0.15), "color": [255, 228, 70], "opacity": 0.40},
                {"type": "red_circle_draw", "region": rois["s09_circle_300"], "at": s09_circle_at, "dur": 0.52, "end": r2(s09_e - 0.15), "style": "circle", "color": [238, 45, 50]},
                make_blink("assets/s09_hung_blink.jpg", "s09_hung_eye", s09_s, s09_e, 1.2, 3.1),
                make_mouth("anh_hai", ["l23_hung", "l25_hung"], "s09_hung_mouth", "assets/s09.jpg", "assets/s09_hung_mouth_closed.jpg", "assets/s09_hung_mouth_open.jpg"),
                make_blink("assets/s09_minh_blink.jpg", "s09_minh_eye", s09_s, s09_e, 2.1, 3.2),
                make_mouth("thang_tun", ["l24_minh"], "s09_minh_mouth", "assets/s09.jpg", "assets/s09_minh_mouth_closed.jpg", "assets/s09_minh_mouth_open.jpg"),
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.24, "vignette": 0.20, "grain": 0.008},
            ],
            "transition_in": {"type": "zoom_punch", "dur": 0.26},
        },
        {
            "id": "s10_notary_and_police",
            "image": "assets/s10.jpg",
            "start": s10_s,
            "end": s10_e,
            "beat_type": "information",
            "motion_level": "C",
            "motion_intent": "16:30 Nắng chiều: Hùng & Minh ra khỏi Văn phòng Thừa phát lại cầm VI BẰNG -> chuyển sang cổng cơ quan công an (detail_reveal) + light_sweep",
            "motion": {"preset": "pan_right", "scale": [1.05, 1.06], "focus": [[0.47, 0.50], [0.53, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s10_police.jpg", "at": s10_police_at, "dur": 0.55},
                {"type": "ambient_particles", "count": 18, "opacity": 0.22, "color": [255, 236, 180], "drift_dir": "float"},
                {"type": "light_sweep", "mode": "light", "intensity": 0.20, "repeat": 1},
                make_blink("assets/s10_hung_blink.jpg", "s10_hung_eye", s10_s, s10_e, 1.3, 3.1),
                make_mouth("anh_hai", ["l26_hung"], "s10_hung_mouth", "assets/s10.jpg", "assets/s10_hung_mouth_closed.jpg", "assets/s10_hung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.18, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.34},
        },
        {
            "id": "s11_intentional_bait_lan",
            "image": "assets/s11.jpg",
            "start": s11_s,
            "end": s11_e,
            "beat_type": "suspicion",
            "motion_level": "C",
            "motion_intent": "V2 (21:50): Lan đã quay lưng đi tới cửa kính, tay khựng nhẹ trên tay nắm cửa ('hơi nhột') khi nghe Hùng nói 'sáng mai lập vi bằng' + focus_highlight + light_shift + Living-Char Hùng & Minh",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "detail_fx": [
                {"type": "focus_highlight", "pos": rois["s11_lan_back_pt"], "radius": [0.22, 0.34], "darken": 0.24, "start": s11_pause_at, "end": r2(lb("l28_lan")[1] + 0.35)},
                {"type": "light_shift", "at": r2(lb("l29_minh")[0] - 0.10), "dur": 0.40, "end": s11_e, "brightness": 0.94, "tint_rgb": [185, 210, 245], "tint_strength": 0.14},
                make_blink("assets/s11_hung_blink.jpg", "s11_hung_eye", s11_s, s11_e, 1.3, 3.2),
                make_mouth("anh_hai", ["l27_hung", "l30_hung"], "s11_hung_mouth", "assets/s11.jpg", "assets/s11_hung_mouth_closed.jpg", "assets/s11_hung_mouth_open.jpg"),
                make_blink("assets/s11_minh_blink.jpg", "s11_minh_eye", s11_s, s11_e, 1.9, 3.3),
                make_mouth("thang_tun", ["l29_minh"], "s11_minh_mouth", "assets/s11.jpg", "assets/s11_minh_mouth_closed.jpg", "assets/s11_minh_mouth_open.jpg"),
                {"type": "color_mood", "mood": "cold_suspicion", "strength": 0.20, "vignette": 0.16, "grain": 0.006},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.34},
        },
        {
            "id": "s12_next_morning_vanished",
            "image": "assets/s12.jpg",
            "start": s12_s,
            "end": s12_e,
            "beat_type": "aftermath",
            "motion_level": "C",
            "motion_intent": "Sáng hôm sau nắng ấm: Minh báo hai trang đã tự xóa đêm qua; Hùng đặt tay lên tập VI BẰNG đã chốt từ chiều hôm trước + detail_reveal",
            "motion": {"preset": "slow_pull_out", "scale": [1.07, 1.02], "focus": [[0.50, 0.49], [0.50, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "detail_fx": [
                {"type": "detail_reveal", "image": "assets/s12_file.jpg", "at": s12_file_at, "dur": 0.45},
                make_blink("assets/s12_minh_blink.jpg", "s12_minh_eye", s12_s, s12_e, 1.2, 3.0),
                make_mouth("thang_tun", ["l31_minh"], "s12_minh_mouth", "assets/s12.jpg", "assets/s12_minh_mouth_closed.jpg", "assets/s12_minh_mouth_open.jpg"),
                make_blink("assets/s12_hung_blink.jpg", "s12_hung_eye", s12_s, s12_e, 2.0, 3.2),
                make_mouth("anh_hai", ["l32_hung"], "s12_hung_mouth", "assets/s12.jpg", "assets/s12_hung_mouth_closed.jpg", "assets/s12_hung_mouth_open.jpg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.20, "vignette": 0.06, "grain": 0.0},
            ],
            "transition_in": {"type": "luma_wipe", "dur": 0.36},
        },
        {
            "id": "s13_red_flags",
            "image": "assets/s13_bg.jpg",
            "start": s13_s,
            "end": s13_e,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Khung văn phòng giữ tĩnh làm tối 60% hiển thị Thẻ NHỚ KỸ + 1 câu Người Bóc Trần (< 8s)",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "fade_black", "dur": 0.35},
        },
        {
            "id": "s14_coda_front_desk",
            "image": "assets/s14.jpg",
            "start": s14_s,
            "end": s14_e,
            "beat_type": "suspicion",
            "motion_level": "B",
            "motion_intent": "2.5D Parallax #4 Coda sảnh lễ tân buổi sáng: Rack Focus + Lan cười nhẹ nhõm + Hùng cảm ơn bình thản rồi ánh mắt lạnh đi (eye_gaze)",
            "motion": {"preset": "pan_left", "scale": [1.05, 1.06], "focus": [[0.53, 0.50], [0.47, 0.50]], "wobble": "none", "easing": "smoothstep"},
            "parallax": {
                "camera": "pan_left",
                "dolly": [1.03, 1.06],
                "shift_x": [11.0, -11.0],
                "shift_y": [1.0, -1.5],
                "focus": [0.50, 0.49],
                "strength": 0.86,
                "easing": "smoothstep",
                "layers": [
                    {"role": "bg", "image": "assets/s14_bg.jpg", "depth": 0.36, "blur_from": 0.5, "blur_to": 3.8, "blur_at": r2(s14_s + 1.0), "blur_dur": 2.6},
                    {"role": "fg", "image": "assets/s14_fg.png", "depth": 1.22, "breathe_y": 1.8, "breathe_period": 3.7, "head_tilt_deg": 0.70, "head_pivot": [0.65, 0.70]},
                ],
            },
            "detail_fx": [
                {"type": "ambient_particles", "count": 16, "opacity": 0.20, "color": [255, 240, 195], "drift_dir": "float"},
                {"type": "eye_gaze", "image": "assets/s14_hung_gaze.jpg", "region": rois["s14_hung_eye"], "feather": 0.008, "at": s14_gaze_at, "dur": 0.16, "hold_dur": 1.35, "layer": "fg"},
                make_blink("assets/s14_hung_blink.jpg", "s14_hung_eye", s14_s, s14_e, 1.2, 3.2, layer="fg"),
                make_mouth("anh_hai", ["l34_hung"], "s14_hung_mouth", "assets/s14.jpg", "assets/s14_hung_mouth_closed.jpg", "assets/s14_hung_mouth_open.jpg", layer="fg"),
                make_blink("assets/s14_lan_blink.jpg", "s14_lan_eye", s14_s, s14_e, 2.0, 3.1, layer="fg"),
                make_mouth("be_na", ["l35_lan"], "s14_lan_mouth", "assets/s14.jpg", "assets/s14_lan_mouth_closed.jpg", "assets/s14_lan_mouth_open.jpg", layer="fg"),
                {"type": "color_mood", "mood": "warm_daily", "strength": 0.16, "vignette": 0.08, "grain": 0.0},
            ],
            "transition_in": {"type": "dissolve", "dur": 0.38},
        },
        {
            "id": "s15_coda_dark_room_reveal",
            "image": "assets/s15.jpg",
            "start": s15_s,
            "end": s15_e,
            "beat_type": "climax",
            "motion_level": "C",
            "motion_intent": "V2 Kiểu A: Phòng tối 22:15 ĐÊM QUA (bỏ sạch khung chat lộ tên!) chỉ thoáng ánh điện thoại + giọng lạnh Admin -> đập cận dấu đỏ VI BẰNG 16:30 + chromatic_pulse + shakes",
            "motion": {"preset": "slow_push_in", "scale": [1.02, 1.07], "focus": [[0.50, 0.50], [0.50, 0.48]], "wobble": "none", "easing": "ease_out"},
            "shakes": [{"at": s15_stamp_at, "amp": 18, "decay": 8.0}],
            "detail_fx": [
                {"type": "screen_glow", "region": rois["s15_phone_glow"], "color": [95, 200, 255], "intensity": 0.30, "start": s15_s, "end": r2(s15_stamp_at - 0.06)},
                {"type": "phone_waveform", "speaker": "chu_no", "line_ids": ["l36_admin_p"], "start": s15_admin_at, "end": r2(s15_stamp_at - 0.08), "pos": [0.78, 0.34], "size": [0.22, 0.075], "color": [255, 105, 100], "label": "SỐ ẨN DANH"},
                {"type": "detail_reveal", "image": "assets/s15_stamp.jpg", "at": s15_stamp_at, "dur": 0.22},
                {"type": "chromatic_pulse", "at": s15_stamp_at, "dur": 0.45, "shift_px": 7, "zoom_blur": 0.025},
                {"type": "color_mood", "mood": "noir_evidence", "strength": 0.24, "vignette": 0.22, "grain": 0.008},
            ],
            "transition_in": {"type": "film_burn", "dur": 0.36},
        },
        {
            "id": "s16_black_cut",
            "image": "assets/s16_black.jpg",
            "start": s16_s,
            "end": s16_e,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Cắt đen đột ngột 1.2s im lặng hoàn toàn sau cú đập dấu đỏ Vi bằng",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "cut", "dur": 0.0},
        },
        {
            "id": "s17_disclaimer",
            "image": "assets/s16_black.jpg",
            "start": s17_s,
            "end": s17_e,
            "beat_type": "ending",
            "motion_level": "A",
            "motion_intent": "Bảng LƯU Ý hư cấu hóa (3.5s)",
            "motion": {"preset": "static_hold", "wobble": "none"},
            "transition_in": {"type": "cut", "dur": 0.0},
        },
    ]

    # Neutral cinematic chat bubbles & notifications matching SCRIPT.md (0 real app branding, 0 forbidden words!)
    chat_bubbles = [
        {
            "sender": "GỠ SẠCH BÀI TỐI NAY",
            "text": "Phí hỗ trợ: 20.000.000đ",
            "side": "left",
            "y": 245,
            "stamp": "ĐÊM TRƯỚC NGÀY KÝ",
            "start": r2(s00_s + 0.85),
            "end": r2(s00_e - 0.30),
        },
        {
            "sender": "BÀI ĐĂNG ẨN DANH",
            "text": "Chưa ghi tên quán · Vài lượt xem",
            "side": "left",
            "y": 215,
            "stamp": "TỐI TRƯỚC NGÀY KÝ",
            "start": r2(s03_s + 0.70),
            "end": r2(s03_s + 5.20),
        },
        {
            "sender": "CHUYỂN KHOẢN: -20.000.000đ",
            "text": "15 phút sau: Nội dung không còn tồn tại.",
            "side": "right",
            "y": 215,
            "stamp": "NHƯỢNG BỘ LẦN ĐẦU",
            "start": r2(s07_gone_at + 0.15),
            "end": r2(s07_e - 0.35),
        },
    ]

    notifications = [
        {
            "title": "16:30 · CHỐT CHỨNG CỨ HỢP PHÁP",
            "text": "Đã lập VI BẰNG & nộp đơn trình báo công an",
            "y": 96,
            "stamp": "16:30",
            "style": "safe",
            "start": r2(s10_police_at + 0.15),
            "end": r2(s10_e - 0.25),
        },
        {
            "title": "22:15 ĐÊM QUA",
            "text": "Tin nhắn mới từ số ẩn danh",
            "y": 110,
            "stamp": "ĐÊM QUA",
            "style": "neutral",
            "start": r2(s15_s + 0.30),
            "end": r2(s15_stamp_at - 0.08),
        },
        {
            "title": "VI BẰNG & TIẾP NHẬN TIN BÁO",
            "text": "Đã chốt nguyên hiện trạng từ 16:30 HÔM QUA",
            "y": 110,
            "stamp": "HẾT ĐƯỜNG CHỐI",
            "style": "danger",
            "start": r2(s15_stamp_at + 0.15),
            "end": r2(s15_e - 0.15),
        },
    ]

    chapters = [
        {"kicker": "HỒI 1", "title": "Hợp đồng 300 khách & Bài đăng ẩn danh sát giờ ký", "start": s02_s, "end": r2(s02_s + 3.2)},
        {"kicker": "HỒI 2", "title": "Dịch vụ xử lý truyền thông & Khoản tiền đầu tiên", "start": s05_s, "end": r2(s05_s + 3.2)},
        {"kicker": "HỒI 3", "title": "Trang mới, ảnh mới & Cái giá gấp ba", "start": s08_s, "end": r2(s08_s + 3.2)},
        {"kicker": "HỒI 4", "title": "Ba người biết, lập vi bằng & Nước cờ 21 giờ 50", "start": s09_s, "end": r2(s09_s + 3.2)},
        {"kicker": "HỒI 5", "title": "Bài xóa lúc nửa đêm & Người biết quá nhiều", "start": s12_s, "end": r2(s12_s + 3.2)},
    ]

    yt_chapters = "\n".join([
        "0:00 Mở màn – Hai chục triệu cho êm & Tấm ảnh hồi sáng",
        f"{fmt_mmss(s02_s)} Hồi 1 – Hợp đồng 300 khách & Bài đăng ẩn danh sát giờ ký",
        f"{fmt_mmss(s05_s)} Hồi 2 – Dịch vụ xử lý truyền thông, cuộc gọi đối tác & Khoản tiền đầu tiên",
        f"{fmt_mmss(s08_s)} Hồi 3 – Bốn ngày sau: Trang mới, ảnh mới & Giá gấp ba (60 triệu)",
        f"{fmt_mmss(s09_s)} Hồi 4 – Ba người biết, lập vi bằng 16:30 & Nước cờ 21 giờ 50",
        f"{fmt_mmss(s12_s)} Hồi 5 – Bài xóa lúc nửa đêm & Thẻ NHỚ KỸ",
        f"{fmt_mmss(s14_s)} Kết mở – Người biết quá nhiều (22:15 đêm qua)",
    ])

    ep = {
        "episode_id": "EP11",
        "slug": "NguoiBietQuaNhieu",
        "title": "Người Biết Quá Nhiều: Chi 20 triệu gỡ bài bôi nhọ, 4 ngày sau bị đòi 60 triệu & Cú lật cờ vi bằng",
        "version": "v2-level3-real-tts-staging" if has_real_tts else "v2-level3-draft",
        "scam_family": "VAR-EXT-01",
        "motion_upgrade": "level3",
        "duration_sec": total_dur,
        "branding": {
            "series_name": "TÈO CẢNH GIÁC · HỒ SƠ CHUYÊN SÂU",
        },
        "hook": {
            "kicker": "BÔI NHỌ VÒI TIỀN GỠ BÀI",
            "title": "Mới chi 20 triệu cho êm... sao tụi nó lại có ảnh sáng nay?!",
            "start": 0.45,
            "end": r2(min(5.20, s00_e - 0.30)),
        },
        "chapters": chapters,
        "scenes": scenes,
        "dialogue": dialogue,
        "chat_bubbles": chat_bubbles,
        "notifications": notifications,
        "callouts": [],
        "red_flags": {
            "start": s13_s,
            "end": s13_e,
            "stagger_sec": 0.40,
            "title": "NHỚ KỸ",
            "items": [
                "Bài bôi nhọ ẩn danh cài chi tiết nội bộ: dùng ảnh góc khuất hoặc lịch làm việc thật để tạo cảm giác nắm thóp sát giờ quan trọng",
                "Đội lốt dịch vụ xử lý truyền thông chào gỡ bài: nói chuyện lịch sự, ra mức phí đầu vừa tầm để dụ chủ quán tặc lưỡi xuống tiền",
                "Trả lần đầu sẽ mở cửa cho lần hai nâng giá: chuyển tiền một lần là xác nhận dễ sợ — chúng lập trang mới đòi gấp nhiều lần",
                "Rò rỉ thông tin từ chính bên trong: khi người ngoài biết rõ lịch ký hợp đồng hay có ảnh khu vực hạn chế, cần rà soát lỗ hổng nội bộ",
            ],
            "action": "Không tự nhắn tin nhận vơ và không chuyển tiền gỡ bài; lưu nguyên đường dẫn, ID trang, tin nhắn, sao kê — lập vi bằng giữ hiện trạng rồi trình báo cơ quan công an!",
        },
        "disclaimer": {
            "start": s17_s,
            "end": s17_e,
            "header": "LƯU Ý",
            "lines": [
                "Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng.",
                "Nhân vật, tên gọi, số điện thoại, tài khoản và số liệu đều là hư cấu.",
            ],
        },
        "audio": {
            "duck_ambience_db": -6.5,
            "ambience": [
                {"preset": "night_room", "start": s00_s, "end": s01_s, "gain_db": -9.5},
                {"preset": "rain", "start": s01_s, "end": s02_s, "gain_db": -8.0},
                {"preset": "crowd", "start": s02_s, "end": s03_s, "gain_db": -12.0},
                {"preset": "room_tone", "start": s03_s, "end": s05_s, "gain_db": -10.5},
                {"preset": "night_room", "start": s05_s, "end": s08_s, "gain_db": -9.5},
                {"preset": "crowd", "start": s08_s, "end": s09_s, "gain_db": -12.0},
                {"preset": "office", "start": s09_s, "end": s10_s, "gain_db": -11.0},
                {"preset": "street", "start": s10_s, "end": s11_s, "gain_db": -11.5},
                {"preset": "night_room", "start": s11_s, "end": s12_s, "gain_db": -9.5},
                {"preset": "room_tone", "start": s12_s, "end": s14_s, "gain_db": -11.0},
                {"preset": "crowd", "start": s14_s, "end": s15_s, "gain_db": -12.5},
                {"preset": "night_room", "start": s15_s, "end": s16_s, "gain_db": -9.5},
                {"preset": "room_tone", "start": s17_s, "end": s17_e, "gain_db": -15.0},
            ],
            "foley": [
                {"preset": "phone_ring", "at": r2(s00_s + 0.15), "dur": 1.15, "gain_db": -2.0},
                {"preset": "notification", "at": r2(s00_s + 0.85), "dur": 0.65, "gain_db": -1.5},
                {"preset": "impact", "at": s01_impact_at, "dur": 1.20, "gain_db": 0.2},
                {"preset": "counter_tick", "at": r2(s01_s + 0.45), "dur": 1.80, "gain_db": -2.5},
                {"preset": "chapter_sting", "at": r2(s02_s + 0.05), "dur": 1.30, "gain_db": -3.0},
                {"preset": "notification", "at": r2(s03_s + 0.55), "dur": 0.60, "gain_db": -2.0},
                {"preset": "low_accent", "at": r2(s03_s + 0.85), "dur": 0.80, "gain_db": -1.5},
                {"preset": "low_accent", "at": s04_reveal_at, "dur": 0.90, "gain_db": -0.8},
                {"preset": "phone_vibrate", "at": r2(s05_s + 0.15), "dur": 0.80, "gain_db": -1.5},
                {"preset": "click", "at": r2(s05_s + 0.82), "dur": 0.18, "gain_db": 0.2},
                {"preset": "call_end", "at": r2(s05_e - 0.55), "dur": 0.90, "gain_db": -1.0},
                {"preset": "phone_ring", "at": r2(s06_s + 0.12), "dur": 0.95, "gain_db": -1.8},
                {"preset": "heartbeat", "at": r2(s06_s + 1.20), "dur": r2(max(2.5, s06_e - s06_s - 1.6)), "gain_db": -2.5},
                {"preset": "click", "at": s07_click_at, "dur": 0.20, "gain_db": 0.5},
                {"preset": "bank_ting", "at": r2(s07_click_at + 0.15), "dur": 1.15, "gain_db": 0.2},
                {"preset": "notification", "at": s07_gone_at, "dur": 0.65, "gain_db": -1.5},
                {"preset": "phone_vibrate", "at": r2(s08_s + 0.18), "dur": 0.85, "gain_db": -1.2},
                {"preset": "counter_tick", "at": r2(lb("l20_admin_p")[0] + 1.4), "dur": 1.85, "gain_db": -2.5},
                {"preset": "low_accent", "at": s08_pulse_at, "dur": 0.90, "gain_db": -0.5},
                {"preset": "call_end", "at": r2(lb("l20_admin_p")[1] + 0.08), "dur": 0.85, "gain_db": -1.2},
                {"preset": "keyboard", "at": r2(s09_s + 0.18), "dur": 0.85, "gain_db": -2.0},
                {"preset": "marker_draw", "at": s09_hl_at, "dur": 0.48, "gain_db": 0.6},
                {"preset": "marker_draw", "at": s09_circle_at, "dur": 0.50, "gain_db": 0.8},
                {"preset": "low_accent", "at": r2(s09_circle_at + 0.30), "dur": 0.85, "gain_db": -0.6},
                {"preset": "chapter_sting", "at": r2(s10_s + 0.08), "dur": 1.25, "gain_db": -3.0},
                {"preset": "click", "at": s10_police_at, "dur": 0.22, "gain_db": 0.5},
                {"preset": "notification", "at": r2(s10_police_at + 0.18), "dur": 0.60, "gain_db": -1.8},
                {"preset": "door_knock", "at": r2(s11_s + 0.12), "dur": 0.90, "gain_db": -2.5},
                {"preset": "low_accent", "at": s11_pause_at, "dur": 0.90, "gain_db": 0.5},
                {"preset": "low_accent", "at": r2(lb("l29_minh")[0] - 0.10), "dur": 0.75, "gain_db": -1.5},
                {"preset": "click", "at": s12_file_at, "dur": 0.22, "gain_db": 0.4},
                {"preset": "bank_ting", "at": r2(s13_s + 0.12), "dur": 1.10, "gain_db": -1.0},
                {"preset": "low_accent", "at": s14_gaze_at, "dur": 1.00, "gain_db": 0.3},
                {"preset": "notification", "at": r2(s15_s + 0.30), "dur": 0.55, "gain_db": -1.8},
                {"preset": "low_accent", "at": s15_admin_at, "dur": 0.70, "gain_db": -1.5},
                {"preset": "click", "at": r2(s15_stamp_at - 0.10), "dur": 0.20, "gain_db": 0.4},
                {"preset": "impact", "at": s15_stamp_at, "dur": 1.40, "gain_db": 0.8},
            ],
            "bgm": [
                {"preset": "suspense_pulse", "start": s00_s, "end": s01_s, "gain_db": -1.8},
                {"preset": "warm_outro", "start": s02_s, "end": s03_s, "gain_db": -2.4},
                {"preset": "investigative_story", "start": s03_s, "end": s05_s, "gain_db": -2.0},
                {"preset": "tension_drone", "start": s05_s, "end": s08_s, "gain_db": -1.6},
                {"preset": "suspense_pulse", "start": s08_s, "end": s09_s, "gain_db": -1.5},
                {"preset": "investigative_story", "start": s09_s, "end": s12_s, "gain_db": -1.8},
                {"preset": "warm_outro", "start": s12_s, "end": s14_s, "gain_db": -1.6},
                {"preset": "tension_drone", "start": s14_s, "end": s16_s, "gain_db": -1.4},
            ],
            "duck_extra": [],
        },
        "forbidden_terms": [],
        "publish": {
            "titles": [
                "Người Biết Quá Nhiều: Chi 20 triệu gỡ bài, 4 ngày sau bị đòi 60 triệu | Tèo Cảnh Giác",
                "Mới chi 20 triệu cho êm, 4 ngày sau tụi nó lại có ảnh chụp ngay trong quán hồi sáng!",
                "Gặp bài bôi nhọ vòi tiền gỡ bài: Đừng chuyển tiền, hãy lập vi bằng trước khi chúng xóa dấu vết!",
            ],
            "description": (
                "🎬 ĐÂY LÀ PHIM HOẠT HÌNH DỰNG LẠI TÌNH HUỐNG ĐỂ CẢNH BÁO · 🤖 Hình ảnh và âm thanh được hỗ trợ sản xuất bởi công cụ AI.\n\n"
                "Đêm trước ngày ký hợp đồng tiệc 300 khách, chủ nhà hàng bất ngờ nhận được bài đăng ẩn danh kèm tấm ảnh chụp lén góc khuất kho bếp "
                "cùng cuộc gọi tự xưng 'dịch vụ hỗ trợ xử lý truyền thông' đòi 20 triệu để gỡ sạch bài trong đêm. "
                "Tưởng bỏ tiền một lần cho êm chuyện, nào ngờ chỉ bốn ngày sau một trang ẩn danh hoàn toàn mới lại tung ảnh khu nhập hàng sáng nay "
                "và đẩy mức đòi lên 60 triệu...\n\n"
                "Từ ba chi tiết tưởng chừng vụn vặt, anh nhận ra lỗ hổng không chỉ nằm ở bên ngoài — và chọn cách xử lý hoàn toàn đúng luật "
                "bằng việc lập vi bằng giữ hiện trạng, trình báo cơ quan công an trước khi tung ra nước cờ lúc 21 giờ 50 tối.\n\n"
                f"⏱️ MỐC THỜI GIAN:\n{yt_chapters}\n\n"
                "Lưu ý: Tình huống trong phim được dựng lại nhằm mục đích cảnh báo cộng đồng. Nhân vật, tên gọi, số điện thoại, tài khoản và số liệu đều là hư cấu."
            ),
            "pinned_comment": (
                "📌 Chủ quán, hộ kinh doanh và anh chị làm dịch vụ nhớ lưu lại video này để phòng thân nhé! "
                "Bị bôi nhọ vòi tiền gỡ bài: càng trả lần đầu càng bị nâng giá lần sau. "
                "Không tự nhắn tin nhận vơ và tuyệt đối không chuyển tiền — hãy lưu nguyên đường dẫn, ID trang, tin nhắn, sao kê, "
                "lập vi bằng giữ hiện trạng trước khi đối phương xóa dấu vết rồi trình báo cơ quan công an, đồng thời rà soát lỗ hổng thông tin nội bộ! "
                "(Lưu ý: không bình luận tên cá nhân, tên quán, SĐT hay STK thật bên dưới nhé.)"
            ),
            "hashtags": ["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo", "#vạnchuyện"],
            "tags": [
                "bôi nhọ vòi tiền gỡ bài",
                "dịch vụ xử lý truyền thông giả",
                "lập vi bằng giữ chứng cứ",
                "rò rỉ thông tin nội bộ",
                "người biết quá nhiều",
                "tèo cảnh giác",
                "vạn chuyện",
                "cảnh giác lừa đảo",
            ],
            "category": "Education (Giáo dục)",
            "playlist": "Tèo Cảnh Giác – Hồ Sơ Chuyên Sâu 16:9",
            "thumbnail_sec": r2(s01_s + 3.4),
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
