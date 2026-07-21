from flask import Flask, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return send_from_directory(
        os.path.join(BASE_DIR, "templates"),
        "index.html"
    )

@app.route("/downloads/<path:filename>")
def downloads(filename):
    return send_from_directory(
        os.path.join(BASE_DIR, "static/downloads"),
        filename
    )

@app.route("/<path:filename>")
def pages(filename):
    return send_from_directory(
        os.path.join(BASE_DIR, "static/university"),
        filename
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)