import json
import os


# Load knowledge base once
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(
    os.path.join(BASE_DIR, "knowledge_base.json"),
    "r",
    encoding="utf-8"
) as f:
    KNOWLEDGE_BASE = json.load(f)


def hierarchy_match(jd_skill, resume_skills):
    """
    Checks whether any resume skill satisfies
    the required JD skill through the hierarchy.

    Returns:
        {
            "matched": bool,
            "resume_skill": str | None,
            "score": float,
            "category": str | None
        }
    """

    for resume_skill in resume_skills:

        skill = KNOWLEDGE_BASE.get(resume_skill)

        if not skill:
            continue

        parents = skill.get("parents", {})

        if jd_skill in parents:

            return {
                "matched": True,
                "resume_skill": resume_skill,
                "score": parents[jd_skill],
                "category": skill.get("category")
            }

    return {
        "matched": False,
        "resume_skill": None,
        "score": 0,
        "category": None
    }

def hierarchy_matches(missing_skills, resume_skills):
    """
    Checks hierarchy matches for all missing JD skills.

    Returns:
        hierarchy_matches
        still_missing
    """

    matched = []
    still_missing = []

    for skill in missing_skills:

        result = hierarchy_match(
            skill,
            resume_skills
        )

        if result["matched"]:

            matched.append({
                "jd_skill": skill,
                "resume_skill": result["resume_skill"],
                "score": result["score"],
                "category": result["category"]
            })

        else:

            still_missing.append(skill)

    return matched, still_missing