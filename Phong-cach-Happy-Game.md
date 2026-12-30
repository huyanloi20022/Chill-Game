# Happy Game · Chuẩn mỹ thuật cảnh hồ

**Cinematic Stylized Realism – Peaceful High Fantasy**

![Ảnh chuẩn ánh sáng, màu sắc và bố cục](ArtSource/Concepts/HappyGame_Style_Master.png)

Ảnh này xác định phong cách và bố cục toàn cảnh. Ở góc nhìn thứ ba (TPS), ưu tiên thấy rõ nhân vật đứng câu, cần và phao. Thuyền và lau sậy có thể nằm ngoài khung TPS. [Bản khoanh vùng](ArtSource/Concepts/HappyGame_Fishing_Scope.png) xác định hai bổ sung duy nhất theo [phạm vi đã chốt](Quy-trinh-Happy-Game.md).

## Bố cục và chiều sâu

- Tiền cảnh giữ thuyền gỗ lệch trái và lau sậy ở mép dưới. Cỏ ôm khung hình, không che bến.
- Trung cảnh giữ bến ngang bên trái và cầu gỗ chéo bên phải. Khoảng nước thoáng trước mặt là nơi người chơi tập trung theo dõi phao.
- Hậu cảnh giữ rừng hồng, nhà nhỏ, núi và vành hành tinh mờ đúng vị trí. Giảm tương phản theo khoảng cách như ảnh. Không thêm điểm nhấn.

## Màu và vật liệu

Mã sRGB ước lượng dùng để so màu bản phác. Giữ chất liệu gần thực, thể hiện nét kỳ ảo qua màu cây và bầu trời.

| Thành phần | Màu gợi ý | Cách thể hiện |
|---|---|---|
| Nước | #386878 đến #9DC3C7 | Phản chiếu trời và hai bờ, gợn nhỏ, giữ vùng phao ít lóa |
| Cây | #203721 đến #B4C961 | Tán thành cụm có khe nắng, lá mỏng sáng ở viền |
| Bến và thuyền | #AB8756 | Vân dọc thớ, cạnh bắt nắng, gỗ gần mặt nước sẫm hơn |
| Nắng | #FFF1CB | Sắc kem ấm trên cỏ và ván gỗ, bóng râm mát |
| Rừng xa | #C77C9A | Hồng dịu qua sương, giữ nguyên diện tích trong ảnh |

Trong UE5, dùng vật liệu PBR với độ nhám riêng cho đá, gỗ và đất. Tránh bóng nhựa, viền hoạt hình, mặt đa giác lộ rõ và màu neon. Giữ tỷ lệ tự nhiên của người, bến và thuyền.

## Ánh sáng và chuyển động

Giữ hướng ngược sáng từ phía trên bên trái. Dùng ánh sáng trời để còn thấy cấu trúc đá trong bóng râm. Sương chỉ làm mềm lớp xa. Bloom tập trung quanh mặt trời. Kiểm tra phơi sáng khi nhìn vào mặt hồ để ánh phản chiếu không nuốt mất phao.

Thác trái bám vách đá tối, bọt trắng tập trung ở chân thác. Giữ chuyển động nước nhẹ dần khi ra vùng câu. Gò đất nối từ phải ra sau dùng cùng màu đất, đá và cỏ của bờ hiện có. Chỉ cần tạo đường viền tự nhiên đủ kín.

## Duyệt hình

- [ ] So chồng ảnh từ góc toàn cảnh với ảnh sạch cùng tỷ lệ. Các mốc chính trùng vị trí và hậu cảnh không đổi.
- [ ] Thu nhỏ ảnh vẫn thấy rõ bến và khoảng nước câu cá. Khi nước chuyển động vẫn nhận ra phao.
- [ ] Thác và gò hòa vào bờ hiện có, không hút mắt khỏi vùng câu. Không lộ mép cảnh.
- [ ] Không có chi tiết hoặc khu vực mới ngoài phần đã khoanh.
- [ ] Từ camera TPS dọc bờ và trên cả hai cầu, dáng đứng và động tác câu rõ trên nền hồ. Nhân vật không che phao và không lộ mép cảnh ở giới hạn xoay.
