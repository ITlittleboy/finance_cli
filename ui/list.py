"""查看列表页：按月份和分类筛选账目，表格展示。"""

import streamlit as st
import pandas as pd

import db


def render_list():
    st.subheader("查看列表")

    months = db.get_months()

    col1, col2 = st.columns(2)
    with col1:
        # 月份筛选：下拉框第一项为「全部」
        month_options = ["全部"] + months
        month = st.selectbox("按月份筛选", month_options)
    with col2:
        category_options = ["全部"] + db.CATEGORIES
        category = st.selectbox("按分类筛选", category_options)

    # 把「全部」转回 None，交给数据层做不过滤处理
    month = None if month == "全部" else month
    category = None if category == "全部" else category

    rows = db.get_transactions(month=month, category=category)

    if not rows:
        st.info("暂无账目，去「添加账目」页记一笔吧。")
        return

    df = pd.DataFrame(rows)
    # 调整列顺序，让 id 在最前，方便删除页查 id
    df = df[["id", "date", "category", "amount", "note"]]
    st.dataframe(df, use_container_width=True, hide_index=True)
