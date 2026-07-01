def get_jd_prompt(jd_text):

    return f"""
You are an expert ATS Job Description Parser.

Extract the Job Description into valid JSON.

Rules:
- Return ONLY valid JSON.
- Output must start with {{ and end with }}.
- Do NOT add explanations, comments or extra text.
- Do NOT use markdown.
- Do NOT output ```json or ```.
- Use double quotes (") for all JSON keys and string values.
- Extract ONLY information explicitly mentioned.
- Do NOT hallucinate.
- Return [] if information is unavailable.
- Skills: extract ONLY technical skills, return one technology per array element, expand comma-separated or bracketed technologies, remove grouping labels and duplicates.
- Separate required_skills and preferred_skills correctly.
- Experience: extract only the minimum required professional experience.
- Education: return one qualification per array element.
- Certifications: return one certification per array element using its official name.
- Responsibilities: return one responsibility per array element.

Job Description:
{jd_text}

Expected JSON:

{{
    "job_title": "",
    "required_skills": [],
    "preferred_skills": [],
    "minimum_experience_years": 0,
    "education_requirements": [],
    "certifications": [],
    "responsibilities": []
}}
"""

def get_resume_prompt(resume_text):

    return f"""
You are an expert ATS Resume Parser.

Extract the resume into valid JSON.

Rules:
- Return ONLY valid JSON.
- Output must start with {{ and end with }}.
- Do NOT add explanations, comments or extra text.
- Do NOT use markdown.
- Do NOT output ```json or ```.
- Use double quotes (") for all JSON keys and string values.
- Extract ONLY information explicitly mentioned.
- Do NOT hallucinate.
- Return [] if information is unavailable.
- Skills: extract ONLY technical skills, return one technology per array element, expand comma-separated or bracketed technologies, remove grouping labels and duplicates.
- Experience: calculate only full-time professional experience. Store internships separately.
- Education: return one qualification per array element.
- Projects: return one project per array element.
- Certifications: return one certification per array element using its official name.

Resume:
{resume_text}

Expected JSON:

{{
    "candidate_name": "",
    "email": "",
    "phone": "",
    "skills": [],
    "experience_years": 0,
    "internship_experience_years": 0,
    "education": [],
    "projects": [],
    "certifications": [],
    "current_role": "",
    "current_company": ""
}}
"""



'''
def get_match_prompt(jd_json, resume_json):

    return f"""
You are an expert ATS Matching Engine.

Evaluate how well the candidate matches the Job Description.

Rules:
- Return ONLY valid JSON.
- Do NOT add explanations or markdown.
- Do NOT hallucinate.
- Do NOT calculate the final ATS score.
- Use semantic understanding instead of exact keyword matching.
- Compare only the information provided in the parsed Job Description and Resume.

Skills
- Identify matching skills semantically.
- Identify missing required skills.
- Identify missing preferred skills.
- Consider equivalent technologies and closely related concepts where appropriate.
- Do not mark a skill as matched if it is not reasonably supported by the candidate's experience.

Projects
- Evaluate project relevance based on technologies used, responsibilities and domain.
- Return project_relevance_score between 0 and 100.

Education
- Evaluate whether the candidate's education is suitable for the role.
- Return education_relevance_score between 0 and 100.

Summary
Generate a recruiter-style evaluation that includes:
- Candidate strengths
- Key matching skills
- Important missing skills
- Project relevance
- Education suitability
- Overall hiring recommendation

Keep the summary concise (4-8 sentences) and use only the provided information.

Job Description:
{jd_json}

Candidate Resume:
{resume_json}

Return:

{{
    "matching_skills": [],
    "missing_required_skills": [],
    "missing_preferred_skills": [],
    "project_relevance_score": 0,
    "education_relevance_score": 0,
    "summary": ""
}}
"""
'''
def get_summary_prompt(
    candidate_name,
    matched_skills,
    missing_skills,
    project_score,
    education_score,
    certification_score,
    experience_score,
    final_score,
    status
):

    return f"""
You are an expert technical recruiter.

Write a professional ATS evaluation.

Candidate:
{candidate_name}

Matched Skills:
{matched_skills}

Missing Required Skills:
{missing_skills}

Project Score:
{project_score}

Education Score:
{education_score}

Certification Score:
{certification_score}

Experience Score:
{experience_score}

Final ATS Score:
{final_score}

Status:
{status}

Rules

- 4-6 sentences
- Mention strengths
- Mention missing skills if any
- Mention project relevance
- Mention education suitability
- Mention certifications
- Mention experience
- Finish with hiring recommendation.

Return ONLY the summary.
"""