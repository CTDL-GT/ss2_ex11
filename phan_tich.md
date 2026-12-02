Các giá là số nguyên không âm, `prices` là list số nguyên, `percent` là số nguyên từ 1 đến 90. Nếu phần trăm ngoài khoảng này thì báo `ValueError` với đúng thông báo của đề.

| Hàm | Đầu vào | Kết quả khi hợp lệ | Khi phần trăm sai / gian hàng rỗng |
|---|---|---|---|
| `discounted_price(price, percent)` | `price: int`, `percent: int` | Trả về một giá `int`, không thấp hơn 1.000đ | Phần trăm sai: `ValueError`. Giá hợp lệ vẫn được làm tròn xuống nghìn. |
| `apply_discount_in_place(prices, percent)` | `prices: list[int]`, `percent: int` | Sửa từng phần tử trong list ban đầu, trả về `None` | Kiểm tra phần trăm trước vòng lặp nên lỗi không làm đổi list. Với `[]`, trả về `None`. |
| `discounted_copy(prices, percent)` | `prices: list[int]`, `percent: int` | Trả list mới theo cùng thứ tự, không đổi list gốc | Phần trăm sai: `ValueError`; với `[]` hợp lệ, trả `[]`. |
| `total_after_discount(prices, percent)` | `prices: list[int]`, `percent: int` | Trả tổng dưới dạng `int`, không tạo list | Phần trăm sai: `ValueError`; với `[]` hợp lệ, trả `0`. |

## 2. Công thức làm tròn xuống đến nghìn đồng
Đầu tiên tính giá sau phần trăm giảm bằng phép chia nguyên. Sau đó chia cho 1.000, bỏ phần dư, rồi nhân lại với 1.000:

```text
price_after_percent = price * (100 - percent) // 100
rounded_price = price_after_percent // 1000 * 1000
result = max(1000, rounded_price)
```

Với giảm 15%:

| Giá gốc | Sau khi giảm | Làm tròn xuống nghìn | Kết quả sau áp dụng giá sàn |
|---:|---:|---:|---:|
| 259.000đ | 220.150đ | 220.000đ | 220.000đ |
| 99.000đ | 84.150đ | 84.000đ | 84.000đ |
| 1.500đ | 1.275đ | 1.000đ | 1.000đ |

## 3. Các list trong bộ nhớ sau khi gọi hàm
Gọi list ban đầu là `L1` và chứa `[259000, 99000, 1490000, 1500]`.

**`apply_discount_in_place(prices, 15)`**: chỉ có một list. Tên `prices` vẫn trỏ tới `L1`; các phần tử của chính `L1` được thay bằng giá mới. Tên `same` (nếu có) cũng vẫn trỏ tới `L1`.

```text
prices ──┐
same   ──┴──> L1 [220000, 84000, 1266000, 1000]
```

**`discounted_copy(prices, 15)`**: có hai list. `prices` trỏ tới list gốc `L1`, `result` và giá trị trả về trỏ tới list mới `L2`. List gốc không đổi.

```text
prices ─────> L1 [259000, 99000, 1490000, 1500]
result ─────> L2 [220000, 84000, 1266000, 1000]
```

**`total_after_discount(prices, 15)`**: chỉ có list đầu vào `L1`; hàm không tạo list nào khác. Biến `total` chỉ giữ một số nguyên, không trỏ tới list.

```text
prices ─────> L1 [259000, 99000, 1490000, 1500]
total = 1571000
```

## 4. Độ phức tạp
Với `discounted_copy` trên 200.000 sản phẩm, hàm gọi `discounted_price` 200.000 lần, nên kiểm tra `percent` bên trong `discounted_price` cũng chạy 200.000 lần (ngoài kiểm tra đầu vào một lần của `discounted_copy`). Việc kiểm tra thêm là số lần tỉ lệ với n, vì vậy thời gian vẫn là `O(n)`; nó chỉ thêm một hằng số công việc cho mỗi sản phẩm.

Trong `apply_discount_in_place`, phần trăm được kiểm tra trước vòng lặp. Nếu sai, `ValueError` xảy ra trước khi gán giá nào, nên list không bị giảm dở dang. Trong trường hợp hợp lệ, `discounted_price` vẫn kiểm tra lại ở mỗi lần gọi.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `discounted_price` | `O(1)` | `O(1)` |
| `apply_discount_in_place` | `O(n)` | `O(1)` |
| `discounted_copy` | `O(n)` | `O(n)` |
| `total_after_discount` | `O(n)` | `O(1)` |

Với 200.000 sản phẩm, `discounted_copy` tạo list kết quả gồm tối đa 200.000 phần tử. Màn hình **Xem trước** cần giữ cả giá cũ và giá mới, nên list mới là cần thiết. Màn hình **Áp dụng** cần sửa ngay list hiện có; nếu dùng `discounted_copy` rồi gán đè thì trong lúc chạy sẽ có thêm một list 200.000 phần tử, tốn bộ nhớ không cần thiết.