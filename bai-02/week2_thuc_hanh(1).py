"""Bài 2 · Tự kiểm chứng trợ lý tìm kiếm có dẫn nguồn.

Mở terminal trong thư mục chứa tệp. Dùng một trong ba lệnh:
    python week2_thuc_hanh.py 4
    python week2_thuc_hanh.py 5
    python week2_thuc_hanh.py 6
Trên Windows bạn cũng có thể dùng py thay cho python.

Mỗi lệnh chạy độc lập. Tệp minh họa dùng 2 thẻ tự chứa, Python chuẩn,
không cần mạng hoặc mô hình. Hai URL .example là mã nguồn giả dùng để so sánh.
Code có chú thích sau dấu #. Ba phần NGÀY 4, 5, 6 đi theo notebook bạn gửi.

Trước khi nhìn code, lấy giấy trả lời ba câu.
4. Nếu câu hỏi có hai ý và mỗi thẻ chỉ giải thích một ý, một thẻ chứng minh được mấy ý?
5. Nếu đổi số [1] thành [2] mà giữ nguyên câu trả lời, nội dung nguồn được dẫn đổi ra sao?
6. Nếu lấy đúng URL của thẻ MCP nhưng trong thẻ thiếu năm, bạn chấm bước tìm và bước viết ra sao?
Mỗi lần thử, giữ nguyên câu hỏi và kho rồi chỉ sửa K. Để thử câu hỏi mới, hãy đặt K về 2.
"""

import sys                           # Đọc số buổi bạn gõ sau tên tệp, ví dụ 4.
from time import perf_counter        # Đồng hồ dùng để đo khoảng thời gian ngắn.

# HAI DÒNG ĐỂ TỰ THỬ. Mỗi lần chỉ sửa một dòng, lưu rồi chạy lại.
K = 2                                # Số thẻ tối đa người viết được đọc.
CAU_HOI = "RAG và MCP là gì?"        # Câu hỏi cho Ngày 4 và 5.

# Một thẻ là một từ điển (dict). Ba khóa là tiêu đề, đoạn văn và địa chỉ nguồn.
# Danh sách (list) giữ thứ tự ban đầu: RAG trước, MCP sau.
KHO = [
    {"title": "RAG", "text": "RAG dùng tài liệu tìm được để hỗ trợ câu trả lời", "url": "https://maven.example/rag"},
    {"title": "MCP", "text": "MCP nối ứng dụng AI với công cụ và dữ liệu", "url": "https://maven.example/mcp"},
]


# NGÀY 4 · Từ câu hỏi tới danh sách thẻ được chọn
def tach_tu(van_ban):
    chu_thuong = van_ban.lower().replace("?", "")   # Đổi MCP thành mcp, bỏ dấu ? trong ví dụ.
    return set(chu_thuong.split())                   # Tách tại khoảng trắng, giữ mỗi từ một lần.


def tim_the_mau(cau_hoi, k):
    tu_pho_bien = {"và", "là", "gì", "ra", "đời", "năm", "nào", "dùng", "để", "làm"}
    tu_hoi = tach_tu(cau_hoi) - tu_pho_bien          # Bỏ các từ thường gặp cho bộ câu hỏi mẫu.
    bang_diem = []                                  # Danh sách rỗng để lưu các cặp (điểm, thẻ).
    for the in KHO:                                 # Mỗi lượt đọc một thẻ theo thứ tự trong kho.
        t = len(tu_hoi & tach_tu(the["title"]))     # & lấy phần chung, len đếm từ khớp ở tiêu đề.
        n = len(tu_hoi & tach_tu(the["text"]))      # Làm tương tự với phần nội dung.
        diem = 2 * t + n                            # 2 là ưu tiên tiêu đề do người thiết kế chọn.
        if diem > 0:                                # Thẻ có ít nhất một từ khớp mới được giữ.
            bang_diem.append((diem, the))           # Lưu điểm kèm đúng thẻ đã tạo ra điểm đó.
    bang_diem.sort(key=lambda cap: cap[0], reverse=True)  # Xếp theo điểm từ cao xuống thấp.
    # cap[0] là điểm của một cặp. Hai thẻ hòa điểm giữ thứ tự ban đầu của KHO.
    return [the for diem, the in bang_diem[:k]]      # Lấy tối đa k cặp đầu rồi trả ra các thẻ.


def in_ten_nguon(cac_the):
    for so, the in enumerate(cac_the, start=1):     # Lượt đầu nhận số 1 và thẻ đầu tiên.
        print(f"[{so}] {the['title']}")             # Điền số và tiêu đề vào chuỗi rồi in một dòng.


def ngay_4():
    cac_the = tim_the_mau(CAU_HOI, K)               # Gửi câu hỏi và giới hạn vào bộ tìm minh họa.
    print(f"Câu hỏi: {CAU_HOI} | k = {K}")         # Xác nhận đúng cấu hình bạn đang chạy.
    print("Số nguồn được chọn:", len(cac_the))      # Có thể ít hơn K nếu kho thiếu thẻ phù hợp.
    in_ten_nguon(cac_the)                           # Quan sát danh sách thật sự chuyển tiếp.


# NGÀY 5 · Theo dấu bằng chứng từ thẻ tới thông điệp
def ghep_thong_diep(cau_hoi, cac_the):
    cac_dong = [cau_hoi]                            # Dòng đầu phần user là câu hỏi.
    for so, the in enumerate(cac_the, start=1):     # Đánh số lại theo danh sách của lượt hiện tại.
        cac_dong.append(f"[{so}] {the['text']}")    # Gắn số ngay trước đoạn bằng chứng tương ứng.
        cac_dong.append(the["url"])                 # Giữ địa chỉ của chính đoạn vừa đưa vào.
    return [                                        # Gửi hai thông điệp theo thứ tự chỉ dẫn rồi câu hỏi.
        {"role": "system", "content": "Dựa vào nguồn đã cho. Ghi số nguồn cạnh từng ý. Nêu dữ kiện còn thiếu."},
        {"role": "user", "content": "\n".join(cac_dong)},  # Ghép câu hỏi và nguồn, xuống dòng giữa các mục.
    ]


def ngay_5():
    cac_the = tim_the_mau(CAU_HOI, K)               # Dùng cùng bộ tìm và cùng K như Ngày 4.
    thong_diep = ghep_thong_diep(CAU_HOI, cac_the)  # Đóng gói đúng những thẻ vừa chọn.
    for tin in thong_diep:                          # Xem từng thông điệp mà người viết sẽ đọc.
        print(tin["role"], tin["content"], sep="\n")  # In vai trò trước, rồi xuống dòng in nội dung.
    print("\nĐến lượt bạn viết: mỗi ý một dòng, cuối dòng ghi số nguồn chứng minh ý ấy.")
    if cac_the:                                     # Chỉ thử trích dẫn [1] khi có ít nhất một thẻ.
        nguon_mot = cac_the[0]                      # Thẻ số [1] nằm ở vị trí 0 trong danh sách Python.
        print("Thử kiểm câu: 'MCP nối ứng dụng AI với công cụ [1]'.")
        print("Phần chữ thật của [1]:", nguon_mot["text"])  # Tự chỉ ra cụm từ làm bằng chứng.
    print("Thử đổi CAU_HOI thành 'MCP ra đời năm nào?'. Gạch dưới cụm từ có thể dùng làm bằng chứng.")
    # Bạn là người viết ở bài tập này. Các dòng trên chỉ hiển thị ngữ cảnh, chưa gọi LLM.


# NGÀY 6 · Chấm tập nguồn, đo thời gian và tính một ví dụ chi phí
# Mỗi ca kiểm tra gồm câu hỏi và tập URL mong đợi. Đây là 5 ca minh họa riêng của tệp.
URL_RAG = KHO[0]["url"]                             # Vị trí 0 là thẻ RAG của kho minh họa.
URL_MCP = KHO[1]["url"]                             # Vị trí 1 là thẻ MCP của cùng kho.
BO_TEST = [
    ("RAG là gì?", {URL_RAG}),                      # Câu hỏi một chủ đề.
    ("MCP dùng để làm gì?", {URL_MCP}),             # Câu hỏi một chủ đề khác.
    ("RAG và MCP là gì?", {URL_RAG, URL_MCP}),      # Câu hỏi đòi hai nguồn.
    ("MCP ra đời năm nào?", {URL_MCP}),             # Có thẻ đúng chủ đề. Phải đọc thẻ để kiểm tra năm.
    ("Mặt Trăng", set()),                           # Tập rỗng vì kho mẫu chưa có thẻ phù hợp.
]


def ngay_6():
    so_dat = 0                                      # Bộ đếm số ca có tập URL đúng hoàn toàn.
    thoi_gian_tim = 0.0                             # Tổng thời gian tìm của năm ca, tính bằng giây.
    for cau_hoi, mong_doi in BO_TEST:               # Mỗi lượt lấy một câu hỏi và đáp án URL của nó.
        bat_dau = perf_counter()                    # Ghi mốc ngay trước lúc tìm.
        cac_the = tim_the_mau(cau_hoi, K)           # Chạy đúng bộ tìm phía trên với cấu hình K hiện tại.
        thoi_gian_tim += perf_counter() - bat_dau   # Cộng thời gian tìm của ca này, chưa tính phần in.
        da_lay = {the["url"] for the in cac_the}    # Lấy URL của mỗi thẻ, gom thành tập hợp.
        if da_lay == mong_doi:                      # Hai tập phải có đúng cùng các phần tử.
            so_dat += 1                             # Ca đạt làm bộ đếm tăng một.
            print("ĐẠT  |", cau_hoi)
        else:                                      # Ca có URL thừa hoặc thiếu, in khác biệt để dò lỗi.
            print("LỆCH |", cau_hoi)
            print("  Thiếu:", sorted(mong_doi - da_lay), "| Thừa:", sorted(da_lay - mong_doi))
    print(f"Tập URL đúng: {so_dat}/{len(BO_TEST)} (k = {K})")  # Kết quả về truy xuất.
    print(f"Thời gian tìm của 5 ca: {thoi_gian_tim * 1000:.3f} ms")  # 1 giây bằng 1.000 ms.

    # Bài tính giả định tách khỏi phép đo trên. Chạy tệp này không phát sinh phí API.
    token_vao, token_ra = 500, 50                   # Số token đầu vào và đầu ra giả định.
    gia_vao, gia_ra = 1, 4                          # Đơn giá giả định: USD cho mỗi triệu token.
    phi_cong_cu = 0                                 # USD cho một lượt giả định này.
    phi_token = (token_vao * gia_vao + token_ra * gia_ra) / 1_000_000  # Chia theo đơn vị triệu token.
    print(f"Chi phí ví dụ: {phi_token + phi_cong_cu:.4f} USD")  # In 4 chữ số sau dấu thập phân.


if __name__ == "__main__":                          # Chỉ chọn buổi học khi chạy trực tiếp tệp này.
    if not isinstance(K, int) or K < 0:             # K dùng để đếm số thẻ nên phải là số nguyên từ 0.
        sys.exit("Hãy đặt K bằng một số nguyên từ 0 trở lên (ví dụ K = 2).")
    ngay = sys.argv[1] if len(sys.argv) > 1 else "4"  # Gõ 4, 5, 6. Bỏ trống thì học Ngày 4.
    if ngay == "4":                                 # Chọn đúng một buổi để đọc ít dòng mỗi lần.
        ngay_4()
    elif ngay == "5":
        ngay_5()
    elif ngay == "6":
        ngay_6()
    else:
        sys.exit("Hãy chạy: python week2_thuc_hanh.py 4 (hoặc thay 4 bằng 5 hay 6).")

# ĐỐI CHIẾU VỚI MAVEN THẬT (tùy chọn). Đây là lệnh cho terminal ở D:\Maven.
# Hai lệnh này dùng bốn thẻ của kho thật, cần các tệp trong dự án của bạn.
# uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --k 2
# uv run --offline python -B bai-02/danh_gia.py --k 2
# Đổi --k 2 thành --k 1 để so. Muốn giữ số đo, thêm --luu rồi đến tên tệp JSON mới.
# Thử đổi kho cục bộ sang Wikipedia: thêm --web ở cuối lệnh tìm kiếm bên dưới.
# uv run --offline python -B tro_ly_v0.py "Mặt Trăng" --k 1 --web
# --offline điều khiển uv. --web điều khiển chương trình Maven, nên cần mạng.
# Nếu đã cài Ollama, dùng "ollama list" để xem tên mô hình đã tải. Ví dụ cú pháp:
# uv run --offline python -B tro_ly_v0.py "RAG và MCP là gì?" --model TEN_MODEL_CUC_BO
# Thay TEN_MODEL_CUC_BO bằng tên thật. Mô hình cục bộ dùng điện/thời gian dù phí API theo token bằng 0.
# Bài cuối: Một người hỏi "MCP dùng để làm gì và chi phí triển khai ở công ty tôi là bao nhiêu?"
# Đọc thẻ của lượt đó, viết tối đa hai câu: dẫn nguồn cho ý được hỗ trợ và nêu dữ kiện còn thiếu.
#
# CÁCH LẦN LỖI KHI LÀM DỰ ÁN THẬT
# 1. Mở nguồn gốc. Nếu kho chưa có dữ kiện được hỏi, cần bổ sung nguồn hoặc báo thiếu.
# 2. Nếu kho có dữ kiện, xem danh sách thẻ ở Ngày 4. Nếu thẻ bị rớt, xem điểm, thứ tự và K.
# 3. Nếu thẻ đã chọn, xem phần user ở Ngày 5. Nếu đoạn bị mất ở đây, kiểm tra bước ghép thông điệp.
# 4. Nếu đoạn đúng đã nằm trong user, đối chiếu từng câu người viết tạo với đoạn họ trích.
# 5. Thêm chính câu từng bị sai vào bộ kiểm tra và chạy lại sau mỗi lần sửa.
