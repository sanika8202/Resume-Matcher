from flask import Flask, render_template, request
from resume_parser.parser import extract_text
from nlp_engine.skill_extractor import extract_skills
from nlp_engine.matcher import calculate_tfidf_score



app = Flask(__name__)

with open("skills_list.txt") as f:
    skills_db = [skill.strip() for skill in f.readlines()]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        resume = request.files["resume"]
        jd_text = request.form["jd"].lower()

        resume_text = extract_text(resume)

        resume_skills = set(extract_skills(resume_text, skills_db))
        jd_skills = set(extract_skills(jd_text, skills_db))

        score = calculate_tfidf_score(resume_text, jd_text)
        missing_skills = jd_skills - resume_skills
        strengths = resume_skills & jd_skills

        suggestions = []
        if missing_skills:
            suggestions.append(
                "Add skills or projects related to: " + ", ".join(missing_skills)
            )
        if score < 50:
            suggestions.append("Improve resume by adding relevant experience")

        return render_template(
            "index.html",
            score=score,
            missing_skills=missing_skills,
            strengths=strengths,
            suggestions=suggestions
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
