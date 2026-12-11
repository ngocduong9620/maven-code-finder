# Bài 1 · Từ tìm tài liệu đến deep learning

Một đồng nghiệp hỏi bạn **“MCP ra đời năm nào?”**. Bạn tìm được một trang có chữ *MCP* ngay trong tiêu đề. Trước khi gửi cho đồng nghiệp, bạn cần kiểm tra điều gì trong trang đó?

Hãy viết câu trả lời của bạn thành một dòng. Ta sẽ quay lại câu hỏi này ở cuối bài. Trong ba buổi ngắn, bạn sẽ tự chấm điểm một tài liệu, dạy một mô hình đổi cách chấm và lần theo một điểm số qua hai tầng nơ-ron. Bạn chỉ cần biết cộng, trừ và nhân.

| Buổi | Câu hỏi chính | Việc bạn tự làm được cuối buổi |
| --- | --- | --- |
| Ngày 1 | Vì sao Maven chọn thẻ này? | Tính điểm bằng tay và đối chiếu với mã đang chạy. |
| Ngày 2 | Máy “học” nghĩa là con số nào thay đổi? | Tính một lần cập nhật trọng số và kiểm tra sai số. |
| Ngày 3 | Thêm tầng giúp mạng biểu diễn điều gì? | Theo dấu một mẫu qua hai tầng ẩn và giải thích đầu ra. |

Mỗi lần học một mục. Ghi dự đoán trước, mở gợi ý khi cần, rồi mới mở phép tính. Các ví dụ Python ở ngày 2 và 3 chạy độc lập. Trong VS Code, bạn có thể dán một khối code vào tệp nháp `hoc_thu.py`, lưu rồi chạy `uv run --offline python hoc_thu.py` từ thư mục chứa tệp. Trên Google Colab, dán khối đó vào một ô và nhấn **Shift + Enter**. Chỉ đoạn ở ngày 1 cần các tệp của Maven.

## Ngày 1 · Máy chọn tài liệu như thế nào?

### 1. Tính thử như người viết bộ tìm kiếm

Giả sử bạn đang tra sổ tay của nhóm. Một thẻ nhắc tới chủ đề ngay ở tiêu đề, một thẻ khác chỉ nhắc trong phần mô tả. Bạn cần một cách để quyết định nên đọc thẻ nào trước. Maven dùng hai số có thể đếm được cho **mỗi cặp câu hỏi và thẻ**.

| Số cần đếm | Ký hiệu | Ví dụ |
| --- | --- | --- |
| Số từ khóa khác nhau trong câu hỏi cũng có ở tiêu đề | `t` | Có từ “MCP” ở cả hai nơi thì từ đó đóng góp 1. |
| Số từ khóa khác nhau trong câu hỏi cũng có ở nội dung | `n` | Nội dung lặp “MCP” ba lần thì từ đó vẫn chỉ đóng góp 1. |

Quy tắc trong hàm `tim_kiem()` là **điểm = 2 × t + n**. Con số 2 thể hiện một giả định của người viết chương trình rằng từ khớp ở tiêu đề đáng được ưu tiên. Hai số đếm là dữ kiện có thể kiểm tra trên văn bản. [Xem hàm `tu_khoa()` và `tim_kiem()`](../tim_kiem.py)

**Tự đoán.** Với câu hỏi chỉ còn từ khóa “MCP”, thẻ A có chữ ấy một lần ở tiêu đề, thẻ B có ba lần trong nội dung. Các vị trí còn lại đều không khớp. Thẻ nào đứng trước và mỗi thẻ được mấy điểm?

<details>
<summary>Gợi ý nếu kẹt</summary>

Viết cặp `(t, n)` của từng thẻ trước. Trong Python, phép `&` giữa hai tập hợp giữ lại các phần tử xuất hiện ở cả hai tập hợp. Mỗi từ chỉ xuất hiện một lần trong kết quả đó.

</details>

<details>
<summary>Đối chiếu sau khi đã tính</summary>

A có cặp (1, 0), được 2 điểm. B có cặp (0, 1), được 1 điểm. A đứng trước. Nếu B có thêm “MCP” ở tiêu đề, B sẽ được 3 điểm. Đây là điểm để xếp thứ tự đọc. Muốn biết thẻ có trả lời đúng câu hỏi hay không, bạn còn phải đọc nội dung.

</details>

### 2. Theo một câu hỏi qua mã Maven

Mở thư mục `D:\Maven` trong VS Code. Trong `tim_kiem.py`, **`main()`** nhận câu hỏi từ terminal và đọc bốn thẻ trong `nguon.json`. **`tu_khoa()`** bỏ những từ thường gặp. **`tim_kiem()`** tính điểm mỗi thẻ, giữ các thẻ có điểm dương rồi lấy tối đa hai thẻ đứng đầu. Cuối cùng, `main()` in đoạn văn đã lưu cùng URL. [Xem bốn thẻ gốc](../nguon.json)

**Trước khi chạy**, dự đoán hai việc riêng cho câu hỏi đầu bài. Maven có tìm được thẻ nào không? Nội dung thẻ ấy có cho phép bạn nói một năm cụ thể không? Sau đó mở **Terminal → New Terminal** và chạy lệnh sau.

```powershell
uv run --offline python tim_kiem.py "MCP ra đời năm nào?"
```

<details>
<summary>Đối chiếu với kết quả trên máy</summary>

Maven in thẻ “MCP kết nối ứng dụng AI với công cụ”. Thẻ giải thích MCP dùng để làm gì và không ghi năm ra đời. Bạn có bằng chứng cho việc tìm đúng **chủ đề**. Để trả lời câu hỏi về **năm**, bạn cần một đoạn tài liệu có nêu mốc đó. Nếu sau này bộ phận viết câu trả lời tự điền một năm từ thẻ này, ta biết phải kiểm tra bước nào.

</details>

## Ngày 2 · Cho máy học cách chấm

### 3. Một nhãn cho máy biết nó đoán lệch bao xa

Giả sử nhóm muốn thử cách xếp hạng mới. Người đọc chấm một thẻ là hữu ích cho một câu hỏi và ghi **nhãn** `y = 1`. Ta thu gọn hai số đếm hôm qua thành hai cờ 0 hoặc 1. Cờ `t` cho biết tiêu đề có ít nhất một từ khớp. Cờ `n` làm điều tương tự cho nội dung. Đây là thí nghiệm trên giấy, tách biệt với bộ đếm đang chạy trong Maven.

Mô hình thử nghiệm tính **điểm = wₜ × t + wₙ × n**. Hai số `w` gọi là **trọng số**. Chúng cho biết từng cờ tác động lên điểm bao nhiêu. Ta khởi đầu cả hai ở 0 để dễ tính. Với một thẻ chỉ khớp tiêu đề, đầu vào là (1, 0), đầu ra dự đoán là 0 và nhãn người đọc cho là 1.

**Tự đoán.** Nếu chỉ được tăng một trọng số để điểm của thẻ này gần 1 hơn, bạn tăng trọng số nào? Thử thay cả hai khả năng vào phép nhân.

<details>
<summary>Gợi ý nếu kẹt</summary>

Tăng số đang được nhân với 0 sẽ làm tổng thay đổi bao nhiêu?

</details>

<details>
<summary>Đối chiếu cách suy luận</summary>

Tăng trọng số tiêu đề làm điểm tăng. Cờ nội dung bằng 0 nên thay trọng số nội dung không ảnh hưởng đến điểm của mẫu này. Qua một ví dụ, ta chưa biết nội dung quan trọng đến đâu trên các câu hỏi khác.

</details>

### 4. Một lần học, tính bằng tay

Ta cần một con số cho biết dự đoán lệch nhãn bao xa. Ở đây chọn **loss = (điểm − nhãn)² / 2**. Bình phương giúp sai lệch hai phía đều tính vào lỗi. Chia 2 giúp công thức tính độ dốc gọn hơn. Khi điểm là 0 và nhãn là 1, loss bằng 0,5.

**Gradient** cho ta biết loss thay đổi theo hướng nào khi tăng một trọng số rất ít. Với công thức trên, độ dốc theo từng trọng số bằng `(điểm − nhãn) × cờ tương ứng`. Trên mẫu (1, 0), hai độ dốc là −1 và 0. Ta đi ngược độ dốc một bước nhỏ. Với độ dài bước học 0,5, trọng số tiêu đề mới bằng `0 − 0,5 × (−1) = 0,5`.

**Tự tính trước khi chạy.** Giữ nguyên thẻ vừa học. Với trọng số mới, điểm là bao nhiêu? Loss mới là bao nhiêu?

```python
tieu_de, noi_dung = 1, 0
nhan = 1
w_tieu_de, w_noi_dung = 0.0, 0.0
buoc_hoc = 0.5

def cham_diem():
    return w_tieu_de * tieu_de + w_noi_dung * noi_dung

diem_cu = cham_diem()
sai_lech = diem_cu - nhan
w_tieu_de -= buoc_hoc * sai_lech * tieu_de
w_noi_dung -= buoc_hoc * sai_lech * noi_dung
diem_moi = cham_diem()
print("Điểm trước và sau:", diem_cu, diem_moi)
print("Loss trước và sau:", sai_lech**2 / 2, (diem_moi - nhan)**2 / 2)
```

<details>
<summary>Đối chiếu sau khi đã tính</summary>

Điểm đi từ 0 đến 0,5. Loss đi từ 0,5 đến 0,125. Mẫu này được dự đoán sát nhãn hơn. Phép cập nhật trọng số là một bước **huấn luyện**. Dùng các trọng số đã có để chấm thẻ là **suy luận**. Muốn biết bộ chấm mới có ích cho người dùng, hãy so nó với quy tắc cũ trên những câu hỏi đã giữ riêng khi huấn luyện. [Bài đọc về gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent)

</details>

## Ngày 3 · Từ một phép chấm đến mạng sâu

### 5. Một tầng có thể tạo ra tín hiệu mới

Người đọc muốn biết **“cả tiêu đề lẫn nội dung đều khớp”**. Làm sao biến hai cờ thành một cờ chung? Thử cộng hai cờ, trừ 1, rồi đưa mọi kết quả âm về 0. Phép giữ phần dương đó có tên **ReLU**, viết bằng Python là `max(0, x)`.

Một **nơ-ron** trong ví dụ này nhân từng đầu vào với một trọng số, cộng lại, thêm một số cố định gọi là **bias**, rồi áp dụng ReLU. Nơ-ron `relu(t + n - 1)` có hai trọng số bằng 1 và bias bằng −1. Đầu vào là hai cờ. Đầu ra là một số.

**Tự đoán.** Nơ-ron cho ra bao nhiêu ở (1, 0) và ở (1, 1)? Việc trừ 1 trước khi dùng ReLU có tác dụng gì?

<details>
<summary>Đối chiếu</summary>

Với (1, 0), ta có max(0, 1 + 0 − 1) = 0. Với (1, 1), ta có max(0, 1 + 1 − 1) = 1. Bias đặt ngưỡng để cả hai tín hiệu phải cùng có mặt mới bật nơ-ron. ReLU cho phép phép biến đổi đổi độ dốc ở ngưỡng đó. Nếu chỉ nối các tầng nhân và cộng, toàn bộ chuỗi vẫn có thể thu gọn thành một phép nhân ma trận và cộng bias.

</details>

### 6. Theo dấu một mẫu qua hai tầng ẩn

Một **tầng** là một nhóm nơ-ron cùng nhận đầu vào. **Tầng ẩn** tạo ra các giá trị trung gian để tầng tiếp theo dùng. *Deep learning* là một nhánh của machine learning dùng mạng nhiều tầng để học các biểu diễn trung gian. Để bạn nhìn được từng bước, ví dụ dưới đặt sẵn trọng số. Khi huấn luyện mạng, ta tính điểm theo chiều từ đầu vào đến đầu ra, đo loss, rồi tính ngược gradient về các tầng bằng **lan truyền ngược** (*backpropagation*). Thuật toán cập nhật dùng các gradient ấy để chỉnh trọng số. [Đọc thêm về mạng nhiều tầng](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html)

| Chặng | Phép tính | Ý nghĩa trong ví dụ |
| --- | --- | --- |
| Đầu vào | `(t, n)` | Hai cờ của một cặp câu hỏi–thẻ. |
| Tầng ẩn 1 | `ca_hai = relu(t + n - 1)`, `chi_tieu_de = relu(t - n)` | Tạo hai tín hiệu trung gian. |
| Tầng ẩn 2 | `muc_uu_tien = relu(2 * ca_hai + chi_tieu_de - 0.5)` | Gom hai tín hiệu thành một mức ưu tiên, với trọng số cao hơn cho trường hợp cả hai cùng khớp. |
| Đầu ra | `diem = 2 * muc_uu_tien` | Đưa mức ưu tiên về thang điểm xếp hạng đã chọn. |

**Tự dự đoán trước khi chạy.** Với thẻ (1, 1), ghi bốn số theo thứ tự `ca_hai → chi_tieu_de → muc_uu_tien → diem`. Nếu kẹt, chỉ tính hàng *Tầng ẩn 1* rồi dừng.

```python
def relu(gia_tri):
    return max(0, gia_tri)

def cham_bang_mang(tieu_de, noi_dung):
    ca_hai = relu(tieu_de + noi_dung - 1)
    chi_tieu_de = relu(tieu_de - noi_dung)
    muc_uu_tien = relu(2 * ca_hai + chi_tieu_de - 0.5)
    diem = 2 * muc_uu_tien
    return ca_hai, chi_tieu_de, muc_uu_tien, diem

for the in [(1, 1), (1, 0), (0, 1)]:
    print(the, cham_bang_mang(*the))
```

<details>
<summary>Đối chiếu đường đi của thẻ (1, 1)</summary>

Hai nơ-ron đầu xuất lần lượt 1 và 0. Tầng sau nhận đúng hai số ấy, tính max(0, 2 × 1 + 0 − 0,5) = 1,5. Điểm cuối bằng 3. Bạn có thể lần ngược từ số 3 về hai cờ ban đầu. Điểm này dùng để sắp thẻ. Muốn diễn giải nó thành xác suất, ta cần thêm mô hình và cách kiểm định phù hợp.

</details>

**Đọc shape.** Nếu xếp ba thẻ trong đoạn code thành một bảng số (*tensor* hai trục), trục đầu là **số cặp câu hỏi–thẻ**, trục sau là **số giá trị cho mỗi cặp**. Đầu vào có shape `(3, 2)`. Sau tầng ẩn 1 vẫn là `(3, 2)`, vì mỗi cặp cho ra hai tín hiệu mới. Sau tầng ẩn 2 là `(3, 1)`, vì hai tín hiệu được gom thành một. Nếu giữ điểm đầu ra ở dạng cột thì shape cuối cũng là `(3, 1)`. Ba thẻ vẫn đi qua đủ ba hàng.

### 7. Đặt deep learning vào đúng chỗ trong Maven

**AI** là phạm vi rộng của các hệ thống thực hiện tác vụ như tìm kiếm hay lập kế hoạch. **Machine learning** cho phép học tham số từ ví dụ, như lần cập nhật ngày 2. **Deep learning** dùng nhiều tầng để học các biểu diễn, như đường đi bạn vừa tính. Trong một sản phẩm, người kỹ sư chọn phần việc nào giao cho mỗi thành phần.

| Việc người dùng cần | Thành phần đảm trách |
| --- | --- |
| Tìm thẻ có từ phù hợp | Bộ tìm kiếm hiện tại đọc bốn thẻ và chấm bằng quy tắc. |
| Viết câu trả lời từ các đoạn đã tìm | Ở v0 hoàn chỉnh, mô hình ngôn ngữ sinh văn bản sẽ nhận câu hỏi kèm các đoạn nguồn. Nó tạo câu trả lời từng **token**, một đơn vị có thể là từ, một phần của từ hoặc dấu câu. |
| Tìm đoạn diễn đạt cùng ý bằng từ khác | Ở v1, mô hình embedding sẽ đổi đoạn văn thành dãy số để so độ tương đồng. Dùng mô hình đã huấn luyện sẵn là một lần suy luận. |
| Tự quyết định cần tìm thêm gì | Ở v2, agent sẽ chọn bước tiếp theo dựa vào câu hỏi, kết quả vừa tìm và điều kiện dừng. |

Với một mô hình ngôn ngữ sinh, **tiền huấn luyện** có thể dùng bài tập đoán token tiếp theo trên rất nhiều văn bản. **Fine-tuning** tiếp tục cập nhật trọng số cho một mục tiêu cụ thể. Một cách dùng **RLHF** là cho người chấm xếp hạng các câu trả lời rồi dùng tín hiệu ưu tiên để tiếp tục huấn luyện. Khi sử dụng mô hình, việc lấy mẫu token có thể khiến cùng câu hỏi cho ra hai cách diễn đạt. Bởi vậy, ta kiểm tra từng câu trả lời dựa trên đoạn nguồn. [Ví dụ thực tế từ nghiên cứu InstructGPT](https://arxiv.org/abs/2203.02155)

## Kiểm tra cuối bài

**Tự tính trên mẫu mới.** Giả sử sau ngày 2 bạn có hai trọng số (0,5 và 0). Mẫu kế tiếp chỉ khớp nội dung, với nhãn 1 và bước học 0,5. Hãy viết hai trọng số sau một lần cập nhật. Sau đó, nếu đưa **một** cặp câu hỏi–thẻ vào mạng ở ngày 3, hãy ghi shape ở từng tầng. Hai bài tính có thể làm trên giấy.

**Quyết định cho sản phẩm.** Một người dùng hỏi **“Phí sử dụng MCP là bao nhiêu?”**. Giả sử bộ tìm kiếm chỉ đưa cho mô hình thẻ MCP hiện có trong `nguon.json`. Trong thẻ không có bảng giá. Một đồng đội đề nghị tăng gấp đôi trọng số tiêu đề để mô hình trả lời được.

Hãy tự trả lời bằng ba câu ngắn. **(1)** Khi tăng trọng số, đại lượng nào thay đổi? **(2)** Dữ kiện nào bạn vẫn cần để trả lời người dùng? **(3)** Bạn sẽ kiểm tra đầu ra của thành phần nào trước khi tin vào con số do mô hình viết ra?

Khi gửi bài, ghi phần bạn tự suy ra và chỗ bạn cần gợi ý. Ta sẽ dùng lập luận của bạn để chọn điểm học tiếp.
