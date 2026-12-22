
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

# Allow website to communicate with backend
CORS(app)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024

ALLOWED_EXTENSIONS = {
    "png", "jpg", "jpeg",
    "mp4", "avi", "mov",
    "mp3", "wav", "ogg"
}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to TruthLens AI Backend",
        "team": "THUNDER",
        "status": "Backend is running"
    })


@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Select a file"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type"}), 400

    filename = secure_filename(file.filename)
    unique_name = str(uuid.uuid4()) + "_" + filename

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_name
    )

    file.save(filepath)

    return jsonify({
        "message": "Upload successful",
        "filename": filename,
        "status": "Waiting for AI analysis"
    })


if __name__ == "__main__":
    app.run(debug=True)
