# 🍔 FOODIFY
### AI-Powered Food Delivery and Data Analytics Platform

## 📌 Project Overview
FOODIFY is a Python-based food delivery and data analytics platform developed using Streamlit and MySQL. It allows users to explore restaurants, browse food items, add products to a cart, apply discount coupons, place orders, track order status, and submit feedback.

The project also includes customer feedback analytics to understand customer satisfaction and rating patterns.

## ✨ Key Features

- **Food Browsing:** Explore food items and restaurants.
- **Search & Filter:** Find food items easily.
- **Budget Offers:** Discover affordable food options and combo deals.
- **Shopping Cart:** Add items, update quantities, and calculate bills.
- **Coupon System:** Apply discount coupons.
- **Checkout:** Place orders using available payment options.
- **Order Tracking:** View order history and order status.
- **Customer Feedback:** Submit ratings and comments.
- **Feedback Analytics:** Analyze customer ratings and feedback.
- **MySQL Integration:** Store customers, restaurants, food items, orders, payments, and feedback.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Streamlit | Web Application |
| MySQL | Database Management |
| Pandas | Data Handling |
| Matplotlib | Data Visualization |
| Git & GitHub | Version Control |

## 🗄️ Database Tables

- customers
- restaurants
- food_items
- orders
- order_items
- payments
- coupons
- feedback

## 📁 Project Structure

```text
FOODIFY/
│
├── main.py
├── main_backup.py
├── database.py
├── db_operations.py
├── test_database.py
├── test_restaurants.py
├── test_update.py
├── README.md
├── .gitignore
└── src/
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/janhavi023/FOODIFY.git
cd FOODIFY
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install streamlit pandas numpy matplotlib seaborn scikit-learn sqlalchemy pymysql mysql-connector-python python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=foodify_db
```

### 6. Create the MySQL Database

Create the `foodify_db` database and configure the required tables using the project's SQL setup.

### 7. Run the Application

```bash
streamlit run main.py
```

## 🚀 Future Enhancements

- AI-based food recommendations.
- Customer segmentation.
- Sales prediction.
- Popular food item prediction.
- Advanced business analytics dashboards.
- Integration with real payment gateways.

## 👩‍💻 Author

**Janhavi Wankhade**

GitHub: [janhavi023](https://github.com/janhavi023)

---

⭐ If you find this project interesting, feel free to explore the repository!
