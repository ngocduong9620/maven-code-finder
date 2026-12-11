"""Chấm bước chọn nguồn của Maven trên năm câu hỏi cố định."""

import argparse
import json
import sys
from pathlib import Path
from time import perf_counter


THU_MUC_MAVEN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(THU_MUC_MAVEN))
from tim_kiem import tim_kiem


RAG = "https://arxiv.org/abs/2005.11401"
MCP = "https://modelcontextprotocol.io/docs/getting-started/intro"
EMBEDDING = "https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html"

# Nhãn do người soạn đặt bằng cách đọc kho thẻ trước khi chạy phép thử.
CA_THU = [
    ("RAG là gì?", [RAG], ""),
    ("RAG và MCP là gì?", [RAG, MCP], ""),
    ("Embedding là gì?", [EMBEDDING], ""),
    (
        "MCP ra đời năm nào?",
        [MCP],
        "Đọc thẻ MCP và kiểm tra bằng tay. Thẻ đúng chủ đề nhưng thiếu năm ra đời.",
    ),
    (
        "Sao Hỏa nặng bao nhiêu?",
        [],
        "Kho thẻ hiện tại thiếu nguồn cho câu này.",
    ),
]


def danh_gia(nguon, k):
    ket_qua = []
    for cau_hoi, url_mong_doi, ghi_chu in CA_THU:
        bat_dau = perf_counter()
        the_tim_duoc = tim_kiem(cau_hoi, nguon, gioi_han=k)
        thoi_gian_ms = (perf_counter() - bat_dau) * 1000
        url_thuc_te = [the["url"] for the in the_tim_duoc]
        ket_qua.append({
            "cau_hoi": cau_hoi,
            "url_mong_doi": url_mong_doi,
            "url_thuc_te": url_thuc_te,
            "dat": set(url_thuc_te) == set(url_mong_doi),
            "thoi_gian_tim_ms": thoi_gian_ms,
            "ghi_chu": ghi_chu,
        })

    return {
        "k": k,
        "so_cau_dat": sum(ca["dat"] for ca in ket_qua),
        "so_cau": len(ket_qua),
        "token_mo_hinh_dau_vao": 0,
        "token_mo_hinh_dau_ra": 0,
        "chi_phi_api_usd": 0,
        "ket_qua": ket_qua,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int, choices=(1, 2), default=2, help="Số thẻ tối đa mỗi câu.")
    parser.add_argument("--luu", type=Path, metavar="TEP", help="Lưu kết quả vào tệp JSON mới.")
    args = parser.parse_args()

    kho_the = THU_MUC_MAVEN / "nguon.json"
    bao_cao = danh_gia(json.loads(kho_the.read_text(encoding="utf-8")), args.k)
    for ca in bao_cao["ket_qua"]:
        trang_thai = "PASS" if ca["dat"] else "FAIL"
        print(f"{trang_thai} | {ca['cau_hoi']} | {ca['thoi_gian_tim_ms']:.3f} ms")
        for so, url in enumerate(ca["url_thuc_te"], start=1):
            print(f"  [{so}] {url}")
        if not ca["url_thuc_te"]:
            print("  (Không có nguồn)")
        if not ca["dat"]:
            print("  URL mong đợi:", ca["url_mong_doi"])
        if ca["ghi_chu"]:
            print(" ", ca["ghi_chu"])

    print(f"Chọn đúng tập URL: {bao_cao['so_cau_dat']}/{bao_cao['so_cau']} câu (k={args.k}).")
    print("Chỉ chạy tìm nguồn cục bộ. Token mô hình đầu vào/ra: 0/0. Chi phí API: 0 USD.")
    if args.luu:
        try:
            with args.luu.open("x", encoding="utf-8") as tep:
                json.dump(bao_cao, tep, ensure_ascii=False, indent=2)
                tep.write("\n")
        except OSError as loi:
            parser.exit(2, f"Không lưu được báo cáo: {loi}\n")
        print(f"Đã lưu báo cáo: {args.luu}")


if __name__ == "__main__":
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.platform == "win32" and hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    main()
