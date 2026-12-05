# Ví dụ áp dụng mẫu: Video vay 8,6 triệu thành nợ 91 triệu

> **Dữ liệu đầu vào giả định minh họa kỹ năng:** Video kể về một người mẹ vay tiền, thực nhận 8,6 triệu đồng và sau đó bị đòi 91 triệu đồng. Người con trai đối diện với vấn đề nợ nần của mẹ.
>
> **Lưu ý kiểm chứng (đặc biệt với `factory196/EP27`):** Đây là ví dụ giả định để minh họa công thức đối lập con số. Riêng ở kịch bản gốc thực tế của `factory196/EP27`, số tiền chủ nợ Long đòi là **9,1 triệu đồng** (*"chín triệu mốt"* — không phải 91 triệu). Toàn bộ con số chỉ được dùng khi đã xác nhận có trong kịch bản thực tế; không tự thêm `"lãi 300%/năm"`, `"tín dụng đen"`, `"lật ngược thế cờ"` hay bất kỳ tình tiết nào kịch bản chưa nêu.

---

## Ba phương án thumbnail & tiêu đề

### Phương án 1: Chênh lệch tiền bạc *(Concept A — Đối lập)*

- **Góc tiếp cận:** Hai con số bất thường.
- **Bố cục:** Bên trái là người mẹ cầm giấy vay tiền. Bên phải là người con trai nhìn vào tờ giấy. Hai con số được đặt ở hai vùng hình ảnh đối lập, chừa khoảng sạch không che mặt và tránh góc dưới bên phải.
- **Chữ trên hình:**
  - `"VAY 8,6 TRIỆU"`
  - `"ĐÒI 91 TRIỆU?"`
- **Tiêu đề:** `Vay 8,6 Triệu Thành Nợ 91 Triệu: Chuyện Gì Đã Xảy Ra?`
- **Vì sao có thể hiệu quả:** Người xem nhận ra ngay mâu thuẫn giữa số tiền thực nhận và số tiền bị đòi, từ đó muốn biết nguyên nhân dẫn đến khoảng chênh lệch.
- **Điều kiện cần kiểm tra:** Xác nhận trong kịch bản đúng số thực nhận `8,6 triệu` và số bị đòi `91 triệu`.

### Phương án 2: Đối chất *(Concept B — Khoảnh khắc đối chất)*

- **Góc tiếp cận:** Xung đột giữa người con trai và chủ nợ.
- **Bố cục:** Hai người ngồi đối diện qua chiếc bàn. Giữa bàn là tờ giấy vay nợ mờ chữ (không giả giấy tờ pháp lý thật). Người con trai có ánh mắt kiên quyết nhưng không mang tính đe dọa.
- **Chữ trên hình:** `"TRẢ 91 TRIỆU?!"`
- **Tiêu đề:** `Vay 8,6 Triệu Bị Đòi 91 Triệu: Người Con Trai Đối Diện Chủ Nợ`
- **Vì sao có thể hiệu quả:** Tạo cảm giác một cuộc đối thoại căng thẳng sắp diễn ra, giữ lại câu hỏi về diễn biến tiếp theo.
- **Điều kiện cần kiểm tra:** Chỉ sử dụng nếu kịch bản **thực sự có cảnh người con trai ngồi đối diện trực tiếp với chủ nợ**.

### Phương án 3: Người mẹ và giấy nợ *(Concept C — Ba yếu tố trọng tâm)*

- **Góc tiếp cận:** Cảm xúc và hậu quả.
- **Bố cục:** Gương mặt người mẹ lo lắng tự nhiên (không khóc lóc cường điệu) ở bên trái, tờ giấy vay nợ ở bên phải. Hai yếu tố đủ lớn để nhận ra ngay trên màn hình điện thoại.
- **Chữ trên hình:**
  - `"8,6 TRIỆU"`
  - `"THÀNH 91 TRIỆU?"`
- **Tiêu đề:** `Ký Giấy 10 Triệu, Cầm Về 8,6 Triệu – Vì Sao Nợ Thành 91 Triệu?`
- **Vì sao có thể hiệu quả:** Kết hợp cảm xúc đời thường của nhân vật với mâu thuẫn tiền bạc cụ thể, tạo sự tò mò mà không cần nhồi quá nhiều thông tin.
- **Điều kiện cần kiểm tra:** Xác nhận kịch bản có đúng chi tiết `"ký giấy 10 triệu, cầm về 8,6 triệu"`.

---

## Ví dụ Mô tả video (Description) đi kèm

*(Bản dành cho `publish.description` trong `episode.json` — chưa lặp nhãn hư cấu/AI & hashtags cuối vì `gate6_package.py` tự động gắn)*:

```text
Cầm về 8,6 triệu đồng từ một khoản vay tưởng như giải quyết xong việc gấp, vì sao người mẹ lại bất ngờ bị đòi con số lên tới 91 triệu?

Trong tập phim cảnh giác này, người con trai phát hiện tờ giấy vay tiền của mẹ và buộc phải đối diện với khoản nợ phình to bất thường. Từ một quyết định ký giấy trong lúc cần tiền gấp, câu chuyện cho thấy những chi tiết dễ bị bỏ qua khi vay mượn ngoài kênh chính thống và cách gia đình cần bình tĩnh đối chiếu giấy tờ, giữ bằng chứng trước khi xử lý.

🔎 Điểm cần lưu ý khi xem:
- Luôn đọc kỹ số tiền ghi trên giấy so với số tiền thực nhận trước khi ký.
- Không giấu gia đình khi khoản vay bắt đầu phát sinh yêu cầu trả tiền bất thường.
- Giữ lại đầy đủ giấy tờ, tin nhắn, biên nhận giao dịch để đối chiếu hoặc trình báo cơ quan chức năng khi cần thiết.

⏱️ MỐC THỜI GIAN:
0:00 [CẦN ĐIỀN MỐC GIÂY KHỚP TIMELINE THỰC TẾ SAU GATE 2]

👉 Nếu thấy tình huống này hữu ích, bạn có thể gửi cho người thân cùng cảnh giác. Khi chia sẻ câu chuyện bên dưới bình luận, vui lòng không đăng tên thật, số điện thoại hay số tài khoản của bất kỳ cá nhân, tổ chức nào.
```

*(Nếu đăng trực tiếp thủ công trên YouTube Studio không qua Gate 6, thêm cuối mô tả:)*

```text
🎬 ĐÂY LÀ PHIM HOẠT HÌNH DỰNG LẠI TÌNH HUỐNG ĐỂ CẢNH BÁO
Nhân vật, tên gọi, số điện thoại, số tiền trong phim đều là hư cấu nhằm mục đích cảnh báo.

🤖 Hình ảnh và âm thanh được hỗ trợ sản xuất bởi công cụ AI.

#teocanhgiac #boctranluadao #canhgiacluadao
```

---

## Ví dụ Prompt tạo ảnh thumbnail (cho Phương án 1 — ảnh sạch không chữ)

- **Tỷ lệ & khung hình:** 16:9 horizontal YouTube thumbnail (`1280x720`), cinematic composition.
- **Phong cách hình ảnh:** `clean-line semi-realistic cinematic 2D anime illustration, crisp dark ink outlines, natural soft cel-shading, authentic everyday contemporary Vietnam home interior, grounded natural lighting` (đồng bộ với `CAST_AND_VISUAL_STYLE.md` và tạo hình đã khóa trong tập phim).
- **Nhân vật & vị trí:**
  - Bên trái khung hình (chiếm ~35% chiều rộng): Người mẹ Việt Nam ngoài 50 tuổi, tóc búi gọn, mặc đồ bộ lụa trầm giản dị, hai tay cầm một tờ giấy vay tiền nhàu nhẹ, ánh mắt lo âu kìm nén nhưng tự nhiên (không khóc lóc gào thét).
  - Bên phải khung hình (chiếm ~35% chiều rộng): Người con trai Việt Nam khoảng 30 tuổi, mặc áo thun/sơ mi thường ngày gọn gàng, hơi nghiêng người nhìn chằm chằm vào tờ giấy với vẻ bàng hoàng, nghiêm túc.
- **Điểm nhìn chính:** Sự kết nối ánh mắt căng thẳng giữa hai mẹ con và tờ giấy cầm trên tay ở trung cảnh thấp.
- **Ánh sáng & màu sắc:** Ánh sáng phòng khách Việt Nam hiện đại rõ nét, tương phản sáng tối tốt — nửa bên người mẹ ánh sáng đèn ấm dịu hơi trầm, nửa bên người con trai ánh sáng xanh lạnh sắc nét nhấn mạnh xung đột; không ám vàng toàn khung, không neon, da tự nhiên không bóng nhựa.
- **Vùng trống dành cho chữ:** Giữ phần nền phía trên bên trái và phía trên bên phải thoáng, ít chi tiết rối để nhà thiết kế ghép 2 cụm chữ ngắn tương phản sau; giữ sạch góc dưới bên phải tránh nhãn thời lượng YouTube.
- **Chi tiết cấm xuất hiện:** `no text, no numbers, no letters, no readable handwriting on paper, no logos, no real bank names, no stamps, no official seals, no watermark, no neon glow, no exaggerated crying face`.
