# Happy Game · Hướng dẫn tạo và duyệt asset trong Blender

**Phong cách đã chốt — Cinematic Stylized Realism – Peaceful High Fantasy.** Cảnh hồ câu cá trong một thung lũng ẩm, cây cỏ mọc hoang và xanh tốt. Hình khối, tỷ lệ, chất liệu và ánh sáng có cơ sở tự nhiên. Sắc hồng của rừng xa, hành tinh mờ, sương và nắng ngược tạo cảm giác kỳ ảo, yên bình. Ở tầm người đứng câu, mắt phải tìm được nhân vật, đầu cần và phao.

> **Quy tắc đồng nhất màu.** Giữ nguyên màu sẵn có và vật liệu của sáu bộ Poly Haven đã tải. Đưa **asset mới** về cùng phong cách bằng cách chỉnh trên bản sao của nó. So với mẫu cùng chất liệu trước, sau đó đặt cạnh các vật liệu lân cận. Lá non, rêu ẩm, đá và gỗ cần có sắc độ riêng. Không phủ một bộ lọc xanh lên cả cảnh để che chênh lệch.

[Ảnh Master](ArtSource/Concepts/HappyGame_Style_Master.png) · [Chuẩn mỹ thuật](Phong-cach-Happy-Game.md) · [Phạm vi](Quy-trinh-Happy-Game.md) · [Quy tắc dự án](AGENTS.md) · [Tiến độ](TIEN-DO.md)

![Ảnh gốc định hướng bố cục, ánh sáng và cảm giác thung lũng](ArtSource/Concepts/HappyGame_Style_Master.png)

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

## 1. Dùng tài liệu này cho lần đặt asset tiếp theo

1. Đọc yêu cầu mới của chủ dự án và xem ảnh được cung cấp. Ghi rõ ảnh nào chỉ định **hình dáng**, ảnh nào chỉ định **vật liệu**, ảnh nào chỉ định **không khí toàn cảnh**. Ví dụ, ảnh chụp một bụi dương xỉ dưới hoàng hôn có thể chỉ dùng để lấy dáng lá. Không bê màu cam của hoàng hôn vào màu gốc của lá.
2. Dùng ảnh Master để giữ hướng nghệ thuật, các file tải về để kiểm tra vật liệu và tỷ lệ chi tiết. Dùng V4 làm ví dụ kỹ thuật cho thực vật ven hồ. Khi chủ dự án đưa chuẩn mới, ghi rõ phần nào thay đổi. Nếu hai tham chiếu mâu thuẫn ở điểm quyết định, nêu đúng khác biệt cần chốt.
3. Phân biệt yêu cầu **đánh giá**, **tìm asset**, **tạo mẫu độc lập** và **đưa vào hồ**. Chỉ tự dựng khi chủ dự án yêu cầu rõ cho bộ đó. Việc đã được tạo ba bộ cỏ riêng không tự cấp quyền tạo mọi asset hoặc rải lên bản đồ. Nếu chỉ được tìm hoặc đánh giá, giữ ở bước đó.
4. Khi được yêu cầu dựng, tạo file riêng cho từng loại. Tự đánh giá, ghi đề xuất chọn bản nào và vì sao. Chỉ tích hợp đúng mẫu, phiên bản và phạm vi đã được chủ dự án duyệt. Ba bộ tự dựng đời đầu đã bị loại bỏ. Không đưa lại vào cảnh.

### Mẫu yêu cầu có thể sao chép

```text
Đọc Huong-dan-tao-asset-Happy-Game.md và các tham chiếu trong đó.
Tạo riêng [tên asset] từ [ảnh hoặc bộ mẫu tôi cung cấp].
Lấy [chi tiết] từ ảnh mới. Giữ hướng mỹ thuật Happy Game và màu các bộ gốc.
Vị trí dự kiến [...]  Khoảng cách gần nhất [...]  Kích thước thật nếu biết [...]
Đặc điểm phải giữ [...]  Điều cần tránh [...]  Mức được phép chỉnh [...]
So với mẫu gốc và phiên bản trước dưới cùng ánh sáng. Tự đánh giá từng loại.
Xuất file Blender, ảnh đối chiếu, tám góc và kết quả kiểm tra. Chưa đưa vào hồ.
```

Nếu thiếu kích thước hoặc góc khuất, dùng mốc có trong cảnh để ước lượng, ghi rõ giả định và phần chưa có ảnh xác nhận. Không ghi thông số suy đoán thành tiêu chuẩn bắt buộc.

## 2. Đá và cỏ tải về hợp nhau ở đâu?

**Có thể dùng chung.** Sáu file 4K đều dùng ảnh màu sRGB cùng normal OpenGL và roughness ở chế độ Non-Color. Đá có khối nặng, cạnh mòn và bề mặt sần. Cỏ có lá mỏng, xuyên sáng, rìa không đều. Rêu xanh ô liu nối hai nhóm về màu. Sự khác nhau giữa bề mặt đá và lá là hợp lý. Cùng nguồn tải và độ phân giải chỉ là dấu hiệu ban đầu, vẫn phải kiểm tra khi đặt cạnh nhau.

![Bãi câu đã có đá và cỏ Poly Haven, dùng để đối chiếu màu hiện hữu](ArtSource/Previews/PolyGrass_Bank.png)

Trong [ảnh bãi câu](ArtSource/Previews/PolyGrass_Bank.png), cỏ tiền cảnh sáng vàng hơn lớp rêu trên đá. Một số ranh cỏ với đất còn khá rõ. Ưu tiên kiểm tra hướng nắng, mật độ và lớp cỏ thấp ở mép trước khi đổi màu. [Ảnh toàn cảnh](ArtSource/Previews/PolyGrass_Master.png) cho thấy bờ đá khá tối so với bãi cỏ. Đây là ảnh cảnh đang phát triển, không phải ảnh V4 đã được rải hay bản hoàn thiện của ảnh Master.

| Bộ tham chiếu có sẵn | Dùng làm chuẩn khi tạo | Điểm cần giữ |
|---|---|---|
| [Grass Medium 01](ArtSource/Models/PolyHaven/grass_medium_01/grass_medium_01_4k.blend) | Thảm cỏ thấp, lá giao nhau | Nhiều độ cao, nền xanh có khe, gốc không xếp thành hàng |
| [Grass Medium 02](ArtSource/Models/PolyHaven/grass_medium_02/grass_medium_02_4k.blend) | Cỏ dài, lá cói, phần lá cỏ nến | Gân, độ xoắn, chuyển màu tươi sang úa, ngọn mảnh |
| [Grass Bermuda 01](ArtSource/Models/PolyHaven/grass_bermuda_01/grass_bermuda_01_4k.blend) | Lá nhỏ, cây non và mép thảm cỏ | Kích thước nhỏ, khoảng trống sát nền, biến thiên màu |
| [Rock Face 01](ArtSource/Models/PolyHaven/rock_face_01/rock_face_01_4k.blend) | Vách, mặt đá lộ thiên | Cỡ mảng đá và đường nứt lớn so với người |
| [Rock Face 02](ArtSource/Models/PolyHaven/rock_face_02/rock_face_02_4k.blend) | Vách bổ sung, chuyển tiếp sang sườn | So hướng lớp đá, độ mòn, độ nhám với Face 01 |
| [Rock Moss Set 01](ArtSource/Models/PolyHaven/rock_moss_set_01/rock_moss_set_01_4k.blend) | Đá ẩm, chân vách và màu rêu | Rêu thành mảng, còn lộ đá, bóng râm vẫn đọc được khối |

### Cách quyết định một asset mới có hợp bộ hay không

- **Tách hai phép so.** Một ảnh giữ đúng tỷ lệ mét, cùng mặt đất và cùng khoảng cách để nhìn kích thước tương đối. Một ảnh căn vừa từng vật để soi vân và mép. Ghi nhãn rõ. Không suy kích thước từ ảnh căn riêng.
- **Khóa điều kiện so.** Dùng cùng camera, đèn, World, phơi sáng, AgX và nền. So dưới ánh sáng trung tính trước, sau đó thử nắng ngược ấm từ trên trái và bóng râm mát. Tắt HDRI hoặc đèn đi kèm bộ tải trong cảnh thử nếu chúng làm sai phép so. Giữ file gốc nguyên vẹn.
- **So ba vùng.** Nhìn phần bắt nắng, phần ánh sáng tản và phần nằm trong bóng. So lá mới với lá gốc cùng tuổi, đá ẩm với đá ẩm. Nếu chỉ sai trong bóng, kiểm tra normals, xuyên sáng, độ nhám và ánh sáng môi trường trước. Nếu cả ba vùng đều sai, sửa màu hoặc texture của bản mới.
- **So chi tiết ở tầm chơi.** Thu nhỏ ảnh đến cỡ vật thể sẽ xuất hiện trong TPS. Nếu lá biến thành dây sáng, kiểm tra bề rộng và alpha. Nếu đá giống nhựa, kiểm tra roughness, normal và kích thước vân. Nếu chỉ một vật quá sắc hoặc quá mờ, điều chỉnh tỷ lệ UV và mật độ điểm ảnh trên mỗi mét.
- **Giữ khác biệt có chủ ý.** Lá non có thể sáng hơn rêu già. Đá ướt sát nước có thể sẫm và bắt phản xạ mạnh hơn đá khô. Màu phải có lời giải thích từ vị trí, ánh sáng, tuổi và độ ẩm.

Các mốc sRGB lấy từ tài liệu mỹ thuật để so **ảnh đã render**. Nước #386878–#9DC3C7, cây #203721–#B4C961, gỗ #AB8756, nắng #FFF1CB, rừng xa #C77C9A. Đây là khoảng gợi ý cho bản phác. Không nhập thẳng màu đã có ánh nắng vào Base Color hoặc dùng chúng thay texture có sẵn.

## 3. Quy trình dựng độc lập trong Blender

### A. Chuẩn bị và phân tích

- Tạo thư mục phiên bản mới dưới `ArtSource/<nhóm>/<phiên bản>/`. Giữ một file nguồn bất biến và file làm việc riêng. Ghi tên bộ nguồn, đường dẫn, tác giả hoặc nhà cung cấp, điều kiện sử dụng nếu có, phần đã thay đổi và ảnh tham chiếu.
- Dùng mét, Z hướng lên. Đặt gốc vật ở vị trí hợp lý để đặt lên đất hoặc lắp ghép. Trong studio, z = 0 là mặt phẳng thử. Trong cảnh hồ, z = 0 là mực nước. Khi rải phải tìm mặt đất thực.
- Trong Blender, xem Dimensions sau biến đổi, đối chiếu người, bậc cầu và tài nguyên lân cận. Tách mesh chính, LOD, đối tượng trình diễn và Geometry Nodes để tránh đếm lặp. Ghi số tam giác, UV, vật liệu, modifier, pivot và vị trí chân.
- Chụp hình nhìn thẳng, nghiêng, trên cao và ngược sáng. Tách hình khối lớn, chi tiết tầm trung và vân nhỏ. Quyết định chi tiết nào cần hình học vì làm đổi đường viền, chi tiết nào chỉ cần texture.

### B. Tạo hình và biến thể

1. Dựng khối chính ở tỷ lệ thật, thử vật liệu xám để nhìn đường viền. Chọn dáng đặc trưng trước khi làm vân. Xoay quanh cả mặt khuất.
2. Lập quy luật dựa trên vật thể. Lá ngoài thường chịu lực rủ nhiều hơn lá non ở giữa. Khe đá theo lớp địa chất. Vân gỗ chạy theo chiều thớ. Biến đổi ngẫu nhiên có giới hạn và seed cố định để tái tạo được kết quả.
3. Tạo biến thể có khác biệt về hình dáng, tuổi, hướng và tỷ lệ. Tránh năm bản chỉ đổi góc xoay. Khi sửa mesh đang được nhiều đối tượng chia sẻ, tạo bản sao dữ liệu riêng.
4. Kiểm tra mép gãy, mặt ngược, UV kéo giãn và khoảng hở trước khi thêm chi tiết. Lá mỏng có thể có cạnh mở chủ ý. Khối đá nhìn được từ phía sau cần mặt sau hợp lý.
5. Tạo các mức chi tiết nếu vật xuất hiện lặp lại. Giữ gốc, chiều cao, khối lớn và hình bóng khi giảm chi tiết. So cận, trung và xa. Đo chi phí với số lượng dự kiến trước khi chọn mật độ.

### C. Vật liệu PBR

| Dữ liệu | Thiết lập | Lỗi thường gặp |
|---|---|---|
| Diffuse / Base Color | sRGB vào Base Color, giữ bản màu gốc | Nhuộm màu hai lần, đưa bóng đổ vào albedo |
| Roughness | Non-Color vào Roughness | Nhầm glossiness, vật bóng như nhựa |
| Normal GL | Non-Color qua Normal Map rồi vào Normal | Gân bị đảo hoặc quá mạnh, sai UV |
| Alpha của lá | Non-Color, giữ cách cắt mép của shader nguồn | Viền đen, mất ngọn khi nhìn xa |
| Ánh sáng xuyên lá | Giữ nhóm Principled BSDF và Translucent BSDF của bộ lá nếu phù hợp | Lá tối đen khi ngược sáng hoặc phát sáng đều |

Điều chỉnh trên bản sao material. Nếu thay node bên trong nhóm dùng chung, sao chép cả nhóm trước. Ghi giá trị cũ và mới. Mỗi lần chỉ đổi một nhóm nguyên nhân như độ sáng, độ bão hòa hoặc độ nhám rồi render lại. Đóng gói texture trong file duyệt hoặc dùng đường dẫn tương đối đã kiểm tra. Mở lại file trong phiên Blender sạch.

## 4. Ví dụ thực hành đã có trong dự án — Bộ cỏ V4

Dự án dùng Blender 5.2.2 chạy nền, Python với `bpy`, `bmesh`, `mathutils` để xử lý mesh và UV, Cycles để render. Python và Pillow ghép các ảnh so sánh. Geometry Nodes dùng cho phân bố khi được phép. Quy trình dưới đây mô tả cách dự án tạo V4. File thành phẩm Poly Haven không cho biết đầy đủ tác giả ban đầu đã dựng hoặc chụp lá bằng cách nào.

[Ảnh duyệt V4](ArtSource/MarshStudio/V4/All1.png) · [Mã dựng thực tế](ArtSource/MarshStudio/V4/generate.py) · [Ảnh so ba bộ gốc và V4](ArtSource/MarshStudio/V4/All0.png)

![Ba bộ Poly Haven ở hàng trên và ba bộ V4 ở hàng dưới, mỗi bụi căn riêng](ArtSource/MarshStudio/V4/All0.png)

### Từ ảnh mẫu đến bốn phiên bản

| Lượt | Điều quan sát được | Quyết định |
|---|---|---|
| V1 | Các đường cong đều, lá sáng và hai dải vân lặp nhiều | Bỏ cách đặt lá tỏa đều quanh một tâm |
| V2 | Cấu trúc tự nhiên hơn, lá bổ sung ở lõi còn lặp | Tái sử dụng phần lá gốc và UV từ nhiều bụi |
| V3 | Có chất hoang dã nhưng ngọn gập sắc, phần khô nổi rõ | Giữ lá gốc, làm mềm tầng lá sống, giảm khô ở phía trên |
| V4 | Tươi hơn, tán cói mềm và lá nến rộng hơn | Dùng làm mốc nghiên cứu bờ ẩm. Bông nâu vẫn cần xem cận |

### Cách tạo một bụi

1. Đọc các mesh `grass_medium_02_a` đến `grass_medium_02_e` từ file nguồn. Tách nhóm đỉnh liên thông bằng các cạnh. Lưu tọa độ đỉnh, thứ tự mặt và UV theo từng góc mặt để giữ đường nối UV. V4 có 191 phần lưới nguồn. Đây không phải 191 texture khác nhau.
2. Đưa điểm thấp nhất về gốc cục bộ. Phân theo chiều cao nguồn tại các mốc 0, 4,5, 13, 24 và 32 cm. Chọn nhiều lá thấp ở gốc, ít lá cao hơn ở đỉnh. Đặt các cụm lệch tâm, thêm độ nghiêng chung nhẹ rồi biến thiên từng lá.
3. Với lõi lá xanh, tìm các hàng đỉnh ngang theo cạnh UV ngắn hơn 0,025 trên atlas này. Chọn chuỗi không phân nhánh, ít nhất 7 hàng, mỗi hàng 2–3 đỉnh và tổng chiều dài UV trên 0,29. V4 có 26 phần phù hợp. Với atlas khác phải đo lại các ngưỡng.
4. Tính t từ 0 đến 1 theo chiều dài tích lũy dọc lá, x là độ lệch ngang của đỉnh. Uốn tâm lá trước, thêm bề rộng, gân giữa và xoắn sau. Giữ UV theo góc mặt gốc. Mã rút gọn dưới đây mô tả trục cao và độ xòe trong `generate.py`.

```python
knee = max(0, t - k)**2 * fold
z = h * (t - bend * t**3.6 - knee)
outward = h * (spread * (0.10*t + 0.49*t*t) + 0.5*knee)
roll = a + twist*t + 0.18*sin(5*t + phi)
half_offset = x * wide * (1 - 0.39*t**5)
```

5. Tăng `bend` ở lá ngoài, nhất là cói. Thêm dao động bên và hướng gió tĩnh. Độ gập tăng dần sau điểm k giúp giảm góc nhọn. Bản V4 chưa có hoạt ảnh gió. Giảm xác suất chọn vật liệu Dry theo độ cao tầng nguồn bằng hệ số 2,4 / 1,08 / 0,15 / 0,03 / 0. Ảnh màu gốc vẫn có thể chứa đầu lá úa.
6. Giữ seed chính `8261 + index*97 + typ*431` và seed lõi `719 + index + typ*41` khi so hai lần chỉnh. `typ` lần lượt là 0, 1, 2 cho TallGrass, Sedge, Cattail. `index` từ 0 đến 4 tương ứng Young, Mature, Late, Bank, Wild. Đổi seed sau khi đã chọn được dáng.
7. Với nến, dựng thân nghiêng có độ cong nhẹ, bông thuôn và biến thiên bán kính theo trục lẫn chu vi. Thêm noise, bump, lớp sợi nhỏ và vài vùng lông tơ. LOD0 có 1.790 sợi mỗi bông. Giữ phần bông và nhánh hạt cỏ dài là chi tiết riêng của dự án. Không dùng số liệu UV lá để đánh giá chúng.

### Thông số tham chiếu của nhóm vật liệu Medium 02

| Preset | Dead Amount | Hue | Value | Saturation | Wetness | Translucency |
|---|---:|---:|---:|---:|---:|---:|
| Gốc tải về | 0 | 0.500 | 0.500 | 1.00 | 0 | 0.30 |
| V4 Fresh | 0 | 0.536 | 0.620 | 1.16 | 0.055 | 0.30 |
| V4 Sun | 0 | 0.518 | 0.745 | 1.16 | 0.055 | 0.30 |
| V4 Shade | 0 | 0.548 | 0.460 | 1.16 | 0.055 | 0.30 |
| V4 Dry | 0.54 | 0.505 | 0.510 | 1.00 | 0.055 | 0.30 |

Các giá trị trên là đầu vào của nhóm shader cụ thể trên **bản sao**. V4 cố ý xanh hơn cho bờ ẩm. Với bộ lá mới, bắt đầu từ giá trị native của bộ đó rồi so ảnh. Không gán các số này cho rêu, đá hoặc gỗ. Wetness tĩnh không tự đọc khoảng cách tới nước.

| Bụi Mature | Tâm mọc | Cao trên đất | Tam giác LOD0 / 1 / 2 | Điểm phải soi |
|---|---:|---:|---|---|
| [Cỏ lá dài](ArtSource/MarshStudio/V4/TallGrass_review.png) | 5 | 0,967 m | 11.581 / 7.171 / 4.620 | Ngọn hạt mảnh, không lặp thành hàng |
| [Cói](ArtSource/MarshStudio/V4/Sedge_review.png) | 6 | 0,674 m | 10.020 / 6.336 / 3.324 | Lá ngoài rủ, tránh tỏa tròn như cây chậu |
| [Nến](ArtSource/MarshStudio/V4/Cattail_review.png) | 4 | 1,515 m | 15.981 / 5.065 / 2.614 | Độ xốp của bông và chỗ tiếp thân |

### Tái tạo bộ V4 trong thư mục thử

Chỉ dùng khi cần tái tạo đúng bộ cỏ. Mã này đọc file nguồn, đặt lại cảnh làm việc trong tiến trình nền và ghi các file đầu ra cùng thư mục script. Không chạy trực tiếp trong cửa sổ đang mở hồ. Không chạy đè V4. Ví dụ PowerShell dưới đây chạy từ thư mục chứa tài liệu, tạo thư mục anh em với V4 để giữ đường dẫn tương đối. Cần Blender đúng đường dẫn, Python có Pillow cho bảng ảnh, các ảnh gốc và V3 vẫn ở vị trí cũ.

```powershell
$blender = 'C:\Program Files\Blender Foundation\Blender 5.2\blender.exe'
$studio = Join-Path (Get-Location) 'ArtSource\MarshStudio'
$source = Join-Path $studio 'V4'
$work = Join-Path $studio ('ThuV4_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff'))
New-Item -ItemType Directory -Path $work -ErrorAction Stop | Out-Null
foreach ($name in 'generate.py','check.py','orbit.py','sheets.py') {
    Copy-Item -LiteralPath (Join-Path $source $name) -Destination $work
}
Push-Location $work
try {
    foreach ($stage in 'generate.py','check.py','orbit.py') {
        & $blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P $stage
        if ($LASTEXITCODE -ne 0) { throw "Lỗi Blender ở $stage" }
    }
    python sheets.py
    if ($LASTEXITCODE -ne 0) { throw 'Không ghép được bảng ảnh' }
} finally {
    Pop-Location
}
```

- [generate.py](ArtSource/MarshStudio/V4/generate.py) tạo file và ảnh. [check.py](ArtSource/MarshStudio/V4/check.py) mở lại để kiểm tra 15 mesh mỗi bộ, texture đóng gói, hình học và ba góc. [orbit.py](ArtSource/MarshStudio/V4/orbit.py) tạo tám góc. [sheets.py](ArtSource/MarshStudio/V4/sheets.py) ghép ảnh từ thư mục hiện hành.
- [audit.py](ArtSource/MarshStudio/V4/audit.py) và [materials.py](ArtSource/MarshStudio/V4/materials.py) tham chiếu đích danh V3, V4. Để đo bản thử, sao chép hai script vào thư mục thử, thay tên phiên bản cần đọc bằng tên thư mục thử trong vòng lặp phiên bản, xác minh đường dẫn rồi chạy từng script như trên. Không dùng kết quả cũ để xác nhận bản mới.
- Với **loại asset khác**, viết quy trình riêng cho hình học, shader, tập đối tượng, camera và tiêu chí kiểm tra. Bộ mã cỏ cố định tên, số lượng và các slot vật liệu. Không đổi mỗi tên file rồi áp cho đá hoặc cầu.

## 5. Chuyển phong cách sang tài nguyên khác

| Loại | Làm gì để đồng bộ | Dấu hiệu phải sửa |
|---|---|---|
| Dương xỉ | So màu với lớp cỏ râm và rêu. Lá non dựng, lá ngoài cong, nhiều tầng. Đặt dự kiến ở đất ẩm có bóng | Mặt lá bóng nhựa, lá xếp đều, mọc xuyên đá |
| Cây rừng | Tách thân, cành cấp lớn và cụm tán. Giữ khe nắng, gốc chịu lực. So kích thước thân với người và bến | Tán thành quả cầu, cây xa có tương phản mạnh hơn điểm câu |
| Đá và rêu | Khớp tỷ lệ vết nứt, mặt lộ thiên khô hơn chân đá. Kiểm tra lưng, chân và vùng tiếp nước | Mặt sau đen, khe xuyên sáng, đá nổi, rêu phủ đồng đều |
| Bến, cầu, thuyền | Vân gỗ theo thớ, bo cạnh theo tỷ lệ thật, sẫm gần nước, có điểm chịu lực và dấu mòn ở chỗ đi lại | Ván trơn như nhựa, từng tấm lặp vân, lệch chiều cao bước chân |
| Hoa và cây điểm nhấn | Lấy màu và chủng loại từ ảnh chủ dự án cung cấp. Thử vài cụm nhỏ trên nền cỏ | Cạnh tranh với phao, lấn màu rừng hồng, lặp đều |

**Ví dụ xử lý ảnh mới.** Với ảnh dương xỉ xanh chụp dưới đèn trắng, lấy số tầng lá và độ cong từ ảnh. Dùng cỏ Medium 01 làm mốc tỷ lệ, sắc rêu của Rock Moss để kiểm tra vùng bóng và Medium 02 để so độ xuyên sáng. Render một cụm riêng cạnh hai mẫu chuẩn. Nếu thân quá vàng chỉ ở ảnh ngược sáng, kiểm tra nguồn sáng và shader trước khi làm xanh toàn cây.

## 6. Duyệt mẫu và quyết định

### Kiểm tra trong studio

- [ ] Mở lại file trong phiên sạch. Kiểm tra texture, UV, normal, số tam giác từng LOD, mặt diện tích 0, đường viền và vị trí pivot. Kiểm tra từng biến thể ở đúng mức hiển thị.
- [ ] Chụp tám hướng từ 0° đến 315° cách 45°, thêm góc cao, sát đất, mặt sau và cận vật liệu. Đổi vị trí khi góc bị che. Tám ảnh chỉ lấy mẫu các hướng. Kiểm tra thêm chi tiết có rủi ro.
- [ ] Để tái lập ảnh đối chiếu V4, dùng Cycles, camera trực giao, AgX Medium High Contrast, World RGB 0,75, Exposure 1,25, hai Sun năng lượng 2,8 và 2, ảnh 640 × 640. Ảnh xoay dùng Exposure 0,54. Không so độ sáng trực tiếp giữa hai bộ ảnh.
- [ ] Với thực vật, kiểm tra từng phần lá độc lập có điểm ở hoặc dưới mặt phẳng gốc. Với cành, hoa, bông và phụ kiện, kiểm tra điểm nối với thân. Với đá, kiểm tra chân đỡ và mặt cắt. Không áp phép thử chạm đất cho mọi chi tiết.
- [ ] Xem màu trên nền trung tính và bên cạnh mẫu đã tải. Đánh giá riêng hình dáng, vân, độ bóng, phản ứng ngược sáng, tỷ lệ, độ tự nhiên và sự hợp môi trường. Đưa ra kết luận cho từng loại, chỉ rõ chỗ yếu và góc nhìn dễ lộ nhất.
- [ ] Bàn giao file độc lập, ảnh các biến thể, ảnh gốc / bản trước / bản mới, góc xoay, nguồn, thông số, lỗi còn lại. Phân biệt đề xuất của người dựng với quyết định của chủ dự án.

**Đọc số liệu đúng cách.** V4 có 45 mesh qua ba mức chi tiết, 117.526 mặt lá khớp bộ tọa độ UV nguồn, 6.504 phần lá liên thông và 0 phần hoàn toàn trên mặt phẳng thử. Đây là số cộng qua nhiều phiên bản LOD. Không suy ra mức giống thị giác 99%, không khẳng định không xuyên đá trên địa hình thật. [Kết quả UV và tiếp đất](ArtSource/MarshStudio/V4/audit.json) · [Số liệu lưới](ArtSource/MarshStudio/V4/metrics.json) · [Diện tích vật liệu khô](ArtSource/MarshStudio/V4/materials.json)

### Chỉ sau khi được duyệt đưa vào hồ

1. Đọc [tiến độ](TIEN-DO.md) để chọn file hiện hành. Tại thời điểm viết là `ArtSource/Blender/FishingLake_MarshV4.blend`. Bảo toàn thay đổi chưa lưu, tạo bản sao làm việc. Giữ camera Master, hai camera TPS và các nhóm V4 được duyệt.
2. Thử một vùng nhỏ. Kiểm tra tỷ lệ thật cạnh đá, nền, nước và người. Dùng `Grass_Density` và `Grass_Exclusion` kết hợp độ dốc, độ ẩm và lớp đá thực. Loại nước sâu, mặt đá, lối đi và vùng thao tác câu. Kiểm tra cả bán kính bụi và phần lá xòe. Cói ở đất ẩm, cỏ nến theo ảnh chuẩn ở tiền cảnh và theo cụm mép nước tại các vùng khác, cỏ thấp ở vùng chuyển tiếp.
3. Nếu mở rộng toàn hồ, phối cả mặt sau gò, bờ xa và góc khuất. Ban đầu chỉ tương tác ở bờ gần. Giữ bến, thuyền, khoảng nước câu, thác và gò đúng [phạm vi](Quy-trinh-Happy-Game.md).
4. Kiểm tra Master, TPS trên hai cầu và dọc bờ, góc thấp ngược sáng, 360° hai bờ. Với vệt đen, xem Solid và mặt trước/sau, soi khe từ phía đối diện, kiểm tra normal, vật liệu và bóng. Giữ bóng đổ tự nhiên. Không nâng sáng hàng loạt để che khe hở.
5. Theo [quy trình hồ](.agents/skills/happy-game-lake/SKILL.md), chạy kiểm tra trên bản lưu mới trong Blender nền. Xem [audit_exact.py](ArtSource/Blender/audit_exact.py), [audit_banks.py](ArtSource/Blender/audit_banks.py), [audit_hidden.py](ArtSource/Blender/audit_hidden.py) và [audit_polygrass.py](ArtSource/Blender/audit_polygrass.py). Bộ chọn đá dựa vào tên và lưới hiện hành. Cập nhật bộ chọn và phép thử khi thêm loại mới. Kiểm tra danh sách rỗng, AIR, BURIED, WALK, EDGE, ảnh chân vách và mức tải. Sửa rồi quét lại. Chỉ cập nhật tiến độ cảnh với kết quả đã kiểm chứng.

### Phiếu bàn giao ngắn

```text
Tên / phiên bản / file / nguồn / quyền sử dụng
Ảnh mới quyết định đặc điểm nào / mẫu cũ nào dùng để so
Kích thước thật / pivot / biến thể / LOD / chi phí hiển thị
Thay đổi về dáng / màu / phản xạ / chi tiết / lý do
Kết quả góc gần, xa, ngược sáng và 360° / ảnh minh chứng
Lỗi còn lại / giả định / việc chưa kiểm tra
Đề xuất của người dựng và lý do
Chủ dự án đã duyệt mẫu nào / đã cho phép đưa vào hồ hay chưa
```
