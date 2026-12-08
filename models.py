class InvalidPriceError(Exception):
    pass


class InsufficientStockError(Exception):
    pass


class Product:
    def __init__(self, name, category, cost_price, sell_price, stock_qty=0, reorder_level=5, supplier_id=None):
        if cost_price <= 0 or sell_price < cost_price:
            raise InvalidPriceError("Cost price must be > 0 and sell price must be >= cost price.")
        self.name = name
        self.category = category
        self.cost_price = cost_price
        self.sell_price = sell_price
        self.stock_qty = stock_qty
        self.reorder_level = reorder_level
        self.supplier_id = supplier_id


class Sale:
    def __init__(self, product_id, qty_sold):
        if qty_sold <= 0:
            raise ValueError("Quantity sold must be greater than 0.")
        self.product_id = product_id
        self.qty_sold = qty_sold
