# Bài 2 · Xây trợ lý tìm kiếm có dẫn nguồn

Một đồng nghiệp hỏi **“RAG và MCP đóng vai trò gì trong một trợ lý tra cứu?”**. Bạn tìm được hai thẻ tài liệu, nhưng chỉ chuyển tiếp cho người viết câu trả lời một thẻ. Người viết có tài đến đâu thì phần bị bỏ lại vẫn thiếu bằng chứng. Trong bài này, bạn sẽ đứng ở cả hai vị trí: người chọn tài liệu và người kiểm tra câu trả lời.

| Buổi | Quyết định bạn sẽ tự đưa ra | Sản phẩm cuối buổi |
| --- | --- | --- |
| Ngày 4 · Chọn ngữ cảnh | Đưa những đoạn nào vào một lượt trả lời? | Một hàm nhỏ do bạn viết, liệt kê chính xác nguồn đã chọn. |
| Ngày 5 · Dựng v0 | Khi nào có đủ bằng chứng để viết một câu? | Một lượt tra cứu có nguồn đánh số, một câu trả lời được đối chiếu với nguồn. |
| Ngày 6 · Đo v0 | Thay giới hạn nguồn có giúp làm việc tốt hơn không? | Kết quả trên năm câu cố định, số đo thời gian và một ca lỗi để mang sang Bài 3. |

Mở **VS Code → File → Open Folder → `D:\Maven`**, rồi chọn **Terminal → New Terminal**. Các lệnh dưới đây chạy từ thư mục đó. Buổi đầu dùng bốn thẻ sẵn có và Python đã có trên máy.

## Ngày 4 · Chọn thứ người viết được đọc

**Một nguyên lý.** Bộ tìm kiếm xếp thứ tự tài liệu. Bước chọn ngữ cảnh quyết định phần nào trong số đó đến được tay người viết. Số `k` là số thẻ tối đa được lấy. Nó đếm **thẻ tài liệu**. Một thẻ dài vẫn có thể chiếm nhiều token hơn vài thẻ ngắn.

**Tính tay trước.** Với câu “RAG và MCP là gì?”, sau khi bỏ “và”, “là”, “gì”, hãy nhìn hai thẻ đầu trong kho. Mỗi từ khớp ở tiêu đề được 2 điểm, ở nội dung được 1 điểm. Hai thẻ được bao nhiêu điểm? Nếu `k = 1`, bạn đoán thẻ nào được giữ, và phần nào của câu hỏi sẽ thiếu nguồn? [Kho bốn thẻ](../nguon.json) · [Hàm `tim_kiem()`](../tim_kiem.py)

```powershell
uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --k 1
uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --k 2
```

<details>
<summary>Gợi ý nếu hai thẻ có vẻ ngang điểm</summary>

Mở hai dòng cuối của hàm `tim_kiem()`. Hàm sắp theo điểm trước, rồi mới cắt danh sách ở giới hạn đã chọn. Khi điểm bằng nhau, phép sắp xếp của Python giữ thứ tự ban đầu.

</details>

<details>
<summary>Đối chiếu khi đã có dự đoán</summary>

Thẻ RAG được 3 điểm từ chữ “RAG”. Thẻ MCP cũng được 3 điểm từ chữ “MCP”. RAG nằm trước trong tệp dữ liệu. Với một chỗ, chỉ thẻ RAG được đưa vào ngữ cảnh. Thẻ MCP xuất hiện khi có chỗ thứ hai. Tăng từ một lên hai có ích **cho câu hỏi này** vì nó hỏi cả hai chủ đề.

</details>

**Đoạn code bạn tự viết.** Trong VS Code, tạo tệp nháp `thu_bai_2.py` cạnh `tim_kiem.py`. Chép phần khung sau và thay dòng `pass` để mỗi nguồn được chọn in ra đúng một dòng, chẳng hạn `[1] Tên tài liệu`. Giữ nguyên thứ tự. Đầu vào của hàm là danh sách thẻ, đầu ra quan sát được là các dòng trong terminal.

```python
import json
from pathlib import Path
from tim_kiem import tim_kiem

def in_ten_nguon(cac_the):
    pass  # Phần bạn viết

kho = json.loads(Path(__file__).with_name("nguon.json").read_text(encoding="utf-8"))
cac_the = tim_kiem("RAG và MCP là gì?", kho, gioi_han=2)
in_ten_nguon(cac_the)
```

Chạy `uv run --offline python -B thu_bai_2.py`. Tự kiểm bằng cách thay `gioi_han=2` thành `1` rồi chạy lại. Lần đầu cần hai dòng, lần sau cần một dòng. Giới hạn chỉ thay đổi lượng bằng chứng, không quyết định nguồn có chứa đáp án.

<details>
<summary>Gợi ý 1 · Cần lặp qua thứ gì?</summary>

Mỗi phần tử của `cac_the` là một từ điển có các khóa `title`, `text`, `url`. Chọn khóa chứa tên tài liệu.

</details>

<details>
<summary>Gợi ý 2 · Lấy số thứ tự từ đâu?</summary>

Thử viết vòng lặp bắt đầu bằng `for so, the in enumerate(cac_the, start=1):`. Bên trong vòng lặp, tự ghép số và tên để in.

</details>

## Ngày 5 · Từ đoạn tìm được đến câu có căn cứ

Hãy theo một lượt v0 từ đầu đến cuối.

| Thành phần | Nó nhận gì? | Nó trả gì? |
| --- | --- | --- |
| `tim_kiem()` hoặc `tim_wikipedia()` | Câu hỏi và số nguồn tối đa | Các thẻ gồm tiêu đề, đoạn văn, URL. |
| `tao_thong_diep()` | Câu hỏi và các thẻ **đã chọn** | Chỉ dẫn cho người viết cùng câu hỏi và bằng chứng đã đánh số. |
| Người học hoặc mô hình cục bộ | Câu hỏi và nội dung các thẻ | Câu trả lời có số nguồn cạnh từng ý, hoặc ghi rõ dữ kiện còn thiếu. |
| Người đọc | Câu trả lời và đoạn mang số tương ứng | Quyết định mỗi ý có căn cứ hay cần tìm lại. |

[Xem phần ghép ngữ cảnh và hiển thị trong tro_ly_v0.py](../tro_ly_v0.py) · [Xem hai kết nối trong ket_noi_v0.py](../ket_noi_v0.py)

**Nhìn đúng thứ mô hình sẽ đọc.** Trong tệp nháp ngày 4, đặt lại `gioi_han=2` rồi thêm đoạn dưới vào cuối tệp. Chạy lại và tìm hai phần: `system` chứa chỉ dẫn, `user` chứa câu hỏi cùng các đoạn được đánh số. Hãy đổi giới hạn về 1 và quan sát đoạn nào biến mất khỏi thông điệp. Lượt này chỉ in nội dung trên máy.

```python
from tro_ly_v0 import tao_thong_diep

for tin in tao_thong_diep("RAG và MCP là gì?", cac_the):
    print(tin["role"], tin["content"])
```

**Tự làm người viết trước.** Chạy lệnh dưới, đọc đúng đoạn hiện ra rồi viết một câu trả lời cho đồng nghiệp. Thử gạch dưới phần văn bản chứng minh cho câu bạn định viết.

```powershell
uv run --offline python -B tro_ly_v0.py "MCP ra đời năm nào?"
```

<details>
<summary>Đối chiếu bằng chứng</summary>

Thẻ có giải thích MCP dùng để kết nối ứng dụng AI với công cụ và nguồn dữ liệu. Thẻ không nêu năm công bố. Một câu trả lời có căn cứ là “Tài liệu [1] giải thích công dụng của MCP nhưng chưa cung cấp năm ra đời.” Nếu người viết đưa ra một năm cụ thể kèm [1], hãy chỉ vào chỗ trong thẻ chứng minh con số ấy. Đây là phép kiểm tra nội dung mà đối chiếu số trích dẫn bằng code không làm được.

</details>

**Đổi kho tài liệu.** Giả sử có người cần tra một kiến thức ngoài bốn thẻ. Hãy dự đoán lần nào có tài liệu rồi so hai lệnh. Cờ `--web` gửi cụm tìm kiếm đến Wikipedia tiếng Việt và lấy đoạn mở đầu của trang. `--offline` ở đây là tùy chọn của **uv** để chạy Python đã cài, còn `--web` là tùy chọn mạng của **chương trình Maven**. [Tài liệu tìm kiếm của MediaWiki](https://www.mediawiki.org/wiki/API:Search)

```powershell
uv run --offline python -B tro_ly_v0.py "Mặt Trăng" --k 1
uv run --offline python -B tro_ly_v0.py "Mặt Trăng" --k 1 --web
```

**Thử bước viết bằng mô hình nếu máy có Ollama và mô hình cục bộ.** Dùng `ollama list` để xem tên ở cột NAME. Trong lệnh dưới, thay `TEN_MODEL_CUC_BO` bằng tên đó. Muốn dùng các đoạn lấy từ Wikipedia, thêm `--web` vào cùng lệnh. Các lượt chỉ tra nguồn ở trên vẫn là bài thực hành đầy đủ cho phần chọn và kiểm tra bằng chứng.

```powershell
uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --model TEN_MODEL_CUC_BO
```

Chấm **từng ý** bằng cách tìm số nguồn đứng cạnh ý đó và đọc lại đoạn mang số tương ứng. Hàm `trich_dan_hop_le()` kiểm tra số nguồn cuối mỗi dòng và chấp nhận câu báo thiếu bằng chứng theo mẫu. Một phản hồi có hai số nguồn hợp lệ vẫn có thể gán ý của MCP cho tài liệu RAG. Hai giá trị token trong một lượt sinh do Ollama trả về đo lượng đầu vào và đầu ra của mô hình. [Tài liệu API chat của Ollama](https://docs.ollama.com/api/chat)

<details>
<summary>Nếu máy báo lỗi khi gọi Ollama</summary>

Khi soạn bài, máy này chưa có dịch vụ trả lời ở cổng 11434. Lệnh tái hiện là `uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --model mo-hinh-thu`. Chương trình đã in hai nguồn, sau đó báo nguyên văn:

```text
Lỗi: Không đọc được phản hồi Ollama tại 127.0.0.1:11434: [WinError 10061] No connection could be made because the target machine actively refused it
```

Bạn vẫn có thể xem trọn thông điệp bằng tệp nháp ở đầu buổi và tự chấm câu trả lời trên hai đoạn nguồn. Bước sinh bằng mô hình thật cần một dịch vụ Ollama cục bộ đang chạy và tên mô hình đã có trên máy.

</details>

## Ngày 6 · Đo thay đổi trên cùng bộ câu hỏi

Giả sử một đồng đội muốn giảm `k` từ 2 xuống 1 để người viết đọc ít hơn. Hai bạn sẽ quyết định dựa trên dữ liệu nào? Trước khi chạy, hãy viết tên **một câu hỏi** bạn nghĩ sẽ mất nguồn. Bộ kiểm tra có năm câu, mỗi câu đi kèm một tập URL mong đợi, bao gồm cả trường hợp tập rỗng. Một ca đạt khi tập URL lấy được trùng chính xác tập mong đợi. [Đọc các ca trong danh_gia.py](danh_gia.py)

```powershell
uv run --offline python -B bai-02/danh_gia.py --k 2
uv run --offline python -B bai-02/danh_gia.py --k 1
```

Muốn giữ số liệu của một lượt để so về sau, thêm `--luu ket_qua_bai_2.json` vào lệnh và chọn tên tệp mới. Trong bảng ghi tay của bạn, dùng các cột **k**, **số câu lấy đúng tập nguồn / 5**, **thời gian đo** và **câu bị ảnh hưởng**. Ở chế độ kho cục bộ, số token mô hình và phí gọi API đều bằng 0. Khi so tốc độ, chạy nhiều lần trên cùng dữ liệu. Một lần đo trên bốn thẻ quá nhỏ để chọn cấu hình theo tốc độ.

<details>
<summary>Đối chiếu sau khi đã chạy cả hai lần</summary>

Với kho mẫu, `k = 2` đạt 5/5 về tập nguồn. Với `k = 1`, câu hỏi cần cả RAG lẫn MCP chỉ còn nguồn RAG, nên còn 4/5. Câu hỏi về năm ra đời của MCP đạt phép đo tìm nguồn vì lấy đúng thẻ MCP, dù thẻ đó thiếu năm. Hãy ghi ca này thành hai dòng đánh giá: “chọn thẻ đúng” và “chưa đủ dữ kiện để nêu năm”.

</details>

**Chi phí của một câu trả lời.** Với API tính tiền theo triệu token, công thức dự toán là `(token vào × đơn giá vào + token ra × đơn giá ra) / 1.000.000`, sau đó cộng phí công cụ nếu có. Đây là bài tính trên giấy. Chẳng hạn, giả sử đơn giá lần lượt là 1 và 4 USD mỗi triệu token. Hãy tự tính tiền cho một lượt có 500 token vào và 50 token ra. Với mô hình chạy tại máy, phí API theo token là 0, còn máy vẫn tiêu thụ điện và thời gian xử lý.

## Kiểm tra cuối bài

Đồng nghiệp đổi câu hỏi thành **“MCP dùng để làm gì và chi phí triển khai ở công ty tôi là bao nhiêu?”**. Chỉ dùng kho cục bộ. Hãy dự đoán phần nào bạn có thể viết ngay, phần nào cần hỏi thêm và cần bằng chứng gì. Sau đó chạy thử và viết câu trả lời tối đa hai câu, đặt số nguồn ngay cạnh ý được nguồn hỗ trợ.

Khi gửi bài, cho mình xem **dự đoán trước khi chạy**, dòng code bạn tự viết ở ngày 4 và một chỗ kết quả khác điều bạn nghĩ. Mình sẽ dựa vào đó để chọn gợi ý tiếp theo. [Quay về lộ trình Maven](../README.md)
