# Happy Game · Hồ câu cá

Mở [tiến độ và việc tiếp theo](TIEN-DO.md) trước khi chỉnh. [Quy trình Blender](.agents/skills/happy-game-lake/SKILL.md) và [AGENTS.md](AGENTS.md) ghi cách kiểm tra sau mỗi thay đổi.

![Góc toàn cảnh](ArtSource/Previews/Seams_Master.png)

## Tiếp tục trên máy khác

Cài Git LFS trước khi clone. Sau khi vào thư mục kho, chạy các lệnh sau.

~~~powershell
git lfs install --local
git lfs pull
git lfs fsck
~~~

Mở [HappyGame_FishingLake.blend](ArtSource/Blender/HappyGame_FishingLake.blend) bằng Blender 5.3.1. Giữ nguyên cấu trúc ArtSource vì texture dùng đường dẫn tương đối. Kiểm tra File → External Data → Report Missing Files. Chọn Z → Rendered để xem vật liệu. Cảnh dùng Cycles với giới hạn texture 1K để giảm bộ nhớ, dữ liệu nguồn vẫn là 4K.

## Kiểm tra từ thư mục gốc

Dùng Blender trong PATH hoặc thay blender bằng đường dẫn cài đặt. Các lệnh chạy ở tiến trình riêng. Lệnh thứ hai cập nhật ảnh Audit_banks.png trong Previews.

~~~powershell
blender -b ArtSource/Blender/HappyGame_FishingLake.blend --python-exit-code 1 -P ArtSource/Blender/audit_exact.py
blender -b ArtSource/Blender/HappyGame_FishingLake.blend --python-exit-code 1 -P ArtSource/Blender/audit_banks.py
~~~

Đọc kết quả kiểm tra kể cả khi lệnh trả về 0. Chọn lần lượt camera Master và TPS west/east trong Blender để render đối chiếu, sau đó trả camera về Master. Các script tạo cảnh khác là lịch sử từng bước, có thể ghi đè file và phụ thuộc bản sao tạm ngoài Git.

[Bản Web thử nghiệm](HappyGame-Web/README.md) có địa hình riêng. Thay đổi trong Blender chưa đồng bộ sang Web hoặc UE5.
