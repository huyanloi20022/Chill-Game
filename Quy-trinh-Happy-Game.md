# Happy Game · Phạm vi cảnh câu cá

**Phối toàn hồ bằng tài nguyên 3D. Giữ bố cục ảnh tham chiếu. Vùng đen trước đây nay là bờ xa sẽ mở tương tác ở giai đoạn sau.

![Sơ đồ giới hạn cảnh do chủ dự án đánh dấu](ArtSource/Concepts/HappyGame_Fishing_Scope.png)

## Ranh giới đã chốt

| Vùng | Dựng đến đâu thì dừng |
|---|---|
| Chính diện | Giữ mặt hồ, bến gỗ, cầu bên phải, thuyền và lau sậy như ảnh gốc. Chừa tầm nhìn thoáng tới phao câu. |
| Bờ xa | Dựng đất, đá, thảm thực vật và nhà trong không gian 3D. Xem từ phía sau và từ bờ xa về bãi câu. Ban đầu chỉ tương tác ở bờ gần. |
| Mép trái | Thêm một thác từ vách đá hiện có đổ thẳng xuống hồ. Kiểm tra cả mặt sau khi nhìn từ bờ xa. |
| Mép phải | Đắp gò đất vừa đủ khuất tầm nhìn ra ngoài. Phối cả sườn khuất trên địa hình hiện có. |
| Sau camera | Nối tiếp chính gò đất bên phải vòng ra sau lưng camera để khép cảnh. Kiểm tra cả sườn ngoài. |

## Kiểm tra riêng bãi câu

Luôn mở [ảnh cỏ nến tiền cảnh](ArtSource/Concepts/HappyGame_Cattail_Foreground.png) và [chuẩn bố cục](Phong-cach-Happy-Game.md). Bãi nến chính ôm đáy khung bên phải ngay sát Master. Giữ lối thuyền bên trái và khoảng nước thông thoáng.

## Trình tự kiểm tra

1. Căn góc toàn cảnh theo [ảnh sạch](ArtSource/Concepts/HappyGame_Style_Master.png). Đối chiếu vị trí bến ngang, cầu chéo, thuyền và đường bờ xa. Sau đó kiểm tra từ camera TPS dọc bờ và trên cả hai cầu.
2. Hoàn thiện phần hồ nhìn thấy, thêm thác trái và gò đất liền mạch bên phải – phía sau. Kiểm tra 360° ở cả hai bờ, từ tầm mắt và trên cao.
3. Kiểm tra độ liền mạch giữa bờ và hai cầu, tầm nhìn mặt nước và mép cảnh khi xoay camera. Giữ thác ngoài vùng câu và tránh để gò che bến.

Để riêng vùng tương tác bờ gần và bờ xa. Chưa kích hoạt tương tác bờ xa. Xem [chuẩn mỹ thuật](Phong-cach-Happy-Game.md) để duyệt hình.
