## 1. Hàm top_prices

- Lỗi: `prices.sort(reverse=True)` sắp xếp trực tiếp list gốc, làm thay đổi thứ tự niêm yết.
- Sửa: Dùng `sorted(prices, reverse=True)` để tạo list mới đã sắp xếp.
- Bộ nhớ phụ sau sửa: O(n).

Nếu viết `ranked = prices.sort(reverse=True)`, `ranked` nhận giá trị `None` vì `sort()` không trả về list. Khi gọi `ranked[:k]` sẽ gây lỗi TypeError.

## 2. Hàm average_price

- Lỗi: `copy = prices[:]` tạo bản sao toàn bộ danh sách. Với 100.000 sản phẩm sẽ tạo thêm 100.000 phần tử.
- Không cần bản sao vì chỉ cần duyệt để tính tổng.
- Sửa: Duyệt trực tiếp `prices`.
- Bộ nhớ phụ: Trước sửa O(n), sau sửa O(1).

Khi danh sách rỗng, `len(prices) = 0`, dẫn đến phép chia cho 0 và gây `ZeroDivisionError`.

Cách sửa: Kiểm tra nếu danh sách rỗng thì trả về `None` trước khi tính trung bình.

## 3. Hàm cheapest_after_discount

- Lỗi: `discounted = prices` không tạo list mới mà chỉ tạo thêm tên tham chiếu đến cùng một list.
- Lệnh `discounted[i] = ...` làm thay đổi trực tiếp giá niêm yết ban đầu.
- Sửa: Duyệt từng phần tử, tính giá sau giảm và lưu giá nhỏ nhất vào một biến `cheapest`.
- Không cần tạo list mới vì chỉ cần tìm giá trị nhỏ nhất.
- Bộ nhớ phụ: O(1).

## 4. Bảng tổng hợp độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| top_prices | O(n log n) | O(n) |
| average_price | O(n) | O(1) |
| cheapest_after_discount | O(n) | O(1) |

## 5. Kết luận

Sau khi sửa, cả ba hàm đều không làm thay đổi list `prices` ban đầu. Hàm `average_price` và `cheapest_after_discount` không tạo list mới, giúp tiết kiệm bộ nhớ. Đồng thời, danh sách rỗng được xử lý bằng cách trả về `None`