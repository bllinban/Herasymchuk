import psycopg2

conn = psycopg2.connect(
    dbname="lab10_db",
    user="postgres",
    password="12345",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

cur.execute("""
DROP TABLE IF EXISTS deliveries;
DROP TABLE IF EXISTS materials;
DROP TABLE IF EXISTS suppliers;
""")

cur.execute("""
CREATE TABLE suppliers (
    supplier_id SERIAL PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL,
    contact_person VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    address VARCHAR(150) NOT NULL,
    rating INTEGER CHECK (rating BETWEEN 1 AND 10)
);
""")

cur.execute("""
CREATE TABLE materials (
    material_id SERIAL PRIMARY KEY,
    material_name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) NOT NULL CHECK (price > 0)
);
""")

cur.execute("""
CREATE TABLE deliveries (
    delivery_id SERIAL PRIMARY KEY,
    supplier_id INTEGER NOT NULL REFERENCES suppliers(supplier_id) ON DELETE CASCADE,
    material_id INTEGER NOT NULL REFERENCES materials(material_id) ON DELETE CASCADE,
    delivery_date DATE NOT NULL,
    delivery_days INTEGER NOT NULL CHECK (delivery_days BETWEEN 1 AND 7),
    quantity INTEGER NOT NULL CHECK (quantity > 0)
);
""")

cur.execute("""
INSERT INTO suppliers (company_name, contact_person, phone, address, rating) VALUES
('ТОВ ДеревоПостач', 'Іван Петренко', '+380671112233', 'м. Київ, вул. Лісова, 12', 9),
('ПП ЛакФарб', 'Олена Коваль', '+380502223344', 'м. Львів, вул. Фарбова, 8', 8),
('ТОВ СтальКомплект', 'Андрій Мельник', '+380933334455', 'м. Харків, просп. Індустріальний, 21', 7),
('ТОВ БудМатеріали', 'Марія Шевченко', '+380684445566', 'м. Одеса, вул. Будівельна, 5', 10);
""")

cur.execute("""
INSERT INTO materials (material_name, price) VALUES
('деревина', 850.00),
('лак', 320.00),
('сталеві деталі', 1250.00);
""")

cur.execute("""
INSERT INTO deliveries (supplier_id, material_id, delivery_date, delivery_days, quantity) VALUES
(1, 1, '2026-04-01', 2, 15),
(1, 2, '2026-04-02', 3, 20),
(1, 3, '2026-04-03', 5, 8),
(2, 2, '2026-04-04', 1, 25),
(2, 1, '2026-04-05', 4, 10),
(2, 3, '2026-04-06', 6, 12),
(3, 3, '2026-04-07', 2, 18),
(3, 1, '2026-04-08', 3, 14),
(3, 2, '2026-04-09', 7, 22),
(4, 1, '2026-04-10', 1, 30),
(4, 2, '2026-04-11', 2, 16),
(4, 3, '2026-04-12', 3, 9),
(1, 1, '2026-04-13', 6, 11),
(2, 2, '2026-04-14', 5, 19),
(3, 3, '2026-04-15', 4, 13),
(4, 1, '2026-04-16', 2, 21),
(1, 2, '2026-04-17', 1, 17),
(2, 3, '2026-04-18', 3, 7),
(3, 1, '2026-04-19', 5, 24),
(4, 2, '2026-04-20', 4, 18),
(1, 3, '2026-04-21', 2, 6),
(2, 1, '2026-04-22', 7, 12);
""")

conn.commit()

cur.close()
conn.close()

print("Базу даних успішно створено, таблиці заповнено даними.")