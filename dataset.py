import yfinance as yf
import pandas as pd

stocks = ["AAPL", "MSFT", "JPM", "XOM", "BTC-USD"]

df_list = []

for stock in stocks:
    temp = yf.download(stock, start="2020-01-01", progress=False)
    temp = temp[["Close"]]
    temp.columns = [stock]
    df_list.append(temp)

# Combine all assets (this creates missing values naturally)
raw_df = pd.concat(df_list, axis=1)

# ❌ Introduce duplicates (realistic issue)
raw_df = pd.concat([raw_df, raw_df.iloc[0:5]])

# ❌ Introduce missing values intentionally
raw_df.iloc[10:15, 0] = None
raw_df.iloc[20:25, 2] = None

raw_df.to_csv("raw_prices_dirty.csv")

print("✅ raw_prices_dirty.csv created (contains missing values & duplicates)")
