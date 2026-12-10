import requests 

url = "https://jsonplaceholder.typicode.com/posts"

# Gửi yêu cầu lấy dữ liệu
response = requests.get(url)

# Đổi dạng văn bản thành list/dict 
data = response.json()
print(data[:2])

parsed = []
for post in data:
    parsed.append({
        "post_id": post["id"],
        "user_id": post["userId"],
        "title" : post["title"],
    })

print(parsed[:2])
