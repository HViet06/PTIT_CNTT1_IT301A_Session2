## 1. Kiểm thử mã AI

| Bộ dữ liệu | min_orders | Kết quả đúng | Kết quả mã AI | Đánh giá |
|---|---:|---|---|---|
| `["KH01", "KH01"]` | 2 | `["KH01"]` | `[]` | Sai |
| `["KH01", "KH01", "kh01 ", "kh01 "]` | 1 | `["KH01"]` | `["KH01", "kh01 "]` | Sai |
| `["KH09"]*3 + ["KH02"]*3` | 2 | `["KH02", "KH09"]` | `["KH09", "KH02"]` | Sai |
| `[" kh03", "KH03 ", "kh03"]` | 3 | `["KH03"]` | `[]` | Sai |
| `["KH01", "KH02"]` | 2 | `[]` | `[]` | Đúng |
| `[]` | 2 | `[]` | `[]` | Đúng |

## 2. Phân tích lỗi

**Lỗi 1: Sai điều kiện ngưỡng**

Dòng gây lỗi: `buyers.count(b) > min_orders`

Phải dùng `>=` vì khách có đúng số đơn tối thiểu vẫn đủ điều kiện.

Ví dụ `["KH01", "KH01"]`, ngưỡng 2: số đơn là 2 nhưng điều kiện `2 > 2` sai.

**Lỗi 2: Không chuẩn hóa mã khách**

Dòng gây lỗi: `buyers.count(b)`

Mã viết thường hoặc thừa khoảng trắng bị tính thành khách khác nhau. Cần dùng `strip().upper()` trước khi đếm.

**Lỗi 3: Không sắp xếp kết quả**

Dòng gây lỗi: `return result`

Kết quả giữ thứ tự xuất hiện trong dữ liệu, không đảm bảo tăng dần. Cần sắp xếp trước khi trả về.

## 3. Độ phức tạp mã AI

- `buyers.count(b)` phải duyệt toàn bộ list: O(n) mỗi lần gọi.
- Với n đơn, gọi `count()` n lần: O(n²).
- `b not in result` cũng phải tìm trong list kết quả. Trường hợp kết quả có n khách, tổng số lần so sánh có thể là `0 + 1 + ... + (n-1)`, tức O(n²).
- Bộ nhớ phụ của mã AI: O(n) trong trường hợp kết quả chứa n khách, không phải O(1).

Với 50.000 đơn và 25.000 khách khác nhau, việc đếm bằng `count()` nhiều lần rất tốn thời gian.

## 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần | Xử lý | Lý do |
|---|---|---|
| Tên hàm, tham số | Giữ | Đúng yêu cầu |
| `result = []` | Giữ | Lưu kết quả |
| `buyers.count(b)` | Giữ ở hàm thường | Yêu cầu dùng cách đếm count |
| `> min_orders` | Sửa thành `>=` | Đúng ngưỡng |
| Mã khách đầu vào | Sửa | Chuẩn hóa chữ hoa, bỏ khoảng trắng |
| `b not in result` | Giữ | Tránh thêm khách trùng |
| `return result` | Sửa | Sắp xếp trước khi trả về |
| Nhận xét O(n), O(1) | Loại bỏ | Độ phức tạp thực tế không đúng |

## 5. Giải pháp thứ hai

Dùng list đã chuẩn hóa và sắp xếp. Sau đó duyệt các mã liên tiếp giống nhau để đếm số đơn.

| Tiêu chí | Dùng `count()` | Sắp xếp và đếm |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(n) | O(n) |
| 50.000 đơn | Chậm | Nhanh hơn đáng kể |
| Độ dễ đọc | Dễ hiểu | Cần xử lý nhóm mã giống nhau |
| 100 đơn | Đủ dùng | Đủ dùng |
| 50.000 đơn | Không phù hợp | Phù hợp |

**Lựa chọn:** Dùng `loyal_customers_fast` cho báo cáo quý có dữ liệu lớn vì thời gian chạy tốt hơn.