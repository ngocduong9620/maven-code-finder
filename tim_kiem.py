"""Bài đầu Chương 2: tìm đoạn trả lời trong các nguồn đã lưu trên máy."""

import json
import re
import sys
import unicodedata
from pathlib import Path


TU_THUONG_GAP = set(
    "bạn bằng bao bị các cách cần cho chúng có của đã đang để đến được dùng gì "
    "hãy hay khi không là lại làm một nào nên như những nhiêu ở ra rằng sao sẽ "
    "sử tại thế thì tôi trong từ và vậy về vì với xin".split()
)


def bo_dau(chu):
    tach_dau = unicodedata.normalize("NFD", chu.replace("đ", "d"))
    return "".join(ky_tu for ky_tu in tach_dau if not unicodedata.combining(ky_tu))


TU_THUONG_GAP_KHONG_DAU = {bo_dau(tu) for tu in TU_THUONG_GAP}


def tu_khoa(van_ban, tim_khong_dau):
    chu = unicodedata.normalize("NFC", van_ban.casefold())
    tu_bo_qua = TU_THUONG_GAP
    if tim_khong_dau:
        chu = bo_dau(chu)
        tu_bo_qua = TU_THUONG_GAP_KHONG_DAU
    return set(re.findall(r"[^\W_]+", chu)) - tu_bo_qua


def tim_kiem(cau_hoi, nguon, gioi_han=2):
    # Khi người dùng gõ có dấu, giữ nguyên dấu để phân biệt “Hỏa” và “hóa”.
    chu = unicodedata.normalize("NFC", cau_hoi.casefold())
    tim_khong_dau = chu == bo_dau(chu)
    can_tim = tu_khoa(cau_hoi, tim_khong_dau)
    ket_qua = []
    for tai_lieu in nguon:
        # Mỗi từ trùng tiêu đề được 2 điểm, trùng nội dung được 1 điểm.
        trung_tieu_de = can_tim & tu_khoa(tai_lieu["title"], tim_khong_dau)
        trung_noi_dung = can_tim & tu_khoa(tai_lieu["text"], tim_khong_dau)
        diem = 2 * len(trung_tieu_de) + len(trung_noi_dung)
        if diem > 0:
            ket_qua.append((diem, tai_lieu))

    ket_qua.sort(key=lambda muc: muc[0], reverse=True)
    return [tai_lieu for diem, tai_lieu in ket_qua[:max(0, gioi_han)]]


def main():
    cau_hoi = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "RAG là gì?"
    duong_dan = Path(__file__).with_name("nguon.json")
    nguon = json.loads(duong_dan.read_text(encoding="utf-8"))
    ket_qua = tim_kiem(cau_hoi, nguon)
    print(f"Câu hỏi: {cau_hoi}")
    if not ket_qua:
        print("Chưa tìm thấy nguồn phù hợp trong bộ tài liệu. Hãy thử từ khóa khác.")
        return

    for so, tai_lieu in enumerate(ket_qua, start=1):
        print(f"\n[{so}] {tai_lieu['text']}")
        print(f"Nguồn [{so}] {tai_lieu['title']} — {tai_lieu['url']}")


if __name__ == "__main__":
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
