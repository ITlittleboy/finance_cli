"""添加账目页：通过网页表单填写金额、分类、日期、备注并写入数据库。"""

import streamlit as st

import db


def render_add():
    st.subheader("添加账目")

    with st.form("add_form"):
        amount = st.number_input("金额", min_value=0.0, step=0.01, format="%.2f")
        category = st.selectbox("分类", db.CATEGORIES)
        date = st.date_input("日期")
        note = st.text_input("备注（可选）")

        submitted = st.form_submit_button("保存")

    if submitted:
        # 日期由 date_input 返回 date 对象，统一转成 'YYYY-MM-DD' 字符串
        db.add_transaction(amount, category, str(date), note)
        st.success("已保存 ✅")
