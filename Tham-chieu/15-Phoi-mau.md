[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 15 · Phối màu sáu nhóm cỏ

Lấy xanh ô liu làm màu chung, lá non sáng hơn, lá già ngả vàng, bông nến nâu. Chỉnh trên vật liệu trong cảnh, giữ nguyên nguồn đã đóng gói.

## Cách làm khi mở rộng

1. Cố định camera và ánh sáng khi so mẫu. Xem cả vùng ngược sáng và vùng bóng đá.
2. Mốc nhóm Grass Fresh, Meadow, Ridge dùng Hue 0,506, Saturation 0,96, Value 1,48 và Translucency 0,48.
3. V4 dùng Value lần lượt 1,22 / 1,28 / 0,98 / 0,66 cho Fresh / Sun / Shade / Dry. Saturation 1,19, riêng Dry là 0,92. Translucency 0,46. [Script phối màu](../ArtSource/Blender/palette_layout_v4.py) cộng Hue tương đối 0,021 hoặc 0,009 cho Dry. Không chạy lặp.

[So với bản trước cân sáng](../ArtSource/Previews/WetlandLayoutV4/Master.png)

## Đối chiếu trước khi duyệt

Đọc lại màu trên bản đã cân sáng. Khi một mảng sáng cục bộ, thử tắt đèn phụ trong bản sao trước khi chỉnh màu lá. Các thông số trên là của nhóm vật liệu tương ứng, không áp toàn bộ lên từng texture.

![Phối màu sáu nhóm cỏ](../ArtSource/Previews/GrassFinish/Far.png)

---

Trước · [14 · Khôi phục bố cục bãi nến và các mảng V4](14-Bai-nen.md)
Tiếp · [16 · Bỏ hai đèn phụ và cân sáng toàn cảnh](16-Anh-sang.md)
