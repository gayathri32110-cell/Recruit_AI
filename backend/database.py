# database connection
import json
import mysql.connector
import hashlib

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Gayu123$",
    database="ats_db"
)

cursor=connection.cursor(buffered=True)

print("Database Connected")

# save resume
def save_resume(resume_json,file_hash):
    query="""
    INSERT INTO resumes(
    candidate_name,
    email,
    phone,
    skills,
    experience_years,
    education,
    projects,
    certifications,
    current_role,
    current_company,
    resume_json,
    file_hash
    )
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values=(
        resume_json["candidate_name"],
        resume_json.get("email",None),
        resume_json.get("phone",None),
        json.dumps(resume_json["skills"]),
        resume_json["experience_years"],
        json.dumps(resume_json["education"]),
        json.dumps(resume_json["projects"]),
        json.dumps(resume_json["certifications"]),
        resume_json.get("current_role",None),
        resume_json.get("current_company",None),
        json.dumps(resume_json),
        file_hash
    )
    cursor.execute(query,values)
    connection.commit()
    print("Resume Saved")
    return cursor.lastrowid

# save jd
def save_job_description(role_id,jd_json):
    query="""
    INSERT INTO job_descriptions(
    role_id,
    job_title,
    required_skills,
    preferred_skills,
    minimum_experience_years,
    education_requirements,
    certifications,
    responsibilities,
    jd_json
    )
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values=(
        role_id,
        jd_json["job_title"],
        json.dumps(jd_json["required_skills"]),
        json.dumps(jd_json["preferred_skills"]),
        jd_json["minimum_experience_years"],
        json.dumps(jd_json["education_requirements"]),
        json.dumps(jd_json["certifications"]),
        json.dumps(jd_json["responsibilities"]),
        json.dumps(jd_json)
    )
    cursor.execute(query,values)
    connection.commit()
    print("JD Saved")
    return cursor.lastrowid

# save ats result
def save_ats_result(
    resume_id,
    job_id,
    skill_score,
    experience_score,
    preferred_score,
    project_score,
    education_score,
    certification_score,
    final_score,
    candidate_status,
    missing_required_skills,
    ai_summary
):

    query="""
    INSERT INTO ats_results(
    resume_id,
    job_id,
    skill_score,
    experience_score,
    preferred_score,
    project_score,
    education_score,
    certification_score,
    final_score,
    candidate_status,
    missing_required_skills,
    ai_summary
    )
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values=(
        resume_id,
        job_id,
        skill_score,
        experience_score,
        preferred_score,
        project_score,
        education_score,
        certification_score,
        final_score,
        candidate_status,
        missing_required_skills,
        ai_summary
    )

    cursor.execute(
        query,
        values
    )

    connection.commit()

    print(
        "ATS Result Saved"
    )

    return cursor.lastrowid

def get_all_jobs():

    query = """
    SELECT

    id,

    job_title

    FROM job_descriptions

    ORDER BY id DESC
    """

    cursor.execute(
        query
    )

    return cursor.fetchall()

def get_job_candidates(
    job_id
):

    query = """
    SELECT

    resumes.id,

    resumes.candidate_name,

    resumes.email,

    ats_results.final_score,

    ats_results.candidate_status

    FROM resumes

    JOIN ats_results

    ON resumes.id = ats_results.resume_id

    WHERE ats_results.job_id = %s

    ORDER BY ats_results.final_score DESC
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    return cursor.fetchall()

def get_candidate(
    candidate_id
):

    query = """
    SELECT

    resumes.candidate_name,

    resumes.email,

    resumes.phone,

    ats_results.skill_score,

    ats_results.preferred_score,

    ats_results.experience_score,

    ats_results.project_score,

    ats_results.education_score,

    ats_results.certification_score,

    ats_results.final_score,

    ats_results.candidate_status,

    ats_results.missing_required_skills,

    ats_results.ai_summary

    FROM resumes

    JOIN ats_results

    ON resumes.id = ats_results.resume_id

    WHERE resumes.id = %s
    """

    cursor.execute(
        query,
        (
            candidate_id,
        )
    )

    return cursor.fetchone()

def search_candidates(
    keyword
):

    query = """
    SELECT

    id,

    candidate_name,

    email,

    current_role,

    current_company

    FROM resumes

    WHERE

    candidate_name LIKE %s

    OR email LIKE %s

    OR current_role LIKE %s

    OR current_company LIKE %s

    ORDER BY candidate_name
    """

    cursor.execute(
        query,
        (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        )
    )

    return cursor.fetchall()

def save_role(role_name):

    query = """
    INSERT INTO roles(
    role_name
    )
    VALUES(%s)
    """

    values = (
        role_name,
    )

    cursor.execute(
        query,
        values
    )

    connection.commit()

    return cursor.lastrowid

def get_roles():

    query = """
    SELECT
    id,
    role_name
    FROM roles
    ORDER BY role_name
    """

    cursor.execute(
        query
    )

    return cursor.fetchall()


def get_role(role_id):

    query = """
    SELECT
    id,
    role_name
    FROM roles
    WHERE id=%s
    """

    cursor.execute(
        query,
        (role_id,)
    )

    return cursor.fetchone()

def delete_role(
    role_id
):

    query = """
    DELETE FROM roles
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            role_id,
        )
    )

    connection.commit()
    return cursor.rowcount

def get_role_jds(
    role_id
):

    query = """
    SELECT

    id,

    job_title,

    created_at

    FROM job_descriptions

    WHERE role_id=%s

    ORDER BY created_at DESC
    """

    cursor.execute(
        query,
        (
            role_id,
        )
    )

    return cursor.fetchall()

def search_roles(
    keyword
):

    query = """
    SELECT

    id,

    role_name

    FROM roles

    WHERE role_name LIKE %s

    ORDER BY role_name
    """

    cursor.execute(
        query,
        (
            f"%{keyword}%",
        )
    )

    return cursor.fetchall()

def role_has_jds(
    role_id
):

    query = """
    SELECT COUNT(*)
    FROM job_descriptions
    WHERE role_id=%s
    """

    cursor.execute(
        query,
        (
            role_id,
        )
    )

    count = cursor.fetchone()[0]

    return count > 0

def get_job(
    job_id
):

    query = """
    SELECT id,

    job_title,

    role_id

    FROM job_descriptions

    WHERE id=%s

    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    return cursor.fetchone()

def get_job_details(
    job_id
):

    query = """
    SELECT

    required_skills,

    preferred_skills,

    minimum_experience_years

    FROM job_descriptions

    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    return cursor.fetchone()

def search_jobs(keyword):

    query = """
    SELECT

    id,

    job_title,

    role_id

    FROM job_descriptions

    WHERE job_title LIKE %s

    ORDER BY created_at DESC
    """

    cursor.execute(
        query,
        (
            f"%{keyword}%",
        )
    )

    return cursor.fetchall()

def delete_job(
    job_id
):

    query = """
    DELETE FROM job_descriptions
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    connection.commit()
    return cursor.rowcount



def create_jd(
    role_id,
    jd_json
):

    return save_job_description(
        role_id,
        jd_json
    )


def get_all_resumes():

    query = """
    SELECT

    id,

    candidate_name,

    email,

    current_role,

    current_company

    FROM resumes

    ORDER BY id DESC
    """

    cursor.execute(
        query
    )

    return cursor.fetchall()

def search_resume(
    keyword
):

    query = """
    SELECT

    id,

    candidate_name,

    email,

    current_role,

    current_company

    FROM resumes

    WHERE

    candidate_name LIKE %s

    OR email LIKE %s

    OR current_role LIKE %s

    OR current_company LIKE %s

    ORDER BY candidate_name
    """

    cursor.execute(
        query,
        (
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%",
            f"%{keyword}%"
        )
    )

    return cursor.fetchall()

def get_resume(
    candidate_id
):

    query = """
    SELECT *

    FROM resumes

    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            candidate_id,
        )
    )

    return cursor.fetchone()

def delete_resume(
    candidate_id
):

    query = """
    DELETE FROM resumes
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            candidate_id,
        )
    )

    connection.commit()

    return cursor.rowcount

def get_role_top_candidates(
    role_id
):
    query = """
    SELECT

    resumes.id,

    resumes.candidate_name,

    resumes.email,

    ats_results.final_score,

    ats_results.candidate_status

    FROM resumes

    JOIN ats_results

    ON resumes.id = ats_results.resume_id

    JOIN job_descriptions

    ON ats_results.job_id = job_descriptions.id

    WHERE job_descriptions.role_id = %s

    ORDER BY ats_results.final_score DESC

    LIMIT 20
    """

    cursor.execute(
        query,
        (
            role_id,
        )
    )

    return cursor.fetchall()

def get_job_top_candidates(
    job_id
):

    query = """
    SELECT

    resumes.id,

    resumes.candidate_name,

    resumes.email,

    ats_results.final_score,

    ats_results.candidate_status

    FROM resumes

    JOIN ats_results

    ON resumes.id = ats_results.resume_id

    WHERE ats_results.job_id = %s

    ORDER BY ats_results.final_score DESC

    LIMIT 20
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    return cursor.fetchall()

def get_candidate_analytics(
    candidate_id
):

    query = """
    SELECT

    resumes.id,

    resumes.candidate_name,

    resumes.email,

    resumes.phone,

    resumes.current_role,

    resumes.current_company,

    ats_results.skill_score,

    ats_results.preferred_score,

    ats_results.experience_score,

    ats_results.project_score,

    ats_results.education_score,

    ats_results.certification_score,

    ats_results.final_score,

    ats_results.candidate_status,

    ats_results.missing_required_skills,

    ats_results.ai_summary

    FROM resumes

    JOIN ats_results

    ON resumes.id = ats_results.resume_id

    WHERE resumes.id = %s
    """

    cursor.execute(
        query,
        (
            candidate_id,
        )
    )

    return cursor.fetchone()

def map_resume_to_job(
    job_id,
    resume_id
):

    query = """
    INSERT INTO job_resumes(
    job_id,
    resume_id
    )
    VALUES(%s,%s)
    """

    cursor.execute(
        query,
        (
            job_id,
            resume_id
        )
    )

    connection.commit()

def get_job_resumes(
    job_id
):

    query = """
    SELECT

    resumes.id,

    resumes.skills,

    resumes.experience_years

    FROM resumes

    JOIN job_resumes

    ON resumes.id = job_resumes.resume_id

    WHERE job_resumes.job_id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    return cursor.fetchall()

def get_jd_json(
    job_id
):

    query = """
    SELECT jd_json
    FROM job_descriptions
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    row = cursor.fetchone()

    if row is None:
        return None

    return json.loads(
        row[0]
    )


def get_job_resume_jsons(
    job_id
):

    query = """
    SELECT

    resumes.id,

    resumes.resume_json

    FROM resumes

    JOIN job_resumes

    ON resumes.id = job_resumes.resume_id

    WHERE job_resumes.job_id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
        )
    )

    rows = cursor.fetchall()

    results = []

    for row in rows:

        results.append({

            "resume_id":
            row[0],

            "resume_json":
            json.loads(
                row[1]
            )

        })

    return results

def ats_result_exists(
    resume_id,
    job_id
):

    query = """
    SELECT id

    FROM ats_results

    WHERE resume_id=%s

    AND job_id=%s
    """

    cursor.execute(
        query,
        (
            resume_id,
            job_id
        )
    )

    return cursor.fetchone()

def update_ats_result(

    resume_id,

    job_id,

    skill_score,

    experience_score,

    preferred_score,

    project_score,

    education_score,
    certification_score ,

    final_score,

    candidate_status,

    missing_required_skills,

    ai_summary

):

    query = """
    UPDATE ats_results

    SET

    skill_score=%s,

    experience_score=%s,

    preferred_score=%s,

    project_score=%s,

    education_score=%s,

    certification_score=%s,

    final_score=%s,

    candidate_status=%s,

    missing_required_skills=%s,

    ai_summary=%s

    WHERE resume_id=%s

    AND job_id=%s
    """

    cursor.execute(

        query,

        (

            skill_score,

            experience_score,

            preferred_score,

            project_score,

            education_score,

            certification_score,

            final_score,

            candidate_status,

            missing_required_skills,

            ai_summary,

            resume_id,

            job_id

        )

    )

    connection.commit()

def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            chunk = file.read(8192)

            if not chunk:

                break

            sha256.update(chunk)

    return sha256.hexdigest()

def get_existing_resume(
    email,
    phone,
    file_hash
):

    if email:

        cursor.execute(
            """
            SELECT id
            FROM resumes
            WHERE email=%s
            """,
            (email,)
        )

        row = cursor.fetchone()

        if row:

            

            return row[0]

    if phone:

        cursor.execute(
            """
            SELECT id
            FROM resumes
            WHERE phone=%s
            """,
            (phone,)
        )

        row = cursor.fetchone()

        if row:

            return row[0]

    cursor.execute(
        """
        SELECT id
        FROM resumes
        WHERE file_hash=%s
        """,
        (file_hash,)
    )

    row = cursor.fetchone()

    

    if row:

        return row[0]

    return None

def job_resume_exists(
    job_id,
    resume_id
):

    query = """
    SELECT id
    FROM job_resumes
    WHERE job_id=%s
    AND resume_id=%s
    """

    cursor.execute(
        query,
        (
            job_id,
            resume_id
        )
    )

    row = cursor.fetchone()

    if row:

        return True

    return False