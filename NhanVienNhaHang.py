import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import requests

# URL của server Flask
get_data_url = 'http://localhost:5000/api/nvnh/get_data'
add_food_url = 'http://localhost:5000/api/nvnh/add_food'

# Hàm gửi yêu cầu đến server để lấy dữ liệu
def get_nvnh_data(name, requested_data):
    url = f'{get_data_url}'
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

# Hàm gửi yêu cầu đến server để thêm món ăn mới
def add_food(name, new_food_name, new_food_price):
    url = f'{add_food_url}'
    headers = {'Content-Type': 'application/json'}
    payload = {
        'name': name,
        'new_food_name': new_food_name,
        'new_food_price': new_food_price
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        return response.json()
    except requests.RequestException as e:
        return {"error": str(e)}

# Hàm xử lý sự kiện nhấn nút để gửi yêu cầu xem dữ liệu
def on_submit_data():
    user_name = name_entry.get()
    
    if not user_name:
        messagebox.showerror("Lỗi", "Vui lòng nhập tên người dùng.")
        return
    
    # Nhập số bàn cần xem order
    table_number = simpledialog.askstring("Số bàn", "Nhập số bàn:")
    
    if not table_number or not table_number.isdigit() or int(table_number) not in range(1, 6):
        messagebox.showerror("Lỗi", "Số bàn không hợp lệ.")
        return
    
    # Gửi yêu cầu để lấy dữ liệu các order của khách
    data_response = get_nvnh_data(user_name, f'{table_number}')
    if 'error' in data_response:
        messagebox.showerror("Lỗi", data_response['error'])
    else:
        # Hiển thị danh sách order của khách
        result_label.config(text=f"Danh sách order của bàn {table_number}:")
        food_listbox.delete(0, tk.END)
        for order in data_response.get('requested_data', []):
            food_listbox.insert(tk.END, f"Món ăn: {order[1]}, Số lượng: {order[2]}")

# Hàm xử lý sự kiện nhấn nút để thêm món ăn mới
def on_add_food():
    user_name = name_entry.get()
    new_food_name = new_food_name_entry.get()
    try:
        new_food_price = float(new_food_price_entry.get())
    except ValueError:
        messagebox.showerror("Lỗi", "Giá món ăn phải là số.")
        return
    
    if not user_name:
        messagebox.showerror("Lỗi", "Vui lòng nhập tên người dùng.")
        return
    
    if not new_food_name:
        messagebox.showerror("Lỗi", "Vui lòng nhập tên món ăn.")
        return
    
    add_food_response = add_food(user_name, new_food_name, new_food_price)
    if 'error' in add_food_response:
        messagebox.showerror("Lỗi", add_food_response['error'])
    else:
        messagebox.showinfo("Thông báo", add_food_response['message'])

# Hàm xử lý sự kiện nhấn nút đăng nhập
def on_login():
    user_name = login_entry.get()
    if not user_name:
        messagebox.showerror("Lỗi", "Vui lòng nhập tên người dùng.")
        return
    name_entry.delete(0, tk.END)
    name_entry.insert(0, user_name)
    login_frame.pack_forget()
    function_frame.pack(padx=10, pady=10)

# Tạo giao diện GUI
root = tk.Tk()
root.title("Client NhanVienNhaHang")

# Frame đăng nhập
login_frame = tk.Frame(root)
login_frame.pack(padx=10, pady=10)

tk.Label(login_frame, text="Tên người dùng:").grid(row=0, column=0, padx=10, pady=10)
login_entry = tk.Entry(login_frame)
login_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Button(login_frame, text="Đăng nhập", command=on_login).grid(row=1, column=0, columnspan=2, padx=10, pady=10)

# Frame chức năng
function_frame = tk.Frame(root)
function_frame.pack_forget()

tk.Label(function_frame, text="Tên người dùng:").grid(row=0, column=0, padx=10, pady=10)
name_entry = tk.Entry(function_frame)
name_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Button(function_frame, text="Xem order của khách", command=on_submit_data).grid(row=1, column=0, columnspan=2, padx=10, pady=10)
tk.Button(function_frame, text="Thêm món ăn", command=on_add_food).grid(row=2, column=0, columnspan=2, padx=10, pady=10)

result_label = tk.Label(function_frame, text="")
result_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

food_listbox = tk.Listbox(function_frame, width=50, height=10)
food_listbox.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

tk.Label(function_frame, text="Tên món ăn mới:").grid(row=5, column=0, padx=10, pady=10)
new_food_name_entry = tk.Entry(function_frame)
new_food_name_entry.grid(row=5, column=1, padx=10, pady=10)

tk.Label(function_frame, text="Giá món ăn mới:").grid(row=6, column=0, padx=10, pady=10)
new_food_price_entry = tk.Entry(function_frame)
new_food_price_entry.grid(row=6, column=1, padx=10, pady=10)

root.mainloop()