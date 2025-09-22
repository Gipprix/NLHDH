from flask import Flask, jsonify, request

app = Flask(__name__)

# Danh sách tên người dùng hợp lệ
valid_users = ['Quanly']
ct=['Daubep','Boiban']

# Dữ liệu mẫu
data_store = {
    'data1': 'This is data 1',
    'data2': 'This is data 2',
    'data3': 'This is data 3'
}

@app.route('/api/greet', methods=['POST'])
def greet():
    data = request.json
    name = data.get('name', 'World')
    
    if name in valid_users:
        return jsonify({
            "message": f"Hello, {name}! You have access to the server data.",
            "data_options": list(data_store.keys())
        })
    else:
        return jsonify({"error": "You do not have permission to access the server."}), 403

@app.route('/api/get_data', methods=['POST'])
def get_data():
    data = request.json
    name = data.get('name', '')
    requested_data = data.get('requested_data', '')
    
    if name in valid_users:
        if requested_data in data_store:
            return jsonify({"requested_data": data_store[requested_data]})
        else:
            return jsonify({"error": "Requested data not found."}), 404
    else:
        return jsonify({"error": "You do not have permission to access the server."}), 403

if __name__ == '__main__':
    app.run(debug=True)
