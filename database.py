import sqlite3
from datetime import datetime

DB_NAME = "tracker.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT UNIQUE,
            title TEXT,
            target_price REAL,
            last_alerted TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS price_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            price REAL,
            checked_at TEXT,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')

    conn.commit()
    conn.close()


def save_product(url, title, target_price):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT OR IGNORE INTO products (url, title, target_price)
        VALUES (?, ?, ?)
    ''', (url, title, target_price))
    conn.commit()
    c.execute('SELECT id FROM products WHERE url = ?', (url,))
    product_id = c.fetchone()[0]
    conn.close()
    return product_id


def log_price(product_id, price):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT INTO price_history (product_id, price, checked_at)
        VALUES (?, ?, ?)
    ''', (product_id, price, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()


def get_lowest_recorded(product_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT MIN(price) FROM price_history WHERE product_id = ?', (product_id,))
    result = c.fetchone()[0]
    conn.close()
    return result


def get_price_history(product_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        SELECT price, checked_at FROM price_history
        WHERE product_id = ?
        ORDER BY checked_at ASC
    ''', (product_id,))
    rows = c.fetchall()
    conn.close()
    return rows


def get_all_products():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT id, url, title, target_price, last_alerted FROM products')
    rows = c.fetchall()
    conn.close()
    return rows


def update_last_alerted(product_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        UPDATE products SET last_alerted = ? WHERE id = ?
    ''', (datetime.now().strftime("%Y-%m-%d"), product_id))
    conn.commit()
    conn.close()