import pandas as pd
import numpy as np
from typing import Optional


def load_transactions(path: Optional[str] = None) -> pd.DataFrame:
    """Load the transactions file or generate a demo DataFrame.

    This function is compatible with pandas >= 2.0 and avoids the pitfalls that were
    highlighted in the original *buggy_pandas.py* example.
    """
    if path:
        # Modern pandas-compatible csv read
        df = pd.read_csv(
            path,
            sep=",",
            parse_dates=["date"],  # only parse columns we are sure exist
            dtype={"user_id": "Int64"},  # nullable integer dtype supports NaNs
            on_bad_lines="skip",  # replacement for the removed *error_bad_lines*
        )
    else:
        # Demo data for illustration purposes
        df = pd.DataFrame(
            {
                "user_id": [1, 2, 2, 3, np.nan],  # includes a missing value
                "amount": [10.0, 20.5, "30.1", 5.0, 2],  # mixed numeric & str
                "fx_rate": [None, 1.1, 1.0, np.nan, 1.2],
                "date": [
                    "2025-07-20",
                    "2025/07/21",
                    "21-07-2025",
                    "2025-07-22 10:00",
                    "invalid",
                ],
                "product": ["A", "B", "C++", "B", "A"],
            }
        )

    # Ensure correct types after loading ------------------------------------------------

    # *amount* may contain strings – force numeric with coercion to NA for invalid rows
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    # Nullable integer for user_id keeps NaNs while being merge-friendly
    df["user_id"] = df["user_id"].astype("Int64")

    return df


def load_users() -> pd.DataFrame:
    """Load a demo *users* table making sure *user_id* matches the dtype of transactions."""
    users = pd.DataFrame(
        {
            "user_id": ["1", "2", "4"],  # deliberately as strings first
            "signup_channel": ["ad", "organic", "referral"],
        }
    )

    # Convert to the same nullable integer dtype as transactions
    users["user_id"] = users["user_id"].astype("Int64")

    return users


def main(path: Optional[str] = None) -> None:
    # -----------------------------------------------------------------------------
    # 1. Load data
    # -----------------------------------------------------------------------------
    transactions = load_transactions(path)
    users = load_users()

    # -----------------------------------------------------------------------------
    # 2. Datetime processing
    # -----------------------------------------------------------------------------
    transactions["date"] = pd.to_datetime(transactions["date"], errors="coerce")

    # Localise naive timestamps to UTC before converting to the desired timezone
    transactions["date"] = (
        transactions["date"]
        .dt.tz_localize("UTC", ambiguous="NaT", nonexistent="shift_forward")
        .dt.tz_convert("Europe/Paris")
    )

    # -----------------------------------------------------------------------------
    # 3. Fill missing FX rates & compute USD amount
    # -----------------------------------------------------------------------------
    transactions.loc[transactions["fx_rate"].isna(), "fx_rate"] = 1.0
    transactions["amount_usd"] = transactions["amount"] * transactions["fx_rate"]

    # -----------------------------------------------------------------------------
    # 4. Combine with *users*
    # -----------------------------------------------------------------------------
    df = transactions.merge(users, on="user_id", how="left")

    # -----------------------------------------------------------------------------
    # 5. Analytical snippets (examples)
    # -----------------------------------------------------------------------------
    threshold = 15
    high_value = df.query("amount_usd > @threshold")

    cpp_sales = df[df["product"].str.contains("C++", regex=False)]

    daily_totals = (
        df
        .set_index("date")
        .resample("D")
        .sum(numeric_only=True)
        .reset_index()
    )

    top_transactions = df.sort_values("amount_usd", ascending=False).head(3)

    channel_stats = df.groupby("signup_channel").agg(
        amount_usd_sum=("amount_usd", "sum"),
        amount_usd_mean=("amount_usd", "mean"),
        amount_usd_median=("amount_usd", lambda x: x.quantile(0.5)),
    )

    # -----------------------------------------------------------------------------
    # 6. Append an extra row using *concat* (since *append* is deprecated)
    # -----------------------------------------------------------------------------
    extra_row = pd.DataFrame(
        [
            {
                "user_id": 5,
                "amount": 9,
                "fx_rate": 1.0,
                "date": pd.Timestamp("2025-07-23", tz="Europe/Paris"),
                "product": "A",
                "amount_usd": 9.0,
                "signup_channel": pd.NA,
            }
        ]
    )
    df = pd.concat([df, extra_row], ignore_index=True)

    # Grab the first row safely
    first_user = df.iloc[0]

    # -----------------------------------------------------------------------------
    # 7. Export to Excel with correct *float_format*
    # -----------------------------------------------------------------------------
    df.to_excel(
        "report.xlsx",
        sheet_name="data",
        index=False,
        float_format="%.2f",
    )

    # -----------------------------------------------------------------------------
    # 8. Minimal console output to indicate success
    # -----------------------------------------------------------------------------
    print("High value transactions:\n", high_value, "\n")
    print("C++ sales:\n", cpp_sales, "\n")
    print("Daily totals:\n", daily_totals, "\n")
    print("Top transactions:\n", top_transactions, "\n")
    print("Channel stats:\n", channel_stats, "\n")
    print("First row of combined DF:\n", first_user, "\n")
    print("All done – exported to report.xlsx.")


if __name__ == "__main__":
    # Pass a CSV path if you have one, otherwise demo data will be used.
    main(None)