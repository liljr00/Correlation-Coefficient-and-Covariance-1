"""
Guided Lab 330.2.1 - Correlation Coefficient and Covariance
Author: [Your Name]
Date: [Current Date]
"""

# Given Dataset
temperature = [18, 23, 13]
ice_cream_sales = [95, 115, 75]
n = 3  # number of days

print("=" * 60)
print("Guided Lab 330.2.1 - Correlation Coefficient and Covariance")
print("=" * 60)

# STEP 1: Calculate the Means
print("\nSTEP 1: Calculate Means")
mean_temp = sum(temperature) / n
mean_sales = sum(ice_cream_sales) / n
print(f"Mean Temperature (X̄) = {mean_temp}")
print(f"Mean Ice Cream Sales (Ȳ) = {mean_sales}")

# STEP 2: Calculate Deviations from the Mean
print("\nSTEP 2: Calculate Deviations")
print("Temperature Deviations (X - X̄):")
for i in range(n):
    dev_x = temperature[i] - mean_temp
    print(f"Day {i+1}: {temperature[i]} - {mean_temp} = {dev_x}")

print("\nIce Cream Sales Deviations (Y - Ȳ):")
for i in range(n):
    dev_y = ice_cream_sales[i] - mean_sales
    print(f"Day {i+1}: {ice_cream_sales[i]} - {mean_sales} = {dev_y}")

# STEP 3: Multiply Deviations and Calculate Covariance
print("\nSTEP 3: Calculate Covariance")
products = []
for i in range(n):
    dev_x = temperature[i] - mean_temp
    dev_y = ice_cream_sales[i] - mean_sales
    product = dev_x * dev_y
    products.append(product)
    print(f"Day {i+1}: ({dev_x}) × ({dev_y}) = {product}")

sum_products = sum(products)
covariance = sum_products / n
print(f"\nSum of products = {sum_products}")
print(f"Covariance = {sum_products} / {n} = {covariance}")
print(f"\nPositive covariance indicates temperature and sales move in same direction")

# STEP 4: Calculate Correlation Coefficient
print("\nSTEP 4: Calculate Correlation Coefficient")

# 4.1 - Square each deviation
print("\n4.1 - Square Each Deviation:")
print("Temperature Deviations Squared:")
squared_temp = []
for i in range(n):
    dev_x = temperature[i] - mean_temp
    squared = dev_x ** 2
    squared_temp.append(squared)
    print(f"({dev_x})² = {squared}")

print("\nIce Cream Sales Deviations Squared:")
squared_sales = []
for i in range(n):
    dev_y = ice_cream_sales[i] - mean_sales
    squared = dev_y ** 2
    squared_sales.append(squared)
    print(f"({dev_y})² = {squared}")

# 4.2 - Calculate variance (mean of squared deviations)
print("\n4.2 - Calculate Variance:")
variance_x = sum(squared_temp) / n
variance_y = sum(squared_sales) / n
print(f"Temperature Variance = {sum(squared_temp)} / {n} = {variance_x}")
print(f"Sales Variance = {sum(squared_sales)} / {n} = {variance_y}")

# 4.3 - Calculate standard deviation
print("\n4.3 - Calculate Standard Deviation:")
import math
std_x = math.sqrt(variance_x)
std_y = math.sqrt(variance_y)
print(f"Temperature Standard Deviation (σₓ) = √{variance_x} = {std_x}")
print(f"Sales Standard Deviation (σᵧ) = √{variance_y} = {std_y}")

# 4.4 - Calculate correlation coefficient
print("\n4.4 - Calculate Correlation Coefficient:")
correlation = covariance / (std_x * std_y)
print(f"r = Cov(X,Y) / (σₓ × σᵧ)")
print(f"r = {covariance} / ({std_x} × {std_y})")
print(f"r = {covariance} / {std_x * std_y}")
print(f"r = {correlation}")

print("\n" + "=" * 60)
print("FINAL RESULTS")
print("=" * 60)
print(f"Covariance: {covariance}")
print(f"Correlation Coefficient: {correlation}")
print(f"Rounded: {round(correlation, 2)}")
print("\nSince r is close to +1, this indicates a strong positive relationship.")
print("As temperature increases, ice cream sales increase.")