---
name: happy-game-lake
description: Tiếp tục cảnh câu cá Happy Game trong Blender, phối vật liệu và kiểm tra toàn cảnh, tám hướng, camera TPS sau mỗi lượt chỉnh.
---

Đọc AGENTS.md, Quy-trinh-Happy-Game.md, Phong-cach-Happy-Game.md và TIEN-DO.md ở gốc dự án. Dùng ảnh Style Master và Fishing Scope trong ArtSource/Concepts. Tra Tham-chieu/README.md và mở bản hiện hành được ghi ở đầu mục lục. Đọc mốc liên quan và dùng Tham-chieu/Mau-moc.md cho từng đợt tạo hoặc sửa. Xem trạng thái chưa lưu và lưu bản sao trước khi chỉnh. Không chạy lại chuỗi Python tạo cảnh cũ vì một số script ghi đè tệp hoặc cần checkpoint cục bộ.

Giữ mực nước Z = 0, đơn vị mét, gò khép sau lưng, khoảng nước trước cần và hai lối lên cầu. Khi sửa đá, kiểm tra cả đường viền nhìn ngang, độ nhọn, khe lưng, tiếp xúc đất, cao độ lớp ẩm và hướng phủ rêu. Dùng bản sao mesh riêng khi chỉnh hình một khối đang chia sẻ dữ liệu. Giữ đường dẫn ảnh tương đối và bản gốc 4K.

Sau mỗi thay đổi, chạy audit_exact.py trên bản đã lưu bằng Blender nền, dựng góc Master, hai TPS và audit_banks.py theo README. Kiểm tra kết quả bằng mắt với ảnh mẫu. AIR, BURIED và WALK cần điều tra nếu khác 0 hoặc danh sách rỗng. EDGE báo đá ven nước, xem từng vị trí liên quan. Bộ đo hiện dựa trên lưới 321 × 490 bước 0,2 m và tiền tố rock_. Nếu đổi topology, tỷ lệ, tên hoặc thêm loại asset khác thì cập nhật kiểm tra tương ứng. Đánh giá riêng cây xuyên đá, cỏ chắn lối và tầm nhìn phao khi thêm thực vật. Sửa lỗi rồi quét lại. Ghi số đo, ảnh và phần chưa kiểm chứng trong Blender vào TIEN-DO.md.
