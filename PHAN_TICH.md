# Phân tích thiết kế hệ thống Agribank Pending Transfers CLI

## 1. Phân tích Chức năng

- **Chức năng 1 (Xem lệnh chờ)**:
  - Input: Danh sách lệnh hiện có.
  - Output: In từng lệnh theo định dạng `LCxxxx | account | money`. Cuối cùng in tổng số lệnh và tổng tiền (dùng `money()` để format).
  - Luồng: Duyệt từ `head` đến `tail` để lấy từng node, cộng dồn số tiền, sau đó in.

- **Chức năng 2 (Nhập lệnh)**:
  - Input: `account_text` (13 chữ số), `amount_text` (số nguyên từ 10.000 đến 500.000.000).
  - Output: Lệnh mới (`tuple`) được thêm vào cuối danh sách. Nếu lỗi, báo `ValueError`.
  - Bẫy: Kiểm tra chuỗi rỗng, không phải số, ngoài phạm vi, sai độ dài tài khoản.

- **Chức năng 3 (Xử lý k lệnh)**:
  - Input: Số lượng lệnh `k_text`.
  - Output: List các tuple lệnh đã xử lý (bị xóa khỏi danh sách).
  - Luồng: Nếu danh sách rỗng, báo `ValueError`. Nếu `k` không hợp lệ, báo `ValueError`. Lấy `k` lần `remove_first()`.

## 2. Big-O và Hiệu năng

- **pop(0)**: Với Python `list`, `pop(0)` có độ phức tạp **O(n)** vì phải dịch chuyển tất cả các phần tử phía sau. Lấy hết n phần tử mất **O(n²)**.
- **remove_first**: Với danh sách liên kết đơn (có `head`, `tail`), `remove_first` có độ phức tạp **O(1)**. Lấy hết n phần tử mất **O(n)**.

| n | pop(0) (ms) | remove_first (ms) |
|---|-------------|-------------------|
| 10.000 | 6.4 | 1.7 |
| 20.000 | 31.1 | 3.7 |
| 40.000 | 124.7 | 7.0 |

- **Nhận xét**: Khi `n` tăng gấp đôi, `pop(0)` tăng khoảng 4-5 lần (theo O(n²)), trong khi `remove_first` chỉ tăng khoảng 2 lần (theo O(n)).

## 3. Bộ nhớ

- **Phân tích**:
  - `list`: Các phần tử được lưu liên tục trong bộ nhớ, Python cấp phát dư để tăng tốc độ.
  - `node`: Tốn nhiều bộ nhớ hơn vì ngoài giá trị còn phải lưu thêm `next` (con trỏ) và cấu trúc của object Python (`__dict__` hoặc `__slots__`).
- **Với 40.000 lệnh**:
  - Chênh lệch bộ nhớ đáng kể. Tuy nhiên, việc đánh đổi bộ nhớ lấy tốc độ là cần thiết cho hệ thống xử lý giao dịch thời gian thực.
- **Kết luận**: Agribank nên dùng danh sách liên kết cho hàng đợi chờ xử lý để đảm bảo hiệu năng trong ngày cao điểm.
