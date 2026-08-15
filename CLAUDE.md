# 记账工具（finance_cli）

一个基于 Python + Streamlit 的网页记账工具，用于记录日常收支账目，支持增、查、删、统计四大功能。

## 技术栈

- **Python 3.x**
- **Streamlit**：网页界面
- **sqlite3**：标准库自带，本地数据库，无需额外安装
- **pandas**：表格展示（Streamlit 的依赖，自动安装）
- 图表使用 Streamlit 自带的 `st.bar_chart`，不引入额外绘图库

## 目录结构

```
finance_cli/
├── app.py               # 主入口：侧边栏导航 + 分发到各页面
├── db.py                # 数据层：sqlite3 建表与增删查函数
├── ui/
│   ├── __init__.py      # 标记为 Python 包
│   ├── add.py           # 添加账目页 render_add()
│   ├── list.py          # 查看列表页 render_list()
│   ├── delete.py        # 删除账目页 render_delete()
│   └── stats.py         # 分类统计页 render_stats()
├── requirements.txt     # 依赖清单
├── README.md            # 使用说明
└── finance.db           # SQLite 数据文件（首次运行后自动生成）
```

## 常用命令

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动网页（浏览器自动打开 http://localhost:8501）
streamlit run app.py
```

## 数据库设计

单表 `transactions`：

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PRIMARY KEY AUTOINCREMENT | 主键，自增 |
| amount | REAL NOT NULL | 金额 |
| category | TEXT NOT NULL | 分类 |
| date | TEXT NOT NULL | 日期，格式 `YYYY-MM-DD` |
| note | TEXT | 备注，可空 |

预设 6 个分类（常量 `CATEGORIES`，定义在 `db.py`）：`餐饮`、`交通`、`购物`、`娱乐`、`居住`、`其他`。

`db.py` 提供的数据层函数：

- `init_db()` — 首次运行时建表（`CREATE TABLE IF NOT EXISTS`）
- `add_transaction(amount, category, date, note)` — 插入一条账目
- `get_transactions(month=None, category=None)` — 按月份/分类筛选查询，返回列表
- `delete_transaction(tid)` — 按 id 删除
- `get_category_stats(month=None)` — 按分类 `GROUP BY` 求金额合计
- `get_months()` — 取现有数据的去重月份列表（用于下拉筛选）

## 代码约定

- **分层**：`db.py` 只管数据读写；`ui/` 下每个功能页一个文件，各暴露一个 `render_xxx()` 函数；`app.py` 只做导航分发，不写业务逻辑。
- **日期存储**：统一用 TEXT，格式 `YYYY-MM-DD`。按月份筛选用 `substr(date, 1, 7) = 'YYYY-MM'`。
- **分类**：只能取 `CATEGORIES` 里的 6 个预设值，新增分类时同步修改 `db.py` 的 `CATEGORIES` 列表。
- **金额**：REAL 类型，允许小数。MVP 阶段不做负数/币种校验。

## 扩展方向

- 导出 CSV
- 编辑已有账目
- 收支类型（收入/支出）区分
- 多账户、多币种
