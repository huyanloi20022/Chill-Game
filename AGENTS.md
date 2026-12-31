# Happy Game · Một cảnh câu cá

Bắt đầu ở [mục lục tham chiếu](Tham-chieu/README.md). Dùng bản hiện hành ghi ở đầu mục lục và TIEN-DO.md. Khi tạo hoặc sửa, ghi từng đợt vào một file riêng theo [mẫu](Tham-chieu/Mau-moc.md). Chỉ chuyển sang đã chốt khi chủ dự án duyệt. Giữ lịch sử và ghi rõ phần bị thay thế.

Đọc [phạm vi cảnh](Quy-trinh-Happy-Game.md) trước khi làm việc. Dựng và phối tài nguyên 3D toàn hồ, kể cả bờ xa, để quan sát 360° và mở rộng tương tác về sau. Ban đầu chỉ cho tương tác ở tiền cảnh. Quyết định này thay giới hạn hậu cảnh trong ảnh khoanh cũ. Tài liệu đảo nông trại trong ArtSource/Concepts/Luu-tru-dao-cu và concept đảo cũ đã hết hiệu lực.

Chỉ làm việc trong Blender. Đọc [chuẩn mỹ thuật](Phong-cach-Happy-Game.md) và xem [ảnh gốc](ArtSource/Concepts/HappyGame_Style_Master.png) trước khi chỉnh hình ảnh. Giữ camera Master và hai camera TPS để kiểm tra bố cục và tầm nhìn ven hồ.

## Kiểm tra sau mỗi lần chỉnh cảnh

Sau mỗi lượt điều chỉnh hoặc thêm asset hay texture, quét lại cảnh và đánh giá kết quả trước khi chốt. Kiểm tra tiếp xúc với địa hình, đá nổi hoặc bị chôn, lối đi, tệp vật liệu, mật độ hình học và các vùng chuyển tiếp. Xem lại toàn cảnh theo ảnh mẫu, xoay 360° và kiểm tra góc TPS. Ghi rõ lỗi còn lại, phần chưa kiểm chứng và quét lại sau khi sửa.

## Kiểm tra lưng và chân vách

Sau mỗi thay đổi địa hình hoặc asset, chạy Blender nền với bản lưu mới nhất và --python-exit-code 1 -P ArtSource/Blender/audit_hidden.py. Xem Contact_test.csv, Contact_Master, West, East, 360, reverse và side trong ArtSource/Previews. Kiểm tra mép lưới hở trên đất, khe xuyên sáng, vách mỏng, chân đá hẫng và camera lọt trong vật thể. Dời góc bị chắn để kiểm tra lại. Phép đo theo tên rock_ và rock_face, lưới hiện tại và mesh gốc của đá. Khi thêm loại asset mới cần cập nhật bộ chọn và kiểm tra phần tiếp đất đúng loại. Chạy riêng ở chế độ nền vì script thay đổi camera tạm thời.

## Quy tắc sử dụng asset

- Chỉ tự dựng khung cảnh và địa hình. Được tạo vùng phân bố, bản đồ mật độ, vùng loại trừ và quy tắc rải asset bằng Geometry Nodes hoặc script.
- Chỉ rải các asset có sẵn do chủ dự án cung cấp hoặc duyệt. Không tự tạo asset, kể cả mẫu tạm, mẫu thay thế hoặc hình học tạo bằng code.
- Nếu thiếu asset, chỉ đánh dấu vị trí dự kiến và báo chủ dự án. Không dùng lại các mẫu cỏ lá dài, cói và cỏ nến tự dựng trước đây cho các lượt rải mới.
Bộ 02 | Marsh đời đầu đã xóa khỏi bản hiện hành. Không nhập lại. Giữ các mẫu V4 đã được duyệt và bố cục ở [mốc 14](Tham-chieu/14-Bai-nen.md).
