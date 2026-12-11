# Maven Code Finder · Nhật ký dự án

## 11/12/2026 · Mốc đầu trên máy

Mục tiêu đã đổi sang tra cứu và đọc mã nguồn Python cho người học AI. Hạn dùng thử là 18/12/2026, ngân sách phát triển 0 đồng. [Kế hoạch hiện tại](plan.md)

- Đọc bốn tệp trong repo. Cây cú pháp Python (AST) xác định được 16 hàm và phương thức, bao gồm cả hàm lồng. Mỗi kết quả có tên, đường dẫn, khoảng dòng và mã thật.
- Tận dụng bộ truy hồi Tuần 3 ở chế độ từ khóa, cùng cách chuẩn hóa tiếng Việt giữa câu hỏi và mã tìm kiếm. Giao diện hiển thị mã nguyên văn từ tệp.
- Nhãn xác minh trước khi chạy là `ChiMuc.tim` của `truy_hoi_v1.py`. Ở dòng 114, hàm gán `diem = (diem_tu + diem_vector) / 2` khi chọn chế độ kết hợp.
- Câu hỏi kiểm tra là “Trong Maven, hàm nào kết hợp điểm từ khóa và điểm véc-tơ?”. Ba kết quả dưới đây lấy từ một lần gọi hàm tìm kiếm với đúng câu hỏi đó.

| Hạng | Tệp | Hàm | Dòng |
|---|---|---|---|
| 1 | `truy_hoi_v1.py` | `ChiMuc.tim` | 88–122 |
| 2 | `tro_ly_v1.py` | `main` | 56–108 |
| 3 | `tim_kiem.py` | `tim_kiem` | 34–49 |

Cả 15 kiểm thử Python đều đạt, gồm 12 kiểm thử cũ và 3 kiểm thử mới. Các ca mới đối chiếu nguyên văn và vị trí của mọi hàm, tên đầy đủ của hàm lồng, giới hạn số kết quả và trường hợp không có từ khớp.

Đã chạy luồng nhập câu hỏi và bấm **Tìm hàm** bằng bộ kiểm thử giao diện Streamlit. Cả ba tên hàm, đường dẫn, số dòng và từng dòng mã hiển thị đều khớp tệp gốc. Hai lần thử với ô nhập rỗng và chuỗi không khớp đều trả thông báo tiếng Việt. Máy chủ Streamlit ở `127.0.0.1:8501` trả `200 ok` tại `/_stcore/health`. Lệnh khởi chạy đã được thử đúng như trong README. Bản công khai dành cho người thử là mốc tiếp theo.

Đã thử thêm trên trình duyệt Chrome thực với cùng câu hỏi. Cả 104 dòng trong ba kết quả hiển thị đúng nội dung và số dòng của repo, bao gồm phép kết hợp điểm tại dòng 114. [Ảnh chụp lần chạy](code-finder.png)

## Lịch sử học trước khi đổi sản phẩm

<details>
<summary>Bài tra cứu thông báo mời chào giá Minh An</summary>

**Cập nhật 11/12/2026 · Tuần 3, buổi 1/3.** Kế hoạch được duyệt ngày 10/12. Người học bắt đầu buổi 1 ngày 11/12. [Lịch từng ngày và phạm vi sản phẩm](plan.md)

## Tiến độ học và triển khai

| Mốc | Trạng thái |
|---|---|
| Tuần 1 | Đã học xong theo nhật ký ban đầu. |
| Tuần 2 | Đã học xong theo nhật ký ban đầu. |
| Tuần 3 | Bắt đầu 11/12. Đã đối chiếu câu trả lời đầu tiên với kết quả truy hồi. Đang chờ người học trích bằng chứng. |
| Tuần 4 · 13–15/12 | Dự kiến. |
| 16/12 · Triển khai thử | Dự kiến. Chốt ngân sách muộn nhất buổi sáng. |
| 17/12 · Sửa lỗi và dọn dẹp | Dự kiến. |
| 18/12 · Dự phòng và công bố | Dự kiến. |

## Quyết định ngày 10/12

- **Đồ án** là trợ lý tra cứu tài liệu có dẫn nguồn (RAG). Tận dụng mã học Tuần 1–2. Ưu tiên một bộ tài liệu và một người dùng thử.
- **Công nghệ** là Python và Streamlit. Triển khai từ GitHub lên Streamlit Community Cloud. Lưu khóa trong phần quản lý bí mật (Secrets).
- **Quyền truy cập.** Người học yêu cầu mật khẩu hoặc giới hạn số lượt hỏi trước khi gửi đường dẫn. Kế hoạch trình duyệt chọn mật khẩu cho bản đầu.
- **Chi phí.** Phát triển ở mức 0 đồng. Đổi chế độ mô hình bằng biến môi trường. Ngân sách triển khai do người học quyết định muộn nhất sáng 16/12. Khi chốt, nhắc cài và kiểm tra hạn mức trên trang quản lý dịch vụ trước lần gọi trả phí đầu tiên.
- **Người thử và tài liệu.** Dự kiến mời thầy, hiện thầy chưa xác nhận. Tài liệu dự kiến là một thông báo mời chào giá công khai bằng tiếng Việt.
- **Lịch học.** Học linh hoạt theo từng phần 15–20 phút. Người học sẽ báo ngày bận sau. Tệp giáo trình đã gửi còn thiếu nội dung các tuần và danh sách đồ án.

## Nhật ký

### 10/12 · Chuẩn bị, trước Ngày 1

- Đã làm: ghi lựa chọn của người học, xếp lịch Tuần 3–4, xác định điều kiện dùng thử và các mốc 16–18/12.
- Kết quả hiện tại: có kế hoạch và phạm vi trình duyệt. Việc triển khai sản phẩm, kiểm thử, tạo bản ghi thay đổi và đẩy lên GitHub chưa bắt đầu cho đợt này.
- Việc tiếp theo: người học duyệt lịch và điền thông tin còn trống. Sau đó bắt đầu phần học của Tuần 3, buổi 1/3.

### 11/12 · Tuần 3, buổi 1/3 · Đối chiếu hạn nộp với giờ mở hồ sơ

- Người học xác nhận 10/12 mới duyệt kế hoạch. Buổi học đầu tiên bắt đầu ngày 11/12, theo từng đợt 15–20 phút.
- Tài liệu dùng trong lượt chạy là thông báo mời chào giá **minh họa** của Trường Minh An, gồm ba câu. Người thử dự kiến là thầy, chưa xác nhận.
- Người học trả lời “8 giờ 59 phút vào ngày 15 tháng 12 năm 2026” và chưa trích nguyên văn câu nguồn. Ngày đúng. Giờ nêu ra sớm hơn hạn ghi trong thông báo một phút. Bằng chứng về hạn nộp nằm ở câu thứ hai: “Hạn nộp hồ sơ chào giá là 09 giờ 00 phút ngày 15/12/2026.”
- Người hướng dẫn đã chạy chính câu hỏi đã giao bằng `ChiMuc.tim` trong `D:\Maven\truy_hoi_v1.py`. Chế độ kết hợp (`ket-hop`), lấy tối đa ba đoạn (`k=3`), chạy ngoại tuyến, phí gọi mô hình 0 đồng.

| Hạng thực tế | Mã đoạn | Điểm (làm tròn) | Nội dung |
|---|---|---|---|
| 1 | T1-C3 | 0,1607 | Mở hồ sơ lúc 09 giờ 30 phút. |
| 2 | T1-C2 | 0,1071 | Hạn nộp là 09 giờ 00 phút ngày 15/12/2026. |
| 3 | T1-C1 | 0,0268 | Mời báo giá 20 bộ bàn ghế học sinh. |

Đoạn đúng nằm ở hạng 2. Lấy riêng hạng 1 sẽ đưa nhầm giờ mở hồ sơ cho người trả lời. Các từ “lúc” và “trường” xuất hiện trong cả câu hỏi lẫn câu mở hồ sơ. Phần mã hóa minh họa của Bài 3 chỉ nhận bốn chủ đề công nghệ đã khai báo, nên với thông báo này thứ tự do các từ trùng quyết định.

**Chạy lại trong PowerShell.** Dán cả khối dưới đây một lần. Dòng `ChiMuc(kho)` tách thông báo thành ba câu. Dòng `chi_muc.tim(...)` xếp hạng chúng. Phần `print` in mã câu, điểm và nguyên văn để đối chiếu.

```powershell
uv run --offline --directory 'D:\Maven' python -X utf8 -B -c @'
from truy_hoi_v1 import ChiMuc

van_ban = """Trường Minh An kính mời các đơn vị gửi báo giá cho 20 bộ bàn ghế học sinh.
Hạn nộp hồ sơ chào giá là 09 giờ 00 phút ngày 15/12/2026.
Tổ tiếp nhận sẽ mở hồ sơ lúc 09 giờ 30 phút cùng ngày tại phòng họp của trường."""
kho = [{"title": "Thông báo mời chào giá — ví dụ minh họa", "text": van_ban, "url": "minh-hoa:truong-minh-an"}]
cau_hoi = "Nếu thầy mang hồ sơ đến trường, thầy cần giao chậm nhất vào ngày nào, lúc mấy giờ?"
chi_muc = ChiMuc(kho)
for doan in chi_muc.tim(cau_hoi, k=3, che_do="ket-hop"):
    print(doan["id"], round(doan["diem"], 4), doan["text"])
'@
```

**Điểm học tiếp.** Người học tự trích nguyên văn cụm chỉ hạn nộp từ kết quả. Chờ câu trả lời trước khi sang bài khác. Khi người học nói “tạm dừng”, lưu phần đã làm và câu đang dở. Khi người học nói “học tiếp”, bắt đầu từ điểm đó.

### Mẫu chốt mỗi ngày

Ghi ngày và buổi, phần đã học, phần tự viết, kết quả kiểm thử thực tế, bản ghi thay đổi và trạng thái đẩy lên GitHub, việc còn vướng cùng việc buổi sau.

| Từ vựng hôm nay | English | Giải thích bằng một câu |
|---|---|---|
| | | | |

</details>
