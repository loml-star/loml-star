# Pandas Bug Fixes Summary

This document explains all 15 bugs found in the original `buggy_pandas.py` file and how they were fixed in `fixed_pandas.py`.

## Bug Summary

| Bug # | Issue | Fix |
|-------|-------|-----|
| 1 | Deprecated `error_bad_lines`/`warn_bad_lines` parameters | Use `on_bad_lines='skip'` |
| 2 | `parse_dates` references non-existent column | Only parse existing columns |
| 3 | `dtype='int64'` fails with NaN values | Use nullable `'Int64'` dtype |
| 4 | Direct `tz_convert` on naive timestamps | First `tz_localize`, then `tz_convert` |
| 5 | Chained assignment warning | Use `.loc` for assignment |
| 6 | Mixed data types in numeric operations | Convert to numeric first |
| 7 | Type mismatch in merge operations | Convert to same type before merge |
| 8 | External variable in query without `@` | Use `@` prefix for external variables |
| 9 | Regex interpretation of special characters | Set `regex=False` for literal strings |
| 10 | Resample on non-DatetimeIndex | Set date column as index first |
| 11 | Chaining after `inplace=True` | Don't use `inplace=True` when chaining |
| 12 | Invalid aggregation functions | Fix aggregation parameters |
| 13 | Deprecated `DataFrame.append()` | Use `pd.concat()` instead |
| 14 | String index with `iloc` | Use integer index with `iloc` |
| 15 | Invalid `float_format` parameter | Use proper format string |

## Detailed Fixes

### Bug 1: Deprecated Parameters in `pd.read_csv()`
**Problem**: `error_bad_lines` and `warn_bad_lines` were removed in pandas 2.0+
```python
# BUGGY
df = pd.read_csv(path, error_bad_lines=False, warn_bad_lines=True)

# FIXED
df = pd.read_csv(path, on_bad_lines='skip')
```

### Bug 2: Non-existent Column in `parse_dates`
**Problem**: Trying to parse 'signup_date' column that doesn't exist
```python
# BUGGY
parse_dates=["date", "signup_date"]

# FIXED
parse_dates=["date"]  # Only parse existing columns
```

### Bug 3: Non-nullable Integer Dtype with NaN
**Problem**: `int64` dtype can't handle NaN values
```python
# BUGGY
dtype={"user_id": "int64"}

# FIXED
dtype={"user_id": "Int64"}  # Nullable integer type
```

### Bug 4: Timezone Conversion on Naive Timestamps
**Problem**: Can't convert timezone on naive (non-timezone-aware) timestamps
```python
# BUGGY
df["date"] = df["date"].dt.tz_convert("Europe/Paris")

# FIXED
df["date"] = df["date"].dt.tz_localize("UTC", nonexistent='NaT').dt.tz_convert("Europe/Paris")
```

### Bug 5: Chained Assignment Warning
**Problem**: Chained assignment doesn't work and triggers warnings
```python
# BUGGY
df[df["fx_rate"].isna()]["fx_rate"] = 1.0

# FIXED
df.loc[df["fx_rate"].isna(), "fx_rate"] = 1.0
```

### Bug 6: Mixed Data Types in Numeric Operations
**Problem**: String values mixed with numbers cause TypeError
```python
# BUGGY
df["amount_usd"] = df["amount"] * df["fx_rate"]  # Fails if amount has strings

# FIXED
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["amount_usd"] = df["amount"] * df["fx_rate"]
```

### Bug 7: Type Mismatch in Merge Operations
**Problem**: Merging on columns with different dtypes (int vs string)
```python
# BUGGY
df = df.merge(users, on="user_id", how="left")  # int vs string types

# FIXED
df["user_id"] = df["user_id"].astype(str)  # Convert to same type
df = df.merge(users, on="user_id", how="left")
```

### Bug 8: External Variable in Query
**Problem**: External variables must be prefixed with `@` in pandas queries
```python
# BUGGY
high = df.query("amount_usd > threshold")

# FIXED
high = df.query("amount_usd > @threshold")
```

### Bug 9: Regex Interpretation of Special Characters
**Problem**: `str.contains()` treats `C++` as regex pattern by default
```python
# BUGGY
cpp = df[df["product"].str.contains("C++")]

# FIXED
cpp = df[df["product"].str.contains("C++", regex=False)]
```

### Bug 10: Resample on Non-DatetimeIndex
**Problem**: `resample()` requires DatetimeIndex
```python
# BUGGY
daily = df.resample("D").sum(numeric_only=True)

# FIXED
df_indexed = df.set_index("date")
daily = df_indexed.resample("D").sum(numeric_only=True)
```

### Bug 11: Chaining After `inplace=True`
**Problem**: `inplace=True` returns `None`, breaking method chaining
```python
# BUGGY
top = df.sort_values("amount_usd", ascending=False, inplace=True).head(3)

# FIXED
top = df.sort_values("amount_usd", ascending=False).head(3)
```

### Bug 12: Invalid Aggregation Functions
**Problem**: Missing parameters and inappropriate aggregations
```python
# BUGGY
agg = df.groupby("signup_channel").agg(
    {"amount_usd": ["sum", "mean", "quantile"], "product": "sum"}
)

# FIXED
agg = df.groupby("signup_channel").agg(
    {"amount_usd": ["sum", "mean", lambda x: x.quantile(0.5)], "product": "count"}
)
```

### Bug 13: Deprecated `DataFrame.append()`
**Problem**: `DataFrame.append()` was removed in pandas 2.0+
```python
# BUGGY
df = df.append({"user_id": 5, ...}, ignore_index=True)

# FIXED
new_row = pd.DataFrame({"user_id": ["5"], ...})
df = pd.concat([df, new_row], ignore_index=True)
```

### Bug 14: String Index with `iloc`
**Problem**: `iloc` requires integer positions, not string labels
```python
# BUGGY
first_user = df.iloc["0"]

# FIXED
first_user = df.iloc[0]
```

### Bug 15: Invalid `float_format` Parameter
**Problem**: `float_format` expects a format string, not a number
```python
# BUGGY
df.to_excel("report.xlsx", float_format=2)

# FIXED
df.to_excel("report.xlsx", float_format="%.2f")
```

## Additional Considerations

### Excel Export with Timezone-aware Dates
When exporting timezone-aware datetimes to Excel, you need to remove the timezone:
```python
df_export = df.copy()
if 'date' in df_export.columns and df_export['date'].dt.tz is not None:
    df_export['date'] = df_export['date'].dt.tz_convert(None)
df_export.to_excel("report.xlsx", ...)
```

## Testing Results

- **Buggy version**: Fails with `TypeError: Cannot convert tz-naive timestamps`
- **Fixed version**: Runs successfully with output:
  ```
  Fixed version completed successfully!
  DataFrame shape: (6, 7)
  High value transactions: 2
  C++ products: 1
  Top user amount: 30.1
  ```

## Key Takeaways

1. **Stay updated**: Many pandas APIs have changed between versions
2. **Handle data types carefully**: Mixed types and NaN values require special attention
3. **Use proper indexing**: `.loc` for label-based, `.iloc` for position-based
4. **Test with real data**: Edge cases often reveal bugs not apparent with clean data
5. **Read documentation**: Parameter names and expected values change over time