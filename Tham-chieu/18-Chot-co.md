[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 18 · Tăng mật độ, chiều cao và chốt lớp cỏ

Đã duyệt FishingLake_GrassFinishV4.blend. Giữ 249.234 điểm cũ, bổ sung 13.613 điểm Medium 01 ở collection 06 và nâng chiều cao cục bộ 55.697 bụi cũ. Tổng 262.847 điểm.

## Cách làm khi mở rộng

1. [finish_grass.py](../ArtSource/Blender/finish_grass.py) dùng seed 44502 trên bản RockMeadowV4. Bảo vệ vùng |X| < 9,5 và −3 < Y < 21, vùng X > 12 và 46 < Y < 63, ô cấm, ô mật độ không dương, vùng sậy và độ dốc từ 30°.
2. Chọn theo thứ tự trong bảng. Mỗi ô chỉ vào một nhóm. Duy trì khoảng cách tâm tối thiểu 6,4 cm cho điểm bổ sung, kiểm tra đá quanh tán. Tăng Scale Z cục bộ của bụi cũ đủ điều kiện, giữ nguyên nến.
3. Mở lại và so [dữ liệu trước chỉnh](../ArtSource/Previews/GrassFinish/baseline.npz). Không chạy lại bước tăng trên bản chốt.

| Ưu tiên | Điều kiện sau khi loại vùng bảo vệ | Thêm điểm | Mật độ | Chiều cao cũ |
|---|---|---:|---:|---:|
| Chân đá | Ô mốc 17, ẩm ≥ 0,23 | 115 | +10% | +5% |
| Hậu cảnh | Far_Bank > 0, mật độ > 0,53, ẩm > 0,14 | 4.530 | +11,5% | +5% |
| Đồng ẩm | Ẩm ≥ 0,31 | 1.838 | +12% | +7,5% |
| Sườn thoải | 6° đến dưới 23°, mật độ > 0,25, ngoài ô mốc 17 | 7.130 | +7% | Giữ |

[Nhìn quanh bãi câu](../ArtSource/Previews/GrassFinish/Orbit.png) · [Tây](../ArtSource/Previews/GrassFinish/West.png) · [Đông](../ArtSource/Previews/GrassFinish/East.png) · [Bờ xa](../ArtSource/Previews/GrassFinish/Far.png)

## Đối chiếu trước khi duyệt

[Kết quả đo](../ArtSource/Previews/GrassFinish/test.json) ghi 262.847 tâm và 2.370.240 mẫu gần gốc mới. Không phát hiện tâm trên đá, dưới nước, ô cấm hoặc hở quá 1 mm. Duyệt 53 góc quanh hồ, 12 góc tầm mắt và ba góc cận. Chưa kiểm chứng va chạm từng ngọn hoặc FPS trong game.

![Tăng mật độ, chiều cao và chốt lớp cỏ](../ArtSource/Previews/GrassFinish/Contact_Master.png)

---

Trước · [17 · Sửa vùng xám và rải cỏ giữa các tảng đá](17-Co-xen-da.md)
[Mở phiếu cho đợt tiếp theo](Mau-moc.md)
