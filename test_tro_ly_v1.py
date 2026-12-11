"""Kiểm tra những hành vi mới ở Bài 3, chạy ngoại tuyến."""

import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from embedding_v1 import bo_ma_hoa_ollama
from tro_ly_v1 import lam_ro_cau_hoi, main
from truy_hoi_v1 import ChiMuc


class KiemTraV1(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kho = json.loads(Path(__file__).with_name("nguon.json").read_text(encoding="utf-8"))
        cls.chi_muc = ChiMuc(cls.kho)

    def test_hai_che_do_chon_hai_doan_cung_nguon(self):
        hoi = "cầu nối công cụ"
        a = self.chi_muc.tim(hoi, 1, "vector")[0]
        b = self.chi_muc.tim(hoi, 1, "ket-hop")[0]
        self.assertEqual((a["id"], b["id"]), ("T2-C1", "T2-C2"))
        self.assertEqual(a["url"], b["url"])
        self.assertIn(b["text"], self.kho[1]["text"])
        self.assertAlmostEqual(b["diem"], 0.875)

    def test_vector_khong_co_tin_hieu(self):
        self.assertEqual(self.chi_muc.tim("Sao Hỏa nặng bao nhiêu?", 3, "vector"), [])

    def test_bo_nho_khong_doan_khi_nhieu_chu_de(self):
        truoc = self.chi_muc.tim("RAG và MCP là gì?", 2)
        with self.assertRaises(ValueError):
            lam_ro_cau_hoi("Nó dùng ở đâu?", truoc)
        with self.assertRaises(ValueError):
            lam_ro_cau_hoi("Đoạn thứ ba nói gì?", truoc)
        self.assertEqual(lam_ro_cau_hoi("TREC là gì?", truoc), ("TREC là gì?", []))

    def test_nguon_thu_hai_giu_dung_ma_doan_khi_goi_mo_hinh(self):
        lenh = ["tro_ly_v1.py", "cầu nối công cụ", "--k", "2", "--tiep",
                "Đoạn thứ hai nói gì?", "--model", "gia-lap"]
        with patch("sys.argv", lenh), redirect_stdout(io.StringIO()):
            with patch("tro_ly_v1.goi_ollama", return_value=("Ví dụ từ tài liệu [1]", 8, 5)) as goi:
                self.assertEqual(main(), 0)
        self.assertEqual(goi.call_count, 2)
        tin = json.loads(goi.call_args.args[1][1]["content"])
        self.assertIn("T2-C3", tin["cau_hoi"])
        self.assertEqual(len(tin["nguon"]), 1)
        self.assertIn("T2-C3", tin["nguon"][0]["tieu_de"])
        self.assertEqual(tin["nguon"][0]["so"], 1)

    def test_doi_so_chieu_bi_phat_hien(self):
        def ma_hoa(van_ban):
            return [[1, 0] for _ in van_ban] if len(van_ban) > 1 else [[1]]

        chi_muc = ChiMuc(self.kho, ma_hoa)
        with self.assertRaisesRegex(ValueError, "số chiều"):
            chi_muc.tim("một câu hỏi")

    def test_dau_noi_embedding_gui_mot_lo_theo_thu_tu(self):
        with patch("embedding_v1.kiem_tra_mo_hinh_cuc_bo", return_value={"capabilities": ["embedding"]}):
            ma_hoa = bo_ma_hoa_ollama("nhung-thu")
        with patch("embedding_v1._gui_ollama", return_value={"embeddings": [[1, 0], [0, 1]]}) as gui:
            self.assertEqual(ma_hoa(["A", "B"]), [[1, 0], [0, 1]])
            gui.assert_called_once_with("/api/embed", {"model": "nhung-thu", "input": ["A", "B"], "truncate": False})
            with self.assertRaises(ValueError):
                ma_hoa(["chỉ một văn bản"])


if __name__ == "__main__":
    unittest.main()
