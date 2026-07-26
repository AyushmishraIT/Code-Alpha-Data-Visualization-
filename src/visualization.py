import matplotlib.pyplot as plt
import seaborn as sns

def sales_by_category(df):
    plt.figure(figsize=(10,5))

    sns.barplot(
        data=df,
        x="product_category",
        y="sales_amount",
        estimator=sum
    )

    plt.xticks(rotation=45)
    plt.title("Sales by Product Category")
    plt.tight_layout()
    plt.show()


def profit_by_region(df):
    plt.figure(figsize=(8,5))

    sns.boxplot(
        data=df,
        x="region",
        y="profit"
    )

    plt.title("Profit by Region")
    plt.show()


def payment_method_chart(df):
    plt.figure(figsize=(7,7))

    df["payment_method"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.ylabel("")
    plt.title("Payment Method Distribution")
    plt.show()