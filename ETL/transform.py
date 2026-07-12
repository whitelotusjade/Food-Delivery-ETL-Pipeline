import pandas as pd

def transform_data(df):
     
    dim_customer = df[['customer_id', 
                       'customer_loyalty_tier',
                       'customer_acquisition_channel',
                       'customer_signup_date']].drop_duplicates()
    
    dim_restaurant = df[['restaurant_id',
                        'restaurant_cuisine', 
                        'restaurant_city', 
                        'restaurant_rating',
                        'restaurant_avg_prep_time']].drop_duplicates()

    dim_menu = df[['menu_item_id', 
                   'menu_item_name',
                   'menu_item_category']].drop_duplicates()
    
    dim_discount = df[['discount_code', 
                       'discount_type', 
                       'discount_value']].drop_duplicates()

    dim_weather = df[['weather_temperature', 
                      'weather_precipitation', 
                      'is_weekend',
                      'is_holiday',
                      'event_flag']].drop_duplicates()

    dim_weather['weather_id'] = dim_weather.index

    df = df.merge(dim_weather, on=[
                    'weather_temperature', 
                    'weather_precipitation', 
                    'is_weekend',
                    'is_holiday',
                    'event_flag'], how='left')

    fact_order = df[[
        'order_id', 
        'customer_id',
        'restaurant_id',
        'menu_item_id',
        'item_price',
        'quantity',
        'order_timestamp',
        'delivery_timestamp',
        'delivery_duration_actual',
        'delivery_duration_estimated', 
        'delivery_fee', 
        'tip', 
        'total_amount',
        'discount_code',
        'order_status',
        'weather_id']]
    
    return{
        'dim_customer' : dim_customer,
        'dim_restaurant': dim_restaurant,
        'dim_menu' : dim_menu,
        'dim_discount' : dim_discount,
        'dim_weather' : dim_weather,
        'fact_orders' : fact_order
    }






