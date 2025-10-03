from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

# Mock order data
orders = [
    {"order_id": 101, "user_id": 1, "item": "Laptop"},
    {"order_id": 102, "user_id": 2, "item": "Phone"}
]

SERVICE1_URL = "http://service1:5001/users"

@app.route('/orders')
def get_orders():
    return jsonify(orders)

@app.route('/orders/<int:order_id>')
def get_order(order_id):
    order = next((o for o in orders if o["order_id"] == order_id), None)
    if order:
        # Validate user by calling Service 1
        response = requests.get(f"{SERVICE1_URL}/{order['user_id']}")
        if response.status_code == 200:
            return jsonify(order)
        else:
            return jsonify({"error": "Invalid user for this order"}), 400
    else:
        return jsonify({"error": "Order not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
