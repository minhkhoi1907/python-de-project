from utils.transform import transform_orders
sample_orders = [
    {"order_id": 1, "amount": "100", "country": "us"},
    {"order_id": 2, "amount": "200", "country": "in"}
]

result = transform_orders(sample_orders)
print(result)