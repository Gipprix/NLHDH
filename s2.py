from flask import Flask, jsonify, request

app = Flask(__name__)

# Danh sách tên người dùng hợp lệ
valid_users = ['Son', 'Gippirx','A44593']

@app.route('/api/greet', methods=['POST'])
def greet():
    data = request.json
    name = data.get('name', 'World')
    
    if name in valid_users:
        return jsonify({"message": f"Hello, {name}! You have access to the server data."})
    else:
        return jsonify({"error": "You do not have permission to access the server."}), 403

if __name__ == '__main__':
    app.run(debug=True)
