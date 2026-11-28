from db_operations import update_order_status
from db_operations import get_all_orders_from_database

result = update_order_status(1, "Preparing")

print("Update Result:", result)

orders = get_all_orders_from_database()

for order in orders:
    print("Order ID:", order["order_id"])
    print("Current Status:", order["status"])