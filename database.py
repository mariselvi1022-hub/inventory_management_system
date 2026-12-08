import mysql.connector
from models import Product, Sale, InsufficientStockError

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",  
    "database": "inventory_db",
}


class InventoryManager:
    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS suppliers (
                supplier_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                phone VARCHAR(20)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                category VARCHAR(50) NOT NULL,
                cost_price DECIMAL(10, 2) NOT NULL,
                sell_price DECIMAL(10, 2) NOT NULL,
                stock_qty INT NOT NULL DEFAULT 0,
                reorder_level INT NOT NULL DEFAULT 5,
                supplier_id INT,
                FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                purchase_id INT AUTO_INCREMENT PRIMARY KEY,
                product_id INT NOT NULL,
                qty_added INT NOT NULL,
                unit_cost DECIMAL(10, 2) NOT NULL,
                purchase_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                sale_id INT AUTO_INCREMENT PRIMARY KEY,
                product_id INT NOT NULL,
                qty_sold INT NOT NULL,
                total_price DECIMAL(10, 2) NOT NULL,
                sale_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(product_id)
            )
        """)
        self.conn.commit()
        cursor.close()

    def add_supplier(self, name, phone):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO suppliers (name, phone) VALUES (%s, %s)", (name, phone))
        self.conn.commit()
        cursor.close()

    def get_suppliers(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM suppliers")
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def add_product(self, p: Product):
        cursor = self.conn.cursor()
        sql = """
            INSERT INTO products (name, category, cost_price, sell_price, stock_qty, reorder_level, supplier_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (p.name, p.category, p.cost_price, p.sell_price, p.stock_qty, p.reorder_level, p.supplier_id))
        self.conn.commit()
        cursor.close()

    def get_products(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def record_purchase(self, product_id, qty_added, unit_cost):
        if qty_added <= 0 or unit_cost <= 0:
            raise ValueError("Quantity and unit cost must be greater than 0.")
        cursor = self.conn.cursor()
        try:
            cursor.execute("SELECT product_id FROM products WHERE product_id = %s", (product_id,))
            if not cursor.fetchone():
                raise ValueError("Product ID not found.")

            cursor.execute(
                "INSERT INTO purchases (product_id, qty_added, unit_cost) VALUES (%s, %s, %s)",
                (product_id, qty_added, unit_cost),
            )
            cursor.execute(
                "UPDATE products SET stock_qty = stock_qty + %s, cost_price = %s WHERE product_id = %s",
                (qty_added, unit_cost, product_id),
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise e
        finally:
            cursor.close()

    def record_sale(self, sale: Sale):
        cursor = self.conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT sell_price, stock_qty FROM products WHERE product_id = %s", (sale.product_id,))
            product = cursor.fetchone()
            if not product:
                raise ValueError("Product ID not found.")
            if product["stock_qty"] < sale.qty_sold:
                raise InsufficientStockError(f"Only {product['stock_qty']} units available in stock.")

            total_price = float(product["sell_price"]) * sale.qty_sold

            cursor.execute(
                "INSERT INTO sales (product_id, qty_sold, total_price) VALUES (%s, %s, %s)",
                (sale.product_id, sale.qty_sold, total_price),
            )
            cursor.execute(
                "UPDATE products SET stock_qty = stock_qty - %s WHERE product_id = %s",
                (sale.qty_sold, sale.product_id),
            )
            self.conn.commit()
            return total_price
        except Exception as e:
            self.conn.rollback()
            raise e
        finally:
            cursor.close()
