# Food Delivery Cost & Profitability Analysis

## 📌 Overview

This project analyzes the **cost structure and profitability** of a food delivery service by examining both **direct** and **indirect** expenses associated with fulfilling customer orders.
 The goal is to determine **per-order profitability** and provide insights into operational efficiency and revenue generation.

------

## 📂 Dataset Information

- **Entries**: 1,000
- **Columns**: 12
- **Missing Values**: None
- **Key Fields**:
  - **Order Date and Time**
  - **Delivery Date and Time**
  - **Order Value**
  - **Delivery Fee**
  - **Payment Processing Fee**
  - **Discounts and Offers**
  - **Restaurant Commission**

------

## 🔍 Data Preparation Steps

1. **Datetime Conversion**
   - Converted *Order Date and Time* and *Delivery Date and Time* into proper datetime format.
2. **Discount Calculation**
   - Created a **Discount Amount** column by extracting and calculating discounts (percentage or fixed) from *Discounts and Offers*.
   - Added a **Discount Percentage** column to show the rate or fixed discount value directly.
3. **Data Formatting**
   - Ensured all monetary values are in numeric format for accurate calculations.

------

## 📊 Cost & Profitability Analysis

### 1. Costs Considered

- **Delivery Fee** – Expense for delivering the order.
- **Payment Processing Fee** – Transaction handling charges.
- **Discount Amount** – Value of discounts offered to customers.

**Total Cost per Order** = Delivery Fee + Payment Processing Fee + Discount Amount

### 2. Revenue Considered

- Primary source: **Commission Fee from Restaurants** based on order value.

### 3. Profitability Calculation

**Profit per Order** = Revenue – Total Cost

------

## 💡 Key Insights

- Discounts have a **direct negative impact** on per-order profitability.
- Payment processing fees remain relatively **consistent**, while delivery fees vary by order.
- Orders with **high delivery distances** or **large discounts** tend to be less profitable.
- Restaurant commissions are the **main revenue driver** and need to offset operational costs.

------

## ✅ Conclusion

- Controlling **discount strategies** can significantly improve profitability.
- Optimizing delivery operations can reduce costs per order.
- Increasing high-value orders or negotiating **better commission rates** with restaurants can boost margins.

------

## 📌 Recommendations

1. Implement **dynamic discounting** — higher discounts only during low-demand hours.
2. Negotiate **lower delivery costs** or improve route optimization.
3. Incentivize customers to place **higher-value orders** to increase commission revenue.