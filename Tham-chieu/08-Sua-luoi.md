[Mục lục](README.md) · [Cảnh đã chốt](../ArtSource/Blender/FishingLake_GrassFinishV4.blend) · [Kiểm tra](Kiem-tra.md)

# 08 · Sửa mặt suy biến và mặt sau lộ ra

Bản Refined xử lý 24 mặt diện tích bằng 0 trên ba vách rock_face_02 và bốn vị trí thấy mặt sau.

## Cách làm khi mở rộng

1. Tìm lại vùng nghi ngờ bằng [audit_shadows.py](../ArtSource/Blender/audit_shadows.py). Ở bản Banks, 468/468 tia thử tại bốn vùng tối gặp đá chắn sáng. Vẫn phải kiểm tra mặt sau riêng.
2. Tách đỉnh trùng gây suy biến. Kiểm tra hướng pháp tuyến và đường biên. Nâng đất cục bộ dưới rock_face_01.004 bằng Contact | east cliff toe.
3. Giữ nguyên ánh sáng khi so trước và sau. Dùng [audit_faces.py](../ArtSource/Blender/audit_faces.py) trên bản đã lưu.

[Bản Refined](../ArtSource/Blender/FishingLake_Refined.blend)

## Đối chiếu trước khi duyệt

Mốc kiểm tra Refined có 0 mặt đá diện tích bằng 0 và 4.680 tia tại bốn điểm cũ đều gặp mặt trước. Khi thay đổi hình học, chạy lại phép đo và cập nhật các điểm kiểm tra.

![Sửa mặt suy biến và mặt sau lộ ra](../ArtSource/Previews/Refined_side.png)

---

Trước · [07 · Sửa khe hở và phần lưng vách](07-Khep-vach.md)
Tiếp · [09 · Hoàn thiện vật liệu và chốt đá](09-Chot-da.md)
