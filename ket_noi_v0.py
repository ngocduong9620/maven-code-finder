"""Hai nguồn tùy chọn của Bài 2. Chỉ dùng thư viện chuẩn của Python."""

import json
from http.client import HTTPConnection, HTTPException
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def tim_wikipedia(cau_hoi, gioi_han=2):
    """Tìm phần mở đầu của tối đa 20 bài trên Wikipedia tiếng Việt."""
    if not cau_hoi.strip() or gioi_han <= 0:
        return []
    tham_so = {
        "action": "query", "format": "json", "formatversion": 2,
        "generator": "search", "gsrsearch": cau_hoi, "gsrnamespace": 0,
        "gsrlimit": min(gioi_han, 20), "prop": "info|extracts", "inprop": "url",
        "exintro": 1, "explaintext": 1, "exchars": 700, "exlimit": min(gioi_han, 20),
    }
    url = "https://vi.wikipedia.org/w/api.php?" + urlencode(tham_so)
    yeu_cau = Request(url, headers={
        "User-Agent": "MavenLearningSearch/0.1 (Python, educational search)"
    })
    try:
        with urlopen(yeu_cau, timeout=15) as phan_hoi:
            du_lieu = json.load(phan_hoi)
    except (OSError, HTTPException, ValueError) as loi:
        raise RuntimeError(f"Không đọc được kết quả Wikipedia: {loi}") from loi
    if "error" in du_lieu:
        raise RuntimeError(f"Wikipedia trả lỗi: {du_lieu['error']}")

    danh_sach = du_lieu.get("query", {}).get("pages", [])
    ket_qua = []
    for trang in sorted(danh_sach, key=lambda trang: trang["index"]):
        doan = trang.get("extract", "").strip()
        if doan and trang.get("fullurl"):
            ket_qua.append({"title": trang["title"], "url": trang["fullurl"], "text": doan})
    return ket_qua


def _gui_ollama(duong_dan, noi_dung):
    # Kết nối thẳng đến máy hiện tại. HTTPConnection không theo chuyển hướng.
    ket_noi = HTTPConnection("127.0.0.1", 11434, timeout=120)
    try:
        ket_noi.request(
            "POST", duong_dan, json.dumps(noi_dung).encode(),
            {"Content-Type": "application/json"},
        )
        phan_hoi = ket_noi.getresponse()
        van_ban = phan_hoi.read().decode("utf-8")
        if phan_hoi.status != 200:
            raise RuntimeError(f"Ollama HTTP {phan_hoi.status} {phan_hoi.reason}: {van_ban}")
        return json.loads(van_ban)
    except (OSError, HTTPException, ValueError) as loi:
        raise RuntimeError(f"Không đọc được phản hồi Ollama tại 127.0.0.1:11434: {loi}") from loi
    finally:
        ket_noi.close()


def kiem_tra_mo_hinh_cuc_bo(mo_hinh):
    """Kiểm tra mô hình trước khi chuyển dữ liệu cho Ollama."""
    if mo_hinh.casefold().endswith((":cloud", "-cloud")):
        raise RuntimeError("Hãy chọn một mô hình Ollama cục bộ đã có trên máy.")
    thong_tin = _gui_ollama("/api/show", {"model": mo_hinh})
    tu_xa = thong_tin.get("remote_model") or thong_tin.get("remote_host")
    if tu_xa or not thong_tin.get("model_info"):
        raise RuntimeError("Ollama chưa xác nhận được mô hình có trọng số cục bộ.")
    return thong_tin


def goi_ollama(mo_hinh, thong_diep):
    """Trả về câu trả lời, số token vào và số token ra từ mô hình đã có trên máy."""
    kiem_tra_mo_hinh_cuc_bo(mo_hinh)
    ket_qua = _gui_ollama("/api/chat", {
        "model": mo_hinh, "messages": thong_diep, "stream": False,
        "options": {"temperature": 0},
    })
    van_ban = ket_qua.get("message", {}).get("content", "").strip()
    if not van_ban or not ket_qua.get("done"):
        ly_do = ket_qua.get("error", "thiếu nội dung")
        raise RuntimeError(f"Ollama chưa trả về câu trả lời hoàn chỉnh: {ly_do}")
    return van_ban, ket_qua.get("prompt_eval_count"), ket_qua.get("eval_count")
