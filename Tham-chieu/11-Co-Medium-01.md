[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 11 · Rải lớp Grass Medium 01

Dùng [Grass Medium 01](../ArtSource/Models/PolyHaven/grass_medium_01) làm lớp cỏ đồng. Collection 01 có 39.541 điểm gốc, 17 mẫu LOD2 và ba biến thể vật liệu.

## Cách làm khi mở rộng

1. Chọn các ô đủ điều kiện ở mốc 10. Trong mỗi mảng, thay tỷ lệ theo độ ẩm và độ thoải, xen bụi non, vừa và cao.
2. Dùng Geometry Nodes với Instance on Points. Lưu Rotation và Scale theo điểm. Xoay theo pháp tuyến và thêm góc quanh trục mọc. Giữ pivot ở gốc.
3. Dùng Fresh, Meadow và Ridge để phân biệt sắc độ. Không tạo bản sao mesh riêng cho từng bụi.

[Bản Meadow](../ArtSource/Blender/FishingLake_Meadow.blend)

## Đối chiếu trước khi duyệt

Xem [bờ xa](../ArtSource/Previews/Meadow_Far.png) và [góc ngược](../ArtSource/Previews/Meadow_Return.png). Kiểm tra khoảng hở và bán kính tán bằng [audit_meadow.py](../ArtSource/Blender/audit_meadow.py). Mốc đệm 40,5 cm chỉ áp dụng cho cấu hình cũ.

![Rải lớp Grass Medium 01](../ArtSource/Previews/Meadow_Bank.png)

---

Trước · [10 · Phân vùng cỏ toàn hồ](10-Quy-hoach-co.md)
Tiếp · [12 · Bổ sung Bermuda 01 và Medium 02](12-Co-bo-sung.md)
