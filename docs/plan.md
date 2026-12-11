# Maven Code Finder · Kế hoạch đến 18/12/2026

## Mục tiêu

Một người học AI nhập câu hỏi bằng tiếng Việt, chọn một trong tối đa ba hàm phù hợp rồi kiểm tra câu trả lời bằng mã nguồn và vị trí thật trong repo Maven. Ngân sách phát triển là 0 đồng. Người dùng xác định bằng chứng đúng và xác nhận kết quả. Codex xây, kiểm thử và triển khai. Phần học khái niệm do ChatGPT hướng dẫn.

## Mốc đầu · Tìm hàm trên máy

- Bốn tệp được chọn là `tim_kiem.py`, `truy_hoi_v1.py`, `tro_ly_v1.py` và `embedding_v1.py`.
- Dùng cây cú pháp của Python (AST) để lấy từng hàm và phương thức, cả hàm lồng nhau. Lưu tên đầy đủ, đường dẫn tương đối, dòng đầu, dòng cuối và nguyên văn.
- Ghép mỗi hàm với một đoạn tìm kiếm của bộ truy hồi Tuần 3. Xếp hạng theo từ khóa từ tên hàm và mã nguồn đã chuẩn hóa. Giao diện Streamlit hiển thị mã gốc khi mở kết quả.
- Ca kiểm chứng độc lập có nhãn là `ChiMuc.tim` trong `truy_hoi_v1.py` vì thân hàm trực tiếp kết hợp hai điểm. Kiểm tra thứ hạng thực đo bằng chính câu hỏi người dùng đưa ra.
- Chạy tại máy, không gửi câu hỏi hay mã nguồn cho dịch vụ mô hình. [Nhật ký kiểm chứng](progress.md)

## Các mốc sau

| Ngày | Đầu ra dự kiến |
|---|---|
| 12–15/12 | Dùng vài câu hỏi thật của người học để kiểm tra hàm được chọn, kết quả thiếu và khả năng đối chiếu vị trí. Điều chỉnh theo lỗi quan sát được. |
| 16/12 | Triển khai thử và xác minh người thử có thể dùng đường dẫn khi máy phát triển tắt. |
| 17/12 | Chỉ sửa lỗi, dọn hướng dẫn và chốt bản có thể công bố. |
| 18/12 | Dự phòng và công bố bản đã kiểm tra. |

Bài mời chào giá Minh An là bài học trước khi chuyển mục tiêu. Giữ nguyên tài liệu mẫu, phép đo và nhật ký của bài đó.
