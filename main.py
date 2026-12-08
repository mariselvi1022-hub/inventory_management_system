from models import Product, Sale, InvalidPriceError, InsufficientStockError
from database import InventoryManager
from reports import ReportGenerator


def main():
    db = InventoryManager()
    reports = ReportGenerator(db.conn)
    print("Connected to MySQL (inventory_db) successfully!")

    while True:
        print("\n--- INVENTORY MANAGEMENT SYSTEM ---")
        print("1. Add Supplier      2. View Suppliers")
        print("3. Add Product       4. View Products")
        print("5. Purchase Stock    6. Record Sale")
        print("7. Low-Stock Report  8. Monthly Profit  9. Category Best-Sellers")
        print("0. Exit")

        choice = input("Choose option: ").strip()

        try:
            match choice:
                case "1":
                    db.add_supplier(input("Supplier Name: "), input("Phone: "))
                    print("Supplier saved!")

                case "2":
                    suppliers = db.get_suppliers()
                    if not suppliers:
                        print("No suppliers found.")
                    for s in suppliers:
                        print(f"ID: {s['supplier_id']} | Name: {s['name']} | Phone: {s['phone']}")

                case "3":
                    sup = input("Supplier ID (press Enter to skip): ").strip()
                    p = Product(
                        name=input("Product Name: "),
                        category=input("Category: "),
                        cost_price=float(input("Cost Price: ")),
                        sell_price=float(input("Sell Price: ")),
                        stock_qty=int(input("Initial Stock: ")),
                        reorder_level=int(input("Reorder Level: ")),
                        supplier_id=int(sup) if sup else None,
                    )
                    db.add_product(p)
                    print("Product saved!")

                case "4":
                    products = db.get_products()
                    if not products:
                        print("No products found.")
                    for p in products:
                        print(
                            f"ID: {p['product_id']} | {p['name']} ({p['category']}) | "
                            f"Cost: {p['cost_price']} | Sell: {p['sell_price']} | Stock: {p['stock_qty']}"
                        )

                case "5":
                    db.record_purchase(
                        product_id=int(input("Product ID: ")),
                        qty_added=int(input("Qty Added: ")),
                        unit_cost=float(input("Unit Cost: ")),
                    )
                    print("Purchase recorded and stock updated!")

                case "6":
                    sale = Sale(int(input("Product ID: ")), int(input("Qty Sold: ")))
                    total = db.record_sale(sale)
                    print(f"Sale recorded! Total Bill: {total:.2f}")

                case "7":
                    rows = reports.low_stock_report()
                    if not rows:
                        print("No products found.")
                    for r in rows:
                        print(
                            f"{r['name']} | Stock: {r['stock_qty']} | "
                            f"Value: {r['stock_value']} | Status: {r['status']}"
                        )

                case "8":
                    rows = reports.monthly_sales_report()
                    if not rows:
                        print("No sales found.")
                    for r in rows:
                        print(
                            f"Month: {r['sales_month']} | Orders: {r['total_orders']} | "
                            f"Revenue: {r['total_revenue']} | Profit: {r['net_profit']}"
                        )

                case "9":
                    rows = reports.category_best_sellers()
                    if not rows:
                        print("No sales found.")
                    for r in rows:
                        print(
                            f"[{r['category']}] Rank #{r['category_rank']}: "
                            f"{r['name']} ({r['units_sold']} sold)"
                        )

                case "0":
                    db.conn.close()
                    print("Goodbye!")
                    break

                case _:
                    print("Invalid option.")

        except (InvalidPriceError, InsufficientStockError, ValueError) as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Database Error: {e}")


if __name__ == "__main__":
    main()
