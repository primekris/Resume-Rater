import pdfplumber
import docx
import re
from typing import Dict, Optional, Any

def extract_text_from_pdf(file_path: str) -> str:
    try:
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Error parsing PDF: {str(e)}")

def extract_text_from_docx(file_path: str) -> str:
    try:
        doc = docx.Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Error parsing DOCX: {str(e)}")

def extract_text_from_txt(file_path: str) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read().strip()
    except Exception as e:
        raise Exception(f"Error parsing TXT: {str(e)}")

def parse_resume(file_path: str, file_type: str) -> Dict[str, Any]:
    if file_type == 'pdf':
        text = extract_text_from_pdf(file_path)
    elif file_type in ['docx', 'doc']:
        text = extract_text_from_docx(file_path)
    elif file_type == 'txt':
        text = extract_text_from_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_type}")
    
    sections = extract_sections(text)
    
    return {
        'raw_text': text,
        'sections': sections,
        'word_count': len(text.split()),
        'char_count': len(text)
    }

def extract_sections(text: str) -> Dict[str, str]:
    sections = {
        'name': '',
        'summary': '',
        'experience': '',
        'education': '',
        'skills': '',
        'other': ''
    }
    
    section_patterns = {
        'summary': r'(?i)(summary|objective|profile|about\s+me)',
        'experience': r'(?i)(experience|work\s+history|employment)',
        'education': r'(?i)(education|academic|qualifications)',
        'skills': r'(?i)(skills|technical\s+skills|competencies|expertise)'
    }
    
    lines = text.split('\n')
    current_section = 'other'
    section_content = {key: [] for key in sections.keys()}
    
    if lines:
        sections['name'] = lines[0].strip()
    
    for line in lines[1:]:
        line_lower = line.lower().strip()
        
        section_found = False
        for section_name, pattern in section_patterns.items():
            if re.match(pattern, line_lower):
                current_section = section_name
                section_found = True
                break
        
        if not section_found and line.strip():
            section_content[current_section].append(line.strip())
    
    for key in sections.keys():
        sections[key] = '\n'.join(section_content[key])
    
    return sections

def extract_contact_info(text: str) -> Dict[str, Optional[str]]:
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    linkedin_pattern = r'linkedin\.com/in/[\w-]+'
    
    email = re.search(email_pattern, text)
    phone = re.search(phone_pattern, text)
    linkedin = re.search(linkedin_pattern, text.lower())
    
    return {
        'email': email.group(0) if email else None,
        'phone': phone.group(0) if phone else None,
        'linkedin': linkedin.group(0) if linkedin else None
    }
