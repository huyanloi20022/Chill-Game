# Happy Game · Phạm vi cảnh câu cá

**Một màn hình, một hồ, một hoạt động duy nhất là câu cá ở mặt hồ phía trước.** Khung cảnh bên trong ảnh gốc là giới hạn dựng cảnh. Viền trắng, chữ và nét khoanh chỉ dùng để chỉ vị trí.

![Sơ đồ giới hạn cảnh do chủ dự án đánh dấu](ArtSource/Concepts/HappyGame_Fishing_Scope.png)

## Ranh giới đã chốt

| Vùng | Dựng đến đâu thì dừng |
|---|---|
| Chính diện | Giữ mặt hồ, bến gỗ, cầu bên phải, thuyền và lau sậy như ảnh gốc. Chừa tầm nhìn thoáng tới phao câu. |
| Hậu cảnh khoanh đen | Khóa nguyên bố cục bờ xa, nhà, rừng, núi và trời. Chỉ dùng làm nền. Không dựng thêm phía sau hoặc tạo đường đi tới đó. |
| Mép trái | Thêm một thác từ vách đá hiện có đổ thẳng xuống hồ. Dừng ở mép thác, không dựng thượng nguồn. |
| Mép phải | Đắp gò đất vừa đủ khuất tầm nhìn ra ngoài. Dừng ngay sau đỉnh gò. |
| Sau camera | Nối tiếp chính gò đất bên phải vòng ra sau lưng camera để khép cảnh. Không dựng thêm phía ngoài gò. |

## Di chuyển tự do trong phạm vi ven hồ

Người chơi tự chọn chỗ đứng câu trên toàn bộ phần bờ gần trong ranh giới đã chốt và trên cả hai cầu gỗ, gồm bến ngang bên trái và cầu chéo bên phải. Có thể đi từ bờ lên từng cầu, ra tận đầu cầu và quay lại bờ. Không mở đường sang bờ xa, vượt thác hay đi ra sau gò đất.

## Góc chơi đã chốt · Góc nhìn thứ ba (TPS)

Camera bám theo nhân vật khi đi dọc bờ và trên cả hai cầu. Khi câu, giữ nhân vật và vùng thả phao trong tầm nhìn. Ảnh toàn cảnh dùng để đối chiếu môi trường khi dựng.

**Cấu hình thử cho bản dựng thô** — Đặt camera sau lưng, cao hơn vai và lệch nhẹ sang phải để nhân vật nằm ở một phần ba bên trái khung hình. Giữ khoảng nước thoáng phía trước đầu cần. Giới hạn góc xoay theo mép cảnh hiện có. Nếu lộ phần chưa dựng, chỉnh camera trong phạm vi hồ.

Đặt nhân vật mẫu, cần và phao trên bản dựng thô. Thử tư thế ném, chờ và kéo cá. Khi phao ở trên nước, kiểm tra đầu, vai và cần không che phao. Chốt khoảng cách, góc xoay và FOV sau khi thử trong UE5.

## Cơ chế đã chốt · Câu cá bán chân thực

1. **Điều chỉnh lực ném.** Người chơi chọn lực để thả phao gần hoặc xa trên mặt hồ phía trước.
2. **Chờ cá cắn.** Quan sát phao để nhận biết thời điểm cá cắn.
3. **Giật cần.** Người chơi chủ động giật cần khi cá cắn để móc cá.
4. **Điều chỉnh lực kéo.** Kéo để đưa cá về gần. Khi cá giãy mạnh, giảm lực để tránh đứt dây. Tăng lực trở lại khi dây bớt căng.

### Đề xuất cho bản thử đầu tiên

- Phao chìm rõ khi cá cắn, khác với nhịp nhấp nhô do sóng. Giật quá sớm hoặc quá muộn sẽ hụt cá.
- Phân biệt lực kéo do người chơi điều chỉnh với độ căng dây do cả người chơi và cá tác động. Dùng độ cong của cần để báo nguy trước khi dây đứt. Cho người chơi đủ thời gian giảm lực.
- Đưa cá về đến vị trí đứng câu thì bắt được cá. Sau khi bắt được, giật hụt hoặc đứt dây, người chơi có thể ném lại ngay tại chỗ.
- Thử từ bờ và từng cầu với hai mức lực ném. Kiểm tra phao rơi xa hơn khi tăng lực cùng hướng ném. Thử giật đúng và sai thời điểm. Khi cá giãy, đối chiếu hai trường hợp giảm lực kịp để giữ cá và kéo quá mạnh kéo dài khiến dây đứt.

Phím điều khiển, thời gian phản ứng và ngưỡng đứt dây sẽ được cân chỉnh khi chơi thử.

## Trình tự kiểm tra

1. Căn góc toàn cảnh theo [ảnh sạch](ArtSource/Concepts/HappyGame_Style_Master.png). Đối chiếu vị trí bến ngang, cầu chéo, thuyền và đường bờ xa. Sau đó kiểm tra từ camera TPS dọc bờ và trên cả hai cầu.
2. Hoàn thiện phần hồ nhìn thấy, thêm thác trái và gò đất liền mạch bên phải – phía sau. Chỉ làm phần cần thiết để không lộ khe hở.
3. Đi thử từ đầu bến trái về bờ, dọc bờ sang tận đầu cầu phải rồi quay lại. Kiểm tra các điểm nối không bị kẹt, camera không xuyên địa hình hay lộ mép cảnh khi đổi hướng. Kiểm tra góc câu từ bờ và trên từng cầu. Phao phải dễ theo dõi trên nền nước, thác không lấn vùng câu, gò không che bến. Khi cả ba điều kiện đạt và các mép đã kín, dừng dựng cảnh.

Không triển khai đảo nông trại, khu khám phá, lối đi mới hay hoạt động phụ. Xem [chuẩn mỹ thuật](Phong-cach-Happy-Game.md) để duyệt hình.
