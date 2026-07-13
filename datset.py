import pandas as pd
import numpy as np

def generate_sales_dataset(num_records=10000):
    np.random.seed(42)

    order_ids = [f'O{i:06d}' for i in range(1, num_records + 1)]

    product_category = np.random.choice(
        ['Electronics', 'Clothing', 'Furniture', 'Food', 'Books'],
        num_records
    )

    customer_gender = np.random.choice(
        ['Male', 'Female'],
        num_records,
        p=[0.5, 0.5]
    )

    customer_age = np.random.randint(18, 70, num_records)

    quantity = np.random.randint(1, 11, num_records)

    unit_price = np.random.uniform(50, 5000, num_records).round(2)

    discount_percent = np.random.randint(0, 31, num_records)

    sales_amount = (quantity * unit_price).round(2)

    discount_amount = (
        sales_amount * discount_percent / 100
    ).round(2)

    final_sales = (
        sales_amount - discount_amount
    ).round(2)

    payment_method = np.random.choice(
        ['Cash', 'Credit Card', 'UPI', 'Net Banking'],
        num_records
    )

    customer_rating = np.random.randint(1, 6, num_records)

    shipping_days = np.random.randint(1, 11, num_records)

    profit_margin = np.random.uniform(5, 40, num_records).round(2)

    profit = (
        final_sales * profit_margin / 100
    ).round(2)

    sales_score = np.clip(
        (final_sales / final_sales.max()) * 100,
        0,
        100
    ).round(1)

    def sales_category(score):
        if score >= 80:
            return "Excellent"
        elif score >= 60:
            return "Good"
        elif score >= 40:
            return "Average"
        else:
            return "Low"

    df = pd.DataFrame({
        "Order_ID": order_ids,
        "Customer_Age": customer_age,
        "Customer_Gender": customer_gender,
        "Product_Category": product_category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Sales_Amount": sales_amount,
        "Discount_Percent": discount_percent,
        "Discount_Amount": discount_amount,
        "Final_Sales": final_sales,
        "Profit": profit,
        "Customer_Rating": customer_rating,
        "Shipping_Days": shipping_days,
        "Payment_Method": payment_method,
        "Sales_Score": sales_score
    })

    df["Sales_Category"] = df["Sales_Score"].apply(
        sales_category
    )

    return df

# Generate Dataset
dataset = generate_sales_dataset(10000)

# Save to Excel
dataset.to_excel("sales_dataset.xlsx", index=False)

print("Sales Dataset Generated Successfully!")
print(dataset.head())