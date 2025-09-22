import tkinter as tk
from tkinter import ttk, messagebox
import requests

# URL của server Flask
server_url = 'http://localhost:5000/api'

# Hàm gửi yêu cầu đến server để lấy dữ liệu
def get_data(name, requested_data):
    url = f'{server_url}/get_data'
    headers = {'Content-Type': 'application/json'}
    payload = {
        'name': name,
        'requested_data': requested_data
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
    except requests.RequestException as e:
        return {"error": str(e)}

# Hàm gửi yêu cầu chào hỏi đến server
def greet(name):
    url = f'{server_url}/greet'
    headers = {'Content-Type': 'application/json'}
    payload = {'name': name}
    try:
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
    except requests.RequestException as e:
        return {"error": str(e)}

# Hàm xử lý sự kiện nhấn nút để gửi yêu cầu
def on_submit():
    user_name = name_entry.get()
    data_type = data_type_combobox.get()
    
    if not user_name:
        messagebox.showerror("Lỗi", "Vui lòng nhập tên người dùng.")
        return
    
    greet_response = greet(user_name)
    if 'error' in greet_response:
        messagebox.showerror("Lỗi", greet_response['error'])
        return
    
    data_response = get_data(user_name, data_type)
    if 'error' in data_response:
        messagebox.showerror("Lỗi", data_response['error'])
    else:
        result_label.config(text=f"Dữ liệu {data_type}: {data_response.get('requested_data', 'Không có dữ liệu')}")

# Tạo cửa sổ chính
root = tk.Tk()
root.title("Client Flask")

# Tạo và bố trí các thành phần giao diện
tk.Label(root, text="Nhập tên người dùng:").grid(row=0, column=0, padx=10, pady=10)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Chọn loại dữ liệu:").grid(row=1, column=0, padx=10, pady=10)
data_type_combobox = ttk.Combobox(root, values=['luong', 'danhgia', 'loinhuan'])
data_type_combobox.grid(row=1, column=1, padx=10, pady=10)
data_type_combobox.set('luong')  # Mặc định chọn 'luong'

submit_button = tk.Button(root, text="Gửi yêu cầu", command=on_submit)
submit_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

result_label = tk.Label(root, text="")
result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

# Chạy ứng dụng
root.mainloop()
