from flask import Flask, jsonify, render_template, request
import db

app = Flask(__name__)
db.reset_db()

#load home page
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/tasks")
def get_tasks():
    return jsonify(db.get_active_tasks())

@app.route("/tasks/add", methods=["POST"])
def add_task():
    data = request.get_json()
    name = data["name"]
    description = data["description"]
    ok = db.add_task(name, description)
    return jsonify({"success": ok}), (201 if ok else 400)


if __name__ == "__main__":
    app.run(debug=True)