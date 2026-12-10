import pandas as pd 

df = pd.read_csv("data/raw/dirty_orders.csv")

# (1) Thay giá trị thiếu NaN bằng 0 (tùy bài toán có thể thay bằng mean, min, max)
df["amount"] = df["amount"].fillna(0)

# (2) Ép kiểu cả cột sang số nguyên int
df["amount"] = df["amount"].astype(int)

# (3) Chuẩn hóa chữ hoa/thường — chú ý phải có .str ở giữa
df["country"] = df["country"].str.upper()

# (4) Group by theo quốc gia 
country_summary = (
    df.groupby("country")
      .agg(
        total_orders=("order_id", "count"),
        total_amount=("amount", "sum"),   
      )
      .reset_index()
)

# (5) Hàm cumsum() tính tích lũy 
df["running_total"] = df["amount"].cumsum()
print(df)


