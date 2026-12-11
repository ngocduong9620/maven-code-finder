# Maven Code Finder

Ứng dụng giúp người học AI đặt câu hỏi bằng tiếng Việt và tìm tới hàm Python liên quan trong kho Maven. Mở từng kết quả để đọc nguyên văn mã nguồn, tên tệp và số dòng. Mục tiêu dùng thử là ngày 18/12/2026. Bản đầu chạy trên máy với chi phí dịch vụ 0 đồng.

## Chạy trên Windows

```powershell
uv run --directory D:\Maven --with-requirements requirements.txt streamlit run app.py --server.address 127.0.0.1 --server.headless true
```

Mở [ứng dụng trên máy](http://127.0.0.1:8501). Lần chạy đầu cần tải Streamlit nếu thư viện chưa có trong bộ nhớ đệm của `uv`. Việc tìm kiếm chạy cục bộ và không cần khóa API.

Nhập **“Trong Maven, hàm nào kết hợp điểm từ khóa và điểm véc-tơ?”** rồi chọn **Tìm hàm**. Kết quả đã kiểm tra trên trình duyệt:

| Hạng | Tệp | Hàm | Dòng |
|---|---|---|---|
| 1 | `truy_hoi_v1.py` | `ChiMuc.tim` | 88–122 |
| 2 | `tro_ly_v1.py` | `main` | 56–108 |
| 3 | `tim_kiem.py` | `tim_kiem` | 34–49 |

Ở dòng 114, hàm hạng 1 thực hiện phép tính `diem = (diem_tu + diem_vector) / 2`. [Đối chiếu với mã nguồn](truy_hoi_v1.py#L114)

![Giao diện tìm hàm, mở kết quả đầu để đọc phép kết hợp hai điểm ở dòng 114.](docs/code-finder.png)

## Điều mình hiểu

## Tiến độ

- [x] Tuần 1–2 · Hoàn thành các bài thực hành tìm tài liệu.
- [x] Tuần 3 · Mốc đầu của Code Finder: tìm hàm bằng tiếng Việt trên bốn tệp, hiển thị nguyên văn và số dòng.
- [ ] Bản dùng thử trực tuyến trước 18/12/2026.

Bài tra cứu hạn nộp và giờ mở hồ sơ Minh An được giữ trong nhật ký học. [Kế hoạch sản phẩm](docs/plan.md) · [Kết quả đã chạy](docs/progress.md)

<details><summary>Học liệu Maven trước khi chuyển sang Code Finder</summary>

# Xây trợ lý tìm kiếm có dẫn nguồn

**Các bài thực hành**

- [Bài 1 · Từ tìm tài liệu đến deep learning](bai-01/README.md)
- [Bài 2 · Xây trợ lý tìm kiếm có dẫn nguồn](bai-02/README.md)
- [Bài 3 · Tìm đúng đoạn khi người hỏi dùng từ khác](bai-03/README.md)

Người dùng đặt một câu hỏi, đọc câu trả lời và mở được tài liệu làm căn cứ cho từng ý. Ví dụ, khi một đồng nghiệp hỏi “RAG và MCP giúp gì cho trợ lý tra cứu?”, kết quả cần giải thích được hai khái niệm, chỉ ra vai trò của từng cái và dẫn người đọc đến hai nguồn tương ứng.

Ta phát triển cùng một công cụ qua ba phiên bản. **v0** tìm nguồn và có thể dùng mô hình cục bộ để viết câu trả lời có trích dẫn. **v1** tìm từng đoạn bằng từ khóa và vector, nhớ các đoạn ở lượt trước và so kết quả với v0. **v2** sẽ tách một câu hỏi lớn thành câu hỏi con, tra nhiều nguồn qua công cụ và viết báo cáo. Bài 2 dùng bốn thẻ trên máy hoặc Wikipedia tiếng Việt. Bài 3 dùng lại bốn thẻ để hai phiên bản được đo trên cùng dữ liệu. Chế độ mặc định của Bài 3 chạy ngoại tuyến, với bộ mã hóa minh họa bốn trục do người soạn đặt. Có thể thử mô hình embedding và mô hình viết câu trả lời qua Ollama nếu đã có sẵn trên máy.

## Chạy bài đầu của Chương 2 trong VS Code

1. Trong VS Code, chọn **File → Open Folder** và mở thư mục **Maven** chứa `tim_kiem.py` và `nguon.json`.
2. Mở **Terminal → New Terminal**. Trước khi gõ lệnh, thử đoán thẻ nào sẽ đứng đầu khi câu hỏi chỉ chứa một từ có nghĩa là “RAG”.
3. Chạy ba câu hỏi sau. Python đọc dữ liệu ngay trên máy, nên buổi này không cần tài khoản dịch vụ hay API key.

```powershell
uv run --offline python tim_kiem.py "RAG là gì?"
uv run --offline python tim_kiem.py "RAG và MCP là gì?"
uv run --offline python tim_kiem.py "Sao Hỏa nặng bao nhiêu?"
```

Nếu máy khác có sẵn Python 3, có thể thay `uv run --offline python` bằng `python`. Nếu học trên Google Colab, tải **cả hai tệp** vào thư mục làm việc, rồi chạy `%run tim_kiem.py "RAG là gì?"` trong một ô.

**Đọc kết quả.** Ở câu thứ nhất, hãy mở đường dẫn của Lewis và cộng sự rồi tìm chữ “retrieval” trong phần Abstract. Đoạn tiếng Việt trên màn hình là lời diễn giải được lưu trong thẻ. Ở câu thứ hai, tìm đủ hai đường dẫn về RAG và MCP. Ở câu thứ ba, chương trình cần báo thiếu nguồn. Một URL đứng cạnh câu trả lời chỉ giúp ta *kiểm tra* phát biểu đó. Chính việc đối chiếu nội dung mới cho biết nguồn có thực sự hỗ trợ câu trả lời hay không.

**Phần code bạn tự sửa.** Mở hàm `tim_kiem` trong `tim_kiem.py`, đổi giá trị mặc định của `gioi_han` từ `2` thành `1`, lưu và chạy lại câu thứ hai. Chủ đề nào mất nguồn? Nếu bước sau chỉ đưa đoạn còn lại cho mô hình, nó có đủ căn cứ giải thích cả hai chủ đề không? Đổi lại thành `2` sau khi thử. Bạn vừa điều khiển một quyết định của *context engineering*, tức chọn bằng chứng nào được đi vào lượt trả lời.

**Thử tìm điểm yếu.** Hỏi “RAG được dùng ở bệnh viện nào?”. Có tài liệu nhắc đến RAG chưa đồng nghĩa với việc tài liệu nêu tên một bệnh viện. Đánh dấu trường hợp này để kiểm tra bước sinh câu trả lời ở buổi sau.

**Kiểm tra sau khi sửa code.** Chạy `uv run --offline python -B test_tim_kiem.py -v` để so các URL tìm được với kết quả mong đợi của ba câu mẫu. Khi giới hạn bằng 1, phép thử cần hai nguồn sẽ báo lỗi. Khôi phục giới hạn bằng 2 rồi chạy lại để thấy cả ba phép thử đạt. Đây là một ví dụ nhỏ về cách dùng câu hỏi tham chiếu để phát hiện khi một thay đổi làm mất kết quả đúng.

## Lịch học 3 ngày mỗi chương

Lịch dưới đây chuyển bốn tuần có bài giảng trong bảng bạn cung cấp thành bốn chương. Tuần 5 của lịch gốc chỉ liệt kê lời giải bài 4. Tuần 6 chưa liệt kê buổi học. Ba ngày làm capstone ở cuối là lịch thực hành đề xuất. Có thể bắt đầu từ ngày 4 nếu bạn giải thích được bài toán và chạy được bài mẫu.

| Ngày | Học và làm trên cùng sản phẩm | Tự kiểm tra cuối buổi |
| --- | --- | --- |
| 1 · Bài toán | Chọn một người dùng và một câu hỏi họ thường mất thời gian tra cứu. So sánh việc tìm tài liệu, nhờ mô hình viết câu trả lời và để agent tự chọn bước tìm tiếp. | Viết một ví dụ gồm người hỏi, câu hỏi, tài liệu tin cậy và tiêu chí để họ chấp nhận câu trả lời. |
| 2 · Mô hình | Học tiền huấn luyện, tinh chỉnh và RLHF (học từ phản hồi của con người). Quan sát một câu hỏi qua nhiều lượt sinh. Ước lượng ảnh hưởng của việc đưa thêm tài liệu vào ngữ cảnh. | Giải thích vì sao cùng câu hỏi có thể có hai cách trả lời và vì sao cần mở nguồn để kiểm chứng. |
| 3 · Môi trường | Mở dự án trong VS Code, chạy Python, chọn bộ câu hỏi tham chiếu đầu tiên. | Python chạy được. Có 5 câu hỏi với nguồn kỳ vọng, gồm cả một câu mà kho tài liệu chưa trả lời được. |
| 4 · Lấy ngữ cảnh | Chạy bài trên. Đọc luồng câu hỏi → tìm thẻ → chọn đoạn → in nguồn. Tự sửa giới hạn nguồn. | Dự đoán được điều gì mất đi khi giảm từ hai đoạn xuống một. |
| 5 · Làm v0 | Nối một nguồn tìm kiếm web vào cùng luồng. Gắn số cho từng đoạn tìm được rồi đưa các đoạn đó cùng câu hỏi vào mô hình. Yêu cầu ghi số nguồn cho từng ý và nêu phần thiếu bằng chứng. | Một câu hỏi mới cho ra câu trả lời ngắn. Mỗi ý chính chỉ về đúng đoạn và URL. |
| 6 · Đo v0 | Viết chương trình chạy lại 5 câu tham chiếu. Lưu nguồn tìm được, thời gian, token đầu vào/ra và chi phí theo đơn giá của mô hình đã dùng. | Mở từng nguồn, ghi số câu đạt trên 5 và lưu một ca sai để thử lại ở v1. |
| 7 · Làm v1 | Chia tài liệu thành đoạn, giữ URL và mã đoạn, tạo embedding rồi lập chỉ mục vector. | Một câu hỏi diễn đạt khác từ ngữ trong tài liệu vẫn tìm được đoạn trả lời. |
| 8 · Cải thiện truy hồi | Kết hợp tìm từ khóa và tìm theo nghĩa, thử xếp hạng lại. Dùng bộ nhớ hội thoại để hiểu câu hỏi tiếp nối như “Còn cách thứ hai thì sao?”. | So sánh hai bộ kết quả trên cùng câu hỏi. Chỉ ra đoạn đổi hạng và kiểm tra một câu hỏi tiếp nối. |
| 9 · Đo v1 | So v0 và v1 trên cùng tập câu đã gắn nhãn. Tính Hit@3 bằng tỉ lệ câu có ít nhất một nguồn đúng trong ba kết quả đầu, chỉ xét các câu có nguồn đúng. Kiểm tra riêng các câu cần báo thiếu nguồn. | Có bảng điểm trước/sau, một câu được cải thiện hoặc bị kém đi, cùng lời giải thích dựa trên kết quả truy hồi. |
| 10 · Làm v2 | Vẽ các bước lập kế hoạch, tìm, đọc, tổng hợp thành đồ thị. Viết vòng lặp Deep Research và đặt giới hạn số lượt tìm. | Một câu hỏi cần hai nguồn tạo ra hai câu hỏi con. Đọc được nhật ký từng bước và lý do dừng. |
| 11 · MCP và thiết kế agent | Đưa hàm tìm kiếm thành một công cụ qua MCP, gọi từ ứng dụng. Thử chia vai người tìm và người kiểm chứng. Học cách quyết định lúc nào cần nhiều agent hoặc fine-tuning. | Thấy tên công cụ, đối số và kết quả thật trong nhật ký. Khi công cụ lỗi, hệ thống kết thúc hoặc thử lại có giới hạn. |
| 12 · Đo v2 | Chấm riêng độ đúng của nguồn, lời gọi công cụ và kết quả cuối. So một số điểm do mô hình chấm theo nghĩa với điểm người đọc chấm tay. Chạy lại một ca nhiều lần để ghi nhận độ dao động. | Có báo cáo nhiều nguồn, có căn cứ cho từng kết luận, số lần gọi công cụ, thời gian và chi phí của lượt chạy. |
| 13 · Capstone | Chọn một tác vụ thật, chẳng hạn giúp nhân viên mới tra cứu tài liệu công khai của đội. Giữ riêng một số câu để thử sau khi xây xong. | Có người dùng cụ thể, tài liệu được phép dùng và tiêu chí họ sẽ chấm. |
| 14 · Đóng gói | Thêm giao diện đặt câu hỏi, mở trích dẫn, hiển thị tình trạng khi nguồn thiếu hoặc dịch vụ lỗi. Viết hướng dẫn chạy lại và đo trên tập câu để riêng. | Có bản dùng thử và bảng chất lượng, chi phí mỗi câu, độ trễ. |
| 15 · Dùng thử | Nhờ một người dùng mục tiêu tự mở sản phẩm, hỏi câu của họ và kiểm tra nguồn. Ghi lỗi, sửa và cho họ thử lại trước khi chuẩn bị demo ngắn. | Người đó tự hoàn thành tác vụ. Ghi lại phiên bản, kết quả đo, phản hồi và giới hạn còn gặp. |

## Các chủ đề đi kèm bài xây

- **Quy trình doanh nghiệp và chi phí token.** Ở v0, vẽ ai hỏi, nguồn nào được đọc và khi nào chuyển cho con người. Ghi token đầu vào/ra theo từng lượt, nhân với đơn giá tương ứng rồi cộng chi phí công cụ. Chạy lại được cùng bộ câu hỏi bằng cùng một lệnh là bước đầu xây bộ chạy đánh giá của riêng bạn (*eval harness*).
- **Độ tin cậy của kết quả đo.** Khi có đủ lượt chạy, ta học cách đọc độ biến thiên, khoảng tin cậy và *pass^k* (đạt trong cả k lần thử). Giữ điểm chấm tay để kiểm tra thiên lệch của mô hình chấm. Đây là phần đào sâu theo nhận xét trong bảng bạn gửi. [Bài đọc của Anthropic về đánh giá agent](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- **Các hướng mở rộng.** Sau v1, thử phân tích một yêu cầu nhập bằng giọng nói, đọc tài liệu có hình, dùng mô hình nhỏ (SLM), hoặc xử lý dữ liệu trong hạ tầng do đơn vị kiểm soát (sovereign AI). Ở v2, xét khi nào dùng A2A để các agent phối hợp, khi nào đóng gói một thao tác thành skill hoặc plugin. Bài khảo sát là chọn một nhu cầu của người dùng và giải thích tác động lên dữ liệu, chất lượng, chi phí. [Tổng quan giao thức A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/)
- **Hệ sinh thái công cụ.** Đối chiếu các ví dụ đối tác trong bảng với việc cần làm như tìm web (Exa), bộ nhớ (Mem0), quan sát và đánh giá (Arize) hay giọng nói (Vapi, Deepgram). Việc tích hợp một nhà cung cấp sẽ dựa trên nhu cầu của phiên bản đang làm và ngân sách bạn chọn.

Khi học cùng nhau, cuối mỗi buổi bạn có thể gửi câu hỏi đã chạy, vài dòng kết quả và một điều khác dự đoán. Mình sẽ dùng đúng ví dụ đó để giải thích luồng code, cùng sửa lỗi và chọn phần tiếp theo của sản phẩm.

</details>
