from src import extract, validate, load, transform

def main():
    print("Starting ETL process...")
    try:

        df_raw = extract.extract_data()
        print("Raw data extracted.")
        
        validate.validate_data(df_raw)
        print("Data validation complete.")

        df_cleaned = transform.clean_data(df_raw)
        print("Data cleaned.")

        load.load_data(df_cleaned)
        print("Data loaded successfully.")

        print("ETL process completed successfully.")
    except Exception as e:
        print(f"An error occurred during the ETL process: {e}")
        raise
if __name__ == "__main__":
    main()

