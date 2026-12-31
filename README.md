# Happy Game · Hồ câu cá

Bắt đầu tại [mục lục các mốc đã chốt](Tham-chieu/README.md). Kiểm tra [tiến độ](TIEN-DO.md) trước khi chỉnh. [Quy trình Blender](.agents/skills/happy-game-lake/SKILL.md) và [AGENTS.md](AGENTS.md) ghi cách kiểm tra sau mỗi thay đổi.

![Góc toàn cảnh](ArtSource/Previews/GrassFinish/Contact_Master.png)

## Tiếp tục trên máy khác

Cài Git LFS trước khi clone. Sau khi vào thư mục kho, chạy các lệnh sau.

~~~powershell
git lfs install --local
git lfs pull
git lfs fsck
~~~

Mở [FishingLake_GrassFinishV4.blend](ArtSource/Blender/FishingLake_GrassFinishV4.blend) bằng Blender 5.2.2 LTS. HappyGame_FishingLake.blend là bản gốc 5.3.1. Khi chuyển máy, kiểm tra cả các bản lưu và nguồn cục bộ ngoài Git. Giữ nguyên cấu trúc ArtSource vì texture dùng đường dẫn tương đối. Kiểm tra File → External Data → Report Missing Files. Chọn Z → Rendered để xem vật liệu. Cảnh dùng Cycles với giới hạn texture 1K để giảm bộ nhớ, dữ liệu nguồn vẫn là 4K.

## Kiểm tra từ thư mục gốc

Dùng [bảng kiểm tra](Tham-chieu/Kiem-tra.md) và [mẫu ghi đợt mới](Tham-chieu/Mau-moc.md).

Dùng Blender trong PATH hoặc thay blender bằng đường dẫn cài đặt. Các lệnh chạy ở tiến trình riêng. Lệnh thứ hai cập nhật ảnh Audit_banks.png trong Previews.

~~~powershell
blender -b ArtSource/Blender/FishingLake_GrassFinishV4.blend --python-exit-code 1 -P ArtSource/Blender/audit_exact.py
blender -b ArtSource/Blender/FishingLake_GrassFinishV4.blend --python-exit-code 1 -P ArtSource/Blender/audit_banks.py
~~~

Đọc kết quả kiểm tra kể cả khi lệnh trả về 0. Chọn lần lượt camera Master và TPS west/east trong Blender để render đối chiếu, sau đó trả camera về Master. Các script tạo cảnh khác là lịch sử từng bước, có thể ghi đè file và phụ thuộc bản sao tạm ngoài Git.

[LakeNature.blend](ArtSource/Blender/LakeNature.blend) là thư viện mẫu cây, bụi, cỏ và đá riêng. Script lake_nature.py tạo lại thư viện và ghi đè tệp này.

## Sáu bộ tài nguyên 4K gốc

[Thư mục ZIP Poly Haven](ArtSource/Originals/PolyHaven) chứa Leafy Grass, Forest Sand 01, Mud Forest, Rock Face 01, Rock Face 02 và Rock Moss Set 01. Kiểm tra bản tải bằng [SHA256SUMS](ArtSource/Originals/PolyHaven/SHA256SUMS). Blender dùng các tệp đã giải nén trong ArtSource/Textures và ArtSource/Models, nên chỉ cần giải nén ZIP khi khôi phục nguồn.
