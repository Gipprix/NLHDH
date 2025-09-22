import requests

url = 'http://127.0.0.1:5000/api/greet'
payload = {'name': str(input())}

response = requests.post(url, json=payload)

if response.status_code == 200:
    print(response.json())
else:
    print('Failed to get response')

