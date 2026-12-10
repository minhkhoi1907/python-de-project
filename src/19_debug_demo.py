""" Cách đọc code khi lỗi
        + Đọc dòng cuối: xác định lỗi là gì
        + Đọc phần Traceback (most recent call last): ưu tiên đọc dòng cuối rồi mới lên trên
"""

# Sai tên
def calculate_total(order):
    return order["amount"] * 2    
 
# Sai kiểu dữ liệu
def calculate(order):
    return order * 2   
 
# Báo lỗi sớm
def calculate_ok(order):
    if "amount" not in order:
        raise ValueError("Missing 'amount' key")
    return order["amount"] * 2

order = {"amont": 100}             
print(calculate_total(order))  
print(calculate(order))   
print(calculate_ok(order))

