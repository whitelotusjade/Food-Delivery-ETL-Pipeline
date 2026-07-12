import pandas as pd

def extract_data():
    df = pd.read_csv(r'data/synthetic_food_delivery_transactions.csv')

    df['order_timestamp'] = pd.to_datetime(df['order_timestamp'])
    df['delivery_timestamp'] = pd.to_datetime(df['delivery_timestamp'])


    df['discount_code'] = df['discount_code'].fillna('No discount')
    df['discount_type'] = df['discount_type'].fillna('Unknown')

    df = df.drop_duplicates()

    return df

extract_data()








