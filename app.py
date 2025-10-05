from flask import Flask, render_template, request
import os
from utils.extract_resume import extract_text_from_file, extract_skills
from utils.match_score import calculate_match

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    resume_file = request.files['resume']
    job_desc = request.form['jobdesc']

    if not resume_file or job_desc.strip() == "":
        return "Please upload a resume and enter a job description."

    file_path = os.path.join(app.config['UPLOAD_FOLDER'], resume_file.filename)
    resume_file.save(file_path)

    resume_text = extract_text_from_file(file_path)
    resume_skills = extract_skills(resume_text)
    match, missing = calculate_match(resume_skills, job_desc)

    return render_template('result.html',
                           score=match,
                           missing=missing,
                           skills=resume_skills)

if __name__ == '__main__':
    app.run(debug=True)
