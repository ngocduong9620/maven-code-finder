"""So sánh nguồn v0 và v1 tìm được trên cùng các câu hỏi tiếng Việt."""

import json
import sys
from pathlib import Path

THU_MUC_MAVEN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(THU_MUC_MAVEN))
from tim_kiem import tim_kiem
from truy_hoi_v1 import ChiMuc


RAG = "https://arxiv.org/abs/2005.11401"
MCP = "https://modelcontextprotocol.io/docs/getting-started/intro"
EMBEDDING = "https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html"
TREC = "https://trec.nist.gov/overview.html"
TEN_NGUON = {RAG: "RAG", MCP: "MCP", EMBEDDING: "Embedding", TREC: "TREC"}

# Nhãn được đặt trước khi chạy. Một câu có thể cần nhiều URL để đủ ý.
CO_DAP_AN = [
    ("RAG là gì?", [RAG]),
    ("MCP nối ứng dụng với công cụ nào?", [MCP]),
    ("Semantic embedding là gì?", [EMBEDDING]),
    ("Bộ chấm thứ hạng", [TREC]),
    ("Tra cứu rồi soạn đáp án", [RAG]),
    ("RAG và MCP là gì?", [RAG, MCP]),
]
NGOAI_KHO = ["Sao Hỏa nặng bao nhiêu?", "Công cụ sửa lốp xe đạp gồm những gì?"]
THIEU_DU_KIEN = "MCP ra đời năm nào?"


def in_xep_hang(ten, ket_qua):
    nhan = []
    for the in ket_qua:
        nguon = TEN_NGUON.get(the["url"], the["url"])
        if "id" in the:
            nguon = f"{nguon} ({the['id']})"
        nhan.append(nguon)
    print(f"  {ten}: " + (" → ".join(nhan) if nhan else "∅"))


def danh_gia_minh_an():
    tep = Path(__file__).with_name("nguon_minh_an.json")
    chi_muc = ChiMuc(json.loads(tep.read_text(encoding="utf-8")))
    cau_hoi = "Nếu thầy mang hồ sơ đến trường, thầy cần giao chậm nhất vào ngày nào, lúc mấy giờ?"
    ket_qua = chi_muc.tim(cau_hoi, k=3, che_do="ket-hop")

    # Nhãn dùng để chấm sau khi tìm. Kiểm tra câu chữ vì các mã đoạn phụ thuộc vị trí.
    ma_dung = "T1-C2"
    bang_chung = "Hạn nộp hồ sơ chào giá là 09 giờ 00 phút ngày 15/12/2026."
    if not any(doan["id"] == ma_dung and doan["text"] == bang_chung for doan in chi_muc.doan):
        raise ValueError(f"Nhãn {ma_dung} không khớp với bằng chứng trong thông báo Minh An.")

    print("\nMinh An · Chấm theo mã đoạn")
    print(f"Câu hỏi: {cau_hoi}")
    print(f"Nhãn: {ma_dung} | {bang_chung}")
    for hang, doan in enumerate(ket_qua, start=1):
        print(f"{hang}. {doan['id']} | {doan['diem']:.4f} | {doan['text']}")
    cac_ma = [doan["id"] for doan in ket_qua]
    for k in (1, 2):
        print(f"Hit@{k} = {int(ma_dung in cac_ma[:k])}/1")


def main():
    kho = json.loads((THU_MUC_MAVEN / "nguon.json").read_text(encoding="utf-8"))
    chi_muc = ChiMuc(kho)

    def so_sanh(cau_hoi):
        ket_qua = {
            "v0": tim_kiem(cau_hoi, kho, gioi_han=3),
            "v1": chi_muc.tim(cau_hoi, k=3, che_do="ket-hop"),
        }
        print(f"\n{cau_hoi}")
        for ten, hang in ket_qua.items():
            in_xep_hang(ten, hang)
        return ket_qua

    print("Ký hiệu nguồn")
    for url, ten in TEN_NGUON.items():
        print(f"  {ten} = {url}")
    print("Cùng kho, tối đa ba kết quả mỗi lượt. v0 trả thẻ, v1 trả đoạn.")
    print("Một URL xuất hiện hai lần vẫn chiếm hai vị trí, chỉ được tính đúng một nguồn.")

    hit_1 = {"v0": 0, "v1": 0}
    hit_3 = {"v0": 0, "v1": 0}
    tu_choi = {"v0": 0, "v1": 0}
    for cau_hoi, nguon_can in CO_DAP_AN:
        ket_qua = so_sanh(cau_hoi)
        print("  Cần:", ", ".join(TEN_NGUON[url] for url in nguon_can))
        hang_dung = {}
        for ten, hang in ket_qua.items():
            urls = [the["url"] for the in hang]
            vi_tri = next((i for i, url in enumerate(urls, 1) if url in nguon_can), None)
            hang_dung[ten] = vi_tri
            hit_1[ten] += vi_tri == 1
            hit_3[ten] += vi_tri is not None
            if len(nguon_can) > 1:
                so_nguon_dung = len(set(urls).intersection(nguon_can))
                print(f"  {ten} lấy đủ {so_nguon_dung}/{len(nguon_can)} nguồn cần trong ba vị trí.")
        if hang_dung["v0"] != hang_dung["v1"]:
            print("  Hạng nguồn đúng đầu tiên đổi:", hang_dung["v0"] or "∅", "→", hang_dung["v1"] or "∅")

    print("\nCâu ngoài kho, kết quả mong đợi là danh sách rỗng")
    for cau_hoi in NGOAI_KHO:
        for ten, hang in so_sanh(cau_hoi).items():
            tu_choi[ten] += not hang

    print("\nCa đọc tay, thẻ MCP có đúng chủ đề nhưng thiếu năm ra đời")
    for ten, hang in so_sanh(THIEU_DU_KIEN).items():
        doan_mcp = next((the["text"] for the in hang if the["url"] == MCP), None)
        print(f"  Bằng chứng MCP đầu tiên của {ten}: {doan_mcp or '∅'}")

    print("\nPhiên bản | Hit@1 | Hit@3 | Trả rỗng đúng trên câu ngoài kho")
    for ten in ("v0", "v1"):
        print(f"{ten} | {hit_1[ten]}/{len(CO_DAP_AN)} | {hit_3[ten]}/{len(CO_DAP_AN)}"
              f" | {tu_choi[ten]}/{len(NGOAI_KHO)}")

    danh_gia_minh_an()


if __name__ == "__main__":
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
