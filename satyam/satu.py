
import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = "orders.csv"

# Create CSV file automatically
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Order_ID", "Product", "Category", "Quantity", "Price"
    ])
    df.to_csv(FILE_NAME, index=False)

    print("orders.csv created successfully!")


# Function to add new orders
def add_orders():

    while True:
        print("\n===== ENTER ORDER DETAILS =====")

        order_id = input("Enter Order ID: ")
        product = input("Enter Product Name: ")
        category = input("Enter Category: ")

        try:
            quantity = int(input("Enter Quantity: "))
            price = float(input("Enter Price: "))

            if quantity <= 0 or price <= 0:
                print("Quantity and Price must be positive!")
                continue

        except ValueError:
            print("Please enter valid numbers!")
            continue

        new_order = {
            "Order_ID": order_id,
            "Product": product,
            "Category": category,
            "Quantity": quantity,
            "Price": price
        }

        df = pd.DataFrame([new_order])
        df.to_csv(FILE_NAME, mode="a", header=False, index=False)

        print("Order added successfully!")

        again = input("Add another order? (yes/no): ")

        if again.lower() != "yes":
            break


# Function to analyze sales
def sales_analysis():

    df = pd.read_csv(FILE_NAME)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert Quantity and Price into numbers
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

    # Remove invalid rows
    for index, row in df.iterrows():

        if pd.isna(row["Quantity"]):
            print(f"Row {index + 2} skipped: invalid Quantity")

        elif pd.isna(row["Price"]):
            print(f"Row {index + 2} skipped: invalid Price")

        elif row["Quantity"] <= 0:
            print(f"Row {index + 2} skipped: Quantity must be positive")

        elif row["Price"] <= 0:
            print(f"Row {index + 2} skipped: Price must be positive")

    df = df.dropna(subset=["Quantity", "Price"])

    df = df[
        (df["Quantity"] > 0) &
        (df["Price"] > 0)
    ]

    if df.empty:
        print("No valid orders available!")
        return

    # Calculate revenue
    df["Revenue"] = df["Quantity"] * df["Price"]

    # Total sales
    total_revenue = df["Revenue"].sum()
    total_orders = len(df)
    total_units = df["Quantity"].sum()

    # Product-wise revenue
    product_sales = df.groupby("Product")["Revenue"].sum()

    # Category-wise revenue
    category_sales = df.groupby("Category")["Revenue"].sum()

    # Find top product
    top_product = product_sales.idxmax()

    # Display menu
    print("\n===== E-COMMERCE SALES ANALYZER =====")
    print("1. Sales Summary")
    print("2. Category-wise Revenue")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n===== SALES SUMMARY =====")
        print("Total Revenue:", total_revenue)
        print("Total Orders:", total_orders)
        print("Units Sold:", total_units)

        print("Top Product:", top_product,
              "(", product_sales[top_product], ")")

        print("\nTop 5 Selling Products:")
        print(product_sales.sort_values(
            ascending=False
        ).head(5))

        # Bar chart
        product_sales.sort_values(
            ascending=False
        ).head(5).plot(
            kind="bar",
            title="Top 5 Selling Products"
        )

        plt.xlabel("Product")
        plt.ylabel("Revenue")
        plt.tight_layout()
        plt.show()

    elif choice == "2":

        print("\n===== CATEGORY-WISE REVENUE =====")

        total = category_sales.sum()

        for category, revenue in category_sales.items():

            percentage = (revenue / total) * 100

            print(category, ":", revenue,
                  f"({percentage:.2f}%)")

        # Pie chart
        category_sales.plot(
            kind="pie",
            autopct="%1.2f%%",
            title="Category-wise Revenue"
        )

        plt.ylabel("")
        plt.tight_layout()
        plt.show()

    else:
        print("Invalid choice!")


# Main menu
while True:

    print("\n===== E-COMMERCE SALES ANALYZER =====")
    print("1. Add New Order")
    print("2. Sales Summary")
    print("3. Category-wise Revenue")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_orders()

    elif choice == "2":
        # Run sales summary
        df = pd.read_csv(FILE_NAME)

        # Sales summary is option 1 inside analysis
        sales_analysis()

    elif choice == "3":
        # Category report is option 2 inside analysis
        sales_analysis()

    elif choice == "4":
        print("Thank you for using E-Commerce Sales Analyzer!")
        break

    else:
        print("Invalid choice! Please try again.")
