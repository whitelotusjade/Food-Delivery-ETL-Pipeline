import pandas as pd


def transform_data(df: pd.DataFrame) -> dict:
    # Create Customer Dimension
    dim_customer = df[
        [
            "customer_id",
            "customer_loyalty_tier",
            "customer_acquisition_channel",
            "customer_signup_date",
        ]
    ].drop_duplicates()

    # Create Restaurant Dimension
    dim_restaurant = df[
        [
            "restaurant_id",
            "restaurant_cuisine",
            "restaurant_city",
            "restaurant_rating",
            "restaurant_avg_prep_time",
        ]
    ].drop_duplicates()

    # Create Menu Dimension
    dim_menu = df[
        [
            "menu_item_id",
            "menu_item_name",
            "menu_item_category",
        ]
    ].drop_duplicates()

    # Create Discount Dimension
    dim_discount = df[
        [
            "discount_code",
            "discount_type",
            "discount_value",
        ]
    ].drop_duplicates()

    # Create the Weather Dimension with unique weather combinations
    dim_weather = df[
        [
            "weather_temperature",
            "weather_precipitation",
            "is_weekend",
            "is_holiday",
            "event_flag",
        ]
    ].drop_duplicates()

    # Renumber the rows from 0
    dim_weather = dim_weather.reset_index(drop=True)

    # Create a weather_id using the row numbers
    dim_weather["weather_id"] = dim_weather.index

    # Add the weather_id back to the original data
    df = df.merge(
        dim_weather,
        on=[
            "weather_temperature",
            "weather_precipitation",
            "is_weekend",
            "is_holiday",
            "event_flag",
        ],
        how="left",
    )

    # Create the Fact Orders table
    fact_orders = df[
        [
            "order_id",
            "customer_id",
            "restaurant_id",
            "menu_item_id",
            "item_price",
            "quantity",
            "order_timestamp",
            "delivery_timestamp",
            "delivery_duration_actual",
            "delivery_duration_estimated",
            "delivery_fee",
            "tip",
            "total_amount",
            "discount_code",
            "order_status",
            "weather_id",
        ]
    ]

    # Return all dimension and fact tables
    return {
        "dim_customer": dim_customer,
        "dim_restaurant": dim_restaurant,
        "dim_menu": dim_menu,
        "dim_discount": dim_discount,
        "dim_weather": dim_weather,
        "fact_orders": fact_orders,
    }