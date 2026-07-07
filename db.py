import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);
""")

cursor.execute("""CREATE TABLE IF NOT EXISTS customers ( 
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    first_name TEXT NOT NULL, 
    last_name TEXT NOT NULL, 
    email TEXT NOT NULL UNIQUE 
);
""")

cursor.execute("""CREATE TABLE IF NOT EXISTS orders ( 
    order_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    customer_id INTEGER NOT NULL, 
    product_id INTEGER NOT NULL, 
    quantity INTEGER NOT NULL, 
    order_date DATE NOT NULL, 
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id), 
    FOREIGN KEY (product_id) REFERENCES products(product_id) 
);
""")

cursor.execute("""INSERT OR IGNORE INTO products (name, category, price)
VALUES
    ("iPhone 15", "Смартфони", 42999.99),
    ("Samsung Galaxy S25", "Смартфони", 38999.99),
    ("Lenovo Legion 5", "Ноутбуки", 52999.99),
    ("MacBook Air M3", "Ноутбуки", 64999.99),
    ("iPad Air", "Планшети", 29999.99),
    ("Samsung Galaxy Tab S10", "Планшети", 24999.99);
""")
conn.commit()


cursor.execute("""INSERT OR IGNORE INTO customers (first_name, last_name, email)
VALUES
    ("Іван", "Петренко", "IvanPetrenko@gmail.com"),
    ("Олена", "Шевченко", "OlenaShevchenko@gmail.com"),
    ("Максим", "Коваленко", "MaksymKovalenko@gmail.com"),
    ("Анна", "Мельник", "AnnaMelnyk@gmail.com"),
    ("Дмитро", "Бондар", "DmytroBondar@gmail.com");
""")
conn.commit()
