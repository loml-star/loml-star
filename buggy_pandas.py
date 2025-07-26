import pandas as pd
import numpy as np

def load_transactions(path: str | None):
    if path:
        # BUG 1: pandas>=2.0 中已移除 error_bad_lines / warn_bad_lines
        # BUG 2: parse_dates 指定了不存在的列 'signup_date'
        # BUG 3: dtype 将含 NA 的整型列强制为 int64，会报错
        df = pd.read_csv(
            path,
            sep=",",
            parse_dates=["date", "signup_date"],   # 'signup_date' 通常不存在
            dtype={"user_id": "int64"},            # 含空值会失败，应使用 'Int64' 或先读取后转换
            error_bad_lines=False,                 # 已移除
            warn_bad_lines=True,                   # 已移除
        )
    else:
        # 构造一份演示数据
        df = pd.DataFrame(
            {
                "user_id": [1, 2, 2, 3, np.nan],         # 空值 + 将与 users 表的 str 键不匹配
                "amount": [10.0, 20.5, "30.1", 5.0, 2],  # 混入 str，后续数值运算隐患
                "fx_rate": [None, 1.1, 1.0, np.nan, 1.2],
                "date": ["2025-07-20", "2025/07/21", "21-07-2025", "2025-07-22 10:00", "invalid"],
                "product": ["A", "B", "C++", "B", "A"],
            }
        )
    return df

def load_users():
    # 故意把 user_id 读成字符串，待会和 transactions 的 int 合并会类型不一致
    users = pd.DataFrame(
        {
            "user_id": ["1", "2", "4"],   # 注意：没有 "3"
            "signup_channel": ["ad", "organic", "referral"]
        }
    )
    return users

def main(path: str | None = None):
    df = load_transactions(path)
    users = load_users()

    # BUG 4: 直接 tz_convert 到时区要求 Series 已 tz-aware；当前是 naive，会报错
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["date"] = df["date"].dt.tz_convert("Europe/Paris")  # 应先 tz_localize 再 tz_convert

    # BUG 5: 链式赋值，不会生效且可能触发 SettingWithCopyWarning
    df[df["fx_rate"].isna()]["fx_rate"] = 1.0  # 正确做法应使用 .loc

    # BUG 6: 数值列混有字符串，下面的运算会抛 TypeError 或产生错误结果
    df["amount_usd"] = df["amount"] * df["fx_rate"]

    # BUG 7: 不同 dtype 的键合并（transactions.user_id 为 float/int，users.user_id 为 str）
    # pandas 会报：You are trying to merge on object and int64 columns
    df = df.merge(users, on="user_id", how="left")

    # BUG 8: query 中引用外部变量 threshold 未使用 @ 前缀
    threshold = 15
    high = df.query("amount_usd > threshold")  # NameError: name 'threshold' is not defined

    # BUG 9: str.contains 默认 regex=True，这里 'C++' 会被当作正则，匹配逻辑错误
    cpp = df[df["product"].str.contains("C++")]  # 需要 regex=False 或转义

    # BUG 10: 对非 DatetimeIndex 直接 resample
    daily = df.resample("D").sum(numeric_only=True)  # 需先 set_index("date")

    # BUG 11: inplace=True 后继续链式调用；sort_values 返回 None，.head() 会 AttributeError
    top = df.sort_values("amount_usd", ascending=False, inplace=True).head(3)

    # BUG 12: groupby 聚合字典写法不匹配列；且对非数值列做 sum
    agg = df.groupby("signup_channel").agg(
        {"amount_usd": ["sum", "mean", "quantile"], "product": "sum"}
    )  # quantile 缺少 q；对字符串列 'product' 做 sum 没意义

    # BUG 13: 已移除的 API：DataFrame.append（pandas 2.0 起移除）
    df = df.append({"user_id": 5, "amount": 9, "fx_rate": 1.0, "date": pd.Timestamp("2025-07-23")}, ignore_index=True)

    # BUG 14: iloc 用标签
    first_user = df.iloc["0"]  # iloc 需要整数位置索引

    # BUG 15: to_excel 的 float_format 传了错误类型（应为格式字符串）
    df.to_excel("report.xlsx", sheet_name="data", index=False, float_format=2)

    print("Done.")

if __name__ == "__main__":
    # 可传入 CSV 路径，例如：python buggy_pandas.py data/transactions.csv
    main(None)