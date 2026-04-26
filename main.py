import psycopg2
from prettytable import PrettyTable

conn = psycopg2.connect(
    dbname="lab10_db",
    user="postgres",
    password="12345",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

def print_query(title, query):
    print("\n" + "="*50)
    print(title)
    print("="*50)

    cur.execute(query)
    rows = cur.fetchall()
    columns = [desc[0] for desc in cur.description]

    table = PrettyTable()
    table.field_names = columns

    for row in rows:
        table.add_row(row)

    print(table)

print_query("ТАБЛИЦЯ: suppliers", "SELECT * FROM suppliers;")
print_query("ТАБЛИЦЯ: materials", "SELECT * FROM materials;")
print_query("ТАБЛИЦЯ: deliveries", "SELECT * FROM deliveries;")

print_query("Запит 1: Поставки ≤ 3 днів",
"""
SELECT s.company_name, d.delivery_days, d.delivery_date
FROM deliveries d
JOIN suppliers s ON d.supplier_id = s.supplier_id
WHERE d.delivery_days <= 3
ORDER BY s.company_name ASC;
""")

print_query("Запит 2: Сума за поставку",
"""
SELECT d.delivery_id, m.material_name, d.quantity, m.price,
       (d.quantity * m.price) AS total_price
FROM deliveries d
JOIN materials m ON d.material_id = m.material_id;
""")

print_query("Запит 3: Поставки матеріалу 'лак'",
"""
SELECT d.*, m.material_name
FROM deliveries d
JOIN materials m ON d.material_id = m.material_id
WHERE m.material_name = 'лак';
""")

print_query("Запит 4: Кількість матеріалів від постачальників",
"""
SELECT s.company_name, m.material_name, SUM(d.quantity) AS total_quantity
FROM deliveries d
JOIN suppliers s ON d.supplier_id = s.supplier_id
JOIN materials m ON d.material_id = m.material_id
GROUP BY s.company_name, m.material_name;
""")

print_query("Запит 5: Загальна кількість матеріалів",
"""
SELECT m.material_name, SUM(d.quantity) AS total_quantity
FROM deliveries d
JOIN materials m ON d.material_id = m.material_id
GROUP BY m.material_name;
""")

print_query("Запит 6: Кількість поставок від постачальників",
"""
SELECT s.company_name, COUNT(d.delivery_id) AS deliveries_count
FROM deliveries d
JOIN suppliers s ON d.supplier_id = s.supplier_id
GROUP BY s.company_name;
""")

cur.close()
conn.close()