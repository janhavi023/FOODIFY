from database import create_connection
def get_all_food_items():

    connection = create_connection()

    if connection:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            f.food_id,
            f.food_name,
            f.food_name AS item,
            f.category,
            f.price,
            f.description,
            f.is_vegetarian,
            r.restaurant_name,
            r.restaurant_name AS restaurant
        FROM food_items f
        JOIN restaurants r
        ON f.restaurant_id = r.restaurant_id
        """

        cursor.execute(query)
        food_items = cursor.fetchall()

        for food in food_items:
            food["icon"] = "🍽️"

        cursor.close()
        connection.close()

        return food_items

    return []

def get_all_restaurants():

    connection = create_connection()

    if connection:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            restaurant_id,
            restaurant_name,
            cuisine,
            location,
            rating
        FROM restaurants
        WHERE is_active = TRUE
        """

        cursor.execute(query)
        restaurants = cursor.fetchall()

        cursor.close()
        connection.close()

        return restaurants

    return []
def save_order_to_database(
    customer_name,
    customer_email,
    address,
    cart_items,
    total_amount,
    payment_method
):
    connection = create_connection()

    if not connection:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT customer_id FROM customers WHERE email = %s",
            (customer_email,)
        )

        customer = cursor.fetchone()

        if customer:
            customer_id = customer[0]

            cursor.execute(
                """
                UPDATE customers
                SET customer_name = %s, address = %s
                WHERE customer_id = %s
                """,
                (customer_name, address, customer_id)
            )
        else:
            cursor.execute(
                """
                INSERT INTO customers
                (customer_name, email, address)
                VALUES (%s, %s, %s)
                """,
                (customer_name, customer_email, address)
            )

            customer_id = cursor.lastrowid

        cursor.execute(
            """
            INSERT INTO orders
            (customer_id, total_amount, order_status, delivery_address)
            VALUES (%s, %s, %s, %s)
            """,
            (customer_id, total_amount, "Placed", address)
        )

        order_id = cursor.lastrowid

        for item in cart_items:

            cursor.execute(
                """
                SELECT f.food_id
                FROM food_items f
                JOIN restaurants r
                ON f.restaurant_id = r.restaurant_id
                WHERE f.food_name = %s
                AND r.restaurant_name = %s
                """,
                (item["item"], item["restaurant"])
            )

            food = cursor.fetchone()

            if not food:
                raise ValueError(f"Food not found: {item['item']}")

            food_id = food[0]
            quantity = int(item["quantity"])
            price = float(item["price"])
            subtotal = price * quantity

            cursor.execute(
                """
                INSERT INTO order_items
                (order_id, food_id, quantity, item_price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (order_id, food_id, quantity, price, subtotal)
            )

        payment_methods = {
            "Cash on Delivery": "COD",
            "UPI (Demo)": "UPI",
            "Card Payment (Demo)": "Card"
        }

        db_payment_method = payment_methods[payment_method]

        cursor.execute(
            """
            INSERT INTO payments
            (order_id, payment_method, payment_amount, payment_status)
            VALUES (%s, %s, %s, %s)
            """,
            (order_id, db_payment_method, total_amount, "Pending")
        )

        connection.commit()

        return True, order_id

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        if cursor:
            cursor.close()
        connection.close()

def get_all_orders_from_database():

    connection = create_connection()

    if not connection:
        return []

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                o.order_id,
                c.customer_name,
                c.email,
                o.delivery_address,
                o.total_amount,
                o.order_status,
                p.payment_method,
                oi.quantity,
                oi.item_price,
                f.food_name
            FROM orders o
            JOIN customers c
                ON o.customer_id = c.customer_id
            LEFT JOIN payments p
                ON o.order_id = p.order_id
            LEFT JOIN order_items oi
                ON o.order_id = oi.order_id
            LEFT JOIN food_items f
                ON oi.food_id = f.food_id
            ORDER BY o.order_id DESC
        """)

        rows = cursor.fetchall()
        orders = {}

        for row in rows:

            order_id = row["order_id"]

            if order_id not in orders:
                orders[order_id] = {
                    "order_id": order_id,
                    "customer": row["customer_name"],
                    "email": row["email"],
                    "address": row["delivery_address"],
                    "payment": row["payment_method"],
                    "status": row["order_status"],
                    "total": float(row["total_amount"]),
                    "items": []
                }

            if row["food_name"]:
                orders[order_id]["items"].append({
                    "item": row["food_name"],
                    "quantity": row["quantity"],
                    "price": float(row["item_price"])
                })

        return list(orders.values())

    except Exception as e:
        print("Order Fetch Error:", e)
        return []

    finally:
        cursor.close()
        connection.close()


def save_feedback_to_database(order_id, rating, comments):

    connection = create_connection()

    if not connection:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT customer_id
            FROM orders
            WHERE order_id = %s
            """,
            (order_id,)
        )

        customer = cursor.fetchone()

        if not customer:
            return False, "Customer not found."

        customer_id = customer[0]

        # Check duplicate feedback
        cursor.execute(
            """
            SELECT feedback_id
            FROM feedback
            WHERE order_id = %s
            """,
            (order_id,)
        )

        existing_feedback = cursor.fetchone()

        if existing_feedback:
            return False, "Feedback already submitted for this order."

        cursor.execute(
            """
            INSERT INTO feedback
            (customer_id, order_id, rating, comments)
            VALUES (%s, %s, %s, %s)
            """,
            (customer_id, order_id, rating, comments)
        )

        connection.commit()
        return True, "Feedback saved successfully!"

    except Exception as e:
        connection.rollback()
        return False, str(e)

    finally:
        if cursor:
            cursor.close()
        connection.close()

def update_order_status(order_id, new_status):

    connection = create_connection()

    if not connection:
        return False

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE orders
            SET order_status = %s
            WHERE order_id = %s
            """,
            (new_status, order_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception as e:
        connection.rollback()
        print("Order Update Error:", e)
        return False

    finally:
        if cursor:
            cursor.close()
        connection.close()

def get_feedback_analytics():

    connection = create_connection()

    if not connection:
        return None

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                COUNT(*) AS total_feedback,
                ROUND(AVG(rating), 2) AS average_rating,
                SUM(CASE WHEN rating = 5 THEN 1 ELSE 0 END) AS five_star,
                SUM(CASE WHEN rating <= 2 THEN 1 ELSE 0 END) AS low_ratings
            FROM feedback
        """)

        return cursor.fetchone()

    except Exception as e:
        print("Feedback Analytics Error:", e)
        return None

    finally:
        cursor.close()
        connection.close()

def get_feedback_rating_distribution():

    connection = create_connection()

    if not connection:
        return []

    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                rating,
                COUNT(*) AS total
            FROM feedback
            GROUP BY rating
            ORDER BY rating
        """)

        return cursor.fetchall()

    except Exception as e:
        print("Rating Distribution Error:", e)
        return []

    finally:
        cursor.close()
        connection.close()