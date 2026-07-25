import pandas as pd

def extract_data():
    # Read the dataset
    df = pd.read_csv("data/synthetic_food_delivery_transactions.csv")

    # Convert timestamp columns to datetime format
    df["order_timestamp"] = pd.to_datetime(df["order_timestamp"])
    df["delivery_timestamp"] = pd.to_datetime(df["delivery_timestamp"])

    # Fill missing discount information
    df["discount_code"] = df["discount_code"].fillna("No discount")
    df["discount_type"] = df["discount_type"].fillna("Unknown")

    # Remove duplicate records
    df = df.drop_duplicates()

    return df










