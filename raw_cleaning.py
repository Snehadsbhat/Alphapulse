import pandas as pd

df = pd.read_csv("raw_prices_dirty.csv", index_col=0, parse_dates=True)

print("Before cleaning")
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.index.duplicated().sum())

# 1️⃣ Remove duplicates
df = df[~df.index.duplicated(keep="first")]

# 2️⃣ Handle missing values (Forward Fill)
df = df.ffill()

# 3️⃣ Final safety check
df.dropna(inplace=True)

df.to_csv("cleaned_prices.csv")

print("\nAfter cleaning")
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.index.duplicated().sum())

print("cleaned_prices.csv created")
