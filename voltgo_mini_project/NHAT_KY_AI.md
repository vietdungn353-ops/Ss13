# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | | FR-05 đến FR-11 |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | 10, 20 → 30 | Tổng đúng |
| ai_bo_phien_xong | Sửa | Hai phiên xong liên tiếp | Bỏ sót và sửa đầu vào |
| ai_dem_luot | Giữ | A, B, A | Đếm đúng nhưng O(n²) |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Đã kiểm tra tiền sạc tại 0, 10, 30, 35 kWh và bảng giá khác; lọc hai phiên xong liên tiếp, giữ nguyên đầu vào
Đã chạy bộ test công khai và bộ test bổ sung: 16 test đạt
Nhóm A cũng được hỗ trợ hoàn thiện trong cuộc trò chuyện này, không đáp ứng quy định AI-0
