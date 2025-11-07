import os
import re
import spacy
import textstat
from typing import Dict, List

try:
    nlp = spacy.load('en_core_web_sm')
except:
    nlp = None

def analyze_content_quality(resume_data: Dict) -> Dict:
    text = resume_data['raw_text']
    sections = resume_data['sections']
    
    passive_voice_issues = detect_passive_voice(text)
    buzzwords = detect_buzzwords(text)
    repetitive_terms = detect_repetition(text)
    readability = calculate_readability(text)
    sentence_analysis = analyze_sentences(text)
    
    suggestions = generate_suggestions(
        passive_voice_issues,
        buzzwords,
        repetitive_terms,
        readability,
        sections
    )
    
    return {
        'passive_voice_count': len(passive_voice_issues),
        'passive_voice_examples': passive_voice_issues[:5],
        'buzzword_count': len(buzzwords),
        'buzzwords': buzzwords,
        'repetitive_terms': repetitive_terms,
        'readability_score': readability,
        'sentence_analysis': sentence_analysis,
        'suggestions': suggestions,
        'overall_quality_score': calculate_quality_score(
            len(passive_voice_issues),
            len(buzzwords),
            len(repetitive_terms),
            readability
        )
    }

def detect_passive_voice(text: str) -> List[str]:
    passive_indicators = [
        r'\b(was|were|been|being|is|are|am)\s+\w+ed\b',
        r'\b(was|were|been|being|is|are|am)\s+\w+en\b'
    ]
    
    sentences = re.split(r'[.!?]+', text)
    passive_sentences = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        for pattern in passive_indicators:
            if re.search(pattern, sentence, re.IGNORECASE):
                if len(sentence) > 10:
                    passive_sentences.append(sentence[:100])
                break
    
    return passive_sentences

def detect_buzzwords(text: str) -> List[str]:
    buzzword_list = [
        'synergy', 'leverage', 'utilize', 'paradigm', 'disrupt', 'innovative',
        'cutting-edge', 'world-class', 'best-in-class', 'game-changer',
        'thought leader', 'guru', 'ninja', 'rockstar', 'wizard'
    ]
    
    found_buzzwords = []
    text_lower = text.lower()
    
    for buzzword in buzzword_list:
        if buzzword in text_lower:
            found_buzzwords.append(buzzword)
    
    return found_buzzwords

def detect_repetition(text: str, threshold: int = 5) -> List[Dict]:
    words = re.findall(r'\b[a-z]{5,}\b', text.lower())
    
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    
    repetitive = []
    for word, count in word_counts.items():
        if count >= threshold and word not in ['experience', 'education', 'skills', 'project', 'developed']:
            repetitive.append({'word': word, 'count': count})
    
    repetitive.sort(key=lambda x: x['count'], reverse=True)
    return repetitive[:10]

def calculate_readability(text: str) -> Dict:
    try:
        flesch_score = textstat.flesch_reading_ease(text)
        flesch_grade = textstat.flesch_kincaid_grade(text)
        
        if flesch_score >= 60:
            readability_level = "Good"
        elif flesch_score >= 30:
            readability_level = "Fair"
        else:
            readability_level = "Difficult"
        
        return {
            'flesch_reading_ease': round(flesch_score, 2),
            'flesch_kincaid_grade': round(flesch_grade, 2),
            'level': readability_level
        }
    except:
        return {
            'flesch_reading_ease': 0,
            'flesch_kincaid_grade': 0,
            'level': "Unable to calculate"
        }

def analyze_sentences(text: str) -> Dict:
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return {'avg_length': 0, 'total_sentences': 0}
    
    total_words = sum(len(s.split()) for s in sentences)
    avg_length = total_words / len(sentences) if sentences else 0
    
    short_sentences = len([s for s in sentences if len(s.split()) < 10])
    long_sentences = len([s for s in sentences if len(s.split()) > 25])
    
    return {
        'total_sentences': len(sentences),
        'avg_length': round(avg_length, 2),
        'short_sentences': short_sentences,
        'long_sentences': long_sentences
    }

def generate_suggestions(passive_voice, buzzwords, repetitive, readability, sections) -> List[Dict]:
    suggestions = []
    
    if len(passive_voice) > 5:
        suggestions.append({
            'category': 'Voice',
            'severity': 'high',
            'message': f'Found {len(passive_voice)} instances of passive voice. Use active voice for stronger impact.',
            'example': 'Instead of "was responsible for", try "led" or "managed"'
        })
    
    if buzzwords:
        suggestions.append({
            'category': 'Buzzwords',
            'severity': 'medium',
            'message': f'Found {len(buzzwords)} buzzwords. Replace with specific achievements.',
            'example': 'Instead of "innovative solution", describe the actual solution and its impact'
        })
    
    if len(repetitive) > 3:
        suggestions.append({
            'category': 'Repetition',
            'severity': 'medium',
            'message': f'Some words are overused. Consider using synonyms.',
            'example': f"'{repetitive[0]['word']}' appears {repetitive[0]['count']} times"
        })
    
    if readability.get('flesch_reading_ease', 0) < 40:
        suggestions.append({
            'category': 'Readability',
            'severity': 'medium',
            'message': 'Text is difficult to read. Simplify sentences and use clearer language.',
            'example': 'Break down complex sentences into shorter, clearer statements'
        })
    
    if sections.get('experience', '') and 'quantif' not in sections['experience'].lower():
        suggestions.append({
            'category': 'Experience',
            'severity': 'high',
            'message': 'Add quantifiable results to your work experience.',
            'example': 'Include numbers, percentages, or metrics (e.g., "increased sales by 30%")'
        })
    
    return suggestions

def calculate_quality_score(passive_count, buzzword_count, repetitive_count, readability) -> int:
    score = 100
    
    score -= min(30, passive_count * 2)
    score -= min(20, buzzword_count * 3)
    score -= min(20, repetitive_count * 2)
    
    flesch_score = readability.get('flesch_reading_ease', 60)
    if flesch_score < 30:
        score -= 15
    elif flesch_score < 50:
        score -= 10
    
    return max(0, score)

def get_ai_rewrite_prompt(bullet_point: str) -> str:
    return f"""Rewrite this resume bullet point to be more impactful and ATS-friendly:

Original: {bullet_point}

Requirements:
1. Start with a strong action verb
2. Include quantifiable results if possible (use realistic estimates if not provided)
3. Keep it concise (1-2 lines maximum)
4. Use active voice
5. Highlight the impact and value

Rewritten version:"""

def generate_section_suggestions(section_name: str, section_content: str) -> List[str]:
    suggestions = []
    
    if section_name == 'summary':
        if len(section_content) < 50:
            suggestions.append("Expand your summary to 2-3 sentences highlighting your key strengths")
        if 'years' not in section_content.lower():
            suggestions.append("Mention your years of experience in the summary")
    
    elif section_name == 'experience':
        bullets = section_content.split('\n')
        if len(bullets) < 3:
            suggestions.append("Add more detail to your work experience with specific accomplishments")
        if not any(char.isdigit() for char in section_content):
            suggestions.append("Include numbers and metrics to quantify your achievements")
    
    elif section_name == 'skills':
        if len(section_content) < 30:
            suggestions.append("Expand your skills section with relevant technical and soft skills")
    
    return suggestions
