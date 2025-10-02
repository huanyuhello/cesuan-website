from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/download/<path:filename>")
def download_file(filename):
    download_dir = os.path.join(app.static_folder, "download")
    return send_from_directory(download_dir, filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
