from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(message="E-commerce backend is running")

@app.route("/products")
def products():
    return jsonify(products=["Laptop", "Mobile", "Headphones"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
