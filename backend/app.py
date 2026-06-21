from flask import Flask, request, jsonify
from flask_cors import CORS
from model import recommend_jobs

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "AI Job Recommender API is running"

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    skills = data.get("skills")

    print("Received skills:", skills)

    results = recommend_jobs(skills)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)