"""Bài 3. Tìm đoạn có dẫn nguồn và thử câu hỏi tiếp nối trong cùng một lần chạy."""

import argparse
import json
import re
import sys
from pathlib import Path

from embedding_v1 import bo_ma_hoa_ollama
from ket_noi_v0 import goi_ollama
from tro_ly_v0 import THIEU_BANG_CHUNG, tao_thong_diep, trich_dan_hop_le
from truy_hoi_v1 import ChiMuc


SO_THU_TU = {
    "đầu tiên": 1, "nhất": 1, "hai": 2, "ba": 3, "tư": 4, "bốn": 4,
    "năm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9, "mười": 10,
}
THAM_CHIEU = re.compile(
    r"\b(?:nguồn|đoạn|kết quả)\s+(?:(?:thứ|số)\s+|(?=đầu tiên|\d|\[))"
    r"(\[\d+\]|\d+\b|(?:đầu tiên|nhất|hai|ba|tư|bốn|năm|sáu|bảy|tám|chín|"
    r"mười(?:\s+(?:một|hai|ba|bốn|lăm|sáu|bảy|tám|chín))?)\b)",
    re.IGNORECASE,
)
DAI_TU_DAU_CAU = re.compile(r"^\s*(?:(?:vậy|còn)\s+)?nó\b", re.IGNORECASE)


def lam_ro_cau_hoi(cau_hoi, ket_qua_truoc):
    """Trả về câu rõ chủ đề và các đoạn được người hỏi chỉ đích danh, nếu có."""
    cac_doan = []

    def thay_so_nguon(khop):
        tu = khop.group(1).strip("[]").casefold()
        so = int(tu) if tu.isdigit() else SO_THU_TU.get(tu, 0)
        if not 1 <= so <= len(ket_qua_truoc):
            raise ValueError(f"Lượt trước có {len(ket_qua_truoc)} đoạn. Hãy chọn lại số nguồn.")
        doan = ket_qua_truoc[so - 1]
        if doan not in cac_doan:
            cac_doan.append(doan)
        return f'đoạn {doan["id"]} ({doan["title"]})'

    cau_ro = THAM_CHIEU.sub(thay_so_nguon, cau_hoi)
    if cac_doan:
        return cau_ro, cac_doan

    if re.match(r"^(?:còn\s+)?(?:cách|phương pháp)\s+thứ\s+", cau_hoi, re.IGNORECASE):
        raise ValueError("Số hiển thị chỉ thứ tự các đoạn. Hãy nêu tên phương pháp hoặc chọn “đoạn thứ hai”.")
    if DAI_TU_DAU_CAU.match(cau_hoi):
        cac_url = {doan["url"] for doan in ket_qua_truoc}
        if len(cac_url) != 1:
            raise ValueError("Hãy nêu tên chủ đề hoặc dùng số nguồn của lượt trước thay cho “nó”.")
        cau_ro = DAI_TU_DAU_CAU.sub(lambda _: ket_qua_truoc[0]["title"], cau_hoi)
    return cau_ro, []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cau_hoi", help="Câu hỏi đầu tiên.")
    parser.add_argument("--tiep", action="append", default=[], metavar="CÂU",
                        help="Thêm một lượt hỏi trong phiên, có thể dùng nhiều lần.")
    parser.add_argument("--k", type=int, choices=range(1, 11), default=3, metavar="1..10",
                        help="Số đoạn tối đa cho một lượt (mặc định 3).")
    parser.add_argument("--che-do", choices=("tu-khoa", "vector", "ket-hop"), default="ket-hop")
    parser.add_argument("--embedding", metavar="TÊN", help="Mô hình embedding Ollama cục bộ.")
    parser.add_argument("--model", metavar="TÊN", help="Mô hình Ollama cục bộ để viết câu trả lời.")
    args = parser.parse_args()
    cac_cau = [cau.strip() for cau in [args.cau_hoi, *args.tiep]]
    if not all(cac_cau):
        parser.error("Mỗi lượt cần có một câu hỏi.")

    tep = Path(__file__).with_name("nguon.json")
    try:
        nguon = json.loads(tep.read_text(encoding="utf-8"))
        ma_hoa = None
        if args.embedding and args.che_do != "tu-khoa":
            ma_hoa = bo_ma_hoa_ollama(args.embedding)
        chi_muc = ChiMuc(nguon, ma_hoa=ma_hoa)
        ket_qua = []
        for luot, cau_hoi in enumerate(cac_cau, start=1):
            print(f"\nLượt {luot} · {cau_hoi}")
            try:
                cau_ro, chi_dinh = lam_ro_cau_hoi(cau_hoi, ket_qua)
            except ValueError as loi:
                print(f"Cần làm rõ. {loi}")
                continue
            if cau_ro != cau_hoi:
                print(f"Câu đã làm rõ: {cau_ro}")
            ket_qua = chi_dinh or chi_muc.tim(cau_ro, k=args.k, che_do=args.che_do)
            if not ket_qua:
                print(THIEU_BANG_CHUNG)
                continue
            for so, doan in enumerate(ket_qua, start=1):
                diem = "" if chi_dinh else f" · điểm {args.che_do} {doan['diem']:.3f}"
                print(f"[{so}] {doan['id']} · {doan['title']}{diem}\n{doan['text']}\n{doan['url']}")
            if args.model:
                the_cho_mo_hinh = [
                    {**doan, "title": f"{doan['id']} · {doan['title']}"}
                    for doan in ket_qua
                ]
                thong_diep = tao_thong_diep(cau_ro, the_cho_mo_hinh)
                tra_loi, _, _ = goi_ollama(args.model, thong_diep)
                if not trich_dan_hop_le(tra_loi, len(ket_qua)):
                    raise ValueError("Bản nháp có dòng thiếu trích dẫn hoặc sai số nguồn.")
                print(f"\nCâu trả lời từ {args.model}:\n{tra_loi}")
    except (OSError, RuntimeError, ValueError) as loi:
        print(f"Lỗi: {loi}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for luong in (sys.stdout, sys.stderr):
            if hasattr(luong, "reconfigure"):
                luong.reconfigure(encoding="utf-8")
    raise SystemExit(main())
