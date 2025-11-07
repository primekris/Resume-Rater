import re
from typing import Dict, List, Set
from backend.skill_analysis import extract_skills, extract_keywords

def match_job_description(resume_data: Dict, job_description: str) -> Dict:
    resume_text = resume_data['raw_text'].lower()
    jd_lower = job_description.lower()
    
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_lower)
    
    resume_keywords = set([kw['word'] for kw in extract_keywords(resume_text, 50)])
    jd_keywords = set([kw['word'] for kw in extract_keywords(jd_lower, 50)])
    
    matching_skills = resume_skills.intersection(jd_skills)
    missing_skills = jd_skills - resume_skills
    
    matching_keywords = resume_keywords.intersection(jd_keywords)
    missing_keywords = jd_keywords - resume_keywords
    
    required_sections = extract_requirements(job_description)
    
    compatibility_score = calculate_compatibility(
        len(matching_skills),
        len(jd_skills),
        len(matching_keywords),
        len(jd_keywords)
    )
    
    suggestions = generate_match_suggestions(
        missing_skills,
        missing_keywords,
        required_sections,
        resume_data
    )
    
    return {
        'compatibility_score': compatibility_score,
        'matching_skills': list(matching_skills),
        'missing_skills': list(missing_skills),
        'matching_keywords': list(matching_keywords)[:20],
        'missing_keywords': list(missing_keywords)[:20],
        'skill_match_percentage': round((len(matching_skills) / len(jd_skills) * 100), 2) if jd_skills else 0,
        'keyword_match_percentage': round((len(matching_keywords) / len(jd_keywords) * 100), 2) if jd_keywords else 0,
        'requirements': required_sections,
        'suggestions': suggestions
    }

def extract_requirements(job_description: str) -> Dict:
    requirements = {
        'required_skills': [],
        'preferred_skills': [],
        'education': [],
        'experience_years': None
    }
    
    required_section = re.search(r'(?i)required.*?(?=preferred|qualifications|responsibilities|$)', 
                                  job_description, re.DOTALL)
    if required_section:
        requirements['required_skills'] = extract_bullet_points(required_section.group(0))
    
    preferred_section = re.search(r'(?i)preferred.*?(?=required|qualifications|responsibilities|$)', 
                                   job_description, re.DOTALL)
    if preferred_section:
        requirements['preferred_skills'] = extract_bullet_points(preferred_section.group(0))
    
    years_match = re.search(r'(\d+)\+?\s*years?\s+(?:of\s+)?experience', job_description.lower())
    if years_match:
        requirements['experience_years'] = int(years_match.group(1))
    
    education_keywords = ['bachelor', 'master', 'phd', 'degree', 'bs', 'ms', 'mba']
    for keyword in education_keywords:
        if keyword in job_description.lower():
            requirements['education'].append(keyword)
    
    return requirements

def extract_bullet_points(text: str) -> List[str]:
    lines = text.split('\n')
    bullets = []
    
    for line in lines:
        line = line.strip()
        if line and (line.startswith('-') or line.startswith('•') or line.startswith('*')):
            bullets.append(line.lstrip('-•* '))
        elif line and len(line) > 10 and len(bullets) < 10:
            bullets.append(line)
    
    return bullets[:10]

def calculate_compatibility(matching_skills_count: int, total_jd_skills: int,
                            matching_keywords_count: int, total_jd_keywords: int) -> int:
    if total_jd_skills == 0 and total_jd_keywords == 0:
        return 50
    
    skill_score = (matching_skills_count / total_jd_skills * 60) if total_jd_skills > 0 else 30
    keyword_score = (matching_keywords_count / total_jd_keywords * 40) if total_jd_keywords > 0 else 20
    
    total_score = skill_score + keyword_score
    
    return min(100, int(total_score))

def generate_match_suggestions(missing_skills: Set[str], missing_keywords: Set[str],
                               requirements: Dict, resume_data: Dict) -> List[Dict]:
    suggestions = []
    
    if missing_skills:
        top_missing = list(missing_skills)[:5]
        suggestions.append({
            'category': 'Skills Gap',
            'severity': 'high',
            'message': f'Add these key skills mentioned in the job description: {", ".join(top_missing)}',
            'action': 'Update your Skills section to include relevant missing skills'
        })
    
    if missing_keywords:
        top_keywords = list(missing_keywords)[:5]
        suggestions.append({
            'category': 'Keywords',
            'severity': 'medium',
            'message': f'Include these important keywords: {", ".join(top_keywords)}',
            'action': 'Naturally incorporate these keywords into your experience and summary sections'
        })
    
    if requirements.get('experience_years'):
        required_years = requirements['experience_years']
        suggestions.append({
            'category': 'Experience',
            'severity': 'high',
            'message': f'Job requires {required_years}+ years of experience',
            'action': 'Clearly highlight your years of relevant experience in your summary'
        })
    
    if requirements.get('education'):
        suggestions.append({
            'category': 'Education',
            'severity': 'medium',
            'message': f'Ensure your education section mentions: {", ".join(requirements["education"])}',
            'action': 'Verify your education credentials are clearly stated'
        })
    
    resume_sections = resume_data.get('sections', {})
    if not resume_sections.get('summary'):
        suggestions.append({
            'category': 'Summary',
            'severity': 'high',
            'message': 'Add a professional summary tailored to this job description',
            'action': 'Create a 2-3 sentence summary highlighting how your experience matches the role'
        })
    
    return suggestions

def analyze_job_title_match(resume_text: str, job_title: str) -> Dict:
    resume_lower = resume_text.lower()
    title_words = set(job_title.lower().split())
    
    title_words.discard('and')
    title_words.discard('or')
    title_words.discard('the')
    
    matches = sum(1 for word in title_words if word in resume_lower)
    match_percentage = (matches / len(title_words) * 100) if title_words else 0
    
    return {
        'match_percentage': round(match_percentage, 2),
        'matching_words': matches,
        'total_words': len(title_words)
    }
