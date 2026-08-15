"""数据层：负责 SQLite 数据库的建表与增删查操作。

本文件不依赖 Streamlit，只处理数据读写，供 ui/ 下的各页面调用。
"""

import sqlite3

DB_FILE = "finance.db"

# 预设的 6 个分类，新增分类时同步修改这里
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]


def _connect():
    """建立数据库连接（每次调用新建连接，用完即关，简单可靠）。"""
    return sqlite3.connect(DB_FILE)


def init_db():
    """首次运行时建表。可重复调用，表已存在则跳过。"""
    conn = _connect()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            amount   REAL    NOT NULL,
            category TEXT    NOT NULL,
            date     TEXT    NOT NULL,
            note     TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def add_transaction(amount, category, date, note):
    """插入一条账目。amount 为数字，date 为 'YYYY-MM-DD' 字符串。"""
    conn = _connect()
    conn.execute(
        "INSERT INTO transactions (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note),
    )
    conn.commit()
    conn.close()


def get_transactions(month=None, category=None):
    """查询账目列表，可按月份、分类筛选（均可选）。

    返回按日期倒序的字典列表，例如：
    [{"id": 1, "amount": 30.0, "category": "餐饮", "date": "2026-08-15", "note": "午饭"}]
    """
    conn = _connect()
    sql = "SELECT id, amount, category, date, note FROM transactions"
    conditions = []
    params = []

    if month:  # 形如 '2026-08'
        conditions.append("substr(date, 1, 7) = ?")
        params.append(month)

    if category:
        conditions.append("category = ?")
        params.append(category)

    if conditions:
        sql += " WHERE " + " AND ".join(conditions)

    sql += " ORDER BY date DESC, id DESC"

    rows = conn.execute(sql, params).fetchall()
    conn.close()

    return [
        {"id": r[0], "amount": r[1], "category": r[2], "date": r[3], "note": r[4]}
        for r in rows
    ]


def delete_transaction(tid):
    """按 id 删除一条账目，返回受影响的行数（0 表示没有该 id）。"""
    conn = _connect()
    cur = conn.execute("DELETE FROM transactions WHERE id = ?", (tid,))
    conn.commit()
    affected = cur.rowcount
    conn.close()
    return affected


def get_category_stats(month=None):
    """按分类汇总金额合计，可选按月筛选。

    返回字典列表，例如：
    [{"category": "餐饮", "total": 130.0}, ...]
    """
    conn = _connect()
    sql = "SELECT category, SUM(amount) FROM transactions"
    params = []

    if month:
        sql += " WHERE substr(date, 1, 7) = ?"
        params.append(month)

    sql += " GROUP BY category ORDER BY SUM(amount) DESC"

    rows = conn.execute(sql, params).fetchall()
    conn.close()

    return [{"category": r[0], "total": r[1]} for r in rows]


def get_months():
    """返回现有数据里的去重月份列表（形如 '2026-08'），按时间倒序。"""
    conn = _connect()
    rows = conn.execute(
        "SELECT DISTINCT substr(date, 1, 7) AS m FROM transactions ORDER BY m DESC"
    ).fetchall()
    conn.close()
    return [r[0] for r in rows]
