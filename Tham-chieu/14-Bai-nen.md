[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 14 · Khôi phục bố cục bãi nến và các mảng V4

Dùng [ảnh bãi nến do chủ dự án chọn](../ArtSource/Concepts/HappyGame_Cattail_Foreground.png). Cỏ mọc thành bãi sát máy từ khoảng 35% chiều ngang sang phải, lá cắt mép dưới, bông nâu cao thấp xen nhau. Lối xuống thuyền nằm bên trái.

## Cách làm khi mở rộng

1. Lấy tọa độ từ [layout.npz](../ArtSource/Previews/WetlandLayoutV4/layout.npz). Các khóa Rush, Sedge, Cattail chỉ định dữ liệu vị trí, tương ứng TallGrass, Sedge, Cattail V4. Không nhập mesh từ Wetlands360.
2. Giữ layout_id theo loài và tọa độ XYZ. Chỉnh góc nghiêng theo đất, giữ hướng xoay, điều chỉnh kích thước theo dáng mẫu. Xem [match_layout_v4.py](../ArtSource/Blender/match_layout_v4.py).
3. Đối chiếu [bãi gần](../ArtSource/Previews/WetlandLayoutV4/Bank.png), [bờ xa](../ArtSource/Previews/WetlandLayoutV4/Far.png) và [sau gò](../ArtSource/Previews/WetlandLayoutV4/Behind.png). Bãi nến chính là ngoại lệ theo bố cục ảnh.

Ảnh trên là mốc vị trí cũ. Dùng [ảnh hiện hành](../ArtSource/Previews/GrassFinish/Contact_Master.png) để duyệt màu và ánh sáng.

## Đối chiếu trước khi duyệt

Giữ 46.014 lá dài, 20.517 cói, 226 nến, tổng 66.757 điểm V4. Bản thử 12.646 bụi hết hiệu lực. LOD theo vùng, chưa tự đổi theo camera. Kiểm tra lối đi trong game khi tích hợp.

![Khôi phục bố cục bãi nến và các mảng V4](../ArtSource/Previews/Wetlands_Master.png)

---

Trước · [13 · Duyệt riêng và đóng gói ba bộ thực vật V4](13-Asset-V4.md)
Tiếp · [15 · Phối màu sáu nhóm cỏ](15-Phoi-mau.md)
