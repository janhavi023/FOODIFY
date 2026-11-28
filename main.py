import streamlit as st
import pandas as pd

from db_operations import (
    get_all_food_items,
    get_all_restaurants,
    save_order_to_database,
    get_all_orders_from_database,
    update_order_status,
    save_feedback_to_database,
    get_feedback_analytics,
    get_feedback_rating_distribution
)

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FOODIFY",
    page_icon="🍔",
    layout="wide"
)

# ==========================================
# 2. RESTAURANT DATA
# ==========================================

# Fetch Restaurants from MySQL
db_restaurants = get_all_restaurants()

restaurants = []

for r in db_restaurants:
    restaurants.append({
        "name": r["restaurant_name"],
        "food": r["cuisine"],
        "rating": float(r["rating"]),
        "icon": "🍽️"
    })

# ==========================================
# 3. FOOD MENU
# ==========================================
# Fetch Food Items from MySQL
db_food_items = get_all_food_items()

food_menu = {}

for food in db_food_items:

    restaurant = food["restaurant_name"]
    category = food["category"]

    if category == "Pizza":
        icon = "🍕"
    elif category == "Burger":
        icon = "🍔"
    elif category == "Biryani":
        icon = "🍛"
    elif category == "Chinese":
        icon = "🍜"
    elif category == "Sandwich":
        icon = "🥪"
    elif category == "Chicken":
        icon = "🍗"
    elif category == "Dessert":
        icon = "🍰"
    elif category == "Healthy":
        icon = "🥗"
    elif category == "Mexican":
        icon = "🌮"
    elif category == "South Indian":
        icon = "🥞"
    else:
        icon = "🍽️"

    if restaurant not in food_menu:
        food_menu[restaurant] = []

    food_menu[restaurant].append({
        "item": food["food_name"],
        "price": float(food["price"]),
        "category": category,
        "icon": icon
    })

# ==========================================
# 4. COMBO OFFERS
# ==========================================

combos = [
    {"item": "Burger + Cold Drink Combo", "price": 149, "restaurant": "FOODIFY Combos", "icon": "🍔"},
    {"item": "Pizza + Garlic Bread Combo", "price": 249, "restaurant": "FOODIFY Combos", "icon": "🍕"},
    {"item": "Biryani + Dessert Combo", "price": 229, "restaurant": "FOODIFY Combos", "icon": "🍛"}
]

# ==========================================
# 5. SESSION STATE
# ==========================================

defaults = {
    "cart": [],
    "orders": [],
    "selected_restaurant": None,
    "coupon_applied": False,
    "customer_name": "",
    "customer_address": "",
    "feedback": [],
    "logged_in": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# 6. HELPER FUNCTIONS
# ==========================================

def add_to_cart(food, restaurant_name):

    existing_item = next(
        (
            item for item in st.session_state.cart
            if item["item"] == food["item"]
            and item["restaurant"] == restaurant_name
        ),
        None
    )

    if existing_item:
        existing_item["quantity"] += 1

    else:
        st.session_state.cart.append({
            "item": food["item"],
            "price": food["price"],
            "restaurant": restaurant_name,
            "quantity": 1,
            "icon": food.get("icon", "🍽️")
        })


# ==========================================
# 7. SIDEBAR
# ==========================================

st.sidebar.title("🍔 FOODIFY")

st.sidebar.write("Your Favourite Food Delivery App")

menu = st.sidebar.selectbox(
    "Choose an Option",
    [
        "Home",
        "Restaurants",
        "Search Food",
        "Offers & Combos",
        "My Cart 🛒",
        "My Orders",
        "My Profile",
        "Feedback",
        "Feedback Analytics",
        "About Us"
    ]
)

st.sidebar.divider()

st.sidebar.metric(
    "Cart Items",
    sum(item["quantity"] for item in st.session_state.cart)
)

# ==========================================
# 8. HOME PAGE
# ==========================================

if menu == "Home":

    st.title("🍔 FOODIFY")
    st.subheader("Your Favourite Food, Delivered Fresh!")

    st.write("Discover delicious food from your favourite restaurants.")

    st.divider()

    st.header("🍽️ Explore Food Categories")

    categories = [
        "All Food", "Pizza", "Burger", "Biryani",
        "Chinese", "Sandwich", "South Indian",
        "Dessert", "Healthy"
    ]

    selected_category = st.selectbox(
        "Select Category",
        categories
    )

    all_foods = get_all_food_items()

    if selected_category == "All Food":
        filtered_foods = all_foods
    else:
        filtered_foods = [
            food for food in all_foods
            if food["category"] == selected_category
        ]

    cols = st.columns(3)

    for i, food in enumerate(filtered_foods):

        with cols[i % 3]:

            with st.container(border=True):

                st.subheader(
                    food.get("icon", "🍽️") + " " + food["item"]
                )

                st.write(food["restaurant"])
                st.write("Price: ₹", food["price"])

                st.button(
                    "Add +",
                    key="home_" + str(food["food_id"]),
                    on_click=add_to_cart,
                    args=(food, food["restaurant"])
                )

    st.divider()

    st.header("🔥 Popular Restaurants")

    cols = st.columns(3)

    for i, restaurant in enumerate(restaurants):

        with cols[i % 3]:

            with st.container(border=True):

                st.subheader(
                    restaurant["icon"] + " " + restaurant["name"]
                )

                st.write(restaurant["food"])
                st.write("⭐", restaurant["rating"])

    st.divider()

    st.header("💰 Budget Friendly Food")

    budget_options = [
        ("Under ₹99", 99),
        ("Under ₹199", 199),
        ("Under ₹299", 299)
    ]

    for title, limit in budget_options:

        st.subheader(title)

        budget_foods = [
            food for food in all_foods
            if food["price"] < limit
        ]

        cols = st.columns(3)

        for i, food in enumerate(budget_foods):

            with cols[i % 3]:

                st.write(food["icon"], food["item"])
                st.write("₹", food["price"])


# ==========================================
# 9. RESTAURANTS PAGE
# ==========================================

elif menu == "Restaurants":

    st.title("🍽️ Explore Restaurants")

    search_restaurant = st.text_input(
        "🔍 Search Restaurant"
    )

    min_rating = st.selectbox(
        "Minimum Rating",
        ["All", "4.0+", "4.5+"]
    )

    filtered_restaurants = restaurants

    if search_restaurant:

        filtered_restaurants = [
            r for r in filtered_restaurants
            if search_restaurant.lower() in r["name"].lower()
            or search_restaurant.lower() in r["food"].lower()
        ]

    if min_rating == "4.0+":

        filtered_restaurants = [
            r for r in filtered_restaurants
            if r["rating"] >= 4.0
        ]

    elif min_rating == "4.5+":

        filtered_restaurants = [
            r for r in filtered_restaurants
            if r["rating"] >= 4.5
        ]

    cols = st.columns(3)

    for i, restaurant in enumerate(filtered_restaurants):

        with cols[i % 3]:

            with st.container(border=True):

                st.subheader(
                    restaurant["icon"] + " " + restaurant["name"]
                )

                st.write(restaurant["food"])
                st.write("⭐", restaurant["rating"])

                if st.button(
                    "View Menu",
                    key="view_" + restaurant["name"]
                ):

                    st.session_state.selected_restaurant = restaurant["name"]

    selected = st.session_state.selected_restaurant

    if selected:

        st.divider()
        st.header("🍴 " + selected + " Menu")

        for food in food_menu[selected]:

            col1, col2 = st.columns([3, 1])

            with col1:

                st.write(food["icon"], food["item"])
                st.write("₹", food["price"])

            with col2:

                st.button(
                    "Add +",
                    key="restaurant_" + food["item"],
                    on_click=add_to_cart,
                    args=(food, selected)
                )

# ==========================================
# 10. SEARCH FOOD PAGE
# ==========================================

elif menu == "Search Food":

    st.title("🔍 Search Your Favourite Food")

    all_foods = get_all_food_items()

    search_text = st.text_input(
        "Search Food",
        placeholder="Enter food name..."
    )

    category_filter = st.selectbox(
        "Food Category",
        ["All"] + sorted(set(food["category"] for food in all_foods))
    )

    max_price = st.slider(
        "Maximum Price",
        min_value=50,
        max_value=500,
        value=500,
        step=10
    )



elif menu == "Search Food":

    st.title("🔍 Search Your Favourite Food")

    search_text = st.text_input("Enter Food Name")

    category_filter = st.selectbox(
        "Select Category",
        ["All", "Pizza", "Burger", "Biryani", "Chinese",
         "Sandwich", "South Indian", "Dessert", "Healthy"]
    )

    max_price = st.slider(
        "Maximum Price",
        min_value=50,
        max_value=1000,
        value=1000
    )

    all_foods = get_all_food_items()

    filtered = all_foods

    if search_text:
        filtered = [
            food for food in filtered
            if search_text.lower() in food["item"].lower()
        ]

    if category_filter != "All":
        filtered = [
            food for food in filtered
            if food["category"] == category_filter
        ]

    filtered = [
        food for food in filtered
        if food["price"] <= max_price
    ]

    if filtered:

        cols = st.columns(3)

        for i, food in enumerate(filtered):

            with cols[i % 3]:

                with st.container(border=True):

                    st.subheader(food["icon"] + " " + food["item"])
                    st.write(food["restaurant"])
                    st.write("₹", food["price"])

                    st.button(
                        "Add to Cart",
                        key="search_" + str(food["food_id"]),
                        on_click=add_to_cart,
                        args=(food, food["restaurant"])
                    )

    else:
        st.warning("No food found. Try another search.")

# ==========================================
# 11. OFFERS AND COMBOS
# ==========================================
elif menu == "Offers & Combos":

    st.title("🎉 Offers & Combo Deals")

    st.subheader("Special Combo Offers")

    cols = st.columns(3)

    for i, combo in enumerate(combos):

        with cols[i % 3]:

            with st.container(border=True):

                st.subheader(combo["icon"])
                st.write(combo["item"])
                st.write("Special Price: ₹", combo["price"])

                st.button(
                    "Add Combo +",
                    key="combo_" + combo["item"],
                    on_click=add_to_cart,
                    args=(combo, combo["restaurant"])
                )

    st.divider()

    st.subheader("🎟️ Special Coupon")

    st.info("Use FOOD10 to get 10% off on your food subtotal.")
# ==========================================
# 12. MY CART PAGE
# ==========================================


elif menu == "My Cart 🛒":

    st.title("🛒 My Cart")

    if not st.session_state.cart:

        st.info("Your cart is empty!")

    else:

        subtotal = 0.0

        for i, item in enumerate(st.session_state.cart):

            st.divider()

            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

            with col1:

                st.write(item["icon"], item["item"])
                st.write(item["restaurant"])
                st.write("Price: ₹", item["price"])

            with col2:

                st.write("Quantity")

                if st.button("−", key="minus_" + str(i)):

                    item["quantity"] -= 1

                    if item["quantity"] <= 0:
                        st.session_state.cart.pop(i)

                    st.rerun()

            with col3:

                st.write(item["quantity"])

                if st.button("+", key="plus_" + str(i)):

                    item["quantity"] += 1
                    st.rerun()

            with col4:

                if st.button("Remove", key="remove_" + str(i)):

                    st.session_state.cart.pop(i)
                    st.rerun()

            item_total = float(item["price"]) * item["quantity"]
            subtotal += item_total

            st.write("Item Total: ₹", item_total)

        st.divider()

        st.header("🧾 Bill Details")

        delivery_charge = 30 if subtotal < 500 else 0
        packaging_charge = 10

        st.write("Subtotal: ₹", subtotal)

        # COUPON
        coupon = st.text_input(
            "Enter Coupon Code",
            placeholder="FOOD10"
        )

        discount = 0

        if st.button("Apply Coupon"):

            if coupon.strip().upper() == "FOOD10":

                st.session_state.coupon_applied = True
                st.success("10% Discount Applied!")

            else:

                st.session_state.coupon_applied = False
                st.error("Invalid Coupon Code!")

        if st.session_state.coupon_applied:
            discount = subtotal * 0.10

        taxable_amount = subtotal - discount + packaging_charge
        gst = taxable_amount * 0.05

        final_total = (
            subtotal
            - discount
            + delivery_charge
            + packaging_charge
            + gst
        )

        st.write("Discount: ₹", round(discount, 2))
        st.write("Delivery Charge: ₹", delivery_charge)
        st.write("Packaging Charge: ₹", packaging_charge)
        st.write("GST (5%): ₹", round(gst, 2))

        st.divider()

        st.subheader("Final Amount: ₹" + str(round(final_total, 2)))

        # CHECKOUT

        st.header("Checkout")

        customer_name = st.text_input("Customer Name")
        customer_email = st.text_input("Email")
        customer_address = st.text_area("Delivery Address")

        payment_method = st.selectbox(
            "Payment Method",
            ["Cash on Delivery", "UPI (Demo)", "Card Payment (Demo)"]
        )

        if st.button("Place Order"):

            if not customer_name.strip() or not customer_address.strip():
                st.warning("Please enter your name and address.")

            elif not customer_email.strip() or "@" not in customer_email:
                st.warning("Please enter a valid email address.")

            elif not st.session_state.cart:
                st.warning("Your cart is empty.")

            else:
                success, result = save_order_to_database(
                    customer_name,
                    customer_email,
                    customer_address,
                    st.session_state.cart,
                    final_total,
                    payment_method
                )

                if success:
                    order = {
                        "order_id": result,
                        "customer": customer_name,
                        "address": customer_address,
                        "items": [item.copy() for item in st.session_state.cart],
                        "subtotal": subtotal,
                        "discount": discount,
                        "delivery": delivery_charge,
                        "packaging": packaging_charge,
                        "gst": gst,
                        "total": final_total,
                        "payment": payment_method,
                        "status": "Order Placed",
                        "rating": None,
                        "feedback": ""
                    }

                    st.session_state.orders.append(order)
                    st.session_state.customer_name = customer_name
                    st.session_state.customer_address = customer_address
                    st.session_state.cart = []
                    st.session_state.coupon_applied = False

                    st.success("🎉 Your Order Has Been Placed!")
                    st.balloons()
                    st.info("Your order has been saved to MySQL Database!")

                else:
                    st.error("Order could not be saved: " + str(result))


# ==========================================
# 13. MY ORDERS AND TRACKING
# ==========================================


elif menu == "My Orders":

    st.title("📦 My Orders & Tracking")

    database_orders = get_all_orders_from_database()

    if not database_orders:

        st.info("You have not placed any orders yet.")

    else:

        statuses = [
            "Placed",
            "Confirmed",
            "Preparing",
            "Out for Delivery",
            "Delivered"
        ]

        for order in database_orders:

            with st.container(border=True):

                st.subheader("Order #" + str(order["order_id"]))

                st.write("Customer:", order["customer"])
                st.write("Email:", order["email"])
                st.write("Address:", order["address"])
                st.write("Payment:", order["payment"] or "Not Available")

                st.write("Status:", order["status"])
                st.write("Ordered Items:")

                for item in order["items"]:

                    st.write(
                        item["item"],
                        "x",
                        item["quantity"],
                        "₹",
                        round(
                            float(item["price"]) * item["quantity"],
                            2
                        )
                    )

                st.write(
                    "Total: ₹",
                    round(float(order["total"]), 2)
                )

                if order["status"] not in ["Delivered", "Cancelled"]:

                    new_status = st.selectbox(
                        "Update Order Status",
                        statuses,
                        index=statuses.index(order["status"])
                        if order["status"] in statuses else 0,
                        key="status_" + str(order["order_id"])
                    )

                    if st.button(
                        "Update Tracking",
                        key="track_" + str(order["order_id"])
                    ):

                        success = update_order_status(
                            order["order_id"],
                            new_status
                        )

                        if success:
                            st.success("Order Status Updated Successfully!")
                            st.rerun()
                        else:
                            st.error("Status could not be updated.")

                    if st.button(
                        "Cancel Order",
                        key="cancel_" + str(order["order_id"])
                    ):

                        success = update_order_status(
                            order["order_id"],
                            "Cancelled"
                        )

                        if success:
                            st.warning("Order Cancelled Successfully!")
                            st.rerun()
                        else:
                            st.error("Order could not be cancelled.")

                elif order["status"] == "Cancelled":

                    st.error("This order has been cancelled.")

                else:

                    st.success("This order has been delivered.")


# ==========================================
# 14. MY PROFILE
# ==========================================


elif menu == "My Profile":

    st.title("👤 My Profile")

    st.subheader("Customer Details")

    name = st.text_input(
        "Your Name",
        value=st.session_state.customer_name
    )

    address = st.text_area(
        "Your Address",
        value=st.session_state.customer_address
    )

    if st.button("Save Profile"):

        if name.strip():

            st.session_state.customer_name = name
            st.session_state.customer_address = address
            st.session_state.logged_in = True

            st.success("Profile Saved Successfully!")

        else:
            st.warning("Please enter your name.")

    st.divider()

    st.write("Total Orders:", len(st.session_state.orders))

    st.write(
        "Cart Items:",
        sum(item["quantity"] for item in st.session_state.cart)
    )


# ==========================================
# 15. CUSTOMER FEEDBACK
# ==========================================

elif menu == "Feedback":

    st.title("⭐ Customer Feedback")

    database_orders = get_all_orders_from_database()

    delivered_orders = [
        order for order in database_orders
        if order["status"] == "Delivered"
    ]

    if not delivered_orders:

        st.info("Feedback is available after an order is marked Delivered.")

    else:

        order_options = {
            "Order #" + str(order["order_id"]): order
            for order in delivered_orders
        }

        selected_order_name = st.selectbox(
            "Select Delivered Order",
            list(order_options.keys())
        )

        selected_order = order_options[selected_order_name]

        rating = st.slider(
            "Rate Your Experience",
            min_value=1,
            max_value=5,
            value=5
        )

        comment = st.text_area(
            "Write Your Feedback"
        )

        if st.button("Submit Feedback"):

            success, message = save_feedback_to_database(
                selected_order["order_id"],
                rating,
                comment
            )

            if success:
                st.success("Thank you! Feedback saved successfully!")
                st.balloons()

            else:
                st.error(message)


# ==========================================
# 16. FEEDBACK ANALYTICS
# ==========================================

elif menu == "Feedback Analytics":

    st.title("📊 Customer Feedback Analytics")

    feedback_data = get_feedback_analytics()

    if feedback_data is not None:

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Feedback",
                feedback_data["total_feedback"] or 0
            )

        with col2:
            avg_rating = feedback_data["average_rating"]

            st.metric(
                "Average Rating ⭐",
                avg_rating if avg_rating is not None else 0
            )

        col3, col4 = st.columns(2)

        with col3:
            st.metric(
                "5 Star Ratings ⭐",
                feedback_data["five_star"] or 0
            )

        with col4:
            st.metric(
                "Low Ratings",
                feedback_data["low_ratings"] or 0
            )

        st.subheader("⭐ Rating Distribution")

        rating_data = get_feedback_rating_distribution()

        if rating_data:

            rating_df = pd.DataFrame(rating_data)

            rating_df["rating"] = (
                rating_df["rating"].astype(str) + " Star"
            )

            st.bar_chart(
                rating_df,
                x="rating",
                y="total"
            )

        else:
            st.info("No rating data available yet.")

    else:
        st.warning("Unable to load feedback analytics.")


# ==========================================
# 17. ABOUT US
# ==========================================

elif menu == "About Us":

    st.title("ℹ️ About FOODIFY")

    st.write(
        "FOODIFY is an AI-powered food delivery platform "
        "designed to make food ordering easy and convenient."
    )

    st.subheader("Our Features")

    st.write("🍕 Explore Restaurants")
    st.write("🔍 Search and Filter Food")
    st.write("🎉 Special Offers and Combos")
    st.write("🛒 Shopping Cart")
    st.write("🧾 Automatic Billing")
    st.write("🎟️ Discount Coupons")
    st.write("💳 Demo Checkout")
    st.write("📦 Order Tracking")
    st.write("⭐ Customer Feedback")
    st.write("👤 Customer Profile")

    st.divider()

    st.write("FOODIFY - Your Food, Your Choice!")
