from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from PIL import Image
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")  # Serve the frontend from Flask

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.form.get("text")
    image = request.files.get("image")

    response = "No issue detected."

    if text:
        response = "Based on symptoms, crop may have fungal infection."

    if image:
        img = Image.open(image)
        img.save(os.path.join(UPLOAD_FOLDER, image.filename))
        response = "Image received. Possible leaf disease detected."

    return jsonify({"result": response})

if __name__ == "__main__":
    app.run(debug=True)
