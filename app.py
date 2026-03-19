from flask import Flask, request, jsonify
import services

app = Flask(__name__)

@app.route("/tasks", methods=["POST"])
def create():
    data = request.json
    task = services.create_task(data["title"])
    return jsonify(task)

@app.route("/tasks", methods=["GET"])
def get_all():
    return jsonify(services.get_tasks())

@app.route("/tasks/<int:id>", methods=["GET"])
def get_one(id):
    task = services.get_task(id)
    if task:
        return jsonify(task)
    return {"error": "Not found"}, 404

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete(id):
    services.delete_task(id)
    return {"message": "Deleted"}

if __name__ == "__main__":
    app.run(debug=True)