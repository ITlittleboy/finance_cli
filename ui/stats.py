"""分类统计页：柱状图 + 统计表，展示各分类的金额合计。"""

import streamlit as st
import pandas as pd

import db


def render_stats():
    st.subheader("分类统计")

    months = db.get_months()
    month_options = ["全部"] + months
    month = st.selectbox("统计月份", month_options)
    month = None if month == "全部" else month

    rows = db.get_category_stats(month=month)

    if not rows:
        st.info("暂无数据可统计。")
        return

    # 转成 DataFrame，以分类为索引、合计金额为值
    df = pd.DataFrame(rows).set_index("category")

    st.bar_chart(df)

    # 统计表：带合计金额列，方便对照
    table = pd.DataFrame(rows)
    table.columns = ["分类", "合计金额"]
    st.dataframe(table, use_container_width=True, hide_index=True)
