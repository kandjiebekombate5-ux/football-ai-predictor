from flask import Flask, request, jsonify
from predictor import predict_match

app = Flask(__name__)

@app.route("/")
def home():
    return "Football AI Predictor - Serveur actif"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}

    try:
        home_goals = float(data["home_goals"])
        away_goals = float(data["away_goals"])

        result = predict_match(home_goals, away_goals)

        return jsonify(result)

    except (KeyError, ValueError, TypeError):
        return jsonify({
            "error": "Veuillez fournir des moyennes de buts valides."
        }), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
