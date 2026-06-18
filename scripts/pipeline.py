from scripts.extract import extract_data
from scripts.load import load_to_db

def run_pipeline():
    customers, products, orders, order_items = extract_data()

    load_to_db(customers, "customers_raw")
    load_to_db(products, "products_raw")
    load_to_db(orders, "orders_raw")
    load_to_db(order_items, "order_items_raw")

    print("PIPELINE DONE SUCCESSFULLY")

if __name__ == "__main__":
    run_pipeline()