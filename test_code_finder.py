"""Kiểm thử việc tìm và hiển thị hàm trên đúng nội dung của kho Maven."""

import ast
import tempfile
import unittest
from pathlib import Path

from code_finder import lap_chi_muc, tim_ham


TEP_MAU = ("tim_kiem.py", "truy_hoi_v1.py", "tro_ly_v1.py", "embedding_v1.py")


class KiemTraCodeFinder(unittest.TestCase):
    def test_moi_ham_that_co_dung_vi_tri_va_nguyen_van(self):
        goc = Path(__file__).resolve().parent
        chi_muc = lap_chi_muc(goc)
        mong_doi = {}
        for tep in TEP_MAU:
            van_ban = (goc / tep).read_bytes().decode("utf-8")
            dong = van_ban.splitlines(keepends=True)
            for nut in ast.walk(ast.parse(van_ban)):
                if isinstance(nut, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    dau = min([nut.lineno] + [d.lineno for d in nut.decorator_list])
                    mong_doi[tep, dau, nut.end_lineno] = "".join(dong[dau - 1:nut.end_lineno])

        thuc_te = {(h.tep, h.dong_dau, h.dong_cuoi): h.ma_nguon for h in chi_muc.cac_ham}
        self.assertEqual(len(chi_muc.cac_ham), len(mong_doi))
        self.assertEqual(thuc_te, mong_doi)

    def test_dinh_danh_ham_long_va_giu_decorator_cua_phuong_thuc(self):
        voi_decorator = (
            "class ViDu:\r\n"
            "    @staticmethod\r\n"
            "    async def ngoai():\r\n"
            "        def trong():\r\n"
            "            return 'Tiếng Việt'\r\n"
            "        return trong()\r\n"
        )
        with tempfile.TemporaryDirectory() as thu_muc:
            goc = Path(thu_muc)
            for tep in TEP_MAU:
                (goc / tep).touch()
            (goc / TEP_MAU[0]).write_bytes(voi_decorator.encode("utf-8"))
            ham = {h.ten: h for h in lap_chi_muc(goc).cac_ham}
        self.assertEqual(set(ham), {"ViDu.ngoai", "ViDu.ngoai.trong"})
        self.assertEqual((ham["ViDu.ngoai"].dong_dau, ham["ViDu.ngoai"].dong_cuoi), (2, 6))
        self.assertTrue(ham["ViDu.ngoai"].ma_nguon.startswith("    @staticmethod\r\n"))
        self.assertEqual((ham["ViDu.ngoai.trong"].dong_dau, ham["ViDu.ngoai.trong"].dong_cuoi), (4, 5))

    def test_tim_theo_noi_dung_va_gioi_han_ba_ket_qua(self):
        with tempfile.TemporaryDirectory() as thu_muc:
            goc = Path(thu_muc)
            for tep in TEP_MAU:
                (goc / tep).touch()
            noi_dung = "".join(
                f'def ham_{i}():\n    """Tìm sản phẩm mã qxj{i} trong đơn hàng."""\n\n'
                for i in range(5)
            )
            (goc / TEP_MAU[0]).write_text(noi_dung, encoding="utf-8")
            chi_muc = lap_chi_muc(goc)
            ket_qua = tim_ham(chi_muc, "sản phẩm")
            self.assertEqual(len(ket_qua), 3)
            self.assertEqual(ket_qua, tim_ham(chi_muc, "sản phẩm"))
            self.assertEqual([h.ten for h in tim_ham(chi_muc, "qxj4")], ["ham_4"])
            self.assertEqual(tim_ham(chi_muc, "    "), [])
            self.assertEqual(tim_ham(chi_muc, "zzkkxx"), [])


if __name__ == "__main__":
    unittest.main()
