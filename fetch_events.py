import requests

url = "http://127.0.0.1:8000/api/events/"
headers = {
    "Authorization": "Bearer <your_access_token_here>"
}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)
print("Response JSON:", response.json())
