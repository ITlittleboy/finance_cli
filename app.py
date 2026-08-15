"""主入口：侧边栏导航，并把请求分发到对应功能页。

本文件只负责导航，不含具体业务逻辑。
"""

import streamlit as st

import db
from ui.add import render_add
from ui.delete import render_delete
from ui.list import render_list
from ui.stats import render_stats

# 页面基本设置
st.set_page_config(page_title="记账工具", page_icon="💰")

# 首次运行时建表
db.init_db()

st.title("💰 记账工具")

# 侧边栏导航
page = st.sidebar.radio("功能导航", ["添加账目", "查看列表", "删除账目", "分类统计"])

# 分发到对应页面
if page == "添加账目":
    render_add()
elif page == "查看列表":
    render_list()
elif page == "删除账目":
    render_delete()
else:
    render_stats()
