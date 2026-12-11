"""Ba câu hỏi tham chiếu cho bài lấy nguồn ở Chương 2."""

import json
import unittest
from pathlib import Path

from tim_kiem import tim_kiem


class KiemTraTimKiem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tep_nguon = Path(__file__).with_name("nguon.json")
        cls.nguon = json.loads(tep_nguon.read_text(encoding="utf-8"))

    def test_mot_chu_de(self):
        ket_qua = tim_kiem("RAG là gì?", self.nguon)
        self.assertEqual([the["url"] for the in ket_qua], ["https://arxiv.org/abs/2005.11401"])

    def test_hai_chu_de(self):
        ket_qua = tim_kiem("RAG và MCP là gì?", self.nguon)
        self.assertCountEqual(
            [the["url"] for the in ket_qua],
            [
                "https://arxiv.org/abs/2005.11401",
                "https://modelcontextprotocol.io/docs/getting-started/intro",
            ],
        )

    def test_cau_hoi_ngoai_kho_nguon(self):
        self.assertEqual(tim_kiem("Sao Hỏa nặng bao nhiêu?", self.nguon), [])


if __name__ == "__main__":
    unittest.main()
