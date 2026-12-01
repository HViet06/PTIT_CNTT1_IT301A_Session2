## 1. Hàm total_pages

- Lỗi: `n_orders // size` sử dụng phép chia lấy phần nguyên nên bỏ qua trang cuối nếu còn đơn dư.
- Với 7 đơn: `7 // 3 = 2`, kết quả đúng phải là 3 trang.
- Công thức sửa: `(n_orders + size - 1) // size`.

Kiểm tra:
- 6 đơn: `(6 + 3 - 1) // 3 = 2`.
- 7 đơn: `(7 + 3 - 1) // 3 = 3`.
- 0 đơn: `(0 + 3 - 1) // 3 = 0`.

## 2. Lỗi tính vị trí trong get_page

- Lỗi: `start = page * size` khiến trang 1 bắt đầu từ vị trí 3 thay vì vị trí 0.
- Sửa: `start = (page - 1) * size`.
- Đơn mới nhất nằm ở vị trí `len(orders) - 1` trong list ban đầu.

Trang 0 có đơn vì chương trình chưa kiểm tra số trang hợp lệ trước khi lấy dữ liệu.

Cần kiểm tra:
- `page < 1`.
- `page > total_pages(len(orders), size)`.

Nếu không hợp lệ thì trả về `[]`.

## 3. Lỗi bộ nhớ phụ

- `orders[::-1]` tạo một list mới chứa toàn bộ phần tử.
- Với 50.000 đơn sẽ tạo thêm 50.000 phần tử.
- Bộ nhớ phụ hiện tại: O(n).

Cách sửa: Tính trực tiếp vị trí trong `orders`, chỉ thêm các đơn thuộc trang cần lấy vào list kết quả.

Công thức vị trí bắt đầu:
`start = len(orders) - page * size`

Với trang 2, 7 đơn và 3 đơn mỗi trang:
- `start = 7 - 2 * 3 = 1`.
- Lấy các vị trí 3, 2, 1 theo thứ tự ngược.
- Kết quả: `['DH8004', 'DH8003', 'DH8002']`.

## 4. Bảng độ phức tạp

| Hàm get_page | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | O(n + size) | O(n + size) |
| Sau khi sửa | O(size) | O(size) |

## 5. Kết luận

Sau khi sửa:
- Số trang được tính chính xác bằng phép chia làm tròn lên.
- Trang 1 hiển thị đơn mới nhất.
- Trang không hợp lệ trả về list rỗng.
- Không tạo bản sao toàn bộ danh sách đơn hàng.
- Không làm thay đổi list `orders` ban đầu.