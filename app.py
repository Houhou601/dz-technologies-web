
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    language = request.args.get("lang", "fr")

    if language not in ("fr", "ar"):
        language = "fr"

    return render_template(
        "index.html",
        language=language
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
