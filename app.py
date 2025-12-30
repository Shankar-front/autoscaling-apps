from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask App is Running", 200

@app.route("/health")
def health():
    return "OK", 200

@app.route("/users")
def users():
    return jsonify([
        {"id": 1, "name": "User One"},
        {"id": 2, "name": "User Two"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
