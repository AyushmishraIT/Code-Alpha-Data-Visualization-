from data_loader import load_data
from visualization import (
    sales_by_category,
    profit_by_region,
    payment_method_chart
)

# Load dataset
df = load_data("../data/retail_sales.csv")

# Generate charts
sales_by_category(df)
profit_by_region(df)
payment_method_chart(df)