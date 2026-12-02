# Skill Nexsis Internship - Week 2: Python for Data Analysis
# Dataset: Global Superstore 2016 (Orders sheet)
# The source dataset has a Sales column rather than a separate Revenue column,
# so Sales is used as the revenue measure for the category summary.

import pandas as pd

# 1. Load CSV file and display basic information
df = pd.read_csv("global_superstore_orders.csv")

print("First five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nMissing values in each column:")
print(df.isna().sum())

# 2. Handle missing values and duplicates
print("\nDuplicate rows before cleaning:", df.duplicated().sum())
df = df.drop_duplicates()

# Postal Code is blank for many records in this dataset.
# Keep those blanks rather than guessing postal codes.
# Remove rows only if other fields are missing.
other_columns = [col for col in df.columns if col != "Postal Code"]
df = df.dropna(subset=other_columns)

print("Duplicate rows after cleaning:", df.duplicated().sum())
print("Missing values after cleaning:")
print(df.isna().sum())

df.to_csv("global_superstore_orders_cleaned.csv", index=False)

# 3. Group by category and calculate total revenue (Sales measure)
category_revenue = (
    df.groupby("Category")["Sales"]
      .sum()
      .sort_values(ascending=False)
)
print("\nTotal revenue measure by category:")
print(category_revenue)

# 4. Sort by multiple columns
# Sort by Region in ascending order, then Sales in descending order.
sorted_data = df.sort_values(
    by=["Region", "Sales"],
    ascending=[True, False]
)
print("\nData sorted by Region (A-Z) and Sales (high to low):")
print(sorted_data[["Region", "Order ID", "Category", "Sales"]].head(10))

# 5. Correlation matrix for numerical analysis columns
# Exclude Row ID and Postal Code because they are identifiers, not measurements.
numeric_columns = ["Sales", "Quantity", "Discount", "Profit", "Shipping Cost"]
correlation_matrix = df[numeric_columns].corr()

print("\nCorrelation matrix:")
print(correlation_matrix.round(3))
