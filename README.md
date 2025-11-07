# Resume & Portfolio Rater

An AI-powered web application that analyzes resumes and provides detailed scoring, ATS compatibility checks, skill gap analysis, and actionable improvements.

![Resume Rater](https://img.shields.io/badge/Flask-3.1.2-green) ![Python](https://img.shields.io/badge/Python-3.11-blue) ![Tailwind](https://img.shields.io/badge/Tailwind-CSS-38B2AC)

## Features

### Core Analysis
- **ATS Compatibility Check** - Detects formatting issues and ensures your resume passes Applicant Tracking Systems
- **Skill Gap Analysis** - Compares your resume against job descriptions and identifies missing skills
- **Content Quality Scanner** - Detects passive voice, buzzwords, and analyzes readability
- **Keyword Optimization** - Identifies important keywords and shows relevance scoring
- **Job Description Matcher** - Shows compatibility score with specific job postings

### Advanced Analysis
- **Smart Suggestions** - Detailed, actionable recommendations for each resume section
- **Readability Analysis** - Flesch-Kincaid scoring and sentence structure analysis
- **Comprehensive Grading** - Letter grades (A-F) with detailed breakdown of scores

### User Interface
- **Drag & Drop Upload** - Easy file upload for PDF, DOCX, and TXT files
- **Visual Analytics** - Interactive charts showing skill distribution and keyword analysis
- **Dark/Light Mode** - Beautiful minimal black, white, and grey theme
- **Responsive Design** - Works perfectly on desktop, tablet, and mobile devices

## Tech Stack

**Backend:**
- Flask 3.1.2
- Python 3.11
- pdfplumber (PDF parsing)
- python-docx (DOCX parsing)
- spaCy (NLP analysis)
- textstat (readability scoring)

**Frontend:**
- HTML5, CSS3, JavaScript
- Tailwind CSS (styling)
- Chart.js (data visualization)

**Deployment:**
- Gunicorn WSGI server
- Render (cloud hosting)

## Installation

### Prerequisites
- Python 3.11+
- pip

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/resume-rater.git
   cd resume-rater
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

3. **Set environment variables**
   ```bash
   export SESSION_SECRET="your-secret-key"
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   ```
   http://localhost:5000
   ```

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions on deploying to Render via GitHub.

### Quick Deploy to Render

1. Push code to GitHub
2. Connect GitHub repo to Render
3. Set environment variables
4. Deploy automatically

## Usage

### Basic Analysis

1. Upload your resume (PDF, DOCX, or TXT)
2. Optionally paste a job description for job matching
3. Click "Analyze Resume"
4. View detailed results including:
   - Overall score
   - ATS compatibility score
   - Content quality score
   - Skill distribution chart
   - Top keywords
   - Detailed recommendations

### Job Matching

1. Upload your resume
2. Paste the target job description in the textarea
3. Get compatibility score and missing skills analysis


## Project Structure

```
resume-rater/
├── app.py                  # Flask application
├── backend/
│   ├── parsing.py          # Resume parsing (PDF, DOCX, TXT)
│   ├── ats_check.py        # ATS compatibility checker
│   ├── skill_analysis.py   # Skill extraction and gap analysis
│   ├── ai_suggestions.py   # Content quality and AI features
│   └── job_matcher.py      # Job description matching
├── templates/
│   └── index.html          # Main frontend template
├── static/
│   ├── css/
│   │   └── styles.css      # Custom styles
│   └── js/
│       └── app.js          # Frontend JavaScript
├── uploads/                # Temporary file storage
├── requirements.txt        # Python dependencies
├── Procfile               # Render deployment config
├── render.yaml            # Render service configuration
├── runtime.txt            # Python version specification
├── README.md              # This file
└── DEPLOYMENT.md          # Deployment guide
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `SESSION_SECRET` | Yes | Secret key for Flask sessions |

## API Endpoints

### `POST /analyze`
Analyzes an uploaded resume file.

**Parameters:**
- `resume` (file): Resume file (PDF, DOCX, or TXT)
- `job_description` (text, optional): Target job description

**Response:**
```json
{
  "success": true,
  "overall_score": 85.5,
  "ats_compatibility": {...},
  "skill_analysis": {...},
  "content_quality": {...},
  "job_match": {...}
}
```


## Features in Detail

### ATS Compatibility Check
- Detects problematic formatting (tables, special characters)
- Checks for required sections (Experience, Education, Skills)
- Analyzes readability and structure
- Provides actionable formatting suggestions

### Skill Analysis
- Extracts skills from resume using NLP
- Categorizes by type (Programming, Web, Data, DevOps, etc.)
- Compares against job description requirements
- Identifies skill gaps and missing keywords

### Content Quality
- Detects passive voice usage
- Identifies overused buzzwords
- Checks for repetitive terms
- Calculates Flesch-Kincaid readability scores
- Analyzes sentence structure

### Job Matching
- Calculates compatibility percentage
- Shows skill match percentage
- Lists missing skills and keywords
- Provides tailored improvement suggestions

## Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge

## License

MIT License - feel free to use this project for personal or commercial purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions:
1. Check [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
2. Review application logs in Render dashboard
3. Create an issue in the GitHub repository

## Roadmap

### Planned Features
- [ ] Resume version comparison
- [ ] PDF export of analysis report
- [ ] User accounts to save analysis history
- [ ] LinkedIn profile analysis
- [ ] Email integration for reports
- [ ] Multi-language support

## Acknowledgments

- Built with Flask and Python
- UI powered by Tailwind CSS
- Charts by Chart.js
- NLP by spaCy

---

**Made with ❤️ for job seekers everywhere**
