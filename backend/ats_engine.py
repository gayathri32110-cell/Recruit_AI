'''def mandatory_check(required_skills,resume_skills):
    """
    Check whether all mandatory skills exist.
    """
    resume_lower = {
        skill.lower()
        for skill in resume_skills
    }
    missing = []
    for skill in required_skills:
        if skill.lower() not in resume_lower:
            missing.append(skill)
    return missing'''

def candidate_status(final_score):

    if final_score >= 70:
        return "QUALIFIED"

    elif final_score >= 50:
        return "REVIEW"

    return "REJECTED"

'''def skills_score(required_skills,resume_skills):
    """
    Score based on required skills match.
    """

    if len(required_skills) == 0:
        return 100

    resume_lower = {
        skill.lower()
        for skill in resume_skills
    }

    matched = 0
    for skill in required_skills:

        if skill.lower() in resume_lower:
            matched += 1
    return round((matched / len(required_skills))* 100,2)


def preferred_score(preferred_skills,resume_skills):
    """
    Score based on preferred skills match.
    """

    if len(preferred_skills) == 0:
        return 100

    resume_lower = {
        skill.lower()
        for skill in resume_skills
    }

    matched = 0

    for skill in preferred_skills:

        if skill.lower() in resume_lower:
            matched += 1

    return round((matched / len(preferred_skills))* 100,2)

'''

def experience_score(minimum_experience,candidate_experience):
    """
    Experience score.
    """

    if minimum_experience == 0:
        return 100

    if candidate_experience >= minimum_experience:
        return 100

    return round(
        (candidate_experience /
         minimum_experience)
        * 100,
        2
    )


def calculate_final_score(skills,experience,preferred,project,education,certification):
    score = (

skills * 0.45 +

experience * 0.20 +

preferred * 0.10 +

project * 0.10 +

education * 0.05 +

certification * 0.10

)
    return round(score, 2)