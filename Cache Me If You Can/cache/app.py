from flask import Flask, request

app = Flask(__name__)

FLAG = "DISA{cache_poisoning_101}"
CACHE = {}

def cache_key():
    return request.path


@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Cache Service</title>
    </head>
    <body>
        <h1>Caching service online</h1>
        <p>Fast responses guaranteed!</p>

        <script>
            fetch('/flag')
                .then(response => response.text())
                .then(data => console.log(data));
        </script>
    </body>
    </html>
    """


@app.route("/flag")
def flag():
    key = cache_key()

    # Admin request poisons cache
    if request.args.get("admin") == "true":
        content = f"FLAG: {FLAG}"
        CACHE[key] = content
        return content

    # Return cached content
    if key in CACHE:
        return CACHE[key]

    return "FLAG: access denied"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)