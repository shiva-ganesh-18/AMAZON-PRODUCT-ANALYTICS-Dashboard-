# 🛒 Amazon Product Analytics Dashboard

An interactive **Amazon Product Analytics Dashboard** built using Python, Pandas, Plotly, and Streamlit. This project analyzes Amazon product data to understand product categories, pricing, discounts, ratings, reviews, and savings through interactive visualizations.

## 📌 Project Overview

The project starts with raw Amazon product data and performs data cleaning and analysis to generate meaningful insights. The cleaned dataset is then connected to an interactive Streamlit dashboard.

The dashboard provides KPI cards, category analysis, product performance analysis, and multiple interactive charts that make the data easier to understand.

## 🎯 Objectives

* Analyze Amazon product data
* Understand product distribution across categories
* Analyze product pricing and discounts
* Study ratings and customer reviews
* Compare category-level performance
* Identify pricing and rating patterns
* Build an interactive data visualization dashboard

## 📊 Dashboard KPIs

The dashboard displays the following key performance indicators:

* 🛍️ **Total Products**
* ⭐ **Average Rating**
* 🏷️ **Average Discount**
* 💰 **Average Price**
* 💬 **Total Reviews**
* 💵 **Average Saving**

## 📈 Dashboard Visualizations

The dashboard includes:

### 📦 Category Insights

* Product Distribution by Category using a **Treemap**
* Price, Rating & Reviews using a **Bubble Chart**

### 📊 Product Performance

* Price Distribution by Category using a **Box Plot**
* Rating Distribution by Category using a **Violin Plot**

### 🌐 Category Analysis

* Category Hierarchy using a **Sunburst Chart**
* Category Performance using a **Radar Chart**

## 🔎 Interactive Features

Users can select a product category using the sidebar filter. The dashboard dynamically updates the KPIs and visualizations based on the selected category.

The radar chart also allows users to select a category and compare its rating, discount, and review performance.

## 🗂️ Dataset

The project contains two datasets:

### `Amazon_Raw_Data.csv`

Original Amazon product dataset used as the source data for analysis and cleaning.

### `amazon_cleaned.csv`

Cleaned and processed dataset used by the Streamlit dashboard.

The dataset contains information such as:

* Product ID
* Product Category
* Product Price
* Discounted Price
* Discount Percentage
* Product Rating
* Rating Count
* Category Levels
* Price Saving

## 🛠️ Technologies Used

| Technology    | Purpose                      |
| ------------- | ---------------------------- |
| **Python**    | Programming and analysis     |
| **Pandas**    | Data cleaning and processing |
| **Plotly**    | Interactive visualizations   |
| **Streamlit** | Dashboard development        |
| **CSV**       | Dataset storage              |

## 📁 Project Structure

```text
AMAZON-PRODUCT-ANALYTICS-Dashboard/
│
├── .gitignore
├── LICENSE
├── README.md
├── dashboard.py
├── requirements.txt
│
├── Amazon_Raw_Data.csv
├── amazon_cleaned.csv
│
├── demo/
│   └── Amazon_Dashboard (1).mp4
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/shiva-ganesh-18/AMAZON-PRODUCT-ANALYTICS-Dashboard-.git
```

### 2. Open the project folder

```bash
cd AMAZON-PRODUCT-ANALYTICS-Dashboard-
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit dashboard

```bash
streamlit run dashboard.py
```

The dashboard will open in your browser.

## 🎥 Dashboard Demo

A demonstration video of the interactive dashboard is included in the `demo` folder.

**Demo:** `demo/Amazon_Dashboard (1).mp4`

The video demonstrates the dashboard interface, filters, KPI cards, and interactive visualizations.

## 💡 Key Insights

This dashboard can help identify:

* Which product categories contain the most products
* Differences in average product prices
* Category-level discount patterns
* Rating distribution across categories
* Customer review activity
* Relationship between price, rating, and reviews
* Average savings offered across products

## 🔮 Future Enhancements

* Add sales and revenue analysis
* Add time-based trend analysis
* Add advanced product segmentation
* Add machine learning-based recommendations
* Add predictive price analysis
* Add additional dashboard filters
* Deploy the Streamlit dashboard online
* Add automated data updates

## 👨‍💻 Project Purpose

This project was developed as a **Data Analytics portfolio project** to demonstrate practical skills in data cleaning, exploratory data analysis, data visualization, Python programming, and interactive dashboard development.

## 📜 License

This project is licensed under the **MIT License**.
