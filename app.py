"""
FaceZoomApp — Flask Backend
============================
Setup & Run Guide:
  1. Install dependency:
       pip install flask
  2. Start the server:
       python app.py
  3. Open your browser and navigate to:
       http://127.0.0.1:5000
  4. Allow camera permissions when prompted.
     Works best in Chrome or Edge on localhost.

All computer vision (hand gesture + face detection) runs entirely
in the browser via MediaPipe loaded from CDN — no heavy Python CV
libraries required.
"""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    """Serve the main application page."""
    return render_template("index.html")


if __name__ == "__main__":
    print("=" * 50)
    print("  FaceZoomApp running at http://127.0.0.1:5000")
    print("  Press Ctrl+C to stop.")
    print("=" * 50)
    # debug=False for production-like stability; use_reloader=False prevents
    # the camera from being opened twice during development restarts.
    app.run(host="127.0.0.1", port=5000, debug=False)
