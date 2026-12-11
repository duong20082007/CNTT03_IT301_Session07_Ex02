# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |Không cần nhập thêm |Vẽ sơ đồ các hàng ghế + màn hình và in Còn trống / ghế |Đặt/hủy ở một hàng chỉ làm thay đổi đúng hàng đó, không ảnh hưởng các hàng khác |
| 2 |Tên ghế: str |Đánh dấu X và in Đã đặt ghế <GHẾ> |Sai dạng ("5B", "CC5", "") lỗi. Ngoài phòng ("F1", "A11", "A0") lỗi ..  |
| 3 |Tên ghế: str |Đổi về . và in Đã hủy ghế <GHẾ> |Sai dạng lỗi. Ngoài phòng lỗi. Ghế đang trống lỗi...|
| 4 |Số người: number |In Gợi ý: <ghế đầu> đến <ghế cuối> |Không đủ k ghế liền nhau trên bất kỳ hàng nào: Không còn đủ ghế liền nhau.. Nhập ngoài 1–10, chữ hoặc trống lỗi ... |
| Menu |Lựa chọn chức năng: str |Chạy chức năng tương ứng; chọn "5" thì in Chúc quý khách xem phim vui vẻ! và thoát |Nhập sai in lựa chọn không hợp lệ và hỏi lại |

## 2. Luồng chương trình
1. Khởi tạo sơ đồ phòng mẫu 5 hàng x 10 ghế bằng make_sample_hall() với các ghế đặt trước theo BOOKED.
2. Bắt đầu vòng lặp vô hạn (while True) để hiển thị menu 5 chức năng và đọc lựa chọn từ người dùng.
3. Kiểm tra lựa chọn:
    - Chọn 1: Gọi render(hall) để in sơ đồ phòng chiếu và gọi free_count(hall) để in số ghế trống trên tổng số ghế.
    - Chọn 2: Đọc tên ghế, gọi book(hall, seat_text). Nếu hợp lệ thì cập nhật X và in xác nhận nếu sai định dạng, ngoài phòng hoặc ghế đã đặt thì bắt ValueError và in Lỗi: ...
    - Chọn 3: Đọc tên ghế, gọi cancel(hall, seat_text). Nếu hợp lệ thì đổi về "." và in xác nhận nếu lỗi thì bắt ValueError và in Lỗi: ...
    - Chọn 4: Đọc số người k, kiểm tra số nguyên trong đoạn 1..10, sau đó gọi find_block(hall, k) để tìm dãy ghế liền nhau đầu tiên từ hàng A trở xuống, từ trái sang phải.
    -Chọn 5: In lời chúc tạm biệt và thoát vòng lặp 
    - Nhập sai: In thông báo nhắc nhập lại và quay về bước 2.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is
Cách sai: hall_bad = [["."] * 3] * 2
Phép nhân list ngoài cùng chỉ nhân bản tham chiếu tới cùng một list con duy nhất trong bộ nhớ
Cách đúng: hall = [["."] * cols for _ in range(rows)]
Vòng lặp list comprehension tạo ra một đối tượng list mới độc lập ở mỗi lần lặp

## 4. Công thức chỉ số và Big-O

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
|Đặt ghế |O(1) |Đổi tên ghế thành (row_idx, col_idx) và truy cập/gán trực tiếp qua chỉ số hall[row_idx][col_idx] trong thời gian hằng số |
|Đếm ghế trống |O(R * C) |Phải duyệt qua toàn bộ R hàng, mỗi hàng C ghế để đếm số ký tự '.' |
|Tìm khối ghế |O(R * C) |Trong trường hợp xấu nhất, duyệt tối đa qua R hàng, mỗi hàng duyệt một lượt đúng C ghế bằng biến đếm liên tiếp streak. |
