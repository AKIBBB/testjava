
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

COMMON_SKILLS = ["java", "spring", "python", "django", "react", "sql", "docker"]

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("text","").lower()
    found = [s for s in COMMON_SKILLS if s in text]
    score = (len(found)/len(COMMON_SKILLS))*100
    return jsonify({"score": round(score,2), "skills": found})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
