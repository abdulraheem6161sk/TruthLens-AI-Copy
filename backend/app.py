
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os
import uuid

# Create Flask application
app = Flask(__name__)
 
# Enable frontend-backend communication
CORS(app)

# Upload configuration
UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024

# Allowed media extensions
ALLOWED_EXTENSIONS = {
    "png", "jpg", "jpeg",
    "mp4", "avi", "mov",
    "mp3", "wav", "ogg"
}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# Check allowed file types
def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# Backend home page
@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Welcome to TruthLens AI Backend",
        "team": "THUNDER",
        "status": "Backend is running"
    })


# Media upload API
@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return jsonify({
            "error": "No file uploaded"
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "error": "Please select a file"
        }), 400

    if not allowed_file(file.filename):
        return jsonify({
            "error": "Unsupported file type"
        }), 400

    filename = secure_filename(file.filename)

    unique_name = str(uuid.uuid4()) + "_" + filename

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_name
    )

    file.save(filepath)

    return jsonify({
        "message": "File uploaded successfully",
        "filename": filename,
        "status": "Waiting for AI analysis",
        "team": "THUNDER"
    })


# Handle large file errors
@app.errorhandler(413)
def file_too_large(error):

    return jsonify({
        "error": "File size exceeds 50 MB limit"
    }), 413


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
