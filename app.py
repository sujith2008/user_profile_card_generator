from flask import Flask, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", error=None)

@app.route("/profile", methods=["POST"])
def create_profile():
    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name or not bio or not image_url:
        return render_template(
            "index.html",
            error="Please fill in all three fields.",
            name=name,
            bio=bio,
            image_url=image_url
        ), 400

    parsed = urlparse(image_url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return render_template(
            "index.html",
            error="Please enter a valid image URL beginning with http:// or https://.",
            name=name,
            bio=bio,
            image_url=image_url
        ), 400

    profile = {"name": name, "bio": bio, "image_url": image_url}
    return render_template("profile.html", profile=profile)

if __name__ == "__main__":
    app.run(debug=True)