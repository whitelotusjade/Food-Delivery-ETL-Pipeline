from sqlalchemy import create_engine

def load_data(tables: dict):

    engine = create_engine('postgresql://postgres:SQLpass123.@localhost:5432/food_delivery_pipeline')

    for table_name, df  in tables.items():
        print(f"Loading {table_name}...")
        df.to_sql(table_name, 
                  engine, 
                  if_exists = 'replace', 
                  index=False)

    print('All table loaded successfully')


