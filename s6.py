from flask import Flask, jsonify, request

app = Flask(__name__)

# Dữ liệu mẫu
data_store = {
    'data1': 'Hôm nay đã sử dụng hết:5kg thịt, 3kg cá, 10kg gạo.',
    'data2': 'Khác đã dùng: 10l bia, 15 chai coca, 5 chai nước lọc',
    'data3': 'Tổng số tiền lãi: 15.000.000'
}

def is_valid_user(name):
    # Kết nối với cơ sở dữ liệu SQLite
    conn = sqlite3.connect('acc.db')
    cursor = conn.cursor()
    
    # Kiểm tra xem tên đăng nhập có tồn tại trong cơ sở dữ liệu hay không
    cursor.execute("SELECT COUNT(1) FROM users WHERE username = ?", (name,))
    result = cursor.fetchone()
    
    conn.close()
    
    return result[0] == 1

# Quyền truy cập dữ liệu cho từng người dùng
access_control = {
    'Faker': list(data_store.keys()),  # Faker có quyền truy cập tất cả dữ liệu
    'Ruler': list(data_store.keys()),  # Ruler có quyền truy cập tất cả dữ liệu
    'Gipprix': list(data_store.keys()),  # Gipprix có quyền truy cập tất cả dữ liệu
    'Messi': ['data1'],  # Messi có quyền truy cập data1
    'Ronaldo': ['data1'],  # Ronaldo có quyền truy cập data1
    'Donk': ['data1'],  # Donk có quyền truy cập data1
    'Zywoo': ['data2'],  # Zywoo có quyền truy cập data2
    'Chovy': ['data2'],  # Chovy có quyền truy cập data2
    'Lil Uzi Vert': ['data2']  # Lil Uzi Vert có quyền truy cập data2
}

@app.route('/api/greet', methods=['POST'])
def greet():
    data = request.json
    name = data.get('name', 'World')
    
    if name in access_control:
        return jsonify({
            "message": f"Hello, {name}! Chúc bạn một ca làm việc vui vẻ.",
            "data_options": access_control[name]
        })
    else:
        return jsonify({"error": "Bạn không phải là nhân viên của nhà hàng vui lòng không truy cập."}), 403

@app.route('/api/get_data', methods=['POST'])
def get_data():
    data = request.json
    name = data.get('name', '')
    requested_data = data.get('requested_data', '')
    
    if name in access_control:
        if requested_data in access_control[name]:
            return jsonify({"requested_data": data_store[requested_data]})
        else:
            return jsonify({"error": "Không tìm thấy dữ liệu hoặc không có quyền truy cập"}), 404
    else:
        return jsonify({"error": "Bạn không phải là nhân viên của nhà hàng vui lòng không truy cập."}), 403

if __name__ == '__main__':
    app.run(debug=True)
