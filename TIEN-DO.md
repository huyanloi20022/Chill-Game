# Bàn giao cảnh hồ · 30/12/2026

**Điểm tiếp tục** — Giữ bản phối đất và đá hiện tại. Chưa thêm cầu gỗ trong Blender. Nếu tiếp tục phần môi trường, đề xuất thử các cụm cỏ thấp, lau sậy và dương xỉ ở chân đá, chừa bãi câu và khoảng nhìn phao. Chờ chỉ dẫn trước khi dựng cầu.

## Các mốc đã thực hiện

1. Dựng lưới địa hình trắng và camera toàn cảnh, TPS trái và phải. Căn theo [ảnh chuẩn](ArtSource/Concepts/HappyGame_Style_Master.png) và [giới hạn cảnh](ArtSource/Concepts/HappyGame_Fishing_Scope.png).
2. Chỉnh bờ, gò phải và gò sau bằng shape key. Đáy sâu khoảng 4,28 m dưới Z = 0. Thêm nước thử, gợn chạy theo frame, ánh sáng và phản chiếu.
3. Phối [Leafy Grass](https://polyhaven.com/a/leafy_grass), [Forest Sand 01](https://polyhaven.com/a/forrest_sand_01), [Mud Forest](https://polyhaven.com/a/mud_forest) trong ArtSource/Textures/PolyHaven.
4. Dựng vách và bờ với [Rock Face 02](https://polyhaven.com/a/rock_face_02), [Rock Face 01](https://polyhaven.com/a/rock_face_01), [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01) trong ArtSource/Models/PolyHaven. Giảm lưới đá từ 9.478.062 xuống 1.842.818 tam giác tính theo các đối tượng trong cảnh.
5. Bo mỏm nhọn rock_face_02.002, nâng đất phía sau, phối rêu ở mép tiếp xúc. Đã sửa một thềm bị lấp và quét lại. Giữ kết quả cuối ở file chính trong README.

## Lần kiểm tra cuối trong Blender

[Toàn cảnh](ArtSource/Previews/Seams_Master.png) · [8 hướng](ArtSource/Previews/Seams_360.png) · [TPS trái](ArtSource/Previews/Seams_West.png) · [TPS phải](ArtSource/Previews/Seams_East.png)

881 đối tượng đá. Không phát hiện đá nổi hoàn toàn, đá bị chôn hoàn toàn, file ảnh thiếu hoặc đá cao trên 10 cm trong ô đi thử. Đá sát mép nước còn cần xem khi đặt cầu. Độ dốc lớn nhất khoảng 59,8° ở vách. Vài cạnh đá còn rõ khi nhìn gần. Chưa kiểm tra va chạm, FPS, phao hoặc cơ chế câu trong game.

## Phần còn lại

Cỏ 3D, lau sậy, cây, thác trái, hậu cảnh khóa theo ảnh, thuyền, hai cầu và thử nhân vật, cần, phao trong UE5. Giữ cơ chế theo [phạm vi](Quy-trinh-Happy-Game.md) và [chuẩn mỹ thuật](Phong-cach-Happy-Game.md). Không mở rộng hồ hay thêm hoạt động.

Bản lưu cục bộ trung gian, ZIP ngoài thư mục [sáu bộ gốc](ArtSource/Originals/PolyHaven), môi trường test và concept đảo cũ không thuộc bản Git. Dùng file chính sau khi kéo LFS. Không chạy lại các script tạo cảnh để mở dự án.

