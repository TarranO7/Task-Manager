from flask import Flask, jsonify, render_template, request
import db

app = Flask(__name__)
db.init_db()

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

@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def edit_task(task_id):
    data = request.get_json()
    column = data["column"]
    value = data["value"]

    if column == "name":
        ok = db.edit_task_name(task_id, value)
    elif column == "description":
        ok = db.edit_task_description(task_id, value)
    else:
        return jsonify({"success": False}), 400

    return jsonify({"success": ok}), (200 if ok else 400)

if __name__ == "__main__":
    app.run(debug=True)