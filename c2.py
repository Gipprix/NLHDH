import requests

SERVER_URL = 'http://127.0.0.1:5000'

def greet(name):
    response = requests.post(f'{SERVER_URL}/api/greet', json={'name': name})
    return response.json()

def get_data(name, requested_data):
    response = requests.post(f'{SERVER_URL}/api/get_data', json={'name': name, 'requested_data': requested_data})
    return response.json()

if __name__ == '__main__':
    name = input("Vị trí làm việc của bạn: ")
    
    greet_response = greet(name)
    print(greet_response)
    
    if "data_options" in greet_response:
        requested_data = input("Bạn muốn kiểm tra vấn đề gì: ")
        data_response = get_data(name, requested_data)
        print(data_response)
    else:
        print("You do not have permission to access the server.")
