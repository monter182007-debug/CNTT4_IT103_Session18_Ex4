## Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

### 1. Input / Output

| **Chức năng**              | **Dữ liệu nhập (kiểu)**                                                         | **Kết quả in ra khi hợp lệ**                                        | **Thông báo trong các bẫy**                                           |
| ---------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Xem bảng kê bưu phẩm           | Không có (hoặc chọn bưu cục / tiêu chí)                                           | Danh sách bưu phẩm đã xếp thứ tự, không đổi list gốc              | Danh sách rỗng -> thông báo không có bưu phẩm                           |
| Thêm / nhận bưu phẩm           | `code`(`str`),`office`(`str`),`time_str`(`str`),`weight`(`float`/`int`) | Xác nhận đã nhận bưu phẩm, chuẩn hóa mã & tên bưu cục            | Sai định dạng / trùng mã / thiếu trường -> báo lỗi rõ ràng          |
| Gộp / trộn bảng kê (`merge`) | `left`,`right`(`list`các bưu phẩm đã sắp xếp)                                | Một bảng kê mới đã gộp đúng thứ tự, giữ nguyên 2 list đầu vào | 1 hoặc 2 bên rỗng -> trả về phần còn lại; dữ liệu lớn -> không treo |
| Thoát                             | Lựa chọn thoát (`str`)                                                               | Lời chào kết thúc, dừng vòng lặp menu                                  | Nhập sai lựa chọn -> báo lỗi, quay lại menu                               |

*(Ghi chú: đảm bảo đủ 5 bẫy dữ liệu trong test/đánh giá: dữ liệu cùng giờ, thứ tự đảo ngược hoàn toàn, danh sách ít phần tử (0/1/2), không làm thay đổi dữ liệu gốc, và bảng kê lớn kiểu báo cáo tháng hàng chục nghìn bưu phẩm.)*

### 2. Luồng chương trình

1. Khởi tạo danh sách bưu phẩm mẫu (hoặc danh sách rỗng).
2. Vào vòng lặp `while True`: hiển thị menu và đọc lựa chọn.
3. Nếu chọn  **Xem bảng kê** : chia đôi / sắp xếp trên bản sao bằng Merge Sort (không sửa list gốc) rồi in.
4. Nếu chọn  **Nhận bưu phẩm** : chuẩn hóa dữ liệu (`strip()`, `upper()` mã), kiểm tra hợp lệ, thêm vào list.
5. Nếu chọn  **Gộp bảng kê** : gọi `merge_parcels(left, right)` trả về list mới.
6. Nếu chọn  **Thoát** : in thông báo và `break`.
7. Các trường hợp nhập sai: báo lỗi và quay lại menu.

### 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

* **Giải thuật trộn (`merge`):**

  1. Dùng 2 con trỏ `i = 0`, `j = 0` duyệt qua `left` và `right`.
  2. So sánh khóa của `left[i]` và `right[j]`. Dùng `<=` để ưu tiên `left[i]` khi bằng nhau (giữ tính ổn định).
  3. Đẩy phần tử nhỏ hơn vào `result` và tăng con trỏ tương ứng.
  4. Nối phần dư còn lại của `left[i:]` và `right[j:]` vào `result` rồi trả về.



* **Chạy tay ví dụ nhỏ (khóa `(time_str, code)`):**

  * `left = [("VP02", "09:00"), ("VP05", "10:30")]`
  * `right = [("VP01", "09:00"), ("VP03", "11:00")]`
  * Bước 1: `("09:00", "VP02") <= ("09:00", "VP01")` Sai -> lấy `VP01`, `result = [VP01]`, `j = 1`.
  * Bước 2: `("09:00", "VP02") <= ("11:00", "VP03")` Đúng -> lấy `VP02`, `result = [VP01, VP02]`, `i = 1`.
  * Bước 3: `("10:30", "VP05") <= ("11:00", "VP03")` Đúng -> lấy `VP05`, `result = [VP01, VP02, VP05]`, `i = 2`.
  * Hết `left` -> nối `right[1:]` (`VP03`) -> `[VP01, VP02, VP05, VP03]`.

### 4. Quy định cùng giờ

* Khi hai bưu phẩm có cùng mốc thời gian (`time_str`), khóa so sánh cần có **tiêu chí phụ rõ ràng** (ví dụ `(time_str, code)` hoặc giữ nguyên thứ tự tiếp nhận nhờ `<=` trong `merge`) để kết quả ổn định, không bị đảo ngẫu nhiên giữa các lần chạy.

### 5. Chi phí khi có **$k$** bưu cục

* **Gộp tuần tự từng bưu cục (nếu mỗi bưu cục có trung bình **$m$** bưu phẩm, tổng **$N = k \cdot m$**):** có thể tốn tới **$O(N \cdot k)$** trong trường hợp xấu nếu gộp dồn từ trái sang phải.
* **Gộp theo cặp / cây nhị phân (divide-and-conquer / min-heap **$k$** đường):** giảm chi phí gộp còn **$O(N \log k)$** thời gian và **$O(N)$** bộ nhớ ph
