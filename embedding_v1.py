"""Bộ mã hóa tùy chọn cho Bài 3, dùng mô hình embedding đã cài trên máy."""

from ket_noi_v0 import _gui_ollama, kiem_tra_mo_hinh_cuc_bo


def bo_ma_hoa_ollama(mo_hinh):
    thong_tin = kiem_tra_mo_hinh_cuc_bo(mo_hinh)
    if "capabilities" in thong_tin and "embedding" not in thong_tin["capabilities"]:
        raise ValueError(f"Mô hình {mo_hinh} chưa hỗ trợ tạo embedding.")

    def ma_hoa(cac_van_ban):
        if not cac_van_ban:
            return []
        ket_qua = _gui_ollama("/api/embed", {
            "model": mo_hinh, "input": cac_van_ban, "truncate": False,
        })
        vector = ket_qua.get("embeddings")
        if not isinstance(vector, list) or len(vector) != len(cac_van_ban):
            raise ValueError("Ollama trả về số vector khác số văn bản đã gửi.")
        return vector

    return ma_hoa
