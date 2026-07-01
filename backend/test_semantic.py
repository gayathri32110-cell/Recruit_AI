from semantic import semantic_match
from normalizer import normalize_resume

resume = {

    "skills": [
        "FastAPI",
        "Docker",
        "K8s"
    ],

    "certifications": [],

    "education": []

}

resume = normalize_resume(resume)

jd = [
    "Python",
    "Docker",
    "Kubernetes"
]

matches, missing = semantic_match(
    jd,
    resume["skills"]
)

print(matches)
print(missing)