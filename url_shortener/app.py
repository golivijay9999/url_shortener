from flask import Flask, render_template, request, redirect
import random
import string

app = Flask(__name__)

# Stores short URL and original URL
url_database = {}


# Generate random short code
def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits

    while True:
        code = ''.join(random.choice(characters) for _ in range(length))
        if code not in url_database:
            return code


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":

        original_url = request.form["url"]

        short_code = generate_short_code()

        url_database[short_code] = original_url

        short_url = request.host_url + short_code

        return render_template(
            "result.html",
            original_url=original_url,
            short_url=short_url
        )

    return render_template("index.html")


@app.route("/<short_code>")
def redirect_url(short_code):

    if short_code in url_database:
        return redirect(url_database[short_code])

    return "<h2>URL Not Found</h2>"


if __name__ == "__main__":
    app.run(debug=True)