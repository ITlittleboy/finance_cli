"""删除账目页：输入 id 删除对应账目。"""

import streamlit as st

import db


def render_delete():
    st.subheader("删除账目")

    tid = st.number_input("要删除的账目 ID", min_value=1, step=1)

    if st.button("删除"):
        affected = db.delete_transaction(int(tid))
        if affected > 0:
            st.success(f"已删除 ID 为 {int(tid)} 的账目 ✅")
        else:
            st.warning(f"没有找到 ID 为 {int(tid)} 的账目，请检查输入。")
