## 1. Input / Output

- `discounted_price(price: int, percent: int)`: Nhận giá và phần trăm giảm, trả về giá sau giảm. Phần trăm sai thì báo `ValueError`.
- `apply_discount_in_place(prices: list, percent: int)`: Cập nhật giá trực tiếp trên list, trả về `None`.
- `discounted_copy(prices: list, percent: int)`: Tạo list mới chứa giá sau giảm, không thay đổi list gốc.
- `total_after_discount(prices: list, percent: int)`: Tính tổng giá sau giảm, trả về số nguyên.

Cả bốn hàm đều xử lý được list rỗng.

## 2. Công thức làm tròn

discounted = price * (100 - percent) // 100
result = max(1000, (discounted // 1000) * 1000)


Với mức giảm 15%:
- 259.000đ → 220.150đ → 220.000đ.
- 99.000đ → 84.150đ → 84.000đ.
- 1.500đ → 1.275đ → 1.000đ.

## 3. Bộ nhớ

**apply_discount_in_place:** Chỉ có một list, cập nhật trực tiếp phần tử.
prices → [220000, 84000, 1266000, 1000]


**discounted_copy:** Có hai list riêng biệt.
prices → [259000, 99000, 1490000, 1500]
result → [220000, 84000, 1266000, 1000]


**total_after_discount:** Chỉ có list đầu vào và biến `total`, không tạo list mới.
prices → [259000, 99000, 1490000, 1500]
total = 1571000


## 4. Kiểm tra phần trăm

Trong `discounted_copy` với 200.000 sản phẩm, `discounted_price` kiểm tra phần trăm 200.000 lần. Không đổi Big-O vì mỗi lần kiểm tra có độ phức tạp O(1).

`apply_discount_in_place` kiểm tra phần trăm trước vòng lặp. Nếu phần trăm sai, list không bị thay đổi một phần.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

`discounted_copy` tạo thêm n phần tử, tương ứng 200.000 phần tử khi gian hàng có 200.000 sản phẩm. Màn hình Áp dụng không dùng hàm này vì sẽ tốn thêm bộ nhớ. Cập nhật trực tiếp giúp tiết kiệm bộ nhớ.