import os
from dotenv import load_dotenv
from sqlalchemy import create_engine


def load_data(tables: dict):
    # Load variables from the .env file
    load_dotenv()

    # Connect to the PostgreSQL database
    engine = create_engine(os.getenv("DATABASE_URL"))

    # Load each table into PostgreSQL
    for table_name, df in tables.items():
        print(f"Loading {table_name}...")
        df.to_sql(
            table_name,
            engine,
            if_exists="replace",
            index=False,
        )

    # Confirm all tables were loaded
    print("All tables loaded successfully.")