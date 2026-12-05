# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Bẫy / lỗi |
|---|---|---|---|
| Xem quầy | Lựa chọn 1 | Danh sách thuốc đánh số từ 1; size/capacity và copies | Không hiển thị ô None |
| Nhập | Mã, tên, số hộp (chuỗi) | Đã cộng thêm hoặc Đã thêm mới, kèm mã và tồn kho | Mã thuốc phải có dạng LC và 3 chữ số; Số hộp phải là số nguyên dương; Tên thuốc không được để trống (mã mới) |
| Tra cứu | Mã (chuỗi) | Vị trí từ 1, tên, tồn kho, số lần so sánh | Không có thuốc này (so sánh k mã). |
| Bán | Mã, số hộp (chuỗi) | Đã bán, mã và tồn kho còn lại | Không có thuốc MÃ; Số hộp phải là số nguyên dương; Không đủ hàng: còn n hộp |
| Thoát | Lựa chọn 5 | Đã đóng quầy. Chúc sức khỏe! | Không áp dụng |
| Menu sai | Lựa chọn ngoài 1–5 | In lại menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Lỗi nghiệp vụ được in với tiền tố `Lỗi: `. Dữ liệu tồn kho không thay đổi khi lỗi. Mã được bỏ khoảng trắng hai đầu và chuyển sang chữ hoa. Tên cũ được giữ khi nhập thêm mã đã tồn tại. Bán hết giữ thuốc với tồn kho 0.

## 2. Luồng chương trình

1. Tạo quầy mẫu với `make_shelf()`, đặt lại hai bộ đếm.
2. In menu, đọc lựa chọn.
3. Xem: duyệt `items()` và hiển thị thống kê.
4. Nhập: chuẩn hóa mã, kiểm tra mã và số hộp, tìm mã; nếu có thì cộng dồn, nếu chưa có thì kiểm tra tên và append.
5. Tra cứu: ghi nhận checks trước khi find, lấy hiệu checks sau và trước để báo chi phí của lần tìm hiện tại.
6. Bán: kiểm tra số hộp, tìm mã, kiểm tra tồn kho rồi mới trừ.
7. Nếu lỗi ValueError, in thông báo và quay lại menu; lựa chọn sai cũng quay lại menu. Nếu chọn 5 thì kết thúc.

Mảng động: khi size bằng capacity, cấp vùng mới gấp đôi, chép từng ô bằng chỉ số, tăng copies mỗi lần chép, rồi gán phần tử mới ở chỉ số size và tăng size. Không dùng append/insert trên vùng lưu trữ.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---:|---:|---:|---:|
|1|1|1|0|
|2|2|2|1|
|3|3|4|3|
|4|4|4|3|
|5|5|8|7|
|6|6|8|7|
|7|7|8|7|
|8|8|8|7|
|9|9|16|15|

Với n >= 1, capacity = 2^ceil(log2(n)), copies = capacity - 1. Tổng số lần chép là O(n), nhỏ hơn 2n; nếu n là lũy thừa của 2 thì bằng n - 1. Vì tổng chi phí của n lần append là O(n), chi phí khấu hao mỗi lần là O(1), dù một lần mở rộng riêng lẻ tốn O(n).

## 4. Tìm theo mã và Big-O

Với n thuốc, mã ở đầu cần 1 lần so sánh, mã ở cuối cần n lần, không có cũng cần n lần. Mảng rỗng cần 0 lần. `find` trả chỉ số từ 0, giao diện hiển thị từ 1.

| Thao tác | Big-O | Lý do |
|---|---|---|
| append không mở rộng | O(1) | Gán một ô |
| append mở rộng | O(n) | Cấp vùng mới và chép n phần tử |
| append khấu hao | O(1) | Tổng chi phí n lần là O(n) |
| find tốt nhất | O(1) | Mã ở đầu |
| find xấu nhất | O(n) | Duyệt toàn bộ thuốc |
| items | O(n) | Tạo danh sách chứa n phần tử |
| get | O(1) | Truy cập chỉ số |
| receive, sell | O(n) | Tìm tuyến tính; nhập mới có thể mở rộng |

Không gian lưu trữ O(n); `items` cần thêm O(n) tham chiếu. Khi đổi vùng cần thêm O(n) ô tạm thời.
