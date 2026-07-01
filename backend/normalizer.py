import re

SKILL_MAP = {

    # ---------- Programming ----------
    "py": "Python",
    "python programming": "Python",

    "js": "JavaScript",
    "javascript es6": "JavaScript",

    "ts": "TypeScript",

    "c sharp": "C#",
    "c#.net": "C#",

    # ---------- Java ----------
    "java se": "Java",
    "java ee": "Java",

    # ---------- Backend ----------
    "nodejs": "Node.js",
    "node js": "Node.js",

    "express": "Express.js",

    "reactjs": "React",
    "react js": "React",

    "vuejs": "Vue",

    "angularjs": "Angular",

    "asp.net": "ASP.NET Core",
    "asp.net core mvc": "ASP.NET Core",

    "dotnet": ".NET",
    ".net core": ".NET",

    # ---------- Cloud ----------
    "amazon web services": "AWS",
    "aws services": "AWS",

    "microsoft azure": "Azure",

    "google cloud platform": "Google Cloud",
    "gcp": "Google Cloud",

    # ---------- Kubernetes ----------
    "k8s": "Kubernetes",

    # ---------- Docker ----------
    "docker containers": "Docker",

    # ---------- Git ----------
    "github": "Git",
    "gitlab": "Git",

    # ---------- Terraform ----------
    "terraform infrastructure": "Terraform",

    # ---------- Monitoring ----------
    "cloud watch": "CloudWatch",

    # ---------- IAM ----------
    "iam policy": "IAM",
    "iam policies": "IAM",

    # ---------- Databases ----------
    "mysql server": "MySQL",

    "postgres": "PostgreSQL",
    "postgresql server": "PostgreSQL",

    "mssql": "SQL Server",
    "ms sql": "SQL Server",

    "mongo": "MongoDB",

    # ---------- CI/CD ----------
    "github actions": "GitHub Actions",

    # ---------- Logging ----------
    "elk": "ELK Stack",

    # ---------- Machine Learning ----------
    "sklearn": "Scikit-learn",

    "opencv-python": "OpenCV",

    "yolov5": "YOLO",
    "yolov8": "YOLO"
}

CERTIFICATION_MAP = {

    # AWS
    "aws certified cloud practitioner":
        "AWS Certified Cloud Practitioner",

    "aws certified solutions architect associate":
        "AWS Certified Solutions Architect",

    "aws solutions architect associate":
        "AWS Certified Solutions Architect",

    "aws certified developer associate":
        "AWS Certified Developer",

    "aws certified devops engineer":
        "AWS Certified DevOps Engineer",

    # Azure
    "az-104":
        "Azure Administrator",

    "microsoft certified azure administrator associate":
        "Azure Administrator",

    "az-305":
        "Azure Architect",

    "azure solutions architect expert":
        "Azure Architect",

    # Kubernetes
    "cka":
        "Certified Kubernetes Administrator",

    "ckad":
        "Certified Kubernetes Application Developer",

    # Terraform
    "terraform associate":
        "Terraform Associate",

    # Cisco
    "ccna":
        "Cisco CCNA",

    "ccnp":
        "Cisco CCNP",

    # RedHat
    "rhcsa":
        "Red Hat Certified System Administrator",

    "rhce":
        "Red Hat Certified Engineer",

    # Scrum
    "psm":
        "Professional Scrum Master",

    "csm":
        "Certified Scrum Master"
}

EDUCATION_MAP = {

    # Bachelor's
    "be":
        "Bachelor of Engineering",

    "b.e":
        "Bachelor of Engineering",

    "bachelor of engineering":
        "Bachelor of Engineering",

    "btech":
        "Bachelor of Technology",

    "b.tech":
        "Bachelor of Technology",

    "bachelor of technology":
        "Bachelor of Technology",

    "bsc":
        "Bachelor of Science",

    "b.sc":
        "Bachelor of Science",

    "bachelor of science":
        "Bachelor of Science",

    "bca":
        "Bachelor of Computer Applications",

    # Master's
    "me":
        "Master of Engineering",

    "m.e":
        "Master of Engineering",

    "mtech":
        "Master of Technology",

    "m.tech":
        "Master of Technology",

    "msc":
        "Master of Science",

    "m.sc":
        "Master of Science",

    "mca":
        "Master of Computer Applications",

    "mba":
        "Master of Business Administration",

    # Branches
    "computer science engineering":
        "Computer Science",

    "computer science and engineering":
        "Computer Science",

    "computer engineering":
        "Computer Science",

    "cse":
        "Computer Science",

    "information technology":
        "Information Technology",

    "it":
        "Information Technology",

    "electronics and communication engineering":
        "Electronics and Communication",

    "ece":
        "Electronics and Communication",

    "electrical and electronics engineering":
        "Electrical and Electronics",

    "eee":
        "Electrical and Electronics",

    "mechanical engineering":
        "Mechanical Engineering",

    "civil engineering":
        "Civil Engineering"
}


def normalize_list(items, mapping):

    normalized = []

    seen = set()

    for item in items:

        if not item:
            continue

        original = item.strip()

        value = original.lower()

        value = re.sub(r"\s+", " ", value)

        normalized_value = original

        # Exact Match
        if value in mapping:

            normalized_value = mapping[value]

        else:

            # Partial Match
            for key, replacement in mapping.items():

                if key in value:

                    normalized_value = replacement

                    break

        if normalized_value not in seen:

            normalized.append(normalized_value)

            seen.add(normalized_value)

    return normalized

def normalize_resume(resume_json):

    resume_json["skills"] = normalize_list(
        resume_json.get("skills", []),
        SKILL_MAP
    )

    resume_json["certifications"] = normalize_list(
        resume_json.get("certifications", []),
        CERTIFICATION_MAP
    )

    resume_json["education"] = normalize_list(
        resume_json.get("education", []),
        EDUCATION_MAP
    )

    return resume_json



def normalize_jd(jd_json):

    jd_json["required_skills"] = normalize_list(
        jd_json.get("required_skills", []),
        SKILL_MAP
    )

    jd_json["preferred_skills"] = normalize_list(
        jd_json.get("preferred_skills", []),
        SKILL_MAP
    )

    jd_json["certifications"] = normalize_list(
        jd_json.get("certifications", []),
        CERTIFICATION_MAP
    )

    jd_json["education_requirements"] = normalize_list(
        jd_json.get("education_requirements", []),
        EDUCATION_MAP
    )

    return jd_json