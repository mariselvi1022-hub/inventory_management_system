class ReportGenerator:
    def __init__(self, conn):
        self.conn = conn

    def low_stock_report(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT product_id, name, stock_qty, reorder_level,
                   (stock_qty * cost_price) AS stock_value,
                   CASE
                       WHEN stock_qty = 0 THEN 'Out of Stock'
                       WHEN stock_qty <= reorder_level THEN 'Low Stock - Reorder'
                       ELSE 'Healthy'
                   END AS status
            FROM products
        """)
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def monthly_sales_report(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT DATE_FORMAT(s.sale_date, '%Y-%m') AS sales_month,
                   COUNT(s.sale_id) AS total_orders,
                   SUM(s.total_price) AS total_revenue,
                   SUM((p.sell_price - p.cost_price) * s.qty_sold) AS net_profit
            FROM sales s
            INNER JOIN products p ON s.product_id = p.product_id
            GROUP BY sales_month
            ORDER BY sales_month DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def category_best_sellers(self):
        cursor = self.conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.category, p.name,
                   SUM(s.qty_sold) AS units_sold,
                   RANK() OVER (PARTITION BY p.category ORDER BY SUM(s.qty_sold) DESC) AS category_rank
            FROM sales s
            INNER JOIN products p ON s.product_id = p.product_id
            GROUP BY p.category, p.name
        """)
        rows = cursor.fetchall()
        cursor.close()
        return rows
