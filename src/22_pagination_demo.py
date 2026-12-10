import requests

page = 1
all_data = []

while True:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        params={"_page": page, "_limit": 5},
    )
    data = response.json()

    if not data:
        break

    all_data.extend(data)
    page += 1

print(len(all_data))