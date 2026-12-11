"""Kiểm tra cách v0 chuyển nguồn sang mô hình và xử lý trích dẫn."""

import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from tro_ly_v0 import THIEU_BANG_CHUNG, main, tao_thong_diep, trich_dan_hop_le


class KiemTraV0(unittest.TestCase):
    def test_thong_diep_giu_thu_tu_va_so_nguon(self):
        the = [
            {"title": "MCP", "text": "Đoạn về MCP.", "url": "https://example.org/mcp"},
            {"title": "RAG", "text": "Đoạn về RAG.", "url": "https://example.org/rag"},
        ]
        chi_dan, du_lieu = tao_thong_diep("So sánh hai chủ đề", the)
        self.assertEqual(chi_dan["role"], "system")
        self.assertEqual(du_lieu["role"], "user")
        self.assertEqual(json.loads(du_lieu["content"])["nguon"], [
            {"so": 1, "tieu_de": "MCP", "doan": "Đoạn về MCP."},
            {"so": 2, "tieu_de": "RAG", "doan": "Đoạn về RAG."},
        ])

    def test_trich_dan_tren_tung_dong(self):
        self.assertTrue(trich_dan_hop_le("Ý thứ nhất [1]\nÝ thứ hai [2]", 2))
        self.assertTrue(trich_dan_hop_le(THIEU_BANG_CHUNG, 2))
        self.assertFalse(trich_dan_hop_le("Ý đúng mẫu [1]\nÝ thiếu nguồn", 2))
        self.assertFalse(trich_dan_hop_le("Ý dùng nguồn không tồn tại [3]", 2))

    def test_bo_qua_mo_hinh_khi_khong_tim_duoc_nguon(self):
        lenh = ["tro_ly_v0.py", "Sao Hỏa nặng bao nhiêu?", "--model", "mo-hinh-thu"]
        with patch("sys.argv", lenh), patch("tro_ly_v0.goi_ollama") as goi:
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(), 0)
            goi.assert_not_called()


if __name__ == "__main__":
    unittest.main()
