# PHÂN TÍCH BÀI 10 – ĐỊNH DẠNG TIỀN BẰNG ĐỆ QUY

## 1. Đầu vào và đầu ra

- Đầu vào: một số nguyên `amount` và tên người nhận `name`.
- Đầu ra: số tiền được thêm dấu chấm sau mỗi nhóm ba chữ số. Hàm `receipt_line` tạo dòng biên lai hoàn chỉnh.

Ví dụ: `1005000` → `1.005.000`.

## 2. Các trường hợp cần xử lý

- Số nhỏ hơn 1.000: giữ nguyên, ví dụ `950` → `950`.
- Số có nhóm hàng nghìn bắt đầu bằng 0: phải thêm đủ số 0, ví dụ `1005` → `1.005`.
- Số âm: thêm dấu trừ trước kết quả định dạng số dương.
- Tên người nhận có nhiều khoảng trắng: chuẩn hóa thành một khoảng trắng.
- Tên người nhận rỗng: thay bằng `Không rõ người nhận`.

## 3. Ý tưởng đệ quy

Hàm `format_money` chia số tiền thành hai phần:

- Phần đầu: `amount // 1000`.
- Ba chữ số cuối: `amount % 1000`.

Sau đó, hàm gọi lại chính nó để định dạng phần đầu. Phần cuối luôn được bổ sung đủ ba chữ số trước khi ghép bằng dấu chấm.

### Trường hợp cơ sở

Nếu `amount < 1000`, trả về `str(amount)`. Khi đó không cần chia tiếp.

### Trường hợp đệ quy

Nếu `amount >= 1000`, định dạng phần đầu bằng lời gọi đệ quy, sau đó ghép với phần cuối đã đủ ba chữ số.

## 4. Mô phỏng format_money(1005000)

1. `1005000 // 1000 = 1005`, phần dư là `0`.
2. Gọi tiếp `format_money(1005)`.
3. `1005 // 1000 = 1`, phần dư là `5`, cần viết thành `005`.
4. Gọi tiếp `format_money(1)`, gặp trường hợp cơ sở và trả về `"1"`.
5. Ghép ngược lại: `"1" + "." + "005" = "1.005"`.
6. Ghép tiếp: `"1.005" + "." + "000" = "1.005.000"`.

Kết quả cuối cùng là `1.005.000`.

## 5. Vì sao không được bỏ qua số 0 ở đầu nhóm?

Nếu chuyển phần dư sang chuỗi mà không bổ sung đủ ba chữ số, số `1005` có thể thành `1.5`, còn `1005000` có thể thành `1.5.0`. Vì vậy, nhóm cuối phải luôn có đủ ba chữ số: `5` thành `005`, `0` thành `000`.

## 6. Xử lý số âm

Nếu số tiền nhỏ hơn 0, hàm trả về dấu `-` ghép với kết quả gọi đệ quy cho giá trị đối của số đó.

Ví dụ: `-1500000` → `-1.500.000`.

## 7. Số lần gọi đệ quy và giới hạn

Mỗi lần gọi đệ quy bỏ đi ba chữ số cuối bằng phép chia nguyên cho 1.000. Vì vậy, số chữ số giảm dần cho đến khi nhỏ hơn 1.000.

Với số có d chữ số, số lần gọi đệ quy cho giá trị không âm xấp xỉ `ceil(d / 3)`, tính cả lần gọi cuối cùng ở trường hợp cơ sở. Với số âm có thêm một lần gọi để xử lý dấu.

Nếu số nguyên có quá nhiều chữ số, số lần gọi có thể vượt giới hạn đệ quy của Python và gây lỗi `RecursionError`. Trường hợp này không ảnh hưởng đến các số tiền thông thường.

## 8. Cách làm khác

Có thể chuyển số thành chuỗi rồi duyệt từ phải sang trái để chèn dấu chấm sau mỗi ba chữ số. Cách này dễ hình dung nhưng cần vòng lặp và không đáp ứng mục tiêu luyện đệ quy của bài.

## 9. Độ phức tạp

Gọi d là số chữ số của số tiền:

- Số tầng đệ quy: O(d), tương đương O(log n).
- Do chuỗi trong Python là bất biến và phép nối chuỗi tạo chuỗi mới, tổng chi phí sao chép ký tự của cách cài đặt này có thể đạt O(d²).

## 10. Kiểm tra kết quả

| Đầu vào | Kết quả mong đợi |
|---:|---:|
| 0 | `0` |
| 7 | `7` |
| 950 | `950` |
| 1000 | `1.000` |
| 1005 | `1.005` |
| 45000 | `45.000` |
| 1234567 | `1.234.567` |
| 1000005 | `1.000.005` |
| 2000000000 | `2.000.000.000` |
| -999 | `-999` |
| -1500000 | `-1.500.000` |

Dòng biên lai:

- `receipt_line("  Nguyễn   Văn An ", 1005000)` → `Chuyển tiền cho Nguyễn Văn An: 1.005.000đ`.
- `receipt_line("   ", 20000)` → `Chuyển tiền cho Không rõ người nhận: 20.000đ`.
