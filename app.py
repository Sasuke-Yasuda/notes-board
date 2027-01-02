from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)

notes = []
next_id = 1


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/api/notes", methods=["GET"])
def get_notes():
    return jsonify(notes), 200


@app.route("/api/notes", methods=["POST"])
def add_note():
    global next_id

    data = request.get_json()

    if not data or not data.get("text"):
        return jsonify({"error": "Text is required"}), 400

    note = {
        "id": next_id,
        "text": data["text"]
    }

    notes.append(note)
    next_id += 1

    return jsonify(note), 201


@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return "", 204

    return jsonify({"error": "Note not found"}), 404