amount = "100"
try: 
    total = amount + 50
except TypeError as e:
    print(f"Loi du lieu: {e}")