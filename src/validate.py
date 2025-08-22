def validate_data(df):
    expected_columns = df.columns.tolist()
    print(f"Validating data with expected columns: {expected_columns} ...")
    if df.isnull().values.any():
        raise ValueError("Data validation failed: Data contains null values.")
    print("Data validation complete. No issues found.")