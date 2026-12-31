[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 05 · Phối đất, cát và nền cỏ 4K

Vật liệu Lake | 4K soil, meadow and wet edge kết hợp ba bộ Poly Haven. Giữ nguồn trong [Textures](../ArtSource/Textures/PolyHaven) và dùng đường dẫn tương đối.

## Cách làm khi mở rộng

1. Dùng Mud Forest ở đất ẩm trũng, Forest Sand 01 cho thềm cát và khoảng trống, Leafy Grass cho nền có khả năng mọc cỏ. Tên file cát là forrest_sand_01.
2. Giữ UV Lake metres và tỷ lệ vân theo mét. Kiểm tra màu, roughness, normal OpenGL và displacement từng bộ. Dữ liệu ngoài màu dùng Non-Color. Đọc [lake_pbr.py](../ArtSource/Blender/lake_pbr.py) như tư liệu dựng.
3. Phối bằng Rock margins, Slope and talus và Shore meadow fingers. Làm ranh chuyển lượn theo chân đá, độ dốc và dải ẩm.

## Đối chiếu trước khi duyệt

Xem Rendered ở gần và xa, kiểm tra lặp vân, đổi tỷ lệ, đường nối và ảnh thiếu. Grass_Plan chỉ là màu sơ đồ. Ô xám trong Solid vẫn có vật liệu nền.

![Phối đất, cát và nền cỏ 4K](../ArtSource/Previews/Ridge_Master.png)

---

Trước · [04 · Mặt hồ, gợn nước và phản chiếu](04-Nuoc.md)
Tiếp · [06 · Bố trí đá theo địa hình](06-Bo-tri-da.md)
