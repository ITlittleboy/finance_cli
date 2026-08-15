# 记账工具

一个基于 Python + Streamlit 的网页记账工具，支持增、查、删、统计四大功能。

## 功能

- **添加账目**：网页表单填写金额、分类、日期、备注
- **查看列表**：按月份和分类筛选，表格展示
- **删除账目**：输入 ID 删除
- **分类统计**：柱状图 + 统计表

预设 6 个分类：餐饮、交通、购物、娱乐、居住、其他。

## 运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`。

## 数据存储

数据保存在项目目录下的 `finance.db`（SQLite 文件），首次运行自动创建。

详细的技术说明见 `CLAUDE.md`。
