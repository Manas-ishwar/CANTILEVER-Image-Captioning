from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("<h2>Image Captioning – Coming Soon</h2>")

if __name__ == "__main__":
    app.run()
