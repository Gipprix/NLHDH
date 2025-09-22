from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

# Kết nối đến các cơ sở dữ liệu
def get_data_from_db(db_name, query, params=()):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

# Quyền truy cập dữ liệu cho từng người dùng
access_control = {
    'Faker': ['luong', 'danhgia', 'loinhuan'],
    'Ruler': ['luong', 'danhgia', 'loinhuan'],
    'Gipprix': ['luong', 'danhgia', 'loinhuan'],
    'Messi': ['luong', 'danhgia'],
    'Ronaldo': ['luong', 'danhgia'],
    'Donk': ['luong', 'danhgia'],
    'Zywoo': ['luong', 'danhgia'],
    'Chovy': ['luong', 'danhgia'],
    'Lil Uzi Vert': ['luong', 'danhgia']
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
            db_map = {
                'luong': 'luong.db',
                'danhgia': 'danhgia.db',
                'loinhuan': 'loinhuan.db'
            }
            db_name = db_map.get(requested_data)
            if db_name:
                if requested_data == 'luong':
                    query = 'SELECT salary FROM salaries WHERE name = ?'
                elif requested_data == 'danhgia':
                    query = 'SELECT rating FROM ratings WHERE name = ?'
                elif requested_data == 'loinhuan':
                    query = 'SELECT profit FROM profits WHERE week = ? AND month = ? AND year = ?'  # Thay đổi truy vấn phù hợp với cấu trúc của bảng trong loinhuan.db
                else:
                    return jsonify({"error": "Dữ liệu yêu cầu không hợp lệ."}), 400
                
                # Lấy dữ liệu phù hợp
                # Ví dụ, bạn có thể sử dụng (tuần, tháng, năm) như các tham số cho truy vấn
                if requested_data == 'loinhuan':
                    week = 'week 1'  # Thay đổi theo yêu cầu
                    month = 'June'   # Thay đổi theo yêu cầu
                    year = 2024      # Thay đổi theo yêu cầu
                    data_value = get_data_from_db(db_name, query, (week, month, year))
                else:
                    data_value = get_data_from_db(db_name, query, (name,))
                
                if data_value is not None:
                    return jsonify({"requested_data": data_value})
                else:
                    return jsonify({"error": "Không tìm thấy dữ liệu cho người dùng này."}), 404
            else:
                return jsonify({"error": "Không tìm thấy cơ sở dữ liệu cho yêu cầu của bạn"}), 404
        else:
            return jsonify({"error": "Không tìm thấy dữ liệu hoặc không có quyền truy cập"}), 404
    else:
        return jsonify({"error": "Bạn không phải là nhân viên của nhà hàng vui lòng không truy cập."}), 403

if __name__ == '__main__':
    app.run(debug=True)
