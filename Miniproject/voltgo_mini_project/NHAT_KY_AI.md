# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini (Antigravity) | (điền link hoặc ghi làm trực tiếp trên IDE) | Hỗ trợ triển khai và kiểm thử Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`), phân tích `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | giữ | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` -> `45`; `ds = []` -> `0` | Code đơn giản, chạy đúng cả trường hợp rỗng và nhiều phần tử, không sửa danh sách gốc và đạt O(n). |
| ai_bo_phien_xong | loại bỏ | Với `ds` ở trên (2 phiên `"xong"` đứng liền nhau): `ai_bo_phien_xong(ds)` trả về `['51K-222.22', '51K-333.33']` (sót mất `51K-222.22` đang là `"xong"`) và làm `len(ds)` gốc giảm từ 3 xuống 2; còn bản viết mới `bo_phien_xong(ds)` trả `['51K-333.33']` và giữ nguyên `len(ds) == 3`. | Vi phạm 3 lỗi: sửa thẳng danh sách đầu vào, xóa trên chính list đang duyệt gây bỏ sót phần tử trùng trạng thái đứng liền nhau, và độ phức tạp O(n^2) do gọi `remove` trong vòng lặp. Cần bỏ cách làm cũ và viết lại `bo_phien_xong` lọc sang list mới trong O(n). |
| ai_dem_luot | sửa | `ds = ["51K-111.11", "30A-222.22", "51K-111.11"]` -> `[("51K-111.11", 2), ("30A-222.22", 1)]` (đúng); nhưng chạy 10.000 lượt (1.000 biển số khác nhau) mất `225.8 ms` vì O(n^2). | Kết quả trả về đúng yêu cầu và giữ đúng thứ tự xuất hiện đầu tiên, nhưng viết chưa tối ưu vì mỗi bước vừa tạo list trung gian `[cap[0] for cap in ket_qua]` vừa gọi `ds_bien_so.count(bs)` gây O(n^2). Khi ứng dụng thực tế chạy dữ liệu lớn cần sửa lại thuật toán (ví dụ đếm một lượt bằng `dict` để đạt O(n)). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong quá trình kiểm chứng Phần 2, mình đã chạy thử các trường hợp biên để kiểm tra mã nguồn:
- **Kiểm tra `main.py` chức năng 6 (Huỷ lịch sạc):** theo mục 3.2 SRS, chức năng 5–8 phải in thêm `Lịch sạc: <ds>` sau thông báo, chỉ trừ khi báo `Lỗi: Biển số không hợp lệ` hoặc `Lỗi: Xe đã có lịch sạc`. Ban đầu dễ nhầm là bỏ luôn dòng `Lịch sạc:` khi gặp `Lỗi: Không có lịch của xe này`, nhưng đối chiếu kỹ bảng SRS thì trường hợp không tìm thấy lịch vẫn phải in `Lịch sạc: <ds>`, còn biển số sai mới không in.
- **Kiểm tra `TramSac.goi_xe()` với 5 xe ưu tiên và 2 xe thường (`U1..U5, T1, T2`):** xác minh đúng thứ tự `U1, U2, U3, T1, U4, U5, T2`, đồng thời kiểm tra thêm trường hợp gọi quá 3 xe ưu tiên khi hàng thường rỗng rồi mới có xe thường đến sau (`_lien_tiep >= 3` sẽ ưu tiên gọi xe thường ngay lượt kế tiếp).
- **Kiểm tra `tien_sac(kwh, bang_gia)`:** thử với `kwh = 0`, `kwh = 10` (đúng biên bậc 1), `kwh = 30` (đúng biên bậc 2), `kwh = 35` (`137.500đ`) và bảng giá tuỳ chỉnh 1 bậc `[(None, 5000)]` hoặc 4 bậc để chắc chắn đệ quy tổng quát cho mọi bảng giá và không dùng vòng lặp hay `sum/map/reduce`.
