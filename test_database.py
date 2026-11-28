from database import create_connection

connection = create_connection()

if connection:
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM customers")

    customers = cursor.fetchall()

    print("\nFOODIFY CUSTOMERS DATA")

    for customer in customers:
        print(customer)

    cursor.close()
    connection.close()
    from database import create_connection


def get_all_food_items():

    connection = create_connection()

    if connection:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            f.food_id,
            f.food_name,
            f.category,
            f.price,
            f.description,
            f.is_vegetarian,
            r.restaurant_name
        FROM food_items f
        JOIN restaurants r
        ON f.restaurant_id = r.restaurant_id
        """

        cursor.execute(query)

        food_items = cursor.fetchall()

        cursor.close()
        connection.close()

        return food_items

    return []


if __name__ == "__main__":

    foods = get_all_food_items()

    print("\nFOODIFY FOOD MENU")

    for food in foods:
        print(
            food["food_name"],
            "|", food["category"],
            "| ₹", food["price"],
            "|", food["restaurant_name"]
        )