from flask import Flask, render_template, send_from_directory, url_for

import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/files")
@app.route("/files/")
def files_index():
    files = os.listdir("static/files")

    listing = "<h2>Index of /files</h2><ul>"
    for f in files:
        listing += f'<li><a href="/files/{f}">{f}</a></li>'
    listing += "</ul>"

    return listing


@app.route("/files/<path:filename>")
def files(filename):
    return send_from_directory("static/files", filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
