# Hồ câu cá · bản hiện hành

**Đã chốt lớp cỏ.** Đọc [mục lục tham chiếu](Tham-chieu/README.md) và [mốc 18](Tham-chieu/18-Chot-co.md). Dương xỉ đang ở bước đề xuất. Các mục sau phần hiện hành là lịch sử, kể cả khi tiêu đề cũ ghi “mới nhất”.

Mở [FishingLake_GrassFinishV4.blend](ArtSource/Blender/FishingLake_GrassFinishV4.blend). Collection 06 | Meadow finish • Poly Haven dùng các mẫu cỏ Medium 01 đã có. Giữ vị trí cũ, bãi nến chính, lối xuống hồ, bãi cát và các sườn từ 30° trở lên.

| Vùng chọn | Bụi cũ | Bổ sung | Tăng mật độ | Tăng chiều cao cỏ cũ trừ nến |
|---|---:|---:|---:|---:|
| Chân đá ẩm | 1.148 | 115 | 10% | 5% |
| Hậu cảnh đất tốt | 39.391 | 4.530 | 11,5% | 5% |
| Đồng cỏ ẩm | 15.318 | 1.838 | 12% | 7,5% |
| Sườn thoải | 101.860 | 7.130 | 7% | 0% |

Tổng 262.847 bụi. Điều chỉnh trục Z cục bộ của 55.697 bụi cũ. Vùng chọn dựa vào Grass_Moisture, Grass_Density, Far_Bank, độ dốc và lớp đất xen đá. Tỷ lệ mật độ tính theo số bụi trong từng vùng. [Kiểm tra](ArtSource/Previews/GrassFinish/test.json) không phát hiện tâm trên đá, ngập hoặc hở trên 1 mm. Kiểm tra thêm 2.370.240 mẫu gần gốc mới. Chưa đo FPS trong game hoặc va chạm từng ngọn lá.

[Master](ArtSource/Previews/GrassFinish/Contact_Master.png) · [Góc quanh hồ](ArtSource/Previews/GrassFinish/Contact_360.png) · [Tầm mắt](ArtSource/Previews/GrassFinish/Orbit.png)

# Nhật ký lịch sử

## Bản trước khi tăng nhẹ mật độ

[FishingLake_RockMeadowV4.blend](ArtSource/Blender/FishingLake_RockMeadowV4.blend). Bản MarshV4 bên dưới được giữ làm mốc trước khi bổ sung cỏ quanh đá.

Collection 05 | Rock meadow • Poly Haven gồm 6.590 bụi Medium 01, 934 bụi Medium 02 và 2.195 bụi Bermuda 01. Tổng cộng 9.719 bụi trên 4.062 ô xám trước đây. Mật độ theo Grass_Moisture, độ cao, độ dốc và các cụm tự nhiên. Giữ nguyên các ô cát màu be. Không bật lại bộ đèn phụ hay các mẫu cỏ cũ.

[Phạm vi bổ sung màu đỏ](ArtSource/Previews/RockMeadow/map.png) · [Bờ tây](ArtSource/Previews/RockMeadow/WestDetail.png) · [Bờ đông](ArtSource/Previews/RockMeadow/EastDetail.png) · [Cát](ArtSource/Previews/RockMeadow/Sand.png) · [360°](ArtSource/Previews/RockMeadow/Contact_360.png)

qa_infill.py kiểm tra 9.719 tâm và 1.738.178 mẫu gần gốc, không phát hiện gốc trên đá. Chưa đo từng ngọn lá hoặc hiệu năng chạy trong game. rock_infill.py chỉ dùng để dựng từ bản MarshV4 ban đầu.

## Marsh V4 trước khi thêm cỏ quanh đá

Bản trước [FishingLake_MarshV4.blend](ArtSource/Blender/FishingLake_MarshV4.blend). Đã xóa collection cũ 02 | Marsh, 15 đối tượng phân bố cũ, 15 mẫu nguồn Rush / Sedge / Cattail đời đầu và dữ liệu riêng của chúng theo yêu cầu mới nhất. Không kích hoạt hoặc nhập lại bộ cũ. Giữ ba lớp Poly Haven và ba bộ V4. LOD được chọn theo khu vực, chưa tự đổi khi camera di chuyển.

## Ánh sáng hiện hành

Đã xóa hai đèn Reeds rim và Reeds fill khỏi bản đồ. Giữ hướng ngang của mặt trời, nâng góc cao lên 29°, đặt Sun 3,6 và góc tỏa 3,2°. Bầu trời dùng Strength 0,84. Giữ AgX, màu và vị trí cây. Khi tinh chỉnh cây về sau, dùng ánh sáng toàn cảnh và kiểm tra ở tầm mắt.

[Master](ArtSource/Previews/NaturalLightV4/Contact_Master.png) · [Bãi cỏ từ trên cao](ArtSource/Previews/NaturalLightV4/High.png) · [12 hướng tầm mắt](ArtSource/Previews/NaturalLightV4/Eye360.png) · [TPS tây](ArtSource/Previews/NaturalLightV4/Contact_West.png) · [TPS đông](ArtSource/Previews/NaturalLightV4/Contact_East.png)

## Bố cục cỏ nến trước khi cân ánh sáng

![Ảnh tham chiếu bãi nến tiền cảnh do chủ dự án cung cấp](ArtSource/Concepts/HappyGame_Cattail_Foreground.png)

![Góc Master sau khi phối màu](ArtSource/Previews/WetlandLayoutV4/Master.png)

Đã đối chiếu đủ 66.757 tọa độ XYZ với [dữ liệu Wetlands360](ArtSource/Previews/WetlandLayoutV4/layout.npz). Dùng 46.014 bụi lá dài, 20.517 bụi cói và 226 bụi nến V4. Mỗi điểm có layout_id riêng trong từng loài. Giữ nguyên ba lớp Poly Haven. Kích thước và độ nghiêng theo mẫu V4 và địa hình. Bản này thay thế lần thử 12.646 bụi.

[Ảnh cũ](ArtSource/Previews/Wetlands_Master.png) · [Bãi câu](ArtSource/Previews/WetlandLayoutV4/Bank.png) · [Bờ xa](ArtSource/Previews/WetlandLayoutV4/Far.png) · [Góc sau](ArtSource/Previews/WetlandLayoutV4/Behind.png) · [360°](ArtSource/Previews/WetlandLayoutV4/Contact_360.png)

[Kiểm tra gốc](ArtSource/Previews/WetlandLayoutV4/roots.json) trên 7.274.395 điểm thấp ở lá và thân V4 không phát hiện gốc trên đá hoặc hở quá 1 mm. Trường path đếm 330 tâm bụi trong vùng kiểm tra rộng |X| < 6,5 và 9 < Y < 15, đều ở Y ≤ 11,76. Giữ nguyên vị trí theo ảnh. Chưa kiểm tra va chạm nhân vật hoặc hiệu năng trong game.

Đã phối lá về xanh ô liu, giữ một ít lá khô và bông nâu. Chỉ chỉnh trong bản đồ. Script match_layout_v4.py dựng bố cục, palette_layout_v4.py chỉnh màu trên bản trung gian chưa phối màu. Không cộng màu lặp lại hoặc chạy các script dựng cũ trên bản chính.

[ZIP Happy Game](ArtSource/Originals/HappyGame) · [File giải nén](ArtSource/Models/HappyGame) · [Hướng dẫn dựng và duyệt](Huong-dan-tao-asset-Happy-Game.md). Giữ cả cây thư mục ArtSource để Blender tìm được ảnh.

# Cỏ Poly Haven · bản nền trước V4

[FishingLake_PolyGrass.blend](ArtSource/Blender/FishingLake_PolyGrass.blend) là bản lịch sử. Không dùng bản PolyGrass hoặc Wetlands cũ làm bản chính.

Ba lớp đang dùng là Grass Medium 01 (39.541 cụm), Grass Bermuda 01 (120.649 điểm cỏ nhỏ và lá đơn), Grass Medium 02 (12.568 bụi). Dùng asset gốc 4K trong ArtSource/Models/PolyHaven. Giữ folder texture tương đối. Bản đồ Grass_Density và Grass_Exclusion giới hạn vùng rải. Xem [toàn cảnh](ArtSource/Previews/PolyGrass_Master.png) và [bãi câu](ArtSource/Previews/PolyGrass_Bank.png). Dùng audit_polygrass.py để xem các góc trong Blender nền.

# Thảm cỏ thung lũng · lưu trữ trước V4

[Wetlands360](ArtSource/Blender/FishingLake_Wetlands360.blend) giữ phiên làm việc và thêm bộ 02 | Marsh • sedges and cattails. Có 39.541 cụm Poly Haven bên dưới cùng 46.014 cụm cỏ dài, 20.517 cụm cói, 226 cụm cỏ nến tự dựng. Bản kiểm tra Wetlands đã render 58 góc với audit_wetlands.py. Bán kính chiếu của cụm bổ sung tính từ tâm ô dưới 39,1 cm, trong khoảng đệm 40,5 cm. Đã mở lại Wetlands360 kiểm tra 15 nhóm và 66.757 cụm bổ sung. Chưa thêm hoa, rừng, nhà và cầu.

[Master](ArtSource/Previews/Wetlands_Master.png) · [Bãi câu](ArtSource/Previews/Wetlands_Bank.png) · [Bờ xa](ArtSource/Previews/Wetlands_Far.png) · [Sau gò](ArtSource/Previews/Wetlands_Behind.png)

# Lớp cỏ 3D · bản hiện tại

Mở [FishingLake_Meadow.blend](ArtSource/Blender/FishingLake_Meadow.blend). Nguồn Grass Medium 01 Poly Haven 4K nằm tại ArtSource/Models/PolyHaven/grass_medium_01. Giữ cấu trúc thư mục texture. Đã rải 39.541 cụm bằng Geometry Nodes trên 17 mẫu LOD2, 3 biến thể vật liệu. Địa hình và bản phân vùng gốc giữ nguyên. Chưa thêm hoa, dương xỉ, lau sậy hoặc cây rừng.

Đã xem 53 góc và 3 ảnh bổ sung. audit_meadow.py kiểm tra tâm gốc và bán kính tán theo mặt lưới đã duyệt. Không có gốc vượt vùng chọn hoặc tán vượt đệm đá theo phép đo. Kiểm tra lại nếu đổi mẫu hoặc tỷ lệ. Không thiếu ảnh, AIR 0, BURIED 0, WALK rỗng.

[Bãi câu](ArtSource/Previews/Meadow_Bank.png) · [Toàn cảnh](ArtSource/Previews/Meadow_Master.png) · [8 hướng](ArtSource/Previews/Meadow_360.png) · [Góc ngược](ArtSource/Previews/Meadow_Return.png)

# Toàn hồ 360° · Bản phân vùng chờ duyệt

[Grass360](ArtSource/Blender/FishingLake_Grass360.blend) và [bản đồ](ArtSource/Previews/Grass360.png) thay GrassZones. Dùng FishingLake_Solid.blend làm nền. Phối tài nguyên toàn hồ, gồm bờ xa, ngay từ giai đoạn dựng cảnh. Tương tác ban đầu giới hạn ở tiền cảnh. Bỏ giới hạn khóa hậu cảnh cũ.

Grass_Plan là màu xem trước, Grass_Density là mật độ tương đối trên mặt lưới. Far_Bank đánh dấu vùng mới, không phải ranh giới va chạm. Fern_Suitability, Reed_Suitability và Tree_Suitability chỉ là gợi ý. Chưa rải asset thật. Duyệt cỏ trước, kiểm tra lại kích thước cụm, đá, mép nước và lối đi trước khi trồng. Các mục bên dưới là lịch sử.

# Bản mới nhất · Hoàn thiện chân vách

Mở [FishingLake_Solid.blend](ArtSource/Blender/FishingLake_Solid.blend). Thay vật liệu Bedrock dùng chung của các mặt nối bằng vân đá 3D. Bổ sung 18 khối đá ở các cụm lỗi. Giữ ánh sáng cũ. 1.080 đối tượng đá. AIR 0, BURIED 0, WALK rỗng, không thiếu ảnh, 0 mặt đá suy biến. Đã xem 53 góc và hai góc bổ sung bằng audit_shore_view.py.

[Bờ trước](ArtSource/Previews/ShoreBefore.png) · [Bờ sau](ArtSource/Previews/ShoreSolid.png) · [Lưng vách](ArtSource/Previews/WestSolid.png) · [360°](ArtSource/Previews/Solid_360.png)

# Kiểm tra lưới · bản mới nhất

Mở [FishingLake_Refined.blend](ArtSource/Blender/FishingLake_Refined.blend). Đã tách đỉnh trùng trên ba vách rock_face_02 để sửa 24 mặt suy biến. Shape key Contact | east cliff toe nâng đất cục bộ dưới rock_face_01.004. Giữ nguyên đèn và bóng. Chạy audit_faces.py trên bản lưu bằng Blender nền, không còn mặt đá diện tích 0, 4.680 tia quanh bốn điểm cũ đều thấy mặt trước. Đã render 53 góc. Không phát hiện đá nổi, đá chôn hoàn toàn, ảnh thiếu hay biên vách hở trên đất trong phép đo.

[Toàn cảnh](ArtSource/Previews/Refined_Master.png) · [Sát vách](ArtSource/Previews/Refined_side.png) · [360°](ArtSource/Previews/Refined_360.png) · [Lưng vách](ArtSource/Previews/Refined_reverse0.png) · [Trên cao](ArtSource/Previews/Refined_reverse1.png)

# Bản mới nhất · Kiểm tra góc khuất

Mở [FishingLake_Banks.blend](ArtSource/Blender/FishingLake_Banks.blend). Đã nối lưng 10 vách xuống dưới đất, xử lý biên đá rêu và thêm 11 đá đỡ. 1.062 đá, 2.339.942 tam giác. AIR 0, BURIED 0, WALK rỗng, không thiếu ảnh. 11 mẫu mỗi cạnh biên của vách đều nằm dưới đất ít nhất 47 cm. Còn bóng tối dưới mỏm nhô và cần xem EDGE khi đặt cầu. Kiểm tra 53 góc bằng audit_hidden.py theo AGENTS.md.

[Đo cạnh](ArtSource/Previews/Contact_test.csv) · [Sát sườn](ArtSource/Previews/Contact_side.png) · [Lưng vách](ArtSource/Previews/Contact_reverse0.png) · [Vòng ngoài](ArtSource/Previews/Contact_reverse1.png) · [Ven hồ](ArtSource/Previews/Contact_360.png)

# Bản chỉnh 360° trong Blender 5.2.2

Mở [FishingLake_Ridge.blend](ArtSource/Blender/FishingLake_Ridge.blend) để xem bản mới. Giữ HappyGame_FishingLake.blend làm bản gốc 5.3.1. Mười cụm đá bổ sung nằm trong collection Slope | outcrops and scree. Vật liệu nền dùng độ dốc, khoảng cách tới đá và vùng chuyển tiếp ven hồ.

Đã mở lại bản lưu và chạy audit_exact.py. Tổng 1.051 đối tượng đá, 2.256.359 tam giác đá. AIR 0, BURIED 0, WALK rỗng, không thiếu ảnh. Kiểm tra lại EDGE khi đặt cầu. Vệt nắng bên trái ảnh TPS đông còn sáng. Chưa thêm cỏ 3D, cây và hậu cảnh.

[Master](ArtSource/Previews/Ridge_Master.png) · [8 hướng](ArtSource/Previews/Ridge_360.png) · [Tây](ArtSource/Previews/Ridge_West.png) · [Đông](ArtSource/Previews/Ridge_East.png)

# Bàn giao cảnh hồ · 30/12/2026

**Điểm tiếp tục** — Giữ bản phối đất và đá hiện tại. Chưa thêm cầu gỗ trong Blender. Nếu tiếp tục phần môi trường, đề xuất thử các cụm cỏ thấp, lau sậy và dương xỉ ở chân đá, chừa bãi câu và khoảng nhìn phao. Chờ chỉ dẫn trước khi dựng cầu.

## Các mốc đã thực hiện

1. Dựng lưới địa hình trắng và camera toàn cảnh, TPS trái và phải. Căn theo [ảnh chuẩn](ArtSource/Concepts/HappyGame_Style_Master.png) và [giới hạn cảnh](ArtSource/Concepts/HappyGame_Fishing_Scope.png).
2. Chỉnh bờ, gò phải và gò sau bằng shape key. Đáy sâu khoảng 4,28 m dưới Z = 0. Thêm nước thử, gợn chạy theo frame, ánh sáng và phản chiếu.
3. Phối [Leafy Grass](https://polyhaven.com/a/leafy_grass), [Forest Sand 01](https://polyhaven.com/a/forrest_sand_01), [Mud Forest](https://polyhaven.com/a/mud_forest) trong ArtSource/Textures/PolyHaven.
4. Dựng vách và bờ với [Rock Face 02](https://polyhaven.com/a/rock_face_02), [Rock Face 01](https://polyhaven.com/a/rock_face_01), [Rock Moss Set 01](https://polyhaven.com/a/rock_moss_set_01) trong ArtSource/Models/PolyHaven. Giảm lưới đá từ 9.478.062 xuống 1.842.818 tam giác tính theo các đối tượng trong cảnh.
5. Bo mỏm nhọn rock_face_02.002, nâng đất phía sau, phối rêu ở mép tiếp xúc. Đã sửa một thềm bị lấp và quét lại. Giữ kết quả cuối ở file chính trong README.

## Lần kiểm tra cuối trong Blender

[Toàn cảnh](ArtSource/Previews/Seams_Master.png) · [8 hướng](ArtSource/Previews/Seams_360.png) · [TPS trái](ArtSource/Previews/Seams_West.png) · [TPS phải](ArtSource/Previews/Seams_East.png)

881 đối tượng đá. Không phát hiện đá nổi hoàn toàn, đá bị chôn hoàn toàn, file ảnh thiếu hoặc đá cao trên 10 cm trong ô đi thử. Đá sát mép nước còn cần xem khi đặt cầu. Độ dốc lớn nhất khoảng 59,8° ở vách. Vài cạnh đá còn rõ khi nhìn gần.

## Phần còn lại

Cỏ 3D, lau sậy, cây, thác trái, hậu cảnh khóa theo ảnh, thuyền và hai cầu. Dựng cảnh Blender theo [phạm vi](Quy-trinh-Happy-Game.md) và [chuẩn mỹ thuật](Phong-cach-Happy-Game.md). Không mở rộng hồ hay thêm hoạt động.

Bản lưu cục bộ trung gian, ZIP ngoài thư mục [sáu bộ gốc](ArtSource/Originals/PolyHaven), concept đảo cũ không thuộc bản Git. Dùng file chính sau khi kéo LFS. Không chạy lại các script tạo cảnh để mở dự án.

## Kiểm tra bóng dưới mỏm

Trên FishingLake_Banks.blend đã đối chiếu 53 góc và 10 ảnh màu phân loại vật liệu không bóng (Contact_unlit.png). Bốn vùng trọng tâm đều có đá che nắng, 468/468 tia. Bốn mẫu bổ sung thấy mặt sau phần nối rock_face_01.004 nhưng các cạnh nối nhất quán. Ba rock_face_02 có 24 mặt diện tích 0, không phát hiện khe xuyên sáng tương ứng. Chưa chỉnh hình học. Dùng audit_shadows.py sau audit_hidden.py trên cùng bản cảnh. Kết quả phụ thuộc camera và độ phân giải hiện tại.

## Đề xuất lớp cỏ 3D chờ duyệt

FishingLake_Solid.blend là nền đã chốt. FishingLake_GrassZones.blend là bản sao để duyệt Grass_Plan (Solid, Color Attribute). Mật độ theo FACE trong Grass_Density, Grass_Moisture là chỉ số tương đối, Grass_Exclusion đánh dấu đá và đệm. [Bản đồ](ArtSource/Previews/GrassPlan.png) và [ô dự kiến](ArtSource/Previews/Grass_sites.csv). 44.138 ô 20 cm có mật độ dương, không phải số bụi. Phải kiểm tra lại bán kính sau khi nhập asset, gồm nghiêng, tỷ lệ và tán lá. Không rải nếu vùng lá giao đá, nước hoặc vùng đã chừa. Chưa trồng cỏ thật.

## Cập nhật bãi câu

Dùng FishingLake_GrassBank_v2.blend và GrassBank_detail.png thay phân vùng bãi câu cũ. Cỏ dày ở giữa tiền cảnh lệch phải, giữ lối thuyền trái và hai đầu cầu. Chưa rải asset 3D.
