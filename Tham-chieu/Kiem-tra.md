[Mục lục](README.md)

# Kiểm tra trước khi chốt một đợt

## Chuẩn bị

- [ ] Ghi file nguồn, phiên bản Blender, tên bản sao và phần được phép sửa. Kiểm tra lưu trên đĩa và thay đổi trong phiên đang mở.
- [ ] Mở lại bản sao trong phiên sạch. Kiểm tra File → External Data → Report Missing Files. So đơn vị mét, ba camera, mặt nước, biến dạng đất và ánh sáng.
- [ ] Giữ ảnh và báo cáo mỗi đợt trong thư mục mới. Các script dựng lịch sử có thể xóa cảnh hoặc ghi đè file. Script render có thể đổi camera trong bộ nhớ và ghi đè ảnh cũ.

## Kiểm tra hình học

Chạy phép đo sau từ gốc Chill-Game trong PowerShell. Nếu kiểm tra bản mới, thay đường dẫn cảnh. Script này đọc lưới 321 × 490 và các đối tượng có tiền tố rock_. Khi đổi cấu trúc, cập nhật bộ đo trước.

~~~powershell
& 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe' -b --disable-autoexec 'ArtSource/Blender/FishingLake_GrassFinishV4.blend' --python-exit-code 1 -P 'ArtSource/Blender/audit_exact.py'
~~~

- [ ] AIR và BURIED bằng 0, WALK rỗng, missing rỗng. EDGE liệt kê đá gần mép nước. Đối chiếu từng điểm liên quan trước khi đặt cầu. Một lệnh thoát thành công chưa đủ để chốt.
- [ ] Dùng [audit_hidden.py](../ArtSource/Blender/audit_hidden.py) ở tiến trình riêng. Tạo bản chạy chuyển đầu ra sang thư mục đợt mới như [audit_finish_grass.py](../ArtSource/Blender/audit_finish_grass.py). Kiểm tra cả đường dẫn trong script con. Đọc [bảng tiếp xúc mốc 18](../ArtSource/Previews/GrassFinish/Contact_test.csv). So khe chân vách và mặt sau bằng tia khi nghi ngờ.
- [ ] Với cây, đo tâm và điểm thấp từng bụi sau xoay, scale và biến dạng đất. Kiểm tra hình chiếu tán, mặt đá, lối đi và nước theo nhóm loài. [check_finish_grass.py](../ArtSource/Blender/check_finish_grass.py) dành riêng cho mốc 18 và cần baseline.npz. Tách dữ liệu đầu vào và phép đo cho loài mới.

## Kiểm tra bằng mắt

- [ ] [Master](../ArtSource/Previews/GrassFinish/Contact_Master.png), [TPS tây](../ArtSource/Previews/GrassFinish/Contact_West.png), [TPS đông](../ArtSource/Previews/GrassFinish/Contact_East.png). Giữ lối xuống hồ và đường nhìn phao.
- [ ] [Ven hồ](../ArtSource/Previews/GrassFinish/Contact_360.png), [lưng vách](../ArtSource/Previews/GrassFinish/Contact_reverse0.png), [vòng ngoài](../ArtSource/Previews/GrassFinish/Contact_reverse1.png), [sát sườn](../ArtSource/Previews/GrassFinish/Contact_side.png). Dời máy nếu bị chắn.
- [ ] [12 hướng tại bãi câu](../ArtSource/Previews/GrassFinish/Orbit.png) cách nhau 30° từ X = 0, Y = 12, mắt cao 1,65 m trên đất. Xem thêm cận cảnh vùng sửa. Tham khảo [orbit_finish_grass.py](../ArtSource/Blender/orbit_finish_grass.py). Chạy lần lượt nếu thiếu bộ nhớ GPU.
- [ ] Ghi lỗi, phạm vi chưa kiểm chứng và ảnh sau sửa. Đánh giá va chạm nhân vật, tốc độ khung hình và chuyển LOD riêng khi tích hợp.
