import json
from dotenv import load_dotenv 
load_dotenv()

import os

from phi.agent import Agent
'''from phi.model.google import Gemini
agent=Agent(model=Gemini(id="gemini-2.5-flash"))'''

from phi.model.groq import Groq
agent=Agent(model=Groq(id="llama-3.3-70b-versatile"))


from prompts import *

def parse_jd(jd_text):
    prompt=get_jd_prompt(jd_text)
    response=agent.run(prompt)
    response_text=response.content
    response_text=response_text.replace("```json", "")
    response_text=response_text.replace("```", "")
    response_text=response_text.strip()

    try:
        return json.loads(response_text)
    except Exception as e:
        print("Error parsing JD JSON:", e)
        print(response_text)

def parse_resume(resume_text):
    prompt=get_resume_prompt(resume_text)
    response=agent.run(prompt)
    response_text=response.content
    response_text=response_text.replace("```json", "")
    response_text=response_text.replace("```", "")
    response_text=response_text.strip()

    try:
        return json.loads(response_text)
    except Exception as e:
        print("Error parsing Resume JSON:", e)
        print("Raw LLM response:")
        print(response_text)
        raise

'''def match_jd_resume(jd_json,resume_json):
    prompt=get_match_prompt(jd_json,resume_json)
    response=agent.run(prompt)
    response_text=response.content
    response_text=response_text.replace("```json", "")
    response_text=response_text.replace("```", "")
    response_text=response_text.strip()
    try:
        return json.loads(response_text)
    except Exception as e:
        print("Error parsing match JSON:",e)
        print(response_text)
'''

def generate_summary(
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

    prompt = get_summary_prompt(
        candidate_name,
        matched_skills,
        missing_skills,
        project_score,
        education_score,
        certification_score,
        experience_score,
        final_score,
        status
    )

    try:
        response = agent.run(prompt)
        return response.content.strip()
    except Exception:
        return "AI summary could not be generated."
