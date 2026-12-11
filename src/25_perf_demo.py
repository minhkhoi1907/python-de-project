import time 
import pandas as pd 
import numpy as np

df = pd.DataFrame({
    "amount": np.random.randint(1, 1000, size=1_000_000)
})

start = time.time()
total = 0 
for val in df["amount"]:
    total += val

print("Sum: ", total)
print("Time: ", time.time() - start)

print()
start = time.time()
total = df["amount"].sum()

print("Sum: ", total)
print("Time: ", time.time() - start)