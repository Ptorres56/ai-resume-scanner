from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from services.pdf_reader import extract_text_from_pdf
from services.job_compare import compare_resume_to_job
from services.ai_suggestions import generate_ai_suggestions
from fpdf import FPDF
import tempfile
import os

app = Flask(__name__)
CORS(app)

@app.route("/scan", methods=["POST"])
def scan_resume():
    try:
        pdf_file = request.files.get("resume")
        job_text = request.form.get("job_description")

        if not pdf_file:
            return jsonify({"error": "No resume uploaded. Please upload a PDF file."}), 400

        if not job_text:
            return jsonify({"error": "Job description is required."}), 400

        resume_text = extract_text_from_pdf(pdf_file)

        results = compare_resume_to_job(resume_text, job_text)

        # --- AI SUGGESTIONS ---
        suggestions = generate_ai_suggestions(
            results["missing_keywords"],
            results["category_scores"],
            results["resume_keywords"]
        )

        results["ai_suggestions"] = suggestions

        return jsonify(results)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/download-report", methods=["POST"])
def download_report():
    """
    Generates a clean PDF report that the user can download.
    """

    data = request.get_json()
    if not data:
        return jsonify({"error": "Missing report data."}), 400

    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Arial", "B", 20)
    pdf.cell(0, 10, "AI Resume Scan Report", ln=True, align="C")

    pdf.ln(8)

    # Scores
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 8, f"Overall Match: {data['overall_score']}%", ln=True)
    pdf.cell(0, 8, f"TF-IDF Similarity: {data['tfidf_similarity']}%", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 8, "Category Scores:", ln=True)

    pdf.set_font("Arial", "", 12)
    for cat, score in data["category_scores"].items():
        pdf.cell(0, 8, f"- {cat.replace('_',' ').title()}: {score}%", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 8, "Missing Keywords:", ln=True)

    pdf.set_font("Arial", "", 12)
    for cat, keywords in data["missing_keywords"].items():
        kw_string = ", ".join(keywords) if keywords else "None 🎉"
        pdf.multi_cell(0, 6, f"- {cat.title()}: {kw_string}")

    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 8, "AI Suggestions:", ln=True)

    pdf.set_font("Arial", "", 12)
    for tip in data["ai_suggestions"]:
        pdf.multi_cell(0, 6, f"- {tip}")

    # Save temp file
    temp_path = tempfile.mktemp(suffix=".pdf")
    pdf.output(temp_path)

    return send_file(temp_path, as_attachment=True, download_name="resume_report.pdf")


if __name__ == "__main__":
    app.run(debug=True)


