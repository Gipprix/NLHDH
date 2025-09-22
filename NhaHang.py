from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

# Kết nối đến các cơ sở dữ liệu
def get_data_from_db(db_name, query, params=()):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def insert_data_into_db(db_name, query, params=()):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()

# Quyền truy cập dữ liệu cho NhanVienNhaHang
access_control_nvnh = {
    'Faker': ['Food', '1', '2', '3', '4', '5'],
    'Ruler': ['Food', '1', '2', '3', '4', '5'],
    'Gipprix': ['Food', 'AddFood', '1', '2', '3', '4', '5'],
    'Messi': ['Food', '1', '2', '3', '4', '5'],
    'Ronaldo': ['Food', '1', '2', '3', '4', '5'],
    'Donk': ['Food', '1', '2', '3', '4', '5'],
    'Zywoo': ['Food', '1', '2', '3', '4', '5'],
    'Chovy': ['Food', '1', '2', '3', '4', '5'],
    'Lil Uzi Vert': ['Food','1', '2', '3', '4', '5']
}

@app.route('/api/nvnh/get_data', methods=['POST'])
def nvnh_get_data():
    data = request.json
    name = data.get('name', '')
    requested_data = data.get('requested_data', '')

    if name in access_control_nvnh:
        if requested_data in access_control_nvnh[name]:
            db_map = {
                'Food': 'Food.db',
                '1': 'Order.db',
                '2': 'Order.db',
                '3': 'Order.db',
                '4': 'Order.db',
                '5': 'Order.db'
            }
            db_name = db_map.get(requested_data)
            if db_name:
                if requested_data == 'Food':
                    query = 'SELECT name, price FROM Food'
                    data_value = get_data_from_db(db_name, query)
                    return jsonify({"requested_data": data_value})
                elif requested_data in db_map:
                    query = f'SELECT * FROM table_{requested_data}'
                    data_value = get_data_from_db(db_name, query)
                    return jsonify({"requested_data": data_value})
                else:
                    return jsonify({"error": "Dữ liệu yêu cầu không hợp lệ."}), 400
            else:
                return jsonify({"error": "Không tìm thấy cơ sở dữ liệu cho yêu cầu của bạn"}), 404
        else:
            return jsonify({"error": "Không tìm thấy dữ liệu hoặc không có quyền truy cập"}), 404
    else:
        return jsonify({"error": "Bạn không phải là nhân viên của nhà hàng vui lòng không truy cập."}), 403

@app.route('/api/khachhang/order', methods=['POST'])
def khachhang_order():
    data = request.json
    quantities = data.get('quantities', {})
    table_number = data.get('table_number', '')

    if not table_number:
        return jsonify({"error": "Thiếu số bàn."}), 400

    if not table_number.isdigit() or int(table_number) not in range(1, 6):
        return jsonify({"error": "Số bàn không hợp lệ."}), 400

    table_number = int(table_number)

    food_query = 'SELECT name, price FROM Food'
    food_items = get_data_from_db('Food.db', food_query)
    food_dict = {item[0]: item[1] for item in food_items}

    orders = []
    total_price = 0

    for food_name, price in food_dict.items():
        quantity = quantities.get(food_name, 0)
        if quantity > 0:
            total_price += price * quantity
            orders.append((food_name, quantity))

    if not orders:
        return jsonify({"error": "Chưa chọn món ăn nào."}), 400

    try:
        conn = sqlite3.connect('Order.db')
        cursor = conn.cursor()

        delete_old_order_query = f'DELETE FROM table_{table_number}'
        cursor.execute(delete_old_order_query)

        insert_order_query = f'INSERT INTO table_{table_number} (food_name, quantity) VALUES (?, ?)'
        for order in orders:
            cursor.execute(insert_order_query, order)

        insert_invoice_query = f'INSERT INTO table_{table_number} (food_name, quantity) VALUES ("Hóa đơn", ?)'
        cursor.execute(insert_invoice_query, (total_price,))

        conn.commit()
        conn.close()

        return jsonify({"message": "Đơn hàng đã được ghi nhận và ghi đè lên đơn hàng cũ.", "price": total_price})
    except Exception as e:
        return jsonify({"error": f"Đã xảy ra lỗi: {str(e)}"}), 500

@app.route('/api/nvnh/add_food', methods=['POST'])
def add_food():
    data = request.json
    name = data.get('name', '')
    new_food_name = data.get('new_food_name', '')
    new_food_price = data.get('new_food_price', 0)

    if name in access_control_nvnh and 'AddFood' in access_control_nvnh[name]:
        if new_food_name and new_food_price > 0:
            try:
                insert_query = 'INSERT INTO Food (name, price) VALUES (?, ?)'
                insert_data_into_db('Food.db', insert_query, (new_food_name, new_food_price))
                return jsonify({"message": "Món ăn đã được thêm thành công."})
            except Exception as e:
                return jsonify({"error": f"Đã xảy ra lỗi: {str(e)}"}), 500
        else:
            return jsonify({"error": "Tên món ăn hoặc giá không hợp lệ."}), 400
    else:
        return jsonify({"error": "Bạn không có quyền thêm món ăn."}), 403

if __name__ == '__main__':
    app.run(debug=True)