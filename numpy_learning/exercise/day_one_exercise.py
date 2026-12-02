print("Create a sales dataset using NumPy with 30 days of sales values.")

import numpy as np

# Generate random daily sales between ₹1,000 and ₹10,000
np.random.seed(42)

sales = np.random.randint(1000, 10001, size=30)

# Create day numbers
days = np.arange(1, 31)

# Display dataset
print("Day\tSales (₹)")
print("-------------------")

for day, sale in zip(days, sales):
    print(f"{day}\t{sale}")

print("\nSales Statistics")
print("-------------------")

print("Total Sales:", np.sum(sales))
print("Average Daily Sales:", np.mean(sales))
print("Highest Sales:", np.max(sales))
print("Lowest Sales:", np.min(sales))
print("Median Sales:", np.median(sales))
print("Standard Deviation:", np.std(sales))

best_day = np.argmax(sales) + 1
worst_day = np.argmin(sales) + 1

print("Best Sales Day:", best_day)
print("Best Sales Amount:", sales[best_day - 1])

print("Worst Sales Day:", worst_day)
print("Worst Sales Amount:", sales[worst_day - 1])

# Count days with sales above ₹5,000
high_sales_days = np.sum(sales > 5000)

# Count days with sales below ₹3,000
low_sales_days = np.sum(sales < 3000)

print("Days with sales above ₹5,000:", high_sales_days)
print("Days with sales below ₹3,000:", low_sales_days)

# Generate sales data for 90 days.Calculate weekly sales totals.Identify the best-performing week.Calculate the average sales for each week.Identify days when sales exceeded the monthly average.
