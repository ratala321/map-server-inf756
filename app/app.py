from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
  return jsonify("""[
    {
      "id": 201,
      "name": "sample",
      "gridConfig": { "width": 3, "height": 3 },
      "tiles": [
        0, 0, 0,
        0, 0, 0,
        0, 0, 0
      ]
    }
  ]"""), 200