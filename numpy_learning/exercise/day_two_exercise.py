
import numpy as np

# 1. Initialize configuration
rng = np.random.default_rng(seed=42)

products = np.array([
    "Laptop",
    "Mobile",
    "Tablet",
    "Headphones",
    "Smartwatch"
])

days = np.arange(1, 31)
threshold = 30000

# 2. Generate sales revenue for 5 products across 30 days
sales = rng.integers(1000, 10001, size=(5, 30))

print("Sales Dataset:")
print(sales)
print("Dataset Shape:", sales.shape)

# 3. Calculate total revenue per product
product_revenue = np.sum(sales, axis=1)

print("\nTotal Revenue Per Product:")
print(np.column_stack((products, product_revenue)))

# Calculate each product's contribution percentage to overall revenue
# Calculate overall revenue
total_revenue = np.sum(product_revenue)

# Calculate contribution percentage
contribution = (product_revenue / total_revenue) * 100

# Round to 2 decimal places
contribution = np.round(contribution, 2)

# Combine product names, revenue, and contribution
result = np.column_stack((
    products,
    contribution
))

print("\nEach Product's Contribution Percentage To Overall Revenue:")
print("Product | Contribution (%)")
print(result)

# Get sorted indices in descending order
sorted_indices = np.argsort(product_revenue)[::-1]

# Sort products and revenue using indices
ranked_products = products[sorted_indices]
ranked_revenue = product_revenue[sorted_indices]

# Generate rank numbers
ranks = np.arange(1, len(products) + 1)

# Combine rank, product, and revenue
ranks_result = np.column_stack((
    ranks,
    ranked_products,
    ranked_revenue
))

print("\nRank All Products From Highest To Lowest Revenue:")
print("Rank | Product | Revenue")
print(ranks_result)

# 4. Find the best-performing product
best_index = np.argmax(product_revenue)

print("\nBest Performing Product:")
print("Product:", products[best_index])
print("Revenue:", product_revenue[best_index])

# 5. Find the lowest-performing product
worst_index = np.argmin(product_revenue)

print("\nLowest Performing Product:")
print("Product:", products[worst_index])
print("Revenue:", product_revenue[worst_index])

# 6. Calculate total daily revenue
daily_revenue = np.sum(sales, axis=0)

print("\nTotal Daily Revenue:")
print(np.column_stack((days, daily_revenue)))

# 7. Calculate average daily revenue
average_daily_revenue = np.mean(daily_revenue)

print("\nAverage Daily Revenue:")
print(round(average_daily_revenue, 2))

# 8. Calculate daily average revenue across products
daily_product_average = np.mean(sales, axis=0)

print("\nDaily Average Revenue Across Products:")
print(daily_product_average)

# 9. Filter days when revenue exceeded the threshold
mask = daily_revenue > threshold

filtered_days = days[mask]
filtered_revenue = daily_revenue[mask]

print("\nDays Exceeding Revenue Threshold:")
print(np.column_stack((filtered_days, filtered_revenue)))

# 10. Calculate overall revenue
total_revenue = np.sum(sales)

print("\nOverall Sales Summary:")
print("Total Revenue:", total_revenue)
print("Average Daily Revenue:", round(average_daily_revenue, 2))
print("High Revenue Days:", np.count_nonzero(mask))


highest_revenue = np.max(sales)

# Find flattened index
max_index = np.argmax(sales)

# Convert flattened index into row and column
product_index, day_index = np.unravel_index(
    max_index, sales.shape
)

print("\nHighest Single-Day Revenue Across All Products:")
print("Product:", products[product_index])
print("Day:", days[day_index])
print(f"Highest Revenue: ₹{highest_revenue:,.2f}")

best_day_index = np.argmax(daily_revenue)

print("Best Day:", days[best_day_index])
print("Highest Daily Revenue:", daily_revenue[best_day_index])

revenue_difference = np.diff(daily_revenue)

result = np.column_stack((
    days[1:],
    daily_revenue[:-1],
    daily_revenue[1:],
    revenue_difference
))

print("\nRevenue Growth or Decline Between Consecutive Days:")
print("Day | Previous Revenue | Current Revenue | Difference")
print(result)

print("\nTop Five Revenue-Generating Days:")
# Sort daily revenue indices in descending order
top_indices = np.argsort(daily_revenue)[::-1][:5]

top_days = days[top_indices]
top_revenue = daily_revenue[top_indices]

ranks = np.arange(1, 6)

top_days_result = np.column_stack((
    ranks,
    top_days,
    top_revenue
))

print("Rank | Day | Revenue")
print(top_days_result)

print("\nStandard Deviation Of Each Product's Revenue:")
product_std = np.std(sales, axis=1)

product_mean = np.mean(sales, axis=1)

product_std_result = np.column_stack((
    products,
    np.round(product_mean, 2),
    np.round(product_std, 2)
))

print("Product | Average Revenue | Standard Deviation")
print(product_std_result)

consistent_index = np.argmin(product_std)
volatile_index = np.argmax(product_std)

print("\nMost Consistent Product:", products[consistent_index])
print("Least Consistent Product:", products[volatile_index])

np.set_printoptions(suppress=True, precision=1)
daily_std = np.std(sales, axis=0)

daily_mean = np.mean(sales, axis=0)

days_std_result = np.column_stack((
    days,
    np.round(daily_mean, 2),
    np.round(daily_std, 2)
))

print("\nStandard Deviation Of Each Day's Revenue:")
print("Days | Average Revenue | Standard Deviation")
print(days_std_result)

consistent_index = np.argmin(daily_std)
volatile_index = np.argmax(daily_std)

print("\nMost Consistent Days:", days[consistent_index])
print("Least Consistent Days:", days[volatile_index])

# First 15 days
first_half_revenue = np.sum(sales[:, :15])

# Last 15 days
second_half_revenue = np.sum(sales[:, 15:])

# Calculate difference
difference = second_half_revenue - first_half_revenue

# Calculate growth percentage
growth = (difference / first_half_revenue) * 100

print("\nFirst 15 Days Versus The Last 15 Days Of Revenue:")
print(f"First 15 Days: ₹{first_half_revenue:,.2f}")
print(f"Last 15 Days: ₹{second_half_revenue:,.2f}")
print(f"Difference: ₹{difference:,.2f}")
print(f"Growth: {growth:.2f}%")

first_half = np.sum(sales[:, :15], axis=1)
second_half = np.sum(sales[:, 15:], axis=1)

difference = second_half - first_half

growth = np.round(
    (difference / first_half) * 100, 2
)

result = np.column_stack((
    products,
    first_half,
    second_half,
    difference,
    growth
))

print("\nCompare Both Periods For Each Product:")
print("Product | First Half | Second Half | Difference | Growth (%)")
print(result)


discount = 10

discounted_sales = sales * (1 - discount / 100)

discounted_sales = np.round(discounted_sales, 2)

original_revenue = np.sum(sales)
discounted_revenue = np.sum(discounted_sales)

revenue_loss = original_revenue - discounted_revenue

print("\nApply a 10% discount to all products' revenue values")
print(f"Original Revenue: ₹{original_revenue:,.2f}")
print(f"Discounted Revenue: ₹{discounted_revenue:,.2f}")
print(f"Revenue Reduction: ₹{revenue_loss:,.2f}")

discounted_product_revenue = np.sum(discounted_sales, axis=1)

discounted_product_result = np.column_stack((
    products,
    product_revenue,
    np.round(discounted_product_revenue, 2)
))

print("\nCalculate discounted revenue per product")
print("Product | Original Revenue | Discounted Revenue")
print(discounted_product_result)