# Happy Game · Chuẩn mỹ thuật cảnh hồ

**Cinematic Stylized Realism – Peaceful High Fantasy**

![Ảnh chuẩn ánh sáng, màu sắc và bố cục](ArtSource/Concepts/HappyGame_Style_Master.png)

Ảnh này xác định phong cách và bố cục toàn cảnh. Ở góc nhìn thứ ba (TPS), ưu tiên thấy rõ nhân vật đứng câu, cần và phao. Thuyền và lau sậy có thể nằm ngoài khung TPS. [Bản khoanh vùng](ArtSource/Concepts/HappyGame_Fishing_Scope.png) là tham chiếu bố cục ban đầu theo [phạm vi đã chốt](Quy-trinh-Happy-Game.md).

## Bãi cỏ nến tiền cảnh · Ảnh chuẩn do chủ dự án chọn

![Cỏ nến mọc dày sát camera, bên phải lối xuống thuyền](ArtSource/Concepts/HappyGame_Cattail_Foreground.png)

**Luôn mở ảnh trên khi chỉnh bông nến, bãi câu hoặc camera Master.** Ảnh này quyết định vị trí và độ phủ của bãi nến. Ảnh Master tổng thể vẫn dùng để kiểm tra ánh sáng, đường bờ và bố cục xa.

- Ở góc Master, lá cỏ bắt đầu khoảng 35% chiều ngang tính từ trái, dày từ giữa tới mép phải và tràn qua cạnh dưới. Các ngọn bông nâu cao nhất chạm khoảng hai phần ba chiều cao khung tính từ trên. Để thân và lá cắt mép hình tự nhiên, không thu nhỏ để thấy trọn bụi.
- Dựng thành một bãi liền sát máy, có lõi lá xanh dày đan xen, bông nâu cao thấp khác nhau, bắt sáng ở viền. Chừa khoảng âm bên trái cho lối xuống thuyền. Không biến bãi này thành hai hàng cỏ dọc mép nước. Không trồng bịt lối ra cầu hoặc che nhân vật, cần, phao trong hai góc TPS.
- Đây là ngoại lệ bố cục có chủ ý so với quy tắc rải nến theo độ ẩm. Đặt bãi chính theo ảnh, trên địa hình ngay trước Master. Vẫn giữ các cụm ven nước tự nhiên ở những đoạn bờ khác. Nếu đổi camera, căn lại theo khung hình và kiểm tra tiếp đất thay vì sao chép tọa độ cũ.
- Dùng lá xanh sáng ở phía đón nắng, gốc tối và ngọn nâu còn thấy kết cấu. Chỉ chỉnh vật liệu trong cảnh. Không sửa các ZIP gốc. Đối chiếu [góc Master hiện tại](ArtSource/Previews/NaturalLightV4/Contact_Master.png), nhìn ngược từ phía bãi câu và soi cả hai mép bụi.
- Dùng mặt trời và bầu trời chung cho toàn cảnh. Tránh đèn phụ cục bộ trên cỏ. Kiểm tra [12 hướng ở tầm mắt](ArtSource/Previews/NaturalLightV4/Eye360.png) khi duyệt màu. Các ảnh WetlandLayoutV4 cũ dùng để so vị trí.
- Giữ [bố cục Wetlands360](ArtSource/Previews/WetlandLayoutV4/layout.npz) khi thay vật liệu. Lấy sắc xanh ô liu của cỏ nền làm chuẩn, lá đón nắng hơi ngả vàng, cói và cỏ nến gần màu cỏ lá dài. Giữ bông nâu. So [bãi câu](ArtSource/Previews/WetlandLayoutV4/Bank.png), [bờ xa](ArtSource/Previews/WetlandLayoutV4/Far.png) và [phía sau](ArtSource/Previews/WetlandLayoutV4/Behind.png) dưới cùng ánh sáng.
- Chỉ dùng các mẫu V4 đã duyệt. Ba bộ đời đầu Rush, Sedge, Cattail và 15 nhóm rải trong collection cũ đã được xóa theo yêu cầu mới. Không khôi phục chúng từ các file lịch sử.

## Bố cục và chiều sâu

- Tiền cảnh giữ thuyền gỗ lệch trái và lau sậy ở mép dưới. Cỏ ôm khung hình, không che bến.
- Trung cảnh giữ bến ngang bên trái và cầu gỗ chéo bên phải. Khoảng nước thoáng trước mặt giúp phao nổi rõ.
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

Trong Blender, dùng vật liệu PBR với độ nhám riêng cho đá, gỗ và đất. Tránh bóng nhựa, viền hoạt hình, mặt đa giác lộ rõ và màu neon. Giữ tỷ lệ tự nhiên của người, bến và thuyền.

## Ánh sáng và chuyển động

Giữ hướng ngược sáng từ phía trên bên trái. Dùng ánh sáng trời để còn thấy cấu trúc đá trong bóng râm. Sương chỉ làm mềm lớp xa. Bloom tập trung quanh mặt trời. Kiểm tra phơi sáng khi nhìn vào mặt hồ để ánh phản chiếu không nuốt mất phao.

Thác trái bám vách đá tối, bọt trắng tập trung ở chân thác. Giữ chuyển động nước nhẹ dần khi ra vùng câu. Gò đất nối từ phải ra sau dùng cùng màu đất, đá và cỏ của bờ hiện có. Chỉ cần tạo đường viền tự nhiên đủ kín.

## Duyệt hình

- [ ] So chồng ảnh từ góc toàn cảnh với ảnh sạch cùng tỷ lệ. Các mốc chính trùng vị trí và bờ xa giữ bố cục khi nhìn từ Master, có chiều sâu khi xoay 360°.
- [ ] Thu nhỏ ảnh vẫn thấy rõ bến và khoảng nước câu cá. Khi nước chuyển động vẫn nhận ra phao.
- [ ] Thác và gò hòa vào bờ hiện có, không hút mắt khỏi vùng câu. Không lộ mép cảnh.
- [ ] Không có chi tiết hoặc khu vực mới ngoài phần đã khoanh.
- [ ] Từ camera TPS dọc bờ và trên cả hai cầu, dáng đứng và động tác câu rõ trên nền hồ. Nhân vật không che phao và không lộ mép cảnh ở giới hạn xoay.
