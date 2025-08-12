# 🛒 Walmart Retail Sales EDA

## 📌 Project Overview
This project performs **Exploratory Data Analysis (EDA)** on the Walmart Retail Sales dataset to uncover trends, patterns, and factors that affect sales across different stores.  
The analysis includes **data cleaning, visualization, and statistical insights** to help understand sales performance over time.

---

## 📂 Dataset
**Dataset Name:** Walmart_Store_sales.csv  
**Source:** [Plotly Datasets - Walmart Store Sales](https://raw.githubusercontent.com/plotly/datasets/master/Walmart_Store_sales.csv)  

**Columns:**
- `Store` – Store number
- `Date` – Date of sales record
- `Weekly_Sales` – Sales amount for the week
- `Holiday_Flag` – Whether the week contains a public holiday
- `Temperature` – Average temperature in the region
- `Fuel_Price` – Fuel price in the region
- `CPI` – Consumer Price Index
- `Unemployment` – Unemployment rate

---

## 📊 Analysis Steps
1. **Data Loading & Inspection**
   - Load CSV file into Pandas DataFrame
   - Check missing values and data types
2. **Data Cleaning**
   - Handle missing values
   - Convert date columns to datetime format
3. **Exploratory Data Analysis**
   - Summary statistics
   - Sales trends over time
   - Impact of holidays on sales
   - Correlation between economic factors and sales
4. **Visualizations**
   - Line charts for sales trends
   - Bar plots for store comparisons
   - Heatmaps for correlations

---

## 📸 Sample Visualizations
- **Weekly Sales Over Time**
- **Sales Comparison by Store**
- **Holiday vs Non-Holiday Sales**
- **Correlation Heatmap**

---

## 🛠️ Technologies Used
- **Python** (Pandas, NumPy, Matplotlib, Seaborn)
- **Jupyter Notebook**

---

## 🚀 How to Run
1. **Clone the repository**  
   ```bash
   git clone https://github.com/<your-username>/walmart-retail-sales-eda.git
   cd walmart-retail-sales-eda
