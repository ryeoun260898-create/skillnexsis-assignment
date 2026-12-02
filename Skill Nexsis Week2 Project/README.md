# Week 2 – Python for Data Analysis

## About This Assignment

This project was completed as part of my **Week 2 Python for Data Analysis** assignment at Skill Nexsis. It uses the Global Superstore dataset to practice data analysis with Python and Pandas.

## Assignment Tasks

1. Load a CSV file using Pandas and display basic information.
2. Handle missing values and duplicate rows.
3. Group data by category and calculate total revenue.
4. Sort data using multiple columns.
5. Create a correlation matrix for numerical columns.

## Dataset

The analysis uses the **Global Superstore 2016** dataset. The `Orders` sheet was exported as a CSV file for use with Pandas.

- **Rows:** 51,290
- **Columns:** 24
- **Revenue measure:** `Sales`

The dataset contains missing values in `Postal Code`. These are retained because the postal code is not required for the analysis. No exact duplicate rows were found.

## Tools and Libraries

- Python
- Pandas
- NumPy

## Project Files

```text
Week-2-Python-Data-Analysis/
├── Skill_Nexsis_Week2_Python_Data_Analysis.py
├── global_superstore_orders.csv
├── global_superstore_orders_cleaned.csv
├── Skill_Nexsis_Week2_Results.txt
└── README.md
```

## How to Run

1. Download or clone this repository.
2. Make sure Python is installed.
3. Install the required libraries:

   ```bash
   pip install pandas numpy
   ```

4. Keep the Python script and CSV file in the same folder.
5. Run the script:

   ```bash
   python Skill_Nexsis_Week2_Python_Data_Analysis.py
   ```

The script displays basic dataset information, checks for missing values and duplicates, calculates total sales by category, sorts the data, and generates a correlation matrix.

## Analysis Summary

### Total Sales by Category

| Category | Total Sales |
|---|---:|
| Technology | 4,744,557.50 |
| Furniture | 4,110,451.90 |
| Office Supplies | 3,787,492.51 |

### Correlation

The correlation matrix examines relationships between `Sales`, `Quantity`, `Discount`, `Profit`, and `Shipping Cost`.

The strongest positive correlation in this matrix is between **Sales and Shipping Cost** (approximately **0.768**). Correlation shows how variables move together; it does not prove that one causes the other.

## Learning Outcome

Through this assignment, I practiced loading and inspecting CSV data, handling data quality issues, grouping and sorting records, and analyzing relationships between numerical columns using Pandas.
