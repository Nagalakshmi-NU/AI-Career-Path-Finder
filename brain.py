import pandas as pd
from sentence_transformers import SentenceTransformer, util
import torch

# Load the AI model
model = SentenceTransformer('all-MiniLM-L6-v2')

def find_best_role(resume_text):
    try:
        # Load your exact career dataset
        df = pd.read_csv('job_descriptions.csv.csv')
        df = df.dropna(subset=['Job Title', 'Job Description'])
    except FileNotFoundError:
        return "Database Missing", 0, {}

    # AI Vector Matching
    resume_vec = model.encode(resume_text, convert_to_tensor=True)
    job_descriptions = df['Job Description'].tolist()
    job_vecs = model.encode(job_descriptions, convert_to_tensor=True)
    
    # Fast semantic search
    cosine_scores = util.cos_sim(resume_vec, job_vecs)
    best_index = torch.argmax(cosine_scores).item()
    
    best_role = df.iloc[best_index]['Job Title']
    raw_score = cosine_scores[0][best_index].item()
    
    # Normalize score
    display_score = round(min(raw_score * 2.5, 0.99) * 100, 2)
    
    # --- FIX: Creating the Link Dictionary ---
    tech_keywords = ["Python", "Java", "SQL", "Flutter", "Django", "React", "Docker", "Machine Learning", "Git", "C++", "AWS", "API"]
    missing_dict = {}
    
    desc_lower = df.iloc[best_index]['Job Description'].lower()
    resume_lower = resume_text.lower()
    
    for skill in tech_keywords:
        # If skill is in the job description but NOT in your resume
        if skill.lower() in desc_lower and skill.lower() not in resume_lower:
            # Create a clickable YouTube link for that skill
            missing_dict[skill] = f"https://www.youtube.com/results?search_query=learn+{skill}+full+course"
            
    return best_role, display_score, missing_dict