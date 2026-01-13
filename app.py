from flask import Flask, request, jsonify
from flask_cors import CORS
from logic import analyze_text # logic.py se function liya

app = Flask(__name__)
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    message = data.get("message", "")
    result = analyze_text(message)
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)