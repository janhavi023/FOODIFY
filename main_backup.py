
import streamlit as st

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

restaurants = [
    {"name": "Pizza Palace", "food": "Pizza & Italian", "rating": 4.5, "icon": "🍕"},
    {"name": "Burger House", "food": "Burgers & Fast Food", "rating": 4.3, "icon": "🍔"},
    {"name": "Indian Kitchen", "food": "Biryani & Thali", "rating": 4.7, "icon": "🍛"},
    {"name": "Chinese Wok", "food": "Noodles & Chinese", "rating": 4.4, "icon": "🍜"},
    {"name": "Cafe Delight", "food": "Sandwich & Snacks", "rating": 4.2, "icon": "🥪"},
    {"name": "Spicy Treats", "food": "Chicken & Starters", "rating": 4.6, "icon": "🍗"},
    {"name": "Sweet Corner", "food": "Desserts & Cakes", "rating": 4.8, "icon": "🍰"},
    {"name": "Healthy Bites", "food": "Healthy Food", "rating": 4.4, "icon": "🥗"},
    {"name": "Mexican Hub", "food": "Mexican & Wraps", "rating": 4.3, "icon": "🌮"},
    {"name": "South Spice", "food": "South Indian", "rating": 4.6, "icon": "🍱"}
]

# ==========================================
# 3. FOOD MENU
# ==========================================

food_menu = {
    "Pizza Palace": [
        {"item": "Margherita Pizza", "price": 149, "category": "Pizza", "icon": "🍕"},
        {"item": "Farmhouse Pizza", "price": 249, "category": "Pizza", "icon": "🍕"},
        {"item": "Cheese Burst Pizza", "price": 299, "category": "Pizza", "icon": "🍕"}
    ],
    "Burger House": [
        {"item": "Veg Burger", "price": 79, "category": "Burger", "icon": "🍔"},
        {"item": "Cheese Burger", "price": 129, "category": "Burger", "icon": "🍔"},
        {"item": "Crispy Chicken Burger", "price": 179, "category": "Burger", "icon": "🍔"}
    ],
    "Indian Kitchen": [
        {"item": "Veg Biryani", "price": 149, "category": "Biryani", "icon": "🍛"},
        {"item": "Chicken Biryani", "price": 199, "category": "Biryani", "icon": "🍗"},
        {"item": "Paneer Thali", "price": 179, "category": "Indian", "icon": "🍱"}
    ],
    "Chinese Wok": [
        {"item": "Veg Noodles", "price": 119, "category": "Chinese", "icon": "🍜"},
        {"item": "Manchurian", "price": 149, "category": "Chinese", "icon": "🥡"},
        {"item": "Fried Rice", "price": 139, "category": "Chinese", "icon": "🍚"}
    ],
    "Cafe Delight": [
        {"item": "Veg Sandwich", "price": 79, "category": "Sandwich", "icon": "🥪"},
        {"item": "Cheese Sandwich", "price": 119, "category": "Sandwich", "icon": "🥪"},
        {"item": "Cold Coffee", "price": 99, "category": "Drinks", "icon": "🥤"}
    ],
    "Spicy Treats": [
        {"item": "Chicken Wings", "price": 179, "category": "Chicken", "icon": "🍗"},
        {"item": "Chicken Tikka", "price": 229, "category": "Chicken", "icon": "🍢"},
        {"item": "Chicken Lollipop", "price": 199, "category": "Chicken", "icon": "🍗"}
    ],
    "Sweet Corner": [
        {"item": "Chocolate Cake", "price": 99, "category": "Dessert", "icon": "🍰"},
        {"item": "Brownie", "price": 79, "category": "Dessert", "icon": "🍫"},
        {"item": "Ice Cream", "price": 59, "category": "Dessert", "icon": "🍨"}
    ],
    "Healthy Bites": [
        {"item": "Fruit Salad", "price": 99, "category": "Healthy", "icon": "🍓"},
        {"item": "Veg Salad", "price": 129, "category": "Healthy", "icon": "🥗"},
        {"item": "Healthy Sandwich", "price": 149, "category": "Sandwich", "icon": "🥪"}
    ],
    "Mexican Hub": [
        {"item": "Veg Tacos", "price": 129, "category": "Mexican", "icon": "🌮"},
        {"item": "Paneer Wrap", "price": 149, "category": "Mexican", "icon": "🌯"},
        {"item": "Burrito Bowl", "price": 199, "category": "Mexican", "icon": "🥙"}
    ],
    "South Spice": [
        {"item": "Masala Dosa", "price": 89, "category": "South Indian", "icon": "🥞"},
        {"item": "Idli Sambar", "price": 59, "category": "South Indian", "icon": "🍚"},
        {"item": "Medu Vada", "price": 69, "category": "South Indian", "icon": "🍩"}
    ]
}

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


def get_all_foods():

    all_foods = []

    for restaurant_name, foods in food_menu.items():

        for food in foods:

            all_foods.append({
                **food,
                "restaurant": restaurant_name
            })

    return all_foods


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

    all_foods = get_all_foods()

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

                st.subheader(food["icon"] + " " + food["item"])
                st.write(food["restaurant"])
                st.write("Price: ₹", food["price"])

                if st.button("Add +", key="home_" + food["item"]):

                    add_to_cart(food, food["restaurant"])
                    st.success("Added to cart!")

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
            r for r in filtered_restaurants if r["rating"] >= 4.0
        ]

    elif min_rating == "4.5+":
        filtered_restaurants = [
            r for r in filtered_restaurants if r["rating"] >= 4.5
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

                if st.button(
                    "Add +",
                    key="restaurant_add_" + food["item"]
                ):

                    add_to_cart(food, selected)
                    st.success("Added to cart!")

# ==========================================
# 10. SEARCH FOOD PAGE
# ==========================================

elif menu == "Search Food":

    st.title("🔍 Search Your Favourite Food")

    all_foods = get_all_foods()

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

                    if st.button(
                        "Add to Cart",
                        key="search_" + food["item"]
                    ):

                        add_to_cart(food, food["restaurant"])
                        st.success("Added to cart!")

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

        with cols[i]:

            with st.container(border=True):

                st.subheader(combo["icon"])
                st.write(combo["item"])
                st.write("Special Price: ₹", combo["price"])

                if st.button(
                    "Add Combo",
                    key="combo_" + str(i)
                ):

                    add_to_cart(combo, combo["restaurant"])
                    st.success("Combo added!")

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

        subtotal = 0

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

            item_total = item["price"] * item["quantity"]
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

        st.header("💳 Checkout")

        customer_name = st.text_input(
            "Customer Name",
            value=st.session_state.customer_name
        )

        customer_address = st.text_area(
            "Delivery Address",
            value=st.session_state.customer_address
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Cash on Delivery",
                "UPI (Demo)",
                "Card Payment (Demo)"
            ]
        )

        if st.button("Place Order"):

            if not customer_name.strip() or not customer_address.strip():

                st.warning("Please enter your name and address.")

            else:

                order = {
                    "order_id": len(st.session_state.orders) + 1,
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

                st.info("Visit My Orders to see your order.")

# ==========================================
# 13. MY ORDERS AND TRACKING
# ==========================================

elif menu == "My Orders":

    st.title("📦 My Orders & Tracking")

    if not st.session_state.orders:

        st.info("You have not placed any orders yet.")

    else:

        statuses = [
            "Order Placed",
            "Preparing",
            "Ready for Pickup",
            "Out for Delivery",
            "Delivered"
        ]

        for order in reversed(st.session_state.orders):

            with st.container(border=True):

                st.subheader("Order #" + str(order["order_id"]))

                st.write("Customer:", order["customer"])
                st.write("Address:", order["address"])
                st.write("Payment:", order["payment"])

                st.write("Status:", order["status"])

                st.write("Ordered Items:")

                for item in order["items"]:

                    st.write(
                        item["item"],
                        "x",
                        item["quantity"],
                        "₹",
                        item["price"] * item["quantity"]
                    )

                st.write("Total: ₹", round(order["total"], 2))

                if order["status"] != "Cancelled":

                    new_status = st.selectbox(
                        "Update Demo Order Status",
                        statuses,
                        index=statuses.index(order["status"])
                        if order["status"] in statuses else 0,
                        key="status_" + str(order["order_id"])
                    )

                    if st.button(
                        "Update Tracking",
                        key="track_" + str(order["order_id"])
                    ):

                        order["status"] = new_status
                        st.rerun()

                    if order["status"] not in ["Delivered", "Cancelled"]:

                        if st.button(
                            "Cancel Order",
                            key="cancel_" + str(order["order_id"])
                        ):

                            order["status"] = "Cancelled"
                            st.warning("Order Cancelled.")
                            st.rerun()

                else:
                    st.error("This order has been cancelled.")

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

    if not st.session_state.orders:

        st.info("Place an order before submitting feedback.")

    else:

        order_options = {
            "Order #" + str(order["order_id"]): order
            for order in st.session_state.orders
            if order["status"] == "Delivered"
        }

        if not order_options:

            st.info("Feedback is available after an order is marked Delivered.")

        else:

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

                selected_order["rating"] = rating
                selected_order["feedback"] = comment

                st.session_state.feedback.append({
                    "order": selected_order_name,
                    "rating": rating,
                    "comment": comment
                })

                st.success("Thank you for your feedback!")

# ==========================================
# 16. ABOUT US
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
