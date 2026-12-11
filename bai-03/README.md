# Bài 3 · Tìm đúng đoạn khi người hỏi dùng từ khác

Một đồng nghiệp hỏi **“MCP giúp ứng dụng làm gì?”**. Cả hai đoạn dưới đây đều đến từ cùng một trang tài liệu.

| Đoạn | Nội dung thẻ Maven |
| --- | --- |
| A | MCP là viết tắt của Model Context Protocol. |
| B | Giao thức này cho phép ứng dụng AI kết nối với công cụ và nguồn dữ liệu theo một chuẩn chung. |

**Khoan chạy code.** Nếu chỉ được gửi một đoạn cho người viết câu trả lời, bạn chọn đoạn nào? Gạch dưới những từ giúp trả lời chữ *“làm gì”*. Đây là quyết định ta muốn bộ truy hồi của v1 thực hiện tốt hơn.

| Buổi | Bạn làm gì trên cùng dự án? | Kết quả có thể kiểm tra |
| --- | --- | --- |
| Ngày 7 | Chia thẻ thành đoạn, giữ nguồn và biểu diễn đoạn bằng vector. | Từ mã đoạn, bạn tìm lại được đúng câu và URL gốc. |
| Ngày 8 | So tìm từ khóa, tìm vector và kết hợp. Thử một câu hỏi tiếp nối. | Bạn giải thích được vì sao một đoạn đổi hạng và “đoạn thứ hai” đang chỉ vào đâu. |
| Ngày 9 | Đo v0 và v1 trên cùng kho, tự điều tra một kết quả sai. | Bạn đọc được Hit@3, tìm ra một lỗi mà điểm số này bỏ sót. |

Mở **VS Code → File → Open Folder → `D:\Maven`**, rồi mở **Terminal → New Terminal**. Các lệnh mặc định chạy bằng Python trên CPU, không cần Internet, Ollama hay API key.

## Ngày 7 · Từ thẻ tài liệu đến đoạn bằng chứng

### 1. Chia nhỏ để biết mình đang trích câu nào

Trong v0, mỗi kết quả là cả một thẻ. Trong v1, hàm `tach_doan()` nhận nguyên bốn thẻ cũ, tách các câu và gắn cho từng câu một mã. `T2-C3` nghĩa là câu thứ ba trong thẻ thứ hai theo thứ tự hiện tại của tệp. Mỗi đoạn giữ tiêu đề và URL của thẻ gốc. Nếu đổi thứ tự thẻ hoặc chèn thêm câu, mã theo vị trí có thể đổi. [Mở hàm tách đoạn](../truy_hoi_v1.py) · [Mở kho thẻ](../nguon.json)

**Chạy sau khi đã chọn A hoặc B.** Đọc câu tiếng Việt dưới kết quả đầu tiên. Đặt ngón tay lên cụm từ mà người viết có thể dùng làm căn cứ.

```powershell
uv run --offline python -B tro_ly_v1.py "cầu nối công cụ" --che-do ket-hop --k 1
```

<details>
<summary>Đối chiếu với mã và văn bản gốc</summary>

Kết quả đầu là `T2-C2`, tức đoạn B. Cụm “kết nối với công cụ và nguồn dữ liệu” trả lời được câu hỏi về công dụng. Đoạn A sẽ có ích nếu người dùng hỏi MCP viết tắt từ gì. Khi tách thành từng câu, có lúc ta mất ngữ cảnh: cụm “Giao thức này” trong B cần tiêu đề MCP hoặc câu liền trước để xác định chủ thể.

</details>

### 2. Hiểu vector bằng bốn con số

Một vector là một dãy số có thứ tự. Để bạn tính tay được, bộ mã hóa mặc định dùng bốn trục **[RAG, MCP, embedding, TREC]**. Trên từng trục, gặp một cụm đã khai báo thì ghi 1, còn lại ghi 0. Chẳng hạn “RAG” được biểu diễn bằng `[1, 0, 0, 0]`; “MCP” bằng `[0, 1, 0, 0]`. Những cụm cùng trục có thể có cách viết khác nhau. Mối liên hệ giữa chúng do người soạn khai báo. Với bộ mã hóa học từ dữ liệu, mỗi tọa độ thường không có một nhãn dễ đọc như vậy. [Xem `CUM_THEO_TRUC` và `vector_minh_hoa()`](../truy_hoi_v1.py)

**Tính tay.** Câu hỏi “RAG và MCP” có vector `[1, 1, 0, 0]`. Nó gần đoạn chỉ nói về RAG hơn, hay gần đoạn chỉ nói về MCP hơn? Ta đo bằng **cosine = tích vô hướng / (độ dài vector hỏi × độ dài vector đoạn)**. Tích vô hướng là cộng các tích theo từng cặp tọa độ.

<details>
<summary>Gợi ý nếu chưa quen vector</summary>

Đối với đoạn RAG, tử số là `1×1 + 1×0 + 0×0 + 0×0`. Thay vector của MCP vào và tính lần thứ hai.

</details>

<details>
<summary>Đối chiếu phép tính</summary>

Cả hai cùng đạt `1 / √2 ≈ 0,707`. Câu hỏi đề cập hai chủ đề ngang nhau. Với dãy toàn số 0, cosine theo công thức toán học không xác định. Trong mã, ta quy ước trường hợp này đóng góp 0 điểm.

</details>

### 3. Tự viết phần đọc chỉ mục

Khi gọi `ChiMuc(kho)`, chương trình tách đoạn và mã hóa chúng một lần. Với kho mẫu, bảng vector có **shape (10, 4)**: 10 hàng ứng với 10 câu, 4 cột ứng với 4 trục. Một câu hỏi tạo thêm một vector 4 số, đem so lần lượt với 10 hàng để thu về 10 điểm. Trong một lần chạy nhiều lượt, các câu hỏi dùng lại cùng chỉ mục.

Tạo tệp nháp `thu_bai_3.py` cạnh `truy_hoi_v1.py`. **Phần bạn tự viết** là thay `pass` bằng lệnh in mã đoạn và vector khi đoạn thuộc thẻ MCP. Hãy dự đoán có bao nhiêu dòng trước khi chạy.

```python
import json
from pathlib import Path
from truy_hoi_v1 import ChiMuc

kho = json.loads(Path(__file__).with_name("nguon.json").read_text(encoding="utf-8"))
chi_muc = ChiMuc(kho)
for doan, vector in zip(chi_muc.doan, chi_muc.vector):
    pass  # Chỉ in các đoạn của thẻ T2
```

```powershell
uv run --offline python -B thu_bai_3.py
```

<details>
<summary>Gợi ý từng nấc</summary>

`zip` ghép đoạn thứ nhất với vector thứ nhất, rồi tiếp tục theo thứ tự. Đọc `doan["id"]`. Phương thức `.startswith("T2-")` kiểm tra mã có thuộc thẻ thứ hai hay không. Khi đúng, bạn cần in hai giá trị. Hãy đối chiếu các mã in ra với số câu trong thẻ MCP.

</details>

**Cơ sở dữ liệu vector giữ gì?** Đó là nơi lưu các vector kèm mã, nội dung hoặc liên kết đến nội dung, và cho phép tìm các vector gần câu hỏi. Chỉ mục của Maven hiện giữ các giá trị này trong RAM và quét từng hàng. Đóng chương trình thì chỉ mục hết, lần sau nó được dựng lại. Với 10 hàng, bạn có thể đọc toàn bộ và kiểm chứng xếp hạng. Nếu chuyển sang kho lưu trên đĩa, cần lưu cả phiên bản bộ mã hóa để khi đọc lại, câu hỏi và tài liệu vẫn cùng một không gian vector. [Tài liệu về tìm kiếm ngữ nghĩa của Sentence Transformers](https://sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)

<details>
<summary>Thực hành thêm · Tra vector bằng SQLite có sẵn trong Python</summary>

Thêm khối này vào cuối tệp nháp ngày 7. Bạn sẽ tạo một bảng SQLite trong RAM chứa mã, văn bản, URL và vector. Vì các vector đã được chuẩn hóa, chỉ cần tích vô hướng để so cosine. Câu SQL quét các hàng và lấy đoạn có điểm cao nhất. Trước khi chạy, hãy đoán kết quả có cùng mã với lệnh tìm “grounded generation” ở buổi sau không.

```python
import sqlite3
from truy_hoi_v1 import don_vi, vector_minh_hoa

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE doan (id TEXT PRIMARY KEY, van_ban TEXT, url TEXT, v TEXT)")
for doan, v in zip(chi_muc.doan, chi_muc.vector):
    db.execute("INSERT INTO doan VALUES (?, ?, ?, ?)",
               (doan["id"], doan["text"], doan["url"], json.dumps(v)))

cau_hoi = don_vi(vector_minh_hoa("grounded generation"))
def do_tuong_dong(v_json):
    return sum(a * b for a, b in zip(cau_hoi, json.loads(v_json)))

db.create_function("cosine", 1, do_tuong_dong)
dong = db.execute("SELECT id, url, cosine(v) AS diem FROM doan "
                  "WHERE cosine(v) > 0 ORDER BY diem DESC, id LIMIT 1").fetchone()
print(dong)
db.close()
```

Đây là phép tìm chính xác bằng quét toàn bảng. Đến khi số đoạn tăng, ta mới cần đo thời gian để quyết định có dùng một chỉ mục tìm lân cận chuyên dụng hay không.

</details>

## Ngày 8 · Kết hợp hai cách tìm và nhớ lượt trước

### 4. Khi các đoạn có cùng vector, dùng thêm từ trong câu

Chạy hai lệnh trên **cùng một câu hỏi**. Ghi mã đoạn đứng đầu và điểm hiện bên cạnh ở mỗi lần.

```powershell
uv run --offline python -B tro_ly_v1.py "cầu nối công cụ" --che-do vector --k 3
uv run --offline python -B tro_ly_v1.py "cầu nối công cụ" --che-do ket-hop --k 3
```

<details>
<summary>Vì sao thứ tự đổi?</summary>

Ba đoạn MCP đều được mã hóa trên cùng trục nên hòa điểm vector 1,000. Python giữ thứ tự gốc và đưa `T2-C1` lên trước. Nhánh từ khóa xét thêm những tiếng xuất hiện trong câu và tiêu đề. Khi kết hợp, `T2-C2` lên đầu với 0,875 vì câu này chứa các tiếng liên quan trực tiếp đến kết nối công cụ. Bạn có thể chạy thêm `--che-do tu-khoa` để tách riêng phần đóng góp đó.

</details>

Trong `ChiMuc.tim()`, nếu câu hỏi có `q` từ khóa khác nhau thì điểm từ khóa bằng `(3 × số từ khớp nội dung + số từ khớp tiêu đề) / (4 × q)`. Điểm vector dưới ngưỡng 0,35 được đưa về 0. Điểm kết hợp là trung bình của hai điểm. Đây là lựa chọn của bài thực hành để bạn thử và đo. [Xem công thức trong mã](../truy_hoi_v1.py)

**Thử một cách diễn đạt khác.** So hai lệnh dưới đây. Sau khi chạy, tìm cụm `grounded generation` trong quy tắc của v1 để giải thích kết quả. Tiếp đó tự thử một cách diễn đạt mới mà bạn chưa thấy trong danh sách cụm.

```powershell
uv run --offline python -B tro_ly_v0.py "grounded generation"
uv run --offline python -B tro_ly_v1.py "grounded generation" --che-do vector --k 1
```

### 5. Dùng bộ nhớ cho đúng câu đang được hỏi

Hãy hình dung bạn đánh số ba đoạn trên màn hình. Người dùng hỏi tiếp “Đoạn thứ hai nói gì?”. Cần nhớ **danh sách đã hiển thị ở lượt trước**, bao gồm thứ tự và mã đoạn. Chạy hai lượt trong cùng một lệnh:

```powershell
uv run --offline python -B tro_ly_v1.py "cầu nối công cụ" --k 3 --tiep "Đoạn thứ hai nói gì?"
```

Lượt sau có thể in `[1]` vì danh sách mới chỉ có một đoạn. Hãy so mã `T…-C…` và URL giữa hai lượt để xác minh hai dòng chỉ cùng một đoạn. Một câu độc lập như “TREC là gì?” sẽ tìm lại theo chủ đề mới. Đại từ “nó” ở đầu câu chỉ được gắn với chủ đề trước khi các đoạn trước đều cùng một URL. Khi có nhiều chủ đề hoặc người dùng nói “cách thứ hai” trong khi chỉ có danh sách đoạn, chương trình yêu cầu làm rõ. Bộ nhớ chỉ có hiệu lực trong lần chạy hiện tại. [Hàm `lam_ro_cau_hoi()`](../tro_ly_v1.py)

**Nếu đã có Ollama cục bộ.** `--embedding TEN_MO_HINH_NHUNG` thay bộ mã hóa bốn trục bằng mô hình embedding có sẵn trên máy. `--model TEN_MO_HINH_CHAT` cho mô hình viết câu trả lời từ các đoạn vừa chọn và dùng lại bước kiểm tra số trích dẫn của Bài 2. Hai cờ có nhiệm vụ độc lập. Các tên in hoa là chỗ để điền tên thực tế. Kết quả đo trong bài dùng bộ bốn trục. [Hàm gọi mô hình embedding](../embedding_v1.py) · [API embedding của Ollama](https://docs.ollama.com/api/embed)

<details>
<summary>Trạng thái kiểm tra mô hình cục bộ khi soạn bài</summary>

Đã kiểm tra định dạng yêu cầu và phản hồi bằng dữ liệu mô phỏng. Khi chạy `uv run --offline python -B tro_ly_v1.py "MCP" --embedding mo-hinh-thu`, máy trả về thông báo dưới đây ngay ở bước kết nối, trước khi xác định tên mô hình. Lượt tạo embedding và sinh câu trả lời bằng mô hình thật vẫn cần kiểm chứng trên máy có Ollama hoạt động.

```text
Lỗi: Không đọc được phản hồi Ollama tại 127.0.0.1:11434: [WinError 10061] No connection could be made because the target machine actively refused it
```

</details>

## Ngày 9 · So v0 với v1 và đọc một ca sai

**Tính tay trước khi chạy.** Câu hỏi cần nguồn MCP. Nếu ba vị trí đầu lần lượt là RAG, MCP, TREC thì câu này đạt Hit@1 hay Hit@3? *Hit@k* đếm một câu là đạt khi **ít nhất một** URL đúng xuất hiện trong k vị trí đầu. Với câu cần cả RAG lẫn MCP, hãy kiểm tra thêm có đủ hai URL hay không.

```powershell
uv run --offline python -B bai-03/danh_gia.py
```

Phép thử dùng lại cùng bốn thẻ cho cả hai phiên bản. Sáu câu có nguồn kỳ vọng dùng để tính Hit@1 và Hit@3. Hai câu ngoài kho được chấm riêng theo việc có trả rỗng đúng hay không. Ca “MCP ra đời năm nào?” được đọc tay vì kho có tài liệu đúng chủ đề nhưng thiếu năm. v0 trả cả thẻ, v1 trả đoạn. Hai đoạn cùng URL chiếm hai vị trí trong danh sách, và chỉ đóng góp một URL khi đo đủ nguồn. [Bộ câu hỏi và cách chấm](danh_gia.py)

<details>
<summary>Đối chiếu kết quả đo và giải thích giới hạn</summary>

| Phép đo trên kho mẫu | v0 | v1 kết hợp |
| --- | --- | --- |
| Hit@1 | 6/6 | 6/6 |
| Hit@3 | 6/6 | 6/6 |
| Số URL cần tìm được cho câu hai chủ đề | 2/2 | 2/2 |
| Trả rỗng đúng ở câu ngoài kho | 1/2 | 1/2 |

Hai phiên bản hòa điểm theo URL. Ở câu “Công cụ sửa lốp xe đạp gồm những gì?”, cả hai đưa nguồn MCP vì trùng “công cụ”. Hãy tự tìm xem trong đoạn đó có bằng chứng nào về lốp xe. Ở ví dụ “cầu nối công cụ”, v1 lại giúp chọn đúng **câu** giải thích công dụng. Để đo cải thiện ấy, cần gắn nhãn cả đoạn chứa bằng chứng. Sáu câu mẫu và các cụm đã viết tay chưa cho biết hệ thống sẽ làm tốt đến đâu với câu hỏi của người dùng mới.

</details>

**Lượt cải tiến bạn tự thực hiện.** Viết hai câu hỏi mới trước khi sửa bất kỳ quy tắc nào. Với mỗi câu, ghi mã đoạn chấp nhận được hoặc “ngoài kho”. Dùng câu thứ nhất để thử một thay đổi nhỏ trong `CUM_THEO_TRUC` hoặc trọng số. Giữ riêng câu thứ hai để kiểm tra sau cùng. Ghi kết quả trước và sau cho cả hai câu, kể cả khi điểm giảm.

## Kiểm tra tôi

Một đồng nghiệp nói *“V1 trả về ba đoạn đều có URL MCP, vậy ta có ba nguồn độc lập và có thể xác nhận năm MCP ra đời.”* Hãy dùng **một đoạn cụ thể** trong kho để chỉ ra điều gì đã được chứng minh, điều gì vẫn còn thiếu và phép đo nào có thể bỏ sót lỗi này.

Khi gửi bài, ghi mã đoạn bạn chọn **trước khi chạy**, kết quả thực tế và chỗ bạn cần gợi ý. [Bài 2](../bai-02/README.md) · [Lộ trình dự án](../README.md)
