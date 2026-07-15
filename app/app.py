from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hola desde GitHub Actions CD!"


@app.route("/health")
def health():
    return {"status": "ok"}
