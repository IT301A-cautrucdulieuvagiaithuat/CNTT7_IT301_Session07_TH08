# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hai quầy | Không nhập | Chuỗi hàng chờ quầy 1 và quầy 2 dạng `101 -> 104 -> None` | Không có |
| Khách vào quầy | Số quầy `str`: `"1"` hoặc `"2"` | Số thứ tự mới đã được cấp và quầy nhận khách | `Lỗi: Quầy phải là 1 hoặc 2` |
| Đóng quầy 2 | Không nhập | Số khách đã chuyển sang quầy 1 | Không có |
| Phục vụ khách | Số quầy `str`: `"1"` hoặc `"2"` | Số khách được phục vụ | `Lỗi: Quầy phải là 1 hoặc 2`; `Lỗi: Quầy <k> không có khách` |
| Đo hai giải pháp | Không nhập trực tiếp | Bảng thời gian cho các kích thước 500, 1.000, 2.000 | Không có |
| Thoát | Không nhập | Thông báo kết thúc chương trình | Không có |

## 2. Luồng chương trình

Chương trình khởi tạo hai danh sách liên kết cho hai quầy và số thứ tự tiếp theo là `111`. Người dùng chọn chức năng trên menu:

1. In toàn bộ hàng chờ của hai quầy.
2. Nhập quầy 1 hoặc 2, cấp số thứ tự tăng dần và thêm khách vào cuối hàng.
3. Gộp hàng quầy 2 vào quầy 1 theo thứ tự số, sau đó để quầy 2 rỗng.
4. Nhập quầy cần phục vụ và lấy khách đầu hàng.
5. Tạo từng cặp danh sách mới và đo thời gian gộp hàng hai cách.
6. Kết thúc vòng lặp.

Nếu dữ liệu quầy không hợp lệ, bắt `ValueError` và in thông báo `Lỗi: <nội dung>`. Nếu quầy rỗng, bắt `ValueError` từ hàm `serve`.

## 3. Hai giải pháp

### Giải pháp 1

Duyệt đồng thời hai danh sách liên kết bằng hai con trỏ `left` và `right`. Luôn chọn node có số thứ tự nhỏ hơn, nối node đó vào danh sách kết quả, rồi bỏ node khỏi danh sách nguồn. Sau khi một danh sách cạn, nối phần còn lại của danh sách kia.

### Giải pháp 2

Chọn node có số nhỏ hơn ở đầu hai danh sách làm node đầu kết quả. Sau đó duyệt hai con trỏ còn lại và nối node kế tiếp trực tiếp bằng thao tác `tail.next`. Cách này tái sử dụng node và phần lớn thao tác nối được thực hiện trực tiếp, không tạo node mới.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n + m); có các vòng nối kết quả riêng | O(n + m); ít vòng trung gian, tối ưu hơn trong thực tế |
| Bộ nhớ phụ | O(1) | O(1) |
| Độ dễ đọc | Rõ ràng, hai nhánh merge tách biệt | Rõ ràng, nhưng phải xử lý trực tiếp đầu và đuôi |
| Dễ bảo trì | Cao | Trung bình |
| Phù hợp ngày đông khách | Tốt cho danh sách cần giữ thứ tự | Tốt hơn khi cần gộp nhanh với chi phí bộ nhớ thấp |

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | Chạy bằng menu 5 để đo trên máy | Chạy bằng menu 5 để đo trên máy |
| 1.000 | Chạy bằng menu 5 để đo trên máy | Chạy bằng menu 5 để đo trên máy |
| 2.000 | Chạy bằng menu 5 để đo trên máy | Chạy bằng menu 5 để đo trên máy |

Lựa chọn và lý do:

Chọn giải pháp 2 để chuyển hàng quầy 2 sang quầy 1 trong thực tế vì thao tác nối trực tiếp trên các node có số phần tử phụ bằng 0 và độ phức tạp vẫn là O(n + m). Giải pháp 1 giữ mã nguồn tách nhánh rõ ràng, nhưng giải pháp 2 ngắn và ít bước trung gian khi gộp hàng.
