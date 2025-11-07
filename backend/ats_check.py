import re
from typing import Dict, List

def check_ats_compatibility(resume_data: Dict) -> Dict:
    text = resume_data['raw_text']
    sections = resume_data['sections']
    
    score = 100
    issues = []
    warnings = []
    recommendations = []
    
    required_sections = {
        'name': sections.get('name', ''),
        'experience': sections.get('experience', ''),
        'education': sections.get('education', ''),
        'skills': sections.get('skills', '')
    }
    
    for section_name, section_content in required_sections.items():
        if not section_content or len(section_content.strip()) < 10:
            score -= 20
            issues.append(f"CRITICAL: Missing or incomplete {section_name.capitalize()} section - required by 99% of ATS systems")
        elif len(section_content.strip()) < 50 and section_name in ['experience', 'education']:
            score -= 10
            warnings.append(f"{section_name.capitalize()} section is too brief - add more details for better ATS parsing")
    
    if not sections.get('summary', ''):
        score -= 8
        warnings.append("Missing Professional Summary/Objective - highly recommended for ATS optimization")
    
    formatting_issues = check_formatting(text)
    score -= len(formatting_issues) * 8
    issues.extend(formatting_issues)
    
    length_check = check_resume_length(text)
    if length_check['too_short']:
        score -= 12
        warnings.append(f"Resume is too short ({length_check['word_count']} words) - aim for 400-800 words for optimal ATS scoring")
    elif length_check['too_long']:
        score -= 8
        warnings.append(f"Resume is too long ({length_check['word_count']} words) - keep it concise (max 2 pages/800 words)")
    
    readability_score = check_readability(text)
    if readability_score < 60:
        score -= 15
        issues.append(f"Poor readability score: {readability_score}/100 - simplify language and sentence structure")
    elif readability_score < 75:
        score -= 8
        warnings.append(f"Moderate readability score: {readability_score}/100 - consider simplifying complex sentences")
    
    contact_check = check_contact_info(text)
    if not contact_check['has_email']:
        score -= 15
        issues.append("CRITICAL: Missing email address - required for ATS processing")
    if not contact_check['has_phone']:
        score -= 10
        warnings.append("Missing phone number - recommended for complete contact information")
    if not contact_check.get('has_linkedin'):
        score -= 5
        recommendations.append("Add LinkedIn profile URL for enhanced professional presence")
    
    section_headers = check_section_headers(text)
    if section_headers['score'] < 50:
        score -= 15
        issues.append("Poor section organization - use clear standard headers (EXPERIENCE, EDUCATION, SKILLS, etc.)")
    elif section_headers['score'] < 75:
        score -= 8
        warnings.append("Section headers could be clearer - use conventional names for better ATS parsing")
    
    bullet_check = check_bullet_points(text)
    if bullet_check['has_bullets']:
        if bullet_check['count'] < 5:
            score -= 10
            warnings.append("Use more bullet points in experience section - aim for 3-5 per job")
    else:
        score -= 12
        issues.append("No bullet points detected - use bullet points for better ATS readability")
    
    date_check = check_dates(text)
    if not date_check['has_dates']:
        score -= 10
        warnings.append("No dates found - include employment/education dates for ATS completeness")
    
    score = max(0, min(100, score))
    
    grade = 'A' if score >= 90 else 'B' if score >= 80 else 'C' if score >= 70 else 'D' if score >= 60 else 'F'
    
    return {
        'score': score,
        'grade': grade,
        'issues': issues,
        'warnings': warnings,
        'recommendations': recommendations,
        'readability': readability_score,
        'has_required_sections': len([i for i in issues if 'CRITICAL' in i]) == 0,
        'formatting_check': {
            'clean': len(formatting_issues) == 0,
            'issues_count': len(formatting_issues)
        },
        'detailed_scores': {
            'sections': 100 - (len(issues) * 5),
            'formatting': 100 - (len(formatting_issues) * 8),
            'readability': readability_score,
            'contact_info': 100 if contact_check['has_email'] and contact_check['has_phone'] else 75,
            'structure': section_headers['score']
        }
    }

def check_formatting(text: str) -> List[str]:
    issues = []
    
    if re.search(r'[^\x00-\x7F]{3,}', text):
        issues.append("Contains non-ASCII special characters (icons, symbols) - replace with text for ATS compatibility")
    
    if text.count('|') > 5:
        issues.append("Excessive use of pipe characters (|) - avoid complex table layouts, use simple lists instead")
    
    if text.count('\t') > 10:
        issues.append("Contains tab characters - use spaces for indentation to ensure consistent ATS parsing")
    
    lines = text.split('\n')
    very_long_lines = [line for line in lines if len(line) > 120]
    if len(very_long_lines) > 5:
        issues.append(f"Found {len(very_long_lines)} very long lines (>120 chars) - indicates table/column formatting that ATS cannot parse")
    
    if re.search(r'[^\w\s]{10,}', text):
        issues.append("Contains long sequences of special characters - remove decorative elements and borders")
    
    if re.search(r'[\u2022\u2023\u2043\u204C\u204D\u2219]{2,}', text):
        issues.append("Multiple bullet characters in sequence - use standard dashes or asterisks")
    
    short_lines = [line for line in lines if 0 < len(line.strip()) < 3]
    if len(short_lines) > 10:
        issues.append(f"Too many very short lines ({len(short_lines)}) - may indicate poor formatting or excessive spacing")
    
    if text.count('___') > 0 or text.count('---') > 3:
        issues.append("Contains underscores or dashes as separators - remove decorative lines")
    
    if re.search(r'\d{4}\s*[-–—]\s*\d{4}', text):
        pass
    else:
        if re.search(r'[–—]', text):
            issues.append("Using em-dash or en-dash - use standard hyphen (-) for better compatibility")
    
    return issues

def check_readability(text: str) -> int:
    words = text.split()
    if len(words) == 0:
        return 0
    
    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if s.strip()]
    
    if len(sentences) == 0:
        return 50
    
    avg_sentence_length = len(words) / len(sentences)
    
    long_words = len([w for w in words if len(w) > 7])
    long_word_ratio = long_words / len(words) if words else 0
    
    score = 100
    
    if avg_sentence_length > 25:
        score -= 20
    elif avg_sentence_length > 20:
        score -= 10
    
    if long_word_ratio > 0.3:
        score -= 15
    elif long_word_ratio > 0.2:
        score -= 10
    
    return max(0, min(100, score))

def check_contact_info(text: str) -> Dict:
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    linkedin_pattern = r'linkedin\.com/in/[\w-]+'
    
    has_email = bool(re.search(email_pattern, text))
    has_phone = bool(re.search(phone_pattern, text))
    has_linkedin = bool(re.search(linkedin_pattern, text, re.IGNORECASE))
    
    return {
        'has_email': has_email,
        'has_phone': has_phone,
        'has_linkedin': has_linkedin
    }

def check_section_headers(text: str) -> Dict:
    standard_headers = [
        r'(?i)^(summary|objective|profile)',
        r'(?i)^(experience|work\s+history|employment)',
        r'(?i)^(education|academic)',
        r'(?i)^(skills|technical\s+skills)'
    ]
    
    found_headers = 0
    for pattern in standard_headers:
        if re.search(pattern, text, re.MULTILINE):
            found_headers += 1
    
    score = (found_headers / len(standard_headers)) * 100
    
    return {
        'score': score,
        'found_count': found_headers,
        'total_expected': len(standard_headers)
    }

def check_resume_length(text: str) -> Dict:
    words = text.split()
    word_count = len(words)
    
    return {
        'word_count': word_count,
        'too_short': word_count < 300,
        'too_long': word_count > 900,
        'optimal': 400 <= word_count <= 800
    }

def check_bullet_points(text: str) -> Dict:
    bullet_patterns = [r'^\s*[-•*]\s', r'^\s*\d+\.\s']
    
    lines = text.split('\n')
    bullet_count = 0
    
    for line in lines:
        for pattern in bullet_patterns:
            if re.match(pattern, line):
                bullet_count += 1
                break
    
    return {
        'has_bullets': bullet_count > 0,
        'count': bullet_count
    }

def check_dates(text: str) -> Dict:
    date_patterns = [
        r'\d{4}\s*[-–]\s*\d{4}',
        r'\d{4}\s*[-–]\s*Present',
        r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}',
        r'\d{1,2}/\d{4}'
    ]
    
    has_dates = False
    for pattern in date_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            has_dates = True
            break
    
    return {
        'has_dates': has_dates
    }
