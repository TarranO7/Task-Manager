from flask import Flask, jsonify, render_template, request
import db

app = Flask(__name__)
db.reset_db()

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)