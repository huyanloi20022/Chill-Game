[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 02 · Dựng khung địa hình và khóa camera

Dùng mét, mặt nước Z = 0 và lưới Shore | editable 20 cm grid. Bản hiện hành có 321 × 490 đỉnh, 156.480 mặt, X từ −32 đến 32 m, Y từ −12 đến 85,8 m.

## Cách làm khi mở rộng

1. Dựng khối trắng trước. Vạch hai bờ bằng đường cong theo Y, mở vùng nước chính, thu hẹp ở giữa và giữ lối nhìn ra bờ xa. Làm bờ gần quanh Y ≈ 16 m. Xem thuật toán ban đầu trong [fishing_lake.py](../ArtSource/Blender/fishing_lake.py). Script này đặt lại cảnh nên chỉ đọc để tham khảo.
2. Ưu tiên dáng lớn rồi mới thêm nhiễu nhỏ. Đắp gò phải và nối vòng ra sau máy. Giữ vùng đứng câu thoải. Chưa rải cây khi đường chân trời còn hở.
3. Lưu ba camera theo bảng dưới. Dùng camera tạm khi khảo sát.

| Camera | XYZ tính bằng mét | Tiêu cự |
|---|---|---|
| Master | (0, 0, 3.65) | 24,75 mm |
| TPS west | (−2, 13.6, 2.42) | 28 mm |
| TPS east | (5.8, 12, 2.42) | 28 mm |

Đây là thông số đọc từ bản chốt. [Ảnh nhìn địa hình](../ArtSource/Previews/LakeRelief.png) ghi lại một bước trước đó.

## Đối chiếu trước khi duyệt

So đường bờ và khoảng trống mặt nước ở cả ba máy. Nếu mở rộng lưới, cập nhật chỉ số hàng/cột, UV, thuộc tính FACE, phép lấy mẫu độ cao và script kiểm tra trước khi rải lại.

![Dựng khung địa hình và khóa camera](../ArtSource/Previews/FishingLake_White.png)

---

Trước · [01 · Phong cách và phạm vi toàn hồ](01-Phong-cach.md)
Tiếp · [03 · Đắp nền, tạo lòng hồ và gò bao quanh](03-Dap-nen.md)
