import pandas as pd
import numpy as np

def load_transactions(path: str | None):
    if path:
        # FIXED 1: Removed deprecated error_bad_lines and warn_bad_lines parameters
        # FIXED 2: Only parse_dates for columns that exist ('date' only)
        # FIXED 3: Use nullable integer dtype 'Int64' instead of 'int64' to handle NAs
        df = pd.read_csv(
            path,
            sep=",",
            parse_dates=["date"],                  # Only parse existing columns
            dtype={"user_id": "Int64"},            # Use nullable integer type
            # Removed deprecated parameters
            on_bad_lines='skip'                    # Modern replacement for error_bad_lines=False
        )
    else:
        # Construct demo data
        df = pd.DataFrame(
            {
                "user_id": [1, 2, 2, 3, np.nan],         
                "amount": [10.0, 20.5, "30.1", 5.0, 2],  
                "fx_rate": [None, 1.1, 1.0, np.nan, 1.2],
                "date": ["2025-07-20", "2025/07/21", "21-07-2025", "2025-07-22 10:00", "invalid"],
                "product": ["A", "B", "C++", "B", "A"],
            }
        )
    return df

def load_users():
    users = pd.DataFrame(
        {
            "user_id": ["1", "2", "4"],   
            "signup_channel": ["ad", "organic", "referral"]
        }
    )
    return users

def main(path: str | None = None):
    df = load_transactions(path)
    users = load_users()

    # FIXED 4: First localize to UTC, then convert to target timezone
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["date"] = df["date"].dt.tz_localize("UTC", nonexistent='NaT').dt.tz_convert("Europe/Paris")

    # FIXED 5: Use .loc to avoid chained assignment warning
    df.loc[df["fx_rate"].isna(), "fx_rate"] = 1.0

    # FIXED 6: Convert amount to numeric first to handle mixed types
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["amount_usd"] = df["amount"] * df["fx_rate"]

    # FIXED 7: Convert user_id columns to same type before merging
    df["user_id"] = df["user_id"].astype(str)
    df = df.merge(users, on="user_id", how="left")

    # FIXED 8: Use @ prefix to reference external variables in query
    threshold = 15
    high = df.query("amount_usd > @threshold")

    # FIXED 9: Set regex=False to treat 'C++' as literal string
    cpp = df[df["product"].str.contains("C++", regex=False)]

    # FIXED 10: Set date column as index before resampling
    df_indexed = df.set_index("date")
    daily = df_indexed.resample("D").sum(numeric_only=True)

    # FIXED 11: Don't use inplace=True when chaining methods
    top = df.sort_values("amount_usd", ascending=False).head(3)

    # FIXED 12: Fix aggregation - provide q parameter for quantile, use appropriate aggregations
    agg = df.groupby("signup_channel").agg(
        {"amount_usd": ["sum", "mean", lambda x: x.quantile(0.5)], "product": "count"}
    )

    # FIXED 13: Use pd.concat instead of deprecated append
    new_row = pd.DataFrame({
        "user_id": ["5"], 
        "amount": [9], 
        "fx_rate": [1.0], 
        "date": [pd.Timestamp("2025-07-23", tz="Europe/Paris")],
        "product": ["D"],
        "amount_usd": [9.0],
        "signup_channel": [None]
    })
    df = pd.concat([df, new_row], ignore_index=True)

    # FIXED 14: Use integer index with iloc
    first_user = df.iloc[0]

    # FIXED 15: Use proper format string for float_format and handle timezone-aware dates
    df_export = df.copy()
    if 'date' in df_export.columns and df_export['date'].dt.tz is not None:
        df_export['date'] = df_export['date'].dt.tz_convert(None)  # Remove timezone for Excel
    df_export.to_excel("report.xlsx", sheet_name="data", index=False, float_format="%.2f")

    print("Fixed version completed successfully!")
    print(f"DataFrame shape: {df.shape}")
    print(f"High value transactions: {len(high)}")
    print(f"C++ products: {len(cpp)}")
    print(f"Top user amount: {top.iloc[0]['amount_usd'] if len(top) > 0 else 'N/A'}")

if __name__ == "__main__":
    # Can pass CSV path, e.g.: python fixed_pandas.py data/transactions.csv
    main(None)