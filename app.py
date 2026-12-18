
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit_complaint():
    name = request.form.get("name")
    category = request.form.get("category")
    location = request.form.get("location")
    description = request.form.get("description")

    return render_template(
        "success.html",
        name=name,
        category=category,
        location=location,
        description=description
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
