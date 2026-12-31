[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 10 · Phân vùng cỏ toàn hồ

Đánh giá đất theo từng mặt 20 cm, kể cả bờ xa. Dùng kết quả đã hiệu chỉnh ở mốc 17 khi tra vùng sát đá.

## Cách làm khi mở rộng

1. Trong Solid chọn Color Attribute và Grass_Plan. Xanh lá chỉ vùng cho cỏ, xám đậm là vùng loại trừ ban đầu, be là đất trống, xanh lam là nước. Xem Rendered để đọc vật liệu thật.
2. Đọc Grass_Density, Grass_Moisture và Grass_Exclusion trên FACE. Độ ẩm là chỉ số tương đối. Far_Bank đánh dấu bờ xa. Fern_Suitability, Reed_Suitability và Tree_Suitability chỉ hỗ trợ chọn vùng.
3. Chừa lối câu, bãi cát và chỗ thuyền. Lấy mẫu mặt đất sau biến dạng, chiếu tán theo tỷ lệ và góc nghiêng. Kiểm tra đá và nước quanh gốc trước khi thêm điểm.

[Bản phân vùng lịch sử](../ArtSource/Blender/FishingLake_Grass360.blend) · [Bố cục bãi câu](../ArtSource/Previews/GrassBank_detail.png)

## Đối chiếu trước khi duyệt

Ô được phép trồng có thể chứa nhiều điểm. Không dùng số ô làm số bụi. Khi đổi lưới hoặc thêm đá cần tính lại vùng bảo vệ. Bản Grass360 thay thế sơ đồ thử chỉ giới hạn chính cảnh.

![Phân vùng cỏ toàn hồ](../ArtSource/Previews/Grass360.png)

---

Trước · [09 · Hoàn thiện vật liệu và chốt đá](09-Chot-da.md)
Tiếp · [11 · Rải lớp Grass Medium 01](11-Co-Medium-01.md)
