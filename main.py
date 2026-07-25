from ETL.extract import extract_data
from ETL.transform import transform_data
from ETL.load import load_data

def run_pipeline():
    print("Starting ETL pipeline...")

    print("Extracting data...")
    df = extract_data()

    print("Transforming data...")
    tables = transform_data(df)

    load_data(tables)

    print("Pipeline Completed.")

if __name__ == '__main__':
    run_pipeline()



