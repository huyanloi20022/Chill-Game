# Happy Game · Web 3D 0.3 · Cảnh hồ

Mở index.html bằng Edge hoặc Chrome có WebGL. Trang chạy ngoại tuyến. V chuyển giữa góc tổng thể và TPS. Nhấn ? ở góc TPS để xem phím điều khiển.

## Blender và Web

- ArtSource/Blender/LakeNature.blend chứa thư viện 9 mẫu gồm hai cây, hai bụi, cỏ và bốn khối đá. Tọa độ của chúng trong thư viện dùng để xem từng mẫu. Bố cục hồ do landscape.js và nature.js đặt theo địa hình.
- Mở tệp này trong Blender để sửa hình học. Giữ tên đối tượng, tên vật liệu và gốc tọa độ từng mẫu. Xuất glTF Binary, Y Up vào ArtSource/Exports/LakeNature.glb. Chạy node build.cjs trong HappyGame-Web và mở lại index.html. Màu cuối được điều chỉnh trong nature.js.
- lake_nature.py tạo lại thư viện gốc bằng Blender. Chạy lại script sẽ ghi đè .blend và .glb hiện có. Lưu riêng các chỉnh sửa thủ công trước khi tái tạo thư viện.
- Hậu cảnh dùng ảnh mẫu gốc. game.js tạo mặt nước và sóng. nature.js dựng ảnh phản chiếu bằng camera đối xứng qua mặt nước khi góc nhìn thay đổi. Khi camera đứng yên, ảnh phản chiếu được dùng lại và shader tiếp tục tạo gợn.
- Chạy node test.cjs để thử logic câu và đường đi giữa hai cầu. Đây là kiểm thử logic, không đo FPS. Nếu thiếu thư viện, chạy npm ci. npm start dựng lại trang và phục vụ trên http://127.0.0.1:5173.
