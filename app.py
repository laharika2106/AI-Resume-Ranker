from flask import Flask, render_template, request, send_file
import os
import pandas as pd
from PyPDF2 import PdfReader
from openpyxl.styles import Font, PatternFill, Alignment

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

SKILL_WEIGHTS = {
    "python":20,
    "java":15,
    "c":10,
    "c++":10,
    "html":8,
    "css":8,
    "javascript":10,
    "react":12,
    "node":12,
    "flask":18,
    "django":18,
    "sql":15,
    "mysql":12,
    "mongodb":12,
    "machine learning":20,
    "deep learning":20,
    "pandas":15,
    "numpy":15,
    "excel":8,
    "power bi":10,
    "git":8,
    "github":5,
    "docker":12,
    "aws":15,
    "azure":15,
    "tensorflow":20,
    "opencv":15
}


def extract_text_from_pdf(pdf_path):
    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text.lower() + " "

    except Exception as e:
        print(e)

    return text


def extract_skills(text):

    skills = []

    text = text.lower()

    for skill in SKILL_WEIGHTS:

        if skill in text:
            skills.append(skill)

    return sorted(list(set(skills)))


def calculate_score(job_skills, resume_skills):

    total_weight = 0
    matched_weight = 0
    matched = []

    for skill in job_skills:

        total_weight += SKILL_WEIGHTS.get(skill, 0)

        if skill in resume_skills:

            matched_weight += SKILL_WEIGHTS.get(skill, 0)
            matched.append(skill)

    if total_weight == 0:
        return 0, matched

    score = (matched_weight / total_weight) * 100

    return round(score, 2), matched
@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        job_description = request.form["job_description"]

        resumes = request.files.getlist("resumes")

        job_skills = extract_skills(job_description)

        candidates = []

        for resume in resumes:

            if resume.filename == "":
                continue

            filepath = os.path.join(
                UPLOAD_FOLDER,
                resume.filename
            )

            resume.save(filepath)

            resume_text = extract_text_from_pdf(filepath)

            resume_skills = extract_skills(resume_text)

            score, matched = calculate_score(
                job_skills,
                resume_skills
            )

            candidates.append({

                "Candidate": resume.filename,

                "Skills Found": ", ".join(resume_skills),

                "Matching Skills": ", ".join(matched),

                "Skill Match %": score,

                "Overall Score": score

            })

        if len(candidates) == 0:
            return render_template("index.html")

        df = pd.DataFrame(candidates)

        df = df.sort_values(
            by="Overall Score",
            ascending=False
        )

        df.insert(
            0,
            "Rank",
            range(1, len(df) + 1)
        )

        output = os.path.join(
            OUTPUT_FOLDER,
            "ranked_candidates.xlsx"
        )
        with pd.ExcelWriter(
            output,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name="Candidate Ranking",
                index=False
            )

            worksheet = writer.sheets["Candidate Ranking"]

            # Header Style
            header_fill = PatternFill(
                fill_type="solid",
                start_color="2563EB",
                end_color="2563EB"
            )

            header_font = Font(
                bold=True,
                color="FFFFFF"
            )

            center = Alignment(
                horizontal="center",
                vertical="center"
            )

            for cell in worksheet[1]:
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = center

            # Auto-size columns
            for column in worksheet.columns:

                max_length = 0

                column_letter = column[0].column_letter

                for cell in column:

                    try:
                        if cell.value:
                            max_length = max(
                                max_length,
                                len(str(cell.value))
                            )
                    except:
                        pass

                worksheet.column_dimensions[
                    column_letter
                ].width = max_length + 5

            # Color Overall Score column (F)
            green_fill = PatternFill(
                fill_type="solid",
                start_color="C6EFCE",
                end_color="C6EFCE"
            )

            yellow_fill = PatternFill(
                fill_type="solid",
                start_color="FFEB9C",
                end_color="FFEB9C"
            )

            red_fill = PatternFill(
                fill_type="solid",
                start_color="FFC7CE",
                end_color="FFC7CE"
            )

            for row in range(2, worksheet.max_row + 1):

                score = worksheet[f"F{row}"].value

                if score >= 80:
                    worksheet[f"F{row}"].fill = green_fill

                elif score >= 50:
                    worksheet[f"F{row}"].fill = yellow_fill

                else:
                    worksheet[f"F{row}"].fill = red_fill

        # Dashboard Statistics
        top_candidate = df.iloc[0].to_dict()

        total_candidates = len(df)

        highest_score = df["Overall Score"].max()

        average_score = round(
            df["Overall Score"].mean(),
            2
        )

        return render_template(
            "index.html",
            table=df.to_html(
                classes="table",
                index=False,
                escape=False
            ),
            top=top_candidate,
            total=total_candidates,
            highest=highest_score,
            average=average_score
        )

    return render_template("index.html")


@app.route("/download")
def download():

    return send_file(
        os.path.join(
            OUTPUT_FOLDER,
            "ranked_candidates.xlsx"
        ),
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)