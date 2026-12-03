from flask import Flask, render_template, abort
from boards import BOARDS, COMPARISON

app = Flask(__name__)

@app.context_processor
def inject():
    return {"boards": BOARDS}

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/compare")
def compare():
    return render_template("compare.html", rows=COMPARISON)

@app.route("/<slug>")
def board(slug):
    if slug not in BOARDS:
        abort(404)
    return render_template("board.html", b=BOARDS[slug])

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
