import sqlite3

# Task 1: Complex JOINs with Aggregation
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

query = """
SELECT o.order_id, SUM(p.price * li.quantity) AS total_price
FROM orders o
JOIN line_items li ON o.order_id = li.order_id
JOIN products p ON li.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id
LIMIT 5;
"""

cursor.execute(query)
rows = cursor.fetchall()
print("Task 1 Results:")
print(rows)


# Task 2: Understanding Subqueries

query = """
SELECT 
	c.customer_name, 
	AVG(sub.total_price) AS average_total_price
FROM customers c
LEFT JOIN( 
	SELECT 
		o.customer_id AS customer_id_b, 
		SUM(p.price * li.quantity) AS total_price
	FROM orders o  
	JOIN  line_items li ON  o.order_id  = li.order_id 
	JOIN  products p ON  li.product_id  = p.product_id
	GROUP BY o.customer_id, o.order_id 
	) AS sub
ON c.customer_id =sub.customer_id_b 
GROUP BY c.customer_id, c.customer_name;
"""

cursor.execute(query)
rows = cursor.fetchall()

print("\nTask 2 Results:")
print(rows)





# --- Task 3: An Insert Transaction Based on Data ---
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

# 1. SELECT customer's id, employee's id 
cursor.execute("SELECT customer_id FROM customers WHERE customer_name = ?", ("Perez and Sons",))
customer_id = cursor.fetchone()[0]

cursor.execute(
    "SELECT employee_id FROM employees WHERE (first_name || ' ' || last_name) = ?",
    ("Miranda Harris",),
)
employee_id = cursor.fetchone()[0]

cursor.execute("SELECT product_id FROM products ORDER BY price ASC LIMIT 5")
product_ids = [row[0] for row in cursor.fetchall()]

# 2. 同一個交易內新增 order 與 5 筆 line_items
try:
    cursor.execute(
        "INSERT INTO orders (customer_id, employee_id) VALUES (?, ?) RETURNING order_id",
        (customer_id, employee_id),
    )
    new_order_id = cursor.fetchone()[0]

    for pid in product_ids:
        cursor.execute(
            "INSERT INTO line_items (order_id, product_id, quantity) VALUES (?, ?, ?)",
            (new_order_id, pid, 10),
        )

    conn.commit()
except Exception as e:
    conn.rollback()
    print("Transaction failed:", e)

# 3. 用 SELECT + JOIN 印出這 5 筆明細的 line_item_id、quantity 與商品名稱
cursor.execute(
    """
    SELECT li.line_item_id, li.quantity, p.product_name
    FROM line_items AS li
    JOIN products AS p ON li.product_id = p.product_id
    WHERE li.order_id = ?
    """,
    (new_order_id,),
)
for row in cursor.fetchall():
    print(row)



#Task 4: Aggregation with HAVING

query = """
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    COUNT(o.employee_id) AS order_count
FROM employees e
JOIN orders o
    ON e.employee_id  = o.employee_id 
GROUP BY e.employee_id, e.first_name, e.last_name
HAVING COUNT(o.employee_id) > 5;
"""

cursor.execute(query)
rows = cursor.fetchall()

print("\nTask 2 Results:")
print(rows)

conn.close()

