# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:**

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue | Thêm O(1), kiểm tra trùng O(n) | FIFO | list lấy đầu O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai Queue và biến đếm | O(1) | Đảm bảo lượt xe thường | Không cần sắp xếp |
| Xe rời hàng chờ (FR-07) | LinkedQueue | O(n) | Duyệt tìm biển số | Không dùng dict |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list và hai LinkedStack | Đặt, huỷ O(n), hoàn tác huỷ O(n) | Giữ thứ tự và lưu thao tác gần nhất | Queue không phù hợp với LIFO |
| Danh sách 5 xe vừa gọi (FR-06) | deque | O(1) | Tự bỏ xe cũ nhất | list phải xóa đầu |
| Tính tiền theo bậc (FR-08) | Đệ quy | O(b²) do cắt bảng giá | Xử lý từng bậc | Không dùng vòng lặp |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Thêm qua tail |
| LinkedQueue.dequeue | O(1) | Lấy qua head |
| LinkedQueue.roi_hang | O(n) | Duyệt tìm node |
| LichSac.huy_lich | O(n) | Tìm và xoá trong list |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại đúng vị trí |
| TramSac.xe_den | O(n) | Kiểm tra trùng |
| TramSac.goi_xe | O(1) | Lấy đầu hàng |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 22.1 | 2.8 | 0.5
40000 | 91.6 | 5.6 | 1.3
80000 | 337.7 | 11.5 | 2.4

```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

List tăng khoảng 4,1 và 3,7 lần do phải dịch phần tử
LinkedQueue tăng khoảng 2 và 2,1 lần vì lấy đầu O(1)
Deque tăng khoảng 2,6 và 1,8 lần, nhanh nhất trong lần đo này
Nên dùng deque nếu không bị ràng buộc tự cài Queue
Số liệu đo trong môi trường kiểm thử Python 3.13.5, chưa đo trên MacBook cá nhân

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | 10 và 20 cho tổng 30 |
| ai_bo_phien_xong | Sai | O(n²) | Hai phiên xong liên tiếp có thể bị bỏ sót, sửa đầu vào |
| ai_dem_luot | Đúng | O(n²) | A, B, A cho (A, 2), (B, 1) |
