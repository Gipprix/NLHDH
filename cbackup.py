import requests
import tkinter as tk
from tkinter import messagebox, ttk

SERVER_URL = 'http://127.0.0.1:5000'

def greet(name):
    response = requests.post(f'{SERVER_URL}/api/greet', json={'name': name})
    return response.json()

def get_data(name, requested_data):
    response = requests.post(f'{SERVER_URL}/api/get_data', json={'name': name, 'requested_data': requested_data})
    return response.json()

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Client Application")
        self.geometry("400x300")
        
        # Create widgets
        self.create_widgets()

    def create_widgets(self):
        # Input for position
        self.name_label = tk.Label(self, text="Tên đăng nhập:")
        self.name_label.pack(pady=10)
        
        self.name_entry = tk.Entry(self)
        self.name_entry.pack(pady=5)
        
        self.greet_button = tk.Button(self, text="Đăng nhập", command=self.handle_greet)
        self.greet_button.pack(pady=10)
        
        # Dropdown for data options
        self.data_options = ttk.Combobox(self)
        self.data_options.pack(pady=5)
        self.data_options.set("Chọn dữ liệu bạn muốn xem")
        
        self.get_data_button = tk.Button(self, text="Lấy dữ liệu", command=self.handle_get_data)
        self.get_data_button.pack(pady=10)
        
        self.result_label = tk.Label(self, text="")
        self.result_label.pack(pady=10)

    def handle_greet(self):
        name = self.name_entry.get()
        response = greet(name)
        if "data_options" in response:
            self.data_options['values'] = response["data_options"]
            self.result_label.config(text="Xin chào! Bạn có thể truy cập vào dữ liệu.")
        else:
            messagebox.showerror("Lỗi", "Bạn không có quyền truy cập vào server.")
            self.data_options['values'] = []

    def handle_get_data(self):
        name = self.name_entry.get()
        requested_data = self.data_options.get()
        if requested_data != "Chọn dữ liệu bạn muốn xem":
            response = get_data(name, requested_data)
            if "requested_data" in response:
                self.result_label.config(text=response["requested_data"])
            else:
                messagebox.showerror("Lỗi", response.get("error", "Không tìm thấy dữ liệu hoặc không có quyền truy cập."))
        else:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn dữ liệu từ danh sách.")

if __name__ == '__main__':
    app = App()
    app.mainloop()
