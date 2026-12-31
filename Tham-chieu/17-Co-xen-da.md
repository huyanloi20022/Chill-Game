[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 17 · Sửa vùng xám và rải cỏ giữa các tảng đá

Giữ bãi cát hình 3. Chỉ mở các ô xám có đất thực sự lộ ở hai bờ và các vùng tương tự. Sơ đồ ban đầu có 16.100 ô xám, trong đó 6.059 tâm không bị đá che.

## Cách làm khi mở rộng

1. Dò đất bằng tia thẳng đứng trên lưới đã biến dạng. Loại điểm bị đá che, dưới nước, sát mép hoặc quá dốc. Dò thêm nhiều vòng quanh tâm theo tán đã xoay và co giãn.
2. [rock_infill.py](../ArtSource/Blender/rock_infill.py) kết hợp 78% Grass_Moisture với 22% trọng số giảm theo cao độ. Giảm mật độ theo độ dốc, biến thiên theo cụm, loại nơi pháp tuyến Z dưới 0,57. Chỉ cập nhật Grass_Plan, Grass_Density và Grass_Exclusion trên ô có cây mới.
3. Lượt đầu 5.680 bụi nhìn quá tối. Bản giữ lại dùng biến thể Fresh, gồm 6.590 Medium 01, 934 Medium 02 và 2.195 Bermuda 01.

Màu đỏ là phạm vi đã bổ sung. [Bản trước lần tăng mật độ cuối](../ArtSource/Blender/FishingLake_RockMeadowV4.blend).

## Đối chiếu trước khi duyệt

Tổng 9.719 bụi trên 4.062 ô. [Danh sách ô](../ArtSource/Previews/RockMeadow/filled.npy) dùng cho bước sau. Không đổi ô ngoài vùng xám. Đã kiểm tra 1.738.178 điểm gần gốc. So [bờ tây](../ArtSource/Previews/RockMeadow/WestDetail.png), [bờ đông](../ArtSource/Previews/RockMeadow/EastDetail.png) và [bãi cát](../ArtSource/Previews/RockMeadow/Sand.png).

![Sửa vùng xám và rải cỏ giữa các tảng đá](../ArtSource/Previews/RockMeadow/map.png)

---

Trước · [16 · Bỏ hai đèn phụ và cân sáng toàn cảnh](16-Anh-sang.md)
Tiếp · [18 · Tăng mật độ, chiều cao và chốt lớp cỏ](18-Chot-co.md)
