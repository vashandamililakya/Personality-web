from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Persona API running 🚀"
    })

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = data.get("text", "")

    if not text:
        return jsonify({"error": "No text provided"}), 400

    if len(text) % 2 == 0:
        personality = "Introvert"
    else:
        personality = "Extrovert"

    return jsonify({
        "prediction": personality,
        "confidence": random.randint(70, 95)
    })

@app.route("/predict_image", methods=["POST"])
def predict_image():
    if "image" not in request.files:
        return jsonify({"error": "No image"}), 400

    return jsonify({
        "prediction": random.choice(["Introvert", "Extrovert"]),
        "confidence": random.randint(70, 95)
    })

if __name__ == "__main__":
    app.run(debug=True)