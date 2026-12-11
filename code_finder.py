"""Tìm hàm trong mã nguồn Maven bằng chỉ mục từ khóa của Bài 3."""

import ast
from dataclasses import dataclass
from pathlib import Path

from truy_hoi_v1 import ChiMuc, cac_tieng


TEP_NGUON = ("tim_kiem.py", "truy_hoi_v1.py", "tro_ly_v1.py", "embedding_v1.py")


@dataclass(frozen=True)
class Ham:
    tep: str
    ten: str
    dong_dau: int
    dong_cuoi: int
    ma_nguon: str


@dataclass
class ChiMucHam:
    ham_theo_vi_tri: dict[str, Ham]
    bo_tim: ChiMuc

    @property
    def cac_ham(self) -> tuple[Ham, ...]:
        return tuple(self.ham_theo_vi_tri.values())


def _duyet_ham(nut, ten_cha=()):
    """Giữ tên lớp và tên hàm bao ngoài khi đi qua cây cú pháp."""
    if isinstance(nut, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
        ten_cha = (*ten_cha, nut.name)
        if not isinstance(nut, ast.ClassDef):
            yield ".".join(ten_cha), nut
    for con in ast.iter_child_nodes(nut):
        yield from _duyet_ham(con, ten_cha)


def _chu_tim_kiem(van_ban: str) -> str:
    # Cùng cách bỏ dấu và tách từ cho câu hỏi, chú thích và tên biến có dấu gạch dưới.
    return cac_tieng(van_ban).replace(" vec to ", " vector ").strip()


def lap_chi_muc(root: Path) -> ChiMucHam:
    ham_theo_vi_tri = {}
    the_tim = []
    for tep in TEP_NGUON:
        van_ban = (root / tep).read_bytes().decode("utf-8-sig")
        cac_dong = van_ban.splitlines(keepends=True)
        for ten, nut in _duyet_ham(ast.parse(van_ban, filename=tep)):
            dong_dau = min((d.lineno for d in nut.decorator_list), default=nut.lineno)
            dong_cuoi = nut.end_lineno
            ma_nguon = "".join(cac_dong[dong_dau - 1 : dong_cuoi])
            vi_tri = f"{tep}#L{dong_dau}"
            ham_theo_vi_tri[vi_tri] = Ham(tep, ten, dong_dau, dong_cuoi, ma_nguon)
            # ChiMuc tách theo câu. Một chuỗi từ trên một dòng giữ cả hàm ở cùng một đoạn.
            the_tim.append({
                "title": _chu_tim_kiem(ten),
                "text": _chu_tim_kiem(ma_nguon),
                "url": vi_tri,
            })
    return ChiMucHam(ham_theo_vi_tri, ChiMuc(the_tim))


def tim_ham(chi_muc: ChiMucHam, cau_hoi: str) -> list[Ham]:
    ket_qua = chi_muc.bo_tim.tim(_chu_tim_kiem(cau_hoi), k=3, che_do="tu-khoa")
    return [chi_muc.ham_theo_vi_tri[doan["url"]] for doan in ket_qua]
