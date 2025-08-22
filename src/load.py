def load_data(df, parquet_path='data/processed/clean_data.parquet'):
    import os
    os.makedirs(os.path.dirname(parquet_path), exist_ok=True)

    df.to_parquet(parquet_path, index=False)
    print(f"Data loaded to {parquet_path} successfully.")

    df.to_csv('data/processed/clean_data.csv', index=False)
    print("Data also saved as CSV.")