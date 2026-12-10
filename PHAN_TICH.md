# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

| Chức năng | Nhập | Kết quả | Trường hợp biên |
|---|---|---|---|
| Xem | 1 | In mã hiện tại | Ban đầu là A100 |
| Mở | 2 và mã bài | Chuẩn hóa mã, lưu bài cũ và xóa lịch sử tiến tới | Mã sai hoặc trùng báo lỗi. Khi hàng đầy, loại bài cũ nhất |
| Quay lại | 3 | Mở bài gần nhất trong back và lưu bài vừa rời vào forward | Back rỗng báo lỗi |
| Tiến tới | 4 | Mở bài đầu tiên có thể tiến tới và lưu bài vừa rời vào back | Forward rỗng báo lỗi |
| Lịch sử | 5 và 1 hoặc 2 | In mã theo thứ tự sẽ mở, hoặc (trống) | Lựa chọn sai báo lỗi. Hai ngăn giữ nguyên |
| Thoát | 6 | In lời cảm ơn | Menu chính sai thì yêu cầu nhập lại |

Tạo Reader, in menu, đọc lựa chọn và gọi hàm nghiệp vụ. In kết quả hoặc thông báo lỗi rồi lặp đến khi chọn Thoát.

| Thao tác | current | back, cũ đến mới | forward, đáy đến đỉnh |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Quay lại, báo lỗi | A100 | [] | [] |
| Mở a201 | A201 | [A100] | [] |
| Mở A202 | A202 | [A100, A201] | [] |
| Mở lại A202, báo lỗi | A202 | [A100, A201] | [] |
| Mở B12, báo lỗi | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Quay lại | A100 | [] | [A202, A201] |
| Xem lịch sử tiến tới | A100 | [] | [A202, A201] |
| Tiến tới | A201 | [A100] | [A202] |
| Mở A305 | A305 | [A100, A201] | [] |
| Mở lần lượt A306 đến A309 | A309 | [A201, A305, A306, A307, A308] | [] |

Xóa đầu list tốn O(n) do phải dịch phần tử. deque(maxlen=5) tự loại phần tử trái khi thêm bên phải vào hàng đầy, giữ bài vừa rời ở đỉnh mà không cần xóa thủ công. Quay lại và tiến tới tốn O(1) khấu hao. Mở bài tốn O(k+1) với k mục tiến tới bị xóa. Xem lịch sử tốn O(n) thời gian và bộ nhớ cho bản sao, với n là số mục của ngăn được xem. Đọc mã hiện tại tốn O(1).
