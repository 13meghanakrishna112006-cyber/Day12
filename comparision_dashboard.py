import matplotlib.pyplot as plt
# Data for bar chart
categories = ['Electronics', 'Clothing', 'Home']
sales = [300, 450, 200]
# Data for line plot (example: monthly total sales trend)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
monthly_sales = [800, 950, 700, 1100, 1000]
# Create figure
plt.figure(figsize=(10, 5))
# Subplot 1: Bar Chart
plt.subplot(1, 2, 1)
plt.bar(categories, sales)
plt.title("Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Sales")
# Subplot 2: Line Plot
plt.subplot(1, 2, 2)
plt.plot(months, monthly_sales)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
# Adjust layout to prevent overlapping
plt.tight_layout()
# Show plot
plt.show()