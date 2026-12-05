# Tích hợp Workspace `socialScamStories` — Tèo Cảnh Giác

Tài liệu này giúp kết nối trực tiếp skill tối ưu Thumbnail, Tiêu đề & Mô tả YouTube với kiến trúc sản xuất hiện có của dự án.

## 1. Nguồn dữ liệu cần đọc trước khi phân tích một tập

Khi người dùng nêu mã tập (ví dụ `factory196/EP13` hoặc `factory619/EP21`), đọc trực tiếp các file thật của tập thay vì suy đoán:

- **Kịch bản & lời thoại:** `factory<196|619>/materialAndDraft/<EP>/script/` và `episode.json`
- **Metadata hiện tại:** khóa `"publish"` trong `materialAndDraft/<EP>/episode.json` (và bản đã xuất nếu có tại `production/<EP>/youtube_upload/`)
- **Tạo hình & bối cảnh đồng bộ:**
  - `materialAndDraft/<EP>/IMAGE_PROMPTS.md` và các ảnh đã dựng trong `materialAndDraft/<EP>/assets/`
  - `00_HARNESS_GUIDELINES/CAST_AND_VISUAL_STYLE.md` (phong cách nền: `clean-line semi-realistic cinematic 2D anime illustration`, bảng ngoại hình nhân vật định kỳ và danh sách negative safety bắt buộc)
- **Rào chắn pháp lý & bộ từ cấm tự động ở Gate 5:**
  - `00_HARNESS_GUIDELINES/CONTENT_LEGAL_SAFETY_HARNESS.md`
  - `00_HARNESS_GUIDELINES/policy_wordlists.json` (`identity_hard_block`, `identity_soft_warn`, `asr_ocr_hard_block`, `asr_ocr_soft_warn`)

## 2. Cách `03_ENGINE/gate6_package.py` xử lý Metadata (`episode.json -> publish`)

Cấu trúc khối `"publish"` trong `episode.json`:

```json
{
  "publish": {
    "titles": [
      "Tiêu đề chính (lưu dòng 1 của 1_TITLE.txt)",
      "Tiêu đề A/B test 2",
      "Tiêu đề A/B test 3"
    ],
    "description": "Nội dung mô tả (KHÔNG lặp nhãn hư cấu/AI và hashtags cuối)",
    "pinned_comment": "Bình luận ghim...",
    "hashtags": ["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo"],
    "tags": ["từ khóa 1", "từ khóa 2"],
    "category": "Education (Giáo dục)",
    "playlist": "Tèo Cảnh Giác – Hồ Sơ Chuyên Sâu 16:9",
    "thumbnail_sec": 134.21
  }
}
```

### Lưu ý kỹ thuật quan trọng để tránh lỗi lặp / lệch chuẩn

1. **Không lặp nhãn hư cấu & nhãn AI trong `publish.description`:**
   `gate6_package.py` tự động nối vào cuối `2_DESCRIPTION.txt`:
   - `🎬 ĐÂY LÀ PHIM HOẠT HÌNH DỰNG LẠI TÌNH HUỐNG ĐỂ CẢNH BÁO` + dòng giải thích hư cấu
   - `🤖 Hình ảnh và âm thanh được hỗ trợ sản xuất bởi công cụ AI.`
   - Chuỗi hashtags (lấy tối đa 3 hashtag đầu tiên từ `publish.hashtags + channel_config.default_hashtags`)

   Vì vậy, khi viết nội dung cho `publish.description`:
   - **Bắt đầu ngay bằng 2 dòng hook nội dung + từ khóa tự nhiên**, KHÔNG đặt dòng `🎬 ... 🤖 ...` lên đầu.
   - **Không chép lại** nhãn hư cấu, nhãn AI và hashtags vào cuối chuỗi `publish.description`.
   - Khai báo đúng 3 hashtags mục tiêu trong `publish.hashtags` (ví dụ `["#tèocảnhgiác", "#bóctrầnlừađảo", "#cảnhgiáclừađảo"]`) để tránh bị chèn hashtag mặc định cũ ngoài ý muốn.

2. **Khác biệt giữa hai nhà máy:**

| Tiêu chí | `factory196` (Phim dài 16:9, ≥ 240s) | `factory619` (Shorts 9:16, ~55–70s) |
| :--- | :--- | :--- |
| **Thumbnail chính** | Bắt buộc thiết kế thumbnail ngang `1280 × 720 px` riêng có chiến lược CTR (không chỉ cắt khung hình ngẫu nhiên ở `thumbnail_sec`) | Khung bìa 9:16 (hoặc chọn frame mở đầu rõ điểm nhìn, tránh UI Shorts ở đáy & cạnh phải); nếu cross-post 16:9 mới cần bản ngang |
| **Tiêu đề** | Gọn 55–75 ký tự (tối đa 100), không nhồi hashtag | Gọn, đánh thẳng nút tò mò trong ~50–65 ký tự, tối đa 1–2 hashtag ngắn cuối tiêu đề nếu cần (`#shorts #tèocảnhgiác`) |
| **Mô tả (Description)** | Đủ 2 dòng hook + bối cảnh ngắn + điểm cảnh giác + `⏱️ MỐC THỜI GIAN:` (khớp timeline WAV thật sau Gate 2/4) | Ngắn gọn hơn: 2 dòng hook + 2–3 gạch đầu dòng cảnh giác cốt lõi (không cần Chapters) |

3. **Lưu ý về ảnh Thumbnail so với Gate 6 hiện tại:**
   - Hiện tại `gate6_package.py` trích 1 frame tĩnh từ video MP4 tại `thumbnail_sec` để tạo `<EP>_Thumbnail_16x9.jpg` và `<EP>_Thumbnail_9x16.jpg`.
   - Với các tập cần tối ưu CTR theo skill này, thiết kế bộ ảnh thumbnail tùy chỉnh riêng (sinh ảnh nền không chữ khớp phong cách tập phim → ghép chữ đúng chính tả, kiểm tra ở kích thước thu nhỏ trên điện thoại) rồi dùng file thiết kế đó tải lên trực tiếp ở bước Upload / Test & Compare trên YouTube Studio.
