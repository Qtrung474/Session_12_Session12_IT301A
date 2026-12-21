# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Trịnh Quốc Trung
- **Lớp:** CNTT4
- **Link repository:** 
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel Core i5-13420H (13th Gen), Windows 11, Python 3.13.13

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` O(1), `dequeue` O(1), `size` O(1), kiểm tra trùng khi `xe_den` O(n) | Đáp ứng quy tắc vào trước ra trước (FIFO), thêm cuối và lấy đầu đều O(1), tự cài bằng `Node` đúng ràng buộc C-02 | `list` dùng `pop(0)` hoặc `insert(0)`: phải dịch toàn bộ phần tử còn lại nên tốn O(n) mỗi lần lấy/thêm, chạy 80.000 xe rất chậm |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | `goi_xe` O(1), `so_xe_cho` O(1) | Tách riêng hai mức ưu tiên nên lấy đầu mỗi hàng đều O(1), dễ xen kẽ 3 ưu tiên – 1 thường để xe thường không bị bỏ quên | Gộp chung 1 list rồi tìm xe ưu tiên đầu tiên mỗi lần gọi: mỗi lượt gọi xe tốn O(n) |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt theo `prev` và nối lại `next` | `roi_hang` O(n) | Gỡ node tại chỗ, chỉ nối lại con trỏ `next` và cập nhật `head`, `tail`, `_size` mà không cần tạo lại danh sách | Chuyển sang `list` rồi xóa và dựng lại hàng đợi: tốn thêm bộ nhớ O(n) và vi phạm ràng buộc không dùng list làm lưu trữ |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` `ds_lich` kết hợp hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`, `pop`, `clear` O(1); `dat_lich` O(n) (kiểm tra trùng), `huy_lich` O(n) | Thao tác gần nhất luôn được hoàn tác trước (LIFO), dùng hai ngăn xếp tách biệt giúp hoàn tác và làm lại rõ ràng, xoá nhánh làm lại trong O(1) bằng `clear()` | Lưu bản sao toàn bộ `ds_lich` sau mỗi bước: tốn bộ nhớ O(m * n) nếu có nhiều thao tác; dùng `list` cho ngăn xếp vi phạm yêu cầu dùng `LinkedStack` |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1), duyệt in O(1) (tối đa 5 phần tử) | Khi đủ 5 xe, `append` tự động đẩy xe cũ nhất ở đầu trái ra trong O(1), luôn giữ đúng 5 xe gần nhất theo thứ tự cũ trước mới sau | `list` rồi gọi `pop(0)` khi quá 5 phần tử: phải tự kiểm tra kích thước, dễ xóa nhầm đầu và dịch phần tử |
| Tính tiền theo bậc (FR-08) | Danh sách bậc giá `list` các tuple `(han_muc, don_gia)` kết hợp đệ quy | `tien_sac` O(b) với b là số bậc giá (bảng mặc định b = 3 -> O(1)) | Cấu trúc bậc thang có tính lặp lại tự nhiên (tính bậc đầu + gọi đệ quy cho phần kWh còn lại và các bậc sau), dễ đổi bảng giá mà không sửa hàm | Viết cứng nhiều câu lệnh `if/elif` cho 3 bậc cố định: chỉ đúng cho 1 bảng giá duy nhất, không tổng quát khi đổi số bậc |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối trực tiếp node mới vào `tail.next`, cập nhật `tail` và `_size` mà không duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị ở `head`, dời `head = head.next` (đưa `tail` về `None` nếu rỗng) và giảm `_size` trong số bước cố định. |
| LinkedQueue.roi_hang | O(n) | Phải duyệt tuần tự từ `head` đến node cuối cùng trong trường hợp xấu nhất (xe ở cuối hoặc không có trong hàng). |
| LichSac.huy_lich | O(n) | Duyệt `ds_lich` tìm vị trí biển số (tối đa n phần tử) rồi `pop(vi_tri)` dịch các phần tử phía sau sang trái. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Lấy thao tác từ `_lich_su` là O(1), nhưng gọi `ds_lich.insert(vi_tri, bien_so)` để trả về vị trí cũ phải dịch tối đa n phần tử sang phải. |
| TramSac.xe_den | O(n) | Phải duyệt qua cả hai hàng chờ để kiểm tra xe đã tồn tại chưa (không dùng `set`/`dict`) trước khi `enqueue` O(1). |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, biến `_lien_tiep`, gọi `dequeue()` ở một trong hai hàng và `gan_day.append()`, tất cả đều O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 353.0 | 2.0 | 0.5
40000 | 1287.9 | 4.0 | 1.1
80000 | 5710.2 | 8.0 | 1.9
```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi `n` tăng gấp đôi (20.000 -> 40.000 -> 80.000), thời gian của `list.pop(0)` tăng khoảng 4 lần mỗi nấc (353.0 ms -> 1287.9 ms -> 5710.2 ms) vì mỗi lần `pop(0)` dịch toàn bộ phần tử còn lại nên tổng thời gian là O(n^2). Trong khi đó, cả `LinkedQueue` (2.0 -> 4.0 -> 8.0 ms) và `deque` (0.5 -> 1.1 -> 1.9 ms) đều chỉ tăng đúng khoảng 2 lần vì mỗi lần lấy đầu chỉ tốn O(1), tổng cho n phần tử là O(n). Giữa hai cách O(n), `deque` nhanh hơn `LinkedQueue` khoảng 4 lần do được cài bằng C trong thư viện chuẩn Python, không tốn chi phí tạo đối tượng `Node` bằng Python. Vì vậy, với trạm VoltGo tuyệt đối không dùng `list.pop(0)`; trong thực tế sản phẩm nên dùng `collections.deque`, còn `LinkedQueue` vẫn hoàn toàn đạt yêu cầu hiệu năng O(1) mỗi lượt và giúp kiểm soát trực tiếp cấu trúc nút khi cần thao tác đặc thù như `roi_hang`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt qua `ds_phien` để cộng dồn `phien["kwh"]`, xử lý đúng cả danh sách rỗng (trả về 0) và không làm thay đổi danh sách đầu vào. |
| ai_bo_phien_xong | Sai | O(n^2) | Vừa sửa trực tiếp `ds_phien` (vi phạm yêu cầu không thay đổi đầu vào), vừa gọi `remove()` ngay trong vòng lặp `for` nên bỏ sót phần tử `"xong"` khi có 2 phiên `"xong"` đứng liền nhau, đồng thời mỗi lần `remove` dịch phần tử tốn O(n) làm tổng chi phí thành O(n^2). |
| ai_dem_luot | Đúng kết quả nhưng chậm | O(n^2) | Trả đúng danh sách `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên, nhưng trong vòng lặp `for` mỗi lượt lại tạo list trung gian `[cap[0] for cap in ket_qua]` để kiểm tra `not in` và gọi `ds_bien_so.count(bs)` duyệt lại cả danh sách, nên chi phí là O(n^2) và chậm khi dữ liệu lớn. |
