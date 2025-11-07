import re
from typing import Dict, List, Set, Optional
from collections import Counter

COMMON_SKILLS = {
    'Programming Languages': [
        'Python', 'JavaScript', 'Java', 'C++', 'C#', 'Ruby', 'PHP', 'Swift', 'Kotlin', 'Go',
        'Rust', 'TypeScript', 'Scala', 'R', 'MATLAB', 'Perl', 'Shell', 'Bash'
    ],
    'Web Technologies': [
        'HTML', 'CSS', 'React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask', 'FastAPI',
        'Express.js', 'Next.js', 'Nuxt.js', 'jQuery', 'Bootstrap', 'Tailwind', 'Redux', 'GraphQL'
    ],
    'Data & AI': [
        'Machine Learning', 'Deep Learning', 'TensorFlow', 'PyTorch', 'Keras', 'Scikit-learn',
        'Pandas', 'NumPy', 'Data Analysis', 'Data Science', 'NLP', 'Computer Vision', 'AI'
    ],
    'Databases': [
        'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Cassandra', 'DynamoDB', 'SQLite',
        'Oracle', 'MariaDB', 'Elasticsearch', 'Firebase'
    ],
    'DevOps & Cloud': [
        'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'CI/CD', 'Terraform',
        'Ansible', 'Git', 'GitHub', 'GitLab', 'Linux', 'Nginx', 'Apache'
    ],
    'Mobile Development': [
        'iOS', 'Android', 'React Native', 'Flutter', 'Xamarin', 'Swift', 'Kotlin'
    ],
    'Soft Skills': [
        'Leadership', 'Communication', 'Teamwork', 'Problem Solving', 'Critical Thinking',
        'Project Management', 'Agile', 'Scrum', 'Time Management', 'Collaboration'
    ],
    'Design & Creative': [
        'UI/UX', 'Figma', 'Adobe XD', 'Photoshop', 'Illustrator', 'Sketch', 'InVision',
        'Wireframing', 'Prototyping', 'User Research'
    ]
}

def analyze_skills(resume_data: Dict, job_description: Optional[str] = None) -> Dict:
    text = resume_data['raw_text'].lower()
    sections = resume_data['sections']
    
    found_skills = extract_skills(text)
    
    skill_distribution = categorize_skills(found_skills)
    
    keywords = extract_keywords(text)
    
    gap_analysis = {}
    if job_description:
        gap_analysis = analyze_skill_gap(found_skills, job_description)
    
    return {
        'found_skills': list(found_skills),
        'skill_count': len(found_skills),
        'skill_distribution': skill_distribution,
        'keywords': keywords,
        'gap_analysis': gap_analysis,
        'top_skills': get_top_skills(found_skills, 10)
    }

def extract_skills(text: str) -> Set[str]:
    found_skills = set()
    text_lower = text.lower()
    
    for category, skills in COMMON_SKILLS.items():
        for skill in skills:
            skill_pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(skill_pattern, text_lower):
                found_skills.add(skill)
    
    return found_skills

def categorize_skills(skills: Set[str]) -> Dict[str, List[str]]:
    distribution = {}
    
    for category, category_skills in COMMON_SKILLS.items():
        found_in_category = [skill for skill in skills if skill in category_skills]
        if found_in_category:
            distribution[category] = found_in_category
    
    return distribution

def extract_keywords(text: str, top_n: int = 20) -> List[Dict]:
    words = re.findall(r'\b[a-z]{4,}\b', text.lower())
    
    stop_words = {
        'the', 'and', 'for', 'with', 'this', 'that', 'from', 'have', 'been',
        'were', 'was', 'are', 'will', 'can', 'has', 'had', 'about', 'into',
        'through', 'during', 'including', 'used', 'using', 'make', 'made'
    }
    
    filtered_words = [w for w in words if w not in stop_words]
    
    word_freq = Counter(filtered_words)
    
    keywords = []
    for word, count in word_freq.most_common(top_n):
        keywords.append({
            'word': word,
            'count': count,
            'relevance': min(100, count * 10)
        })
    
    return keywords

def analyze_skill_gap(resume_skills: Set[str], job_description: str) -> Dict:
    jd_skills = extract_skills(job_description.lower())
    
    matching_skills = resume_skills.intersection(jd_skills)
    missing_skills = jd_skills - resume_skills
    extra_skills = resume_skills - jd_skills
    
    if len(jd_skills) > 0:
        match_percentage = (len(matching_skills) / len(jd_skills)) * 100
    else:
        match_percentage = 0
    
    return {
        'match_percentage': round(match_percentage, 2),
        'matching_skills': list(matching_skills),
        'missing_skills': list(missing_skills),
        'extra_skills': list(extra_skills),
        'jd_skill_count': len(jd_skills),
        'resume_skill_count': len(resume_skills)
    }

def get_top_skills(skills: Set[str], n: int) -> List[str]:
    return list(skills)[:n]

def optimize_keywords(resume_text: str, target_role: Optional[str] = None) -> Dict:
    role_keywords = {
        'software engineer': ['coding', 'programming', 'development', 'debugging', 'testing', 'algorithms'],
        'data scientist': ['analysis', 'statistics', 'modeling', 'visualization', 'insights', 'prediction'],
        'product manager': ['roadmap', 'strategy', 'stakeholders', 'requirements', 'prioritization', 'metrics'],
        'designer': ['user experience', 'interface', 'prototyping', 'visual design', 'research', 'wireframes'],
        'marketing': ['campaigns', 'analytics', 'content', 'seo', 'social media', 'engagement']
    }
    
    suggestions = []
    
    if target_role and target_role.lower() in role_keywords:
        role_text = resume_text.lower()
        for keyword in role_keywords[target_role.lower()]:
            if keyword not in role_text:
                suggestions.append(f"Consider adding '{keyword}' to strengthen your {target_role} profile")
    
    return {
        'suggestions': suggestions,
        'target_role': target_role
    }
