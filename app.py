"""Giao diện tra cứu hàm Python trong kho Maven."""

from html import escape
from pathlib import Path

import streamlit as st

from code_finder import lap_chi_muc, tim_ham


def hien_ma_nguon(ham):
    # Số dòng nằm ở lề để người đọc có thể chọn và sao chép nguyên văn mã.
    dong_html = [
        f'<span class="mcf-line" data-line="{so}">{escape(dong)}</span>'
        for so, dong in enumerate(ham.ma_nguon.splitlines(), start=ham.dong_dau)
    ]
    noi_dung = "\n".join(dong_html)
    st.html(f'<pre class="mcf-source"><code>{noi_dung}</code></pre>')


def main():
    st.set_page_config(page_title="Maven Code Finder", page_icon="🔎")
    st.title("Maven Code Finder")
    with st.form("tim_ham", border=False):
        cau_hoi = st.text_input(
            "Bạn muốn tìm hàm làm việc gì?",
            placeholder="Nhập câu hỏi bằng tiếng Việt",
        ).strip()
        da_gui = st.form_submit_button("Tìm hàm", type="primary")

    if not cau_hoi:
        if da_gui:
            st.info("Hãy nhập câu hỏi để tìm hàm.")
        return

    try:
        chi_muc = lap_chi_muc(Path(__file__).resolve().parent)
        ket_qua = tim_ham(chi_muc, cau_hoi)
    except (OSError, SyntaxError, UnicodeError) as loi:
        st.error(f"Chưa đọc được mã nguồn trong kho Maven. {loi}")
        return

    if not ket_qua:
        st.info("Chưa tìm thấy hàm phù hợp. Hãy thử một từ có trong tên hàm hoặc mã nguồn.")
        return

    st.html("""
        <style>
        .mcf-source {
            max-height: min(27rem, 60vh);
            overflow: auto;
            margin: 0;
            padding: .8rem 1rem;
            border-radius: .45rem;
            color: inherit;
            background: var(--st-secondary-background-color, transparent);
            font: .86rem/1.6 ui-monospace, Consolas, monospace;
            white-space: pre;
            tab-size: 4;
        }
        .mcf-source code { font: inherit; color: inherit; }
        .mcf-line::before {
            content: attr(data-line);
            display: inline-block;
            min-width: 3ch;
            margin-right: 1rem;
            padding-right: .7rem;
            border-right: 1px solid currentColor;
            opacity: .6;
            text-align: right;
            user-select: none;
        }
        </style>
    """)
    for vi_tri, ham in enumerate(ket_qua, start=1):
        with st.expander(f"{vi_tri}. `{ham.ten}`", expanded=vi_tri == 1):
            st.caption(f"`{ham.tep}` · Dòng {ham.dong_dau}–{ham.dong_cuoi}")
            hien_ma_nguon(ham)


if __name__ == "__main__":
    main()
