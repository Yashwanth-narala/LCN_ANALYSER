from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import shutil

from analyzer import run_cnn_analysis
from report_generator import generate_csv, generate_pdf

UPLOAD_FOLDER = 'static/uploads'
OUTPUT_FOLDER = 'static/output'

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
app = Flask(__name__)
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze_images():
    if 'images' not in request.files:
        return jsonify({"error": "No images uploaded"}), 400

    # Clear previous uploads
    shutil.rmtree(UPLOAD_FOLDER, ignore_errors=True)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Save uploaded images
    files = request.files.getlist('images')
    for f in files:
        f.save(os.path.join(UPLOAD_FOLDER, f.filename))

    try:
        # Run analysis
        analysis_result = run_cnn_analysis(UPLOAD_FOLDER)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Analysis failed", "details": str(e)}), 500

    # Save reports
    csv_path = os.path.join(OUTPUT_FOLDER, "results.csv")
    pdf_path = os.path.join(OUTPUT_FOLDER, "results.pdf")
    generate_csv(csv_path, analysis_result)
    generate_pdf(pdf_path, analysis_result)

    return jsonify({
        "metrics": analysis_result["metric_data"],
        "transitions": analysis_result["transitions"],
        "csv_url": request.host_url.rstrip('/') + "/download/csv",
        "pdf_url": request.host_url.rstrip('/') + "/download/pdf"
    })

@app.route('/download/csv', methods=['GET'])
def download_csv():
    path = os.path.join(OUTPUT_FOLDER, "results.csv")
    if not os.path.exists(path):
        return jsonify({"error": "CSV not found"}), 404
    return send_file(path, as_attachment=True, download_name="liquid_crystal_analysis.csv")

@app.route('/download/pdf', methods=['GET'])
def download_pdf():
    path = os.path.join(OUTPUT_FOLDER, "results.pdf")
    if not os.path.exists(path):
        return jsonify({"error": "PDF not found"}), 404
    return send_file(path, as_attachment=True, download_name="liquid_crystal_analysis.pdf")

if __name__ == '__main__':
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    app.run(debug=True)
