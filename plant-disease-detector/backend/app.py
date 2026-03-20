from flask import Flask, render_template, request
import os
from predict import predict_image

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===============================
# Disease Information Dictionary
# ===============================
disease_info = {
    "Tomato Early blight leaf": {
        "cause": "Fungal infection caused by Alternaria solani in warm and humid conditions.",
        "treatment": "Remove infected leaves and spray Mancozeb or Chlorothalonil fungicide every 7–10 days."
    },
    "Tomato leaf late blight": {
        "cause": "Caused by Phytophthora infestans in cool and wet weather conditions.",
        "treatment": "Use copper-based fungicide and remove infected plants immediately."
    },
    "Tomato leaf": {
        "cause": "Healthy tomato leaf. No disease detected.",
        "treatment": "Maintain proper watering, sunlight and balanced fertilizer."
    },
    "Wheat leaf Healthy": {
        "cause": "Healthy wheat leaf. No disease detected.",
        "treatment": "Maintain good irrigation and field sanitation."
    },
    "Wheat leaf septoria": {
        "cause": "Fungal disease caused by Zymoseptoria tritici in cool and wet climate.",
        "treatment": "Apply Azoxystrobin or Propiconazole fungicide."
    },
    "Wheat leaf stripe_rust": {
        "cause": "Fungal disease caused by Puccinia striiformis in cool temperatures with high humidity.",
        "treatment": "Spray Tebuconazole or Propiconazole fungicide."
    }
}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        file = request.files["file"]
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        disease, confidence = predict_image(filepath)

        info = disease_info.get(disease, {
            "cause": "Information not available.",
            "treatment": "Consult agricultural expert."
        })

        return render_template(
            "index.html",
            prediction=disease,
            confidence=confidence,
            cause=info["cause"],
            treatment=info["treatment"],
            image_path=filepath
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)