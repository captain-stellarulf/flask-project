from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/greeting")
def greeting():
    return render_template("greeting.html")


@app.route("/greet", methods=["POST"])
def greet():
    username = request.form.get("username")
    return f"Hello, {username}!"
