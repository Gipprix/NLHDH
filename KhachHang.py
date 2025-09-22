import tkinter as tk
from tkinter import messagebox
import requests
import sqlite3

# URL của server Flask
SERVER_URL = 'http://127.0.0.1:5000/api/khachhang/order'

# Lấy danh sách món ăn từ cơ sở dữ liệu
def get_food_items():
    conn = sqlite3.connect('Food.db')
    cursor = conn.cursor()
    cursor.execute('SELECT name, price FROM Food')
    items = cursor.fetchall()
    conn.close()
    return items

def place_order():
    table_number = entry_table_number.get()
    
    if not table_number:
        messagebox.showerror("Error", "Thiếu số bàn.")
        return
    
    orders = []
    for item in food_items:
        food_name = item[0]
        quantity = quantity_vars[food_name].get()
        if quantity > 0:
            orders.append({'food_name': food_name, 'quantity': quantity})
    
    if not orders:
        messagebox.showerror("Error", "Chưa chọn món ăn nào.")
        return

    try:
        response = requests.post(SERVER_URL, json={
            'orders': orders,
            'table_number': table_number
        })
        response.raise_for_status()  # Kiểm tra nếu mã trạng thái không phải 200
        response_data = response.json()
        
        if response.status_code == 200:
            messagebox.showinfo("Success", f"Đơn hàng đã được ghi nhận.\nGiá: {response_data['price']}")
        else:
            messagebox.showerror("Error", response_data.get('error', 'Đã xảy ra lỗi.'))
    except requests.ConnectionError:
        messagebox.showerror("Error", "Không thể kết nối đến server.")
    except requests.HTTPError as e:
        messagebox.showerror("Error", f"Lỗi HTTP: {e}")
    except Exception as e:
        messagebox.showerror("Error", f"Đã xảy ra lỗi: {e}")

# Tạo giao diện Tkinter
root = tk.Tk()
root.title("Khách Hàng Đặt Món Ăn")

# Lấy danh sách món ăn từ cơ sở dữ liệu
food_items = get_food_items()

# Khung chứa danh sách món ăn
frame_foods = tk.Frame(root)
frame_foods.pack(padx=10, pady=10, fill=tk.X)

tk.Label(frame_foods, text="Tên món ăn").grid(row=0, column=0, padx=10, pady=10)
tk.Label(frame_foods, text="Số lượng").grid(row=0, column=1, padx=10, pady=10)

quantity_vars = {}
for index, (name, price) in enumerate(food_items):
    tk.Label(frame_foods, text=name).grid(row=index + 1, column=0, padx=10, pady=5, sticky='w')
    var = tk.IntVar(value=0)
    quantity_vars[name] = var
    tk.Entry(frame_foods, textvariable=var, width=5).grid(row=index + 1, column=1, padx=10, pady=5)

# Vị trí bàn ăn
tk.Label(root, text="Số bàn:").pack(padx=10, pady=10, anchor='w')
entry_table_number = tk.Entry(root)
entry_table_number.pack(padx=10, pady=10)

# Nút đặt hàng
tk.Button(root, text="Đặt hàng", command=place_order).pack(pady=20)

root.mainloop()