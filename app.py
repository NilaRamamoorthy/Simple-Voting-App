from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Candidate list and votes
candidates = [
    {"id": 1, "name": "Alice", "votes": 0},
    {"id": 2, "name": "Bob", "votes": 0},
    {"id": 3, "name": "Charlie", "votes": 0}
]

@app.route("/")
def index():
    return render_template("index.html", candidates=candidates, title="Simple Voting App")

@app.route("/api/vote", methods=["POST"])
def vote():
    data = request.get_json()
    candidate_id = data.get("candidate_id")

    for candidate in candidates:
        if candidate["id"] == candidate_id:
            candidate["votes"] += 1
            return jsonify({"message": "Vote counted!"}), 200
    
    return jsonify({"error": "Invalid candidate"}), 400

@app.route("/api/results", methods=["GET"])
def results():
    total_votes = sum(c["votes"] for c in candidates) or 1  # avoid div/0
    results_data = [
        {
            "id": c["id"],
            "name": c["name"],
            "votes": c["votes"],
            "percentage": round((c["votes"] / total_votes) * 100, 1)
        }
        for c in candidates
    ]
    return jsonify(results_data)

if __name__ == "__main__":
    app.run(debug=False)
