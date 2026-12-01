## 1. Input / Output

- `discounted_price(price, percent)`: Nhận giá và phần trăm giảm, trả về giá sau giảm. Nếu phần trăm không từ 1 đến 90 thì báo `ValueError`.
- `apply_discount_in_place(prices, percent)`: Cập nhật giá trực tiếp trên list, trả về `None`.
- `discounted_copy(prices, percent)`: Tạo list mới chứa giá sau giảm, không thay đổi list gốc.
- `total_after_discount(prices, percent)`: Tính tổng giá sau giảm, trả về một số nguyên.

Các hàm đều xử lý được list rỗng.

## 2. Công thức làm tròn
discounted = price * (100 - percent) // 100
result = max(1000, (discounted // 1000) * 1000)

Ví dụ giảm 15%:
- 259.000đ → 220.000đ.
- 99.000đ → 84.000đ.
- 1.500đ → 1.000đ.

## 3. Bộ nhớ

**apply_discount_in_place:** Chỉ có một list, cập nhật trực tiếp giá trong list đó.
prices → [220000, 84000, 1266000, 1000]
**discounted_copy:** Có hai list riêng biệt.
prices → [259000, 99000, 1490000, 1500]
result → [220000, 84000, 1266000, 1000]
**total_after_discount:** Chỉ có list đầu vào và biến `total`, không tạo list mới.
prices → [259000, 99000, 1490000, 1500]
total = 1571000
## 4. Kiểm tra phần trăm

Với 200.000 sản phẩm, `discounted_price` kiểm tra phần trăm 200.000 lần khi được gọi trong `discounted_copy`. Việc này không đổi Big-O vì mỗi lần kiểm tra là O(1).

`apply_discount_in_place` kiểm tra phần trăm trước vòng lặp nên nếu dữ liệu sai, list không bị thay đổi một phần.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm 200.000 phần tử. Màn hình Áp dụng không dùng hàm này vì sẽ tốn thêm bộ nhớ. Cập nhật trực tiếp trên list tiết kiệm bộ nhớ hơn.