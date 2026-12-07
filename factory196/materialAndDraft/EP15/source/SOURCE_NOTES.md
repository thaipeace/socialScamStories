# GHI CHÚ NGUỒN CẢM HỨNG & AN TOÀN BIÊN TẬP NỘI BỘ – EP15 (`DungMatConTrenMay`)

> Tài liệu nội bộ phục vụ lưu vết thẩm định (`CLEARANCE.md` mục 9), **không công bố nguyên văn** lên video, mô tả hay bình luận.

## 1. Chất liệu thực tế truyền cảm hứng (đã khử định danh & hư cấu hóa 100%)
- **Nguồn tham khảo nội bộ:** Video cảnh báo cộng đồng về một trường hợp người mẹ lớn tuổi (mới tập sử dụng mạng xã hội) bị lừa gần 200 triệu đồng từ chính tài khoản nhắn tin bị chiếm quyền của con gái (`~/Downloads/me-con-dao-lua.mp4`).
- **5 cơ chế thực tế cốt lõi rút ra từ vụ việc:**
  1. **Ảo giác "Đúng khung chat cũ = Đúng con":** Người lớn tuổi mới dùng mạng xã hội không phân tách khái niệm *tài khoản* với *con người thật*; thấy đúng ảnh đại diện, đúng tên, nhắn nối ngay dưới cuộc trò chuyện mẹ con hôm trước nên mặc định tin 100%.
  2. **Đòn khóa miệng xác minh bằng tâm lý "sợ làm phiền con đang làm việc":** Nạn nhân đã chủ động bấm gọi video ngay trong ứng dụng nhắn tin nhưng bị bỏ lỡ; lập tức bên kia nhắn cớ cực đời thường (*"Mẹ nhắn tin đi, con đang làm việc ở phòng kế toán"*) — đánh thẳng vào phản xạ tế nhị của cha mẹ Việt sợ gọi điện làm con bị sếp rầy, tự bỏ ý định gọi số điện thoại thường.
  3. **Đọc lén lịch sử chat lấy chi tiết thật & hợp thức hóa tên tài khoản người lạ:** Nhắc đúng tên đồng nghiệp/môi trường làm việc lấy từ lịch sử trò chuyện (*"để con nhắn qua [tên đồng nghiệp] báo một tiếng"*), vừa củng cố niềm tin tuyệt đối, vừa gỡ luôn chốt chặn khi giao dịch viên ngân hàng hỏi về tên chủ tài khoản nhận không phải tên con gái.
  4. **Chuyển tiền nhiều đợt tại quầy ngân hàng + tự cô lập giữ thể diện cho con:** Không hề cài ứng dụng ngân hàng hay chia sẻ màn hình, nhưng vì cớ *"đóng bù/đóng phạt kẻo gặp rắc rối ở chỗ làm"* kết hợp áp lực cảm giác áy náy (*"Mẹ đang bận à, sao con nhắn không thấy trả lời"*), người mẹ tự cầm sổ ra quầy ngân hàng chuyển nhiều đợt cho tới khi cạn sạch tiền; chỉ khi bị ép đi cầm cố tài sản phải hỏi mượn người thân thì bức tường cô lập mới vỡ.
  5. **Lỗ hổng bấm "Gọi lại" ngay trong khung chat bị chiếm quyền & nguồn cơn mất nick:** Gọi ngay trong ứng dụng nhắn tin thực chất là gọi cho kẻ đang giữ tài khoản (có thể tắt máy viện cớ hoặc phát hình/giọng ghép); nguồn cơn mất tài khoản thường đến từ việc người thân/con cái bấm đường dẫn "bình chọn" lạ hoặc nhập xác nhận ngoài ứng dụng.

## 2. Nguyên tắc chuyển hóa & rào chắn pháp lý (`HRN-LEGAL-SCAM-V1`)
- **Khử định danh tuyệt đối (`L1`, `L2`):** Xóa bỏ 100% tên người thật, tên tài khoản thật, tên đồng nghiệp thật, hình ảnh/tên cán bộ cảnh báo trong clip gốc và con số vụ án thật (hư cấu hóa thành `180 triệu` chia 3 đợt `30tr → 60tr → 90tr`, đồng thời né trùng mốc `200 triệu` của `factory196/EP07`).
- **Tách biệt sạch khỏi các tập đã phát hành:**
  - Khác `factory619/EP03` (số lạ gọi báo con nhỏ cấp cứu 1 lần).
  - Khác `factory619/EP13`, `EP16` (đứng ở góc người bị mất nick).
  - Khác `factory619/EP19` (cha mẹ >60 bị lừa thao tác công nghệ & chia sẻ màn hình; tập này khai thác nghịch lý **không dùng app ngân hàng, tự ra quầy chuyển tiền vẫn dính**).
  - Khác `factory196/EP08` (quan hệ sếp–nhân viên + bẫy chuyển tiền tam giác).
- **Tôn trọng nạn nhân (`L5`):** Khắc họa sâu tình mẫu tử ấm áp, nỗi lo của người mẹ và sự ân hận của người con; tuyệt đối không chê bai người lớn tuổi "cả tin/không biết xài điện thoại", không bi lụy sến sẩm.
- **Không dạy lừa (`L3`) & Sạch thuật toán (`L4`):** Không hướng dẫn cách chiếm tài khoản hay dựng link bình chọn; không nêu tên mạng xã hội, ứng dụng nhắn tin hay ngân hàng thật (`policy_wordlists.json` = 0 hard block, 0 soft warn).
