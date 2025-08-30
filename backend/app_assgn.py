from flask import Flask, jsonify
from app import read_names

app = Flask('__name__')
@app.route('/')
def index():
    return "The First Assignment of Flask Tutorial"
@app.route('/api', methods=['GET'])
def api():
    names = read_names()
    names={
        'names': names
    }
    return jsonify(names)

app.run(debug=True, port=8000)