An AI-based web application that compares a candidate’s resume with a Job Description (JD) and provides meaningful insights such as a match score, missing skills, strengths, and suggestions for improvement.



Features:

-Upolad resume in PDF or TXT format

-Paste job description text

-Extract skills using keyword-based NLP techniques

-Calculate resume–JD match score

\-Display missing skills, strengths, and improvement suggestions

\-Simple and clean user interface





Tech Stack:

\-Python

\-Flask

\-HTML / CSS

\-Natural Language Processing (Skill Matching)

\-pdfplumber (for PDF text extraction)





How It Works:

\-The user uploads a resume and pastes the job description

\-Text is extracted from the resume (PDF or TXT)

\-Skills are identified from a predefined skill database

\-Resume skills are compared with job description skills





The application displays:

\-Match score

\-Missing skills

\-Strengths

\-Resume improvement suggestions



How to Run the Project:

\-python -m venv venv

\-venv\\Scripts\\activate

\-pip install -r requirements.txt

\-python app.py





Open your browser and go to:

http://127.0.0.1:5000





Future Enhancements



\-TF-IDF based semantic similarity matching



\-Advanced NLP using spaCy or BERT



\-User login and resume history tracking



\-ATS-friendly resume scoring









