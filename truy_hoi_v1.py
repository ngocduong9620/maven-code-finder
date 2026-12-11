"""Chỉ mục đoạn văn trong RAM cho Bài 3, với bộ mã hóa minh họa bốn chiều."""

import math
import re
import unicodedata

from tim_kiem import bo_dau, tu_khoa


# Mỗi hàng là một trục do người soạn định nghĩa. Các cụm trong một hàng là
# những tín hiệu cùng chủ đề. Bộ mã hóa mặc định không cần tải mô hình.
CUM_THEO_TRUC = (
    ("rag", "retrieval augmented generation", "grounded generation",
     "tra cứu rồi soạn đáp án", "tạo sinh có truy xuất", "sinh câu trả lời từ tài liệu"),
    ("mcp", "model context protocol", "tool interoperability", "cầu nối công cụ",
     "kết nối với công cụ", "giao thức kết nối công cụ"),
    ("embedding", "text encoder", "vector", "nhúng ngữ nghĩa", "biểu diễn ngữ nghĩa",
     "tương đồng về nghĩa", "mã hóa vào cùng một không gian"),
    ("trec", "nist", "retrieval benchmark", "bộ chấm thứ hạng", "chuẩn chấm thứ hạng",
     "chấm mức độ liên quan"),
)


def cac_tieng(van_ban):
    chu = unicodedata.normalize("NFC", van_ban.casefold())
    return " " + " ".join(re.findall(r"[^\W_]+", bo_dau(chu))) + " "


def vector_minh_hoa(van_ban):
    """Mỗi tọa độ bằng 1 nếu đoạn chứa ít nhất một cụm của trục tương ứng."""
    chu = cac_tieng(van_ban)
    return [int(any(cac_tieng(cum) in chu for cum in nhom)) for nhom in CUM_THEO_TRUC]


def tach_doan(nguon):
    cac_doan = []
    for so_the, the in enumerate(nguon, start=1):
        cac_cau = re.split(r"(?<=[.!?])\s+|\s*\n\s*", the["text"].strip())
        for so_cau, cau in enumerate(filter(None, cac_cau), start=1):
            cac_doan.append({
                "id": f"T{so_the}-C{so_cau}",
                "title": the["title"],
                "url": the["url"],
                "text": cau,
            })
    return cac_doan


def don_vi(vector):
    """Chuẩn hóa để tích vô hướng của hai vector đơn vị cho ra cosine."""
    gia_tri = [float(x) for x in vector]
    if not gia_tri or not all(math.isfinite(x) for x in gia_tri):
        raise ValueError("Vector phải có ít nhất một tọa độ và mọi tọa độ phải hữu hạn.")
    do_dai = math.hypot(*gia_tri)
    return [x / do_dai for x in gia_tri] if do_dai else gia_tri


class ChiMuc:
    def __init__(self, nguon, ma_hoa=None, nguong_cos=0.35):
        if not 0 <= nguong_cos <= 1:
            raise ValueError("Ngưỡng cosine phải nằm trong khoảng từ 0 đến 1.")
        self.nguong_cos = nguong_cos
        self.doan = tach_doan(nguon)
        self.ma_hoa = ma_hoa
        # Mã hóa nội dung từng câu. Tiêu đề chỉ hỗ trợ nhánh từ khóa.
        self.vector = self._ma_hoa([doan["text"] for doan in self.doan])
        self.tu = {}
        for khong_dau in (False, True):
            self.tu[khong_dau] = [
                (tu_khoa(doan["text"], khong_dau), tu_khoa(doan["title"], khong_dau))
                for doan in self.doan
            ]

    def _ma_hoa(self, van_ban):
        if not van_ban:
            return []
        if self.ma_hoa is None:
            ket_qua = [vector_minh_hoa(chu) for chu in van_ban]
        else:
            ket_qua = self.ma_hoa(van_ban)
        if len(ket_qua) != len(van_ban):
            raise ValueError("Số vector trả về phải bằng số văn bản đầu vào.")
        vector = [don_vi(v) for v in ket_qua]
        if any(len(v) != len(vector[0]) for v in vector):
            raise ValueError("Các vector trong cùng chỉ mục phải có cùng số chiều.")
        return vector

    def tim(self, cau_hoi, k=3, che_do="ket-hop"):
        if che_do not in {"tu-khoa", "vector", "ket-hop"}:
            raise ValueError("Chế độ hỗ trợ gồm tu-khoa, vector, ket-hop.")
        if k <= 0 or not self.doan or not cau_hoi.strip():
            return []
        chu = unicodedata.normalize("NFC", cau_hoi.casefold())
        khong_dau = bo_dau(chu) == chu
        tu_hoi = tu_khoa(chu, khong_dau)
        vector_hoi = None
        if che_do != "tu-khoa":
            vector_hoi = self._ma_hoa([cau_hoi])[0]
            if len(vector_hoi) != len(self.vector[0]):
                raise ValueError("Vector câu hỏi và vector chỉ mục phải có cùng số chiều.")

        ket_qua = []
        for i, doan in enumerate(self.doan):
            tu_noi_dung, tu_tieu_de = self.tu[khong_dau][i]
            diem_tu = 0.0
            if tu_hoi:
                trong_so = 3 * len(tu_hoi & tu_noi_dung) + len(tu_hoi & tu_tieu_de)
                diem_tu = trong_so / (4 * len(tu_hoi))
            cos = 0.0
            if vector_hoi is not None:
                cos = sum(a * b for a, b in zip(vector_hoi, self.vector[i]))
            diem_vector = cos if cos >= self.nguong_cos else 0.0
            if che_do == "ket-hop":
                diem = (diem_tu + diem_vector) / 2
            elif che_do == "vector":
                diem = diem_vector
            else:
                diem = diem_tu
            if diem > 0:
                ket_qua.append({**doan, "diem": diem})
        ket_qua.sort(key=lambda doan: doan["diem"], reverse=True)
        return ket_qua[:k]
