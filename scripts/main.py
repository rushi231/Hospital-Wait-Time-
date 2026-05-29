from extract import extract_data
from transform import transform_data
from validate import validate_data
from load import load_data

FILE_PATH = "../data/raw/hospital_wait_times.csv"

def run_pipeline():
    df = extract_data(FILE_PATH)
    df = transform_data(df)
    df = validate_data(df)
    load_data(df)
    print("ETL Completed")

if __name__ == "__main__":
    run_pipeline()
