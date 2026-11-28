from db_operations import get_all_restaurants

restaurants = get_all_restaurants()

print("\nFOODIFY RESTAURANTS")

for restaurant in restaurants:
    print(
        restaurant["restaurant_name"],
        "|", restaurant["cuisine"],
        "|", restaurant["rating"]
    )
    