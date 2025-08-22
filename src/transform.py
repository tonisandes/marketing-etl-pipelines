import pandas as pd
import numpy as np

def clean_data(df):
    df = df.copy()
    print("Cleaning data ...")
    
    df["age"] = pd.to_numeric(df["age"], errors='coerce')
    df["balance"] = pd.to_numeric(df["balance"], errors="coerce")
    df["duration"] = pd.to_numeric(df["duration"], errors="coerce")
    df["campaign"] = pd.to_numeric(df["campaign"], errors="coerce")
    df["pdays"] = pd.to_numeric(df["pdays"], errors="coerce")
    df["previous"] = pd.to_numeric(df["previous"], errors="coerce")

    binary_map = {"yes": True, "no": False}
    for col in ["default", "housing", "loan", "deposit"]:
        if col in df.columns:
            df[col] = df[col].map(binary_map)
    
    df["age_group"] = pd.cut (
        df["age"],
        bins = [0, 30, 45, 60, 100],
        labels = ["<30", "30-45", "45-60", "60+"]
    )

    df["balance_group"] = pd.cut(
        df["balance"],
        bins = [-np.inf, 0, 1000, 5000, np.inf],
        labels = ["Negative", "0-1000", "1000-5000", "+5000"]
    )

    df["was_contacted_before"] = np.where(df["pdays"] == -1, False, True)

    df.drop_duplicates(inplace=True)
    print("Data cleaning complete.")
    return df