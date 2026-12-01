    ## 1. Input / Output

**parse_hour(text)**
- Input: Chuỗi thời gian `HH:MM`.
- Output: Số nguyên từ 0 đến 23 nếu hợp lệ, ngược lại trả về `None`.
- Xử lý khoảng trắng bằng `strip()`.

**count_by_hour(times)**
- Input: List các chuỗi thời gian.
- Output: Tuple gồm list 24 số đếm và số dòng lỗi.
- Chuỗi không hợp lệ được bỏ qua và tăng biến đếm lỗi.

**peak_hour_message(times)**
- Input: List các chuỗi thời gian.
- Output: Chuỗi thông báo giờ cao điểm và số dòng lỗi.
- Nếu không có đơn hợp lệ thì thông báo chưa có đơn hàng hợp lệ.

## 2. Thiết kế giải pháp

Sử dụng list gồm 24 ô đếm, mỗi ô tương ứng một giờ từ 0 đến 23. Mỗi đơn hợp lệ chỉ làm tăng một ô tương ứng.

Không cần lưu từng đơn vì chỉ cần biết số lượng đơn trong từng giờ để tìm giờ cao điểm.

Các ô khác 0 trong kịch bản đầu tiên:

| Giờ | Số đơn |
|---|---:|
| 20 | 3 |
| 9 | 1 |
| 13 | 1 |
| 21 | 1 |

Tổng số dòng lỗi: 3.

## 3. Các bước kiểm tra trong parse_hour

1. Xóa khoảng trắng hai đầu bằng `strip()`.
2. Kiểm tra chuỗi có đúng 5 ký tự.
3. Kiểm tra ký tự thứ 3 là dấu `:`.
4. Kiểm tra hai phần giờ và phút đều là chữ số.
5. Chuyển giờ và phút sang số nguyên.
6. Kiểm tra giờ từ 0 đến 23 và phút từ 0 đến 59.
7. Hợp lệ thì trả về giờ, ngược lại trả về `None`.

Cần kiểm tra độ dài và dấu `:` trước khi gọi `int()` để tránh lỗi chuyển đổi với chuỗi sai định dạng.

## 4. Mã giả peak_hour_message
Đếm số đơn theo 24 giờ và số dòng lỗi.
Nếu tổng số đơn hợp lệ bằng 0:
    Trả về thông báo chưa có đơn hợp lệ.
Tìm giờ có số đơn lớn nhất.

Nếu có nhiều giờ bằng nhau:
    Chọn giờ nhỏ hơn.

Trả về thông báo gồm:
    Giờ bắt đầu - giờ kết thúc.
    Số đơn.
    Số dòng lỗi.

Duyệt giờ từ 0 đến 23 và chỉ cập nhật khi tìm được số đơn lớn hơn số lớn nhất hiện tại. Vì vậy, khi bằng nhau, giờ sớm hơn được giữ lại.

## 5. Mở rộng khung giờ vắng nhất

Thêm biến lưu số đơn nhỏ nhất và duyệt 24 ô đếm. Chỉ xét những giờ có ít nhất một đơn.

Độ phức tạp không thay đổi vì vẫn chỉ duyệt tối đa 24 ô.

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| parse_hour | O(1) | O(1) |
| count_by_hour | O(n) | O(1) |
| peak_hour_message | O(n) | O(1) |

**So sánh:** Nếu lưu tất cả giờ vào list rồi sắp xếp thì cần O(n log n) thời gian và O(n) bộ nhớ phụ. Cách dùng 24 ô đếm chỉ cần O(n) thời gian và O(1) bộ nhớ phụ.

## 7. Kết luận
Giải pháp sử dụng 24 ô đếm giúp thống kê giờ cao điểm nhanh, tiết kiệm bộ nhớ, không cần sắp xếp hoặc lưu lại từng đơn và xử lý được dữ liệu lỗi.