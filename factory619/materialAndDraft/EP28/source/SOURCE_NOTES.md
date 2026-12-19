# HỒ SƠ CHUYỂN HÓA CHẤT LIỆU (SOURCE NOTES) – EP28 (`BayBuaAppTaiXe`)

## 1. Bối cảnh chất liệu đời thực (nội bộ — đã hư cấu hóa 100% khi lên kịch bản)
- **Thực trạng "bùa app / thả ghim ảo / độ máy" trong cộng đồng tài xế công nghệ tại Việt Nam:**
  - Do áp lực cạnh tranh cuốc xe, chi phí xăng xe/trả góp và tình trạng nắng nóng ế đơn, một bộ phận tài xế tìm đến các điểm "độ máy", mua ứng dụng ngoài kho hoặc cài phần mềm giả lập vị trí (chấm tọa độ sân bay/điểm nóng) và tự động bắt đơn (cần cấp quyền Trợ năng/đọc màn hình).
  - **Cơ chế tâm lý & kỹ thuật khác biệt so với lừa gọi điện thông thường:** Tài xế công nghệ vốn rất cảnh giác với cuộc gọi/SMS lạ đòi cài file ngoài kho, nhưng lại **tự nguyện bỏ qua cảnh báo đỏ của hệ điều hành và trả phí 500k–2 triệu** khi tin rằng "bản độ phải bật quyền đọc màn hình mới tự chớp cuốc được".
- **Rủi ro 4 phía có thật đã ghi nhận tại Việt Nam:**
  1. **Mất nghề vĩnh viễn:** Các nền tảng công nghệ áp dụng chính sách không khoan nhượng, quét thiết bị can thiệp và tọa độ bất thường -> khóa tài khoản vĩnh viễn theo CCCD, khóa thiết bị và treo/thu hồi quyền lợi vi phạm.
  2. **Bẫy kép "Cò mở khóa tài khoản nội bộ":** Ngay khi bị khóa tài khoản, tài xế hoảng loạn vì mất kế sinh nhai và áp lực tiền góp xe -> tiếp tục bị lừa 2–5 triệu bởi các tài khoản ảo rao nhận "lo hồ sơ nội bộ mở khóa trong ngày".
  3. **Rủi ro mã độc núp bóng bản độ:** File ngoài kho hoặc quá trình đưa máy cho thợ không rõ nguồn gốc can thiệp + bật quyền Trợ năng/đọc màn hình có thể bị lợi dụng đọc trộm thông tin ví, tài khoản ngân hàng hoặc chiếm tài khoản chạy xe.
  4. **Rủi ro pháp lý hình sự:** Thực tế tại Việt Nam năm 2025–2026, Cơ quan CSĐT Công an TP. Hà Nội đã khởi tố các vụ việc can thiệp mã nguồn ứng dụng điều phối gọi xe (theo khoản 1 Điều 289 BLHS về tội *Xâm nhập trái phép vào mạng máy tính, mạng viễn thông hoặc phương tiện điện tử của người khác*) và các đường dây mua bán thiết bị điện tử phá cảm biến giám sát xe dịch vụ.

## 2. Chuyển hóa hư cấu hóa cho `EP28` (`factory619`)
- Tuyệt đối không sử dụng tên hãng xe, tên sân bay, tên công cụ can thiệp, tên ngân hàng, tên mạng xã hội hay chi tiết cá nhân thật.
- Xây dựng tuyến đối đầu trực diện ngoài đời thực giữa **Hùng** (nam tài xế nóng tính, thực dụng) và **Chị Lan** (nữ tài xế kỳ cựu chạy 5 năm, thẳng tính, chạy chân chính) để tạo xung đột ngay giây đầu, loại bỏ hoàn toàn cảnh gọi điện giả danh, và kết bằng bài học ứng phó cụ thể (tắt mạng → máy sạch khóa thẻ → đặt lại gốc máy).
