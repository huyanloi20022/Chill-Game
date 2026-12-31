[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 04 · Mặt hồ, gợn nước và phản chiếu

Giữ mặt nước ở cao độ thế giới Z = 0. Đối tượng Lake | Preview Z 0 có gốc ở Z = −2,6 m. Đặt gốc về 0 sẽ làm sai cao độ mặt hồ.

## Cách làm khi mở rộng

1. Đánh dấu giao tuyến giữa đất sau biến dạng và mặt nước. Đối chiếu [waterline.py](../ArtSource/Blender/waterline.py) và [dữ liệu đường bờ](../ArtSource/Blender/waterline.npy) của đợt dựng.
2. Giữ gợn nhỏ theo khung hình. So ít nhất hai frame ở cùng camera để phân biệt gợn với nhiễu render.
3. So góc Master và hai góc TPS. Vệt phản chiếu được thay đổi theo góc nhìn. Duy trì vùng nước thoáng trước cần.

[Đối chiếu vòng quanh hồ](../ArtSource/Previews/Water_360.png)

## Đối chiếu trước khi duyệt

Kiểm tra đường nước quanh mỏm đá và thềm cát. Không để mặt nước cắt vùng đứng. Khi đổi mực nước, cập nhật dải đất ẩm, vùng loại trừ và điểm đặt cây.

![Mặt hồ, gợn nước và phản chiếu](../ArtSource/Previews/Water_Master.png)

---

Trước · [03 · Đắp nền, tạo lòng hồ và gò bao quanh](03-Dap-nen.md)
Tiếp · [05 · Phối đất, cát và nền cỏ 4K](05-Vat-lieu-nen.md)
