import requests
url = "https://petstore.swagger.io/v2/store/inventory"
print("Fetching pet store inventory...")
response = requests.get(url)
data = response.json()
print("Pet Store Inventory:")
valid_status = ["available", "pending", "sold"]
for status in valid_status:
    count = data.get(status, 0)
    print(f"{status.capitalize()}: {count} pets")
