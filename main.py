from db import conn, cursor

while True:
    print("===== Меню =====")
    print("1. Додати замовлення")
    print("2. Загальний обсяг продажів")
    print("3. Кількість замовлень кожного клієнта")
    print("4. Середній чек")
    print("5. Найпопулярніша категорія")
    print("6. Кількість товарів кожної категорії")
    print("7. Підняти ціни смартфонів на 10%")
    print("8. Зберегти зміни")
    print("9. Вийти")

    choice = input("Оберіть пункт: ")

    if choice == "1":
        customer_id = int(input("Ваше id: "))
        product_id = int(input("ID товару: "))
        quantity = int(input("Кількість: "))
        order_date = input("Дата (YYYY-MM-DD): ")

        cursor.execute("""INSERT INTO orders
            (customer_id, product_id, quantity, order_date)
            VALUES (?, ?, ?, ?)""",
            (customer_id, product_id, quantity, order_date))

        print("Замовлення додано (ще не збережено).")

    elif choice == "2":
        cursor.execute("""
        SELECT SUM(orders.quantity * products.price)
        FROM orders
        JOIN products
        ON orders.product_id = products.product_id
        """)

        print("Загальний обсяг продажів:", cursor.fetchone()[0])

    elif choice == "3":
        cursor.execute("""
        SELECT
            customers.first_name,
            customers.last_name,
            COUNT(*) AS total_orders
        FROM customers
        JOIN orders
        ON customers.customer_id = orders.customer_id
        GROUP BY customers.customer_id
        """)

        for row in cursor.fetchall():
            print(row)

    elif choice == "4":
        cursor.execute("""
        SELECT AVG(orders.quantity * products.price)
        FROM orders
        JOIN products
        ON orders.product_id = products.product_id
        """)

        print("Середній чек:", cursor.fetchone()[0])

    elif choice == "5":
        cursor.execute("""
        SELECT
            products.category,
            COUNT(*) AS count_category
        FROM orders
        JOIN products
        ON orders.product_id = products.product_id
        GROUP BY category
        ORDER BY count_category DESC
        LIMIT 1
        """)

        print(cursor.fetchone())

    elif choice == "6":
        cursor.execute("""
        SELECT
            category,
            COUNT(*) AS total_products
        FROM products
        GROUP BY category
        """)

        for row in cursor.fetchall():
            print(row)

    elif choice == "7":
        cursor.execute("""
        UPDATE products
        SET price = price * 1.10
        WHERE category = "Смартфони"
        """)

        print("Ціни оновлено (ще не збережено).")

    elif choice == "8":
        conn.commit()
        print("Зміни збережено!")

    elif choice == "9":
        save = input("Зберегти зміни перед виходом? (так/ні): ")

        if save.lower() == "так":
            conn.commit()
            print("Збережено!")

        conn.close()
        break