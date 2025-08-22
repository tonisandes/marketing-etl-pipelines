import pandas as pd

def extract_data(file_path = 'data/raw/data.csv'):
    print(f"Extracting data from {file_path} ...")
    df = pd.read_csv(file_path, sep=',')
    print("Data extraction complete.")
    print(f'{len(df)} rows extracted.')
    return df
