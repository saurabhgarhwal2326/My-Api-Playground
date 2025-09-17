from flask import Flask, render_template, request, jsonify
from data import profile_data, projects_data

app = Flask(__name__)

# --------- API Endpoints (Backend JSON) --------- #
@app.route("/api/profile")
def api_profile():
    return jsonify(profile_data)

@app.route("/api/projects")
def api_projects():
    return jsonify(projects_data)

@app.route("/api/search")
def api_search():
    skill = request.args.get("skill", "").lower()
    results = [
        p for p in projects_data if skill in [s.lower() for s in p["skills"]]
    ] if skill else []
    return jsonify(results)

# --------- Frontend Route --------- #
@app.route("/")
def home():
    skill = request.args.get("skill")
    search_results = None
    if skill:
        search_results = [
            p for p in projects_data if skill.lower() in [s.lower() for s in p["skills"]]
        ]
    return render_template("index.html", profile=profile_data, projects=projects_data, search_results=search_results)

if __name__ == "__main__":
    app.run(debug=True)
