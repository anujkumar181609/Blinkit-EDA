# 📦 Blinkit Dataset – Exploratory Data Analysis (EDA)

This project performs an in-depth Exploratory Data Analysis (EDA) of a **Blinkit grocery dataset**, uncovering insights about product categories, pricing, customer ratings, delivery patterns, and brand performance.

---

## 🧭 Project Overview

The goal of this project is to analyze Blinkit's product-level data and understand:

- Product distribution across categories  
- Top brands and best-selling segments  
- Pricing and discount behavior  
- Delivery time patterns  
- Organic vs non-organic product distribution  
- Rating trends  
- Most reviewed products  
- Delivery performance (On-time vs Delayed)

This analysis is helpful for **e-commerce analytics, operations teams, and business intelligence**.

---

## 📁 Dataset Features

The dataset contains fields such as:

- `product_id`, `product_name`, `category`, `brand`
- `price`, `discount_pct`, `final_price`
- `rating`, `num_reviews`
- `delivery_time_min`, `delivery_status`
- `city`, `seller`
- `stock`, `sold_quantity`
- `profit_margin_pct`
- `is_organic`, `packaging_type`
- `date_added`, `expiry_date`
- `offer_type`, `demand_index`

---

## 📊 Visualizations Included

### ✔ Product Category Distribution  
Bar graph showing number of products in each category.

### ✔ Top 10 Brands  
Most frequent brands on Blinkit.

### ✔ Price Distribution  
Histogram showing product price variation.

### ✔ Average Delivery Time by Category  
Category-wise delivery efficiency plot.

### ✔ Ratings Distribution  
Histogram of overall product ratings.

### ✔ Discount % vs Final Price  
Scatter plot showing how discount impacts prices.

### ✔ Organic vs Non-Organic  
Pie chart showing distribution of organic products.

### ✔ Top 10 Most Reviewed Products  
Bar chart of items with highest number of reviews.

### ✔ Delivery Status  
Pie chart of on-time vs delayed deliveries.

All graphs are saved as **high-quality PNG files** (`dpi=300`).

---

## 🛠 Technologies Used

- **Python**
- **Pandas**
- **Matplotlib**
- (Optional) Seaborn (if extended)

---

## 🧼 Data Cleaning Steps

- Removed rows with missing values across essential attributes  
- Verified numeric fields  
- Sorted values for ranking and visualization  
- Formatted categories and labels for readability  

---

## 📁 Project Structure

📦 Blinkit_EDA
├── blinkit_dataset.csv
├── analysis.ipynb / analysis.py
├── Product Distribution by Category.png
├── Top 10 Brands on Blinkit.png
├── Price Distribution.png
├── Average Delivery Time by Category.png
├── Product Ratings Distribution.png
├── Discount Percentage vs Final Price.png
├── Organic vs Non-Organic Products.png
├── Top 10 Most Reviewed Products.png
├── Delivery Status.png
└── README.md

## ⭐ Conclusion

This project provides comprehensive insights into Blinkit’s product ecosystem, covering delivery patterns, pricing, ratings, and brand trends. It is a strong analytics foundation for anyone exploring **e-commerce data, retail analytics, or supply-chain insights**.

---
