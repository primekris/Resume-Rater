import os


# Set the folder name and create if it doesn't exist
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

import sys
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import traceback

sys.path.insert(0, os.path.dirname(__file__))

from backend.parsing import parse_resume, extract_contact_info
from backend.ats_check import check_ats_compatibility
from backend.skill_analysis import analyze_skills, optimize_keywords
from backend.ai_suggestions import analyze_content_quality, generate_section_suggestions
from backend.job_matcher import match_job_description

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
CORS(app)

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_resume():
    try:
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file provided'}), 400
        
        resume_file = request.files['resume']
        
        if resume_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(resume_file.filename):
            return jsonify({'error': 'Invalid file type. Please upload PDF, DOCX, or TXT'}), 400
        
        filename = secure_filename(resume_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        resume_file.save(file_path)
        
        file_extension = filename.rsplit('.', 1)[1].lower()
        
        resume_data = parse_resume(file_path, file_extension)
        
        ats_results = check_ats_compatibility(resume_data)
        
        job_description = request.form.get('job_description', '')
        skill_results = analyze_skills(resume_data, job_description if job_description else None)
        
        content_quality = analyze_content_quality(resume_data)
        
        contact_info = extract_contact_info(resume_data['raw_text'])
        
        job_match = None
        if job_description:
            job_match = match_job_description(resume_data, job_description)
        
        section_suggestions = {}
        for section_name, section_content in resume_data['sections'].items():
            if section_content:
                suggestions = generate_section_suggestions(section_name, section_content)
                if suggestions:
                    section_suggestions[section_name] = suggestions
        
        overall_score = calculate_overall_score(ats_results, content_quality, skill_results, job_match)
        
        try:
            os.remove(file_path)
        except:
            pass
        
        return jsonify({
            'success': True,
            'overall_score': overall_score,
            'ats_compatibility': ats_results,
            'skill_analysis': skill_results,
            'content_quality': content_quality,
            'contact_info': contact_info,
            'job_match': job_match,
            'section_suggestions': section_suggestions,
            'resume_data': {
                'word_count': resume_data['word_count'],
                'sections': {k: len(v) for k, v in resume_data['sections'].items() if v}
            }
        })
    
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': f'Error analyzing resume: {str(e)}'}), 500

def calculate_overall_score(ats_results, content_quality, skill_results, job_match):
    ats_score = ats_results['score']
    quality_score = content_quality['overall_quality_score']
    
    if job_match:
        match_score = job_match['compatibility_score']
        overall = (ats_score * 0.4) + (quality_score * 0.3) + (match_score * 0.3)
    else:
        overall = (ats_score * 0.5) + (quality_score * 0.5)
    
    return round(overall, 2)

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(host='0.0.0.0', port=5000, debug=True)
