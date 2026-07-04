from fastapi import FastAPI, Form ,UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from semantic import semantic_match
import shutil
import os
import traceback
import json


from pdf_read import *
from ai_service import *
from ats_engine import *
from database import *
from normalizer import *
from hierarchy import *
from semantic import *
from email_service import *

class RoleRequest(
    BaseModel
):

    role_name: str

app = FastAPI(
    title="AI ATS System",
    version="2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

os.makedirs(
    "uploads",
    exist_ok=True
)


@app.get("/")
def home():

    return {
        "message": "AI ATS Backend Running"
    }



@app.post("/roles")
def create_role(
    role: RoleRequest
):

    role_id = save_role(
        role.role_name
    )

    return {

        "role_id":
        role_id,

        "role_name":
        role.role_name

    }

@app.get("/roles")
def view_roles():

    roles = get_roles()

    return {
        "count": len(roles),
        "results": roles
    
    }
@app.get("/roles/search/{keyword}")
def find_roles(
    keyword:str
):

    roles = search_roles(
        keyword
    )

    return {

        "count": len(roles),

        "results": roles

    }

@app.delete("/roles/{role_id}")
def remove_role(
    role_id: int,
    confirm: bool = False
):  
    if role_has_jds(
        role_id
    ) and not confirm:

        raise HTTPException(
            status_code=409,
            detail="Role contains job descriptions. Confirmation required."
        )

    rows_deleted=delete_role(
        role_id
    )

    if rows_deleted==0:
        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    return {

        "message":
        "Role deleted"

    }

@app.get("/roles/{role_id}/jds")
def view_role_jds(
    role_id:int
):

    role = get_role(
        role_id
    )

    if role is None:

        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    jds = get_role_jds(
        role_id
    )

    return {

        "role_id": role[0],

        "role_name": role[1],

        "count": len(jds),

        "results": jds

    }



@app.delete("/jds/{job_id}")
def remove_job(
    job_id:int
):

    rows_deleted=delete_job(
        job_id
    )
    if rows_deleted==0:
        raise HTTPException(
            status_code=404,
            detail="JD not found"
        )

    return {

        "message": "JD deleted",
    }

@app.post("/roles/{role_id}/jds")
async def create_jd_for_role(

    role_id: int,

    jd_file: UploadFile = File(...)

):

    try:

        role = get_role(
            role_id
        )

        if role is None:

            raise HTTPException(

                status_code=404,

                detail="Role not found"

            )

        jd_path = os.path.join(

            "uploads",

            jd_file.filename

        )

        with open(

            jd_path,

            "wb"

        ) as buffer:

            shutil.copyfileobj(

                jd_file.file,

                buffer

            )

        jd_text = extract_pdf(

            jd_path

        )

        jd_json = parse_jd(

            jd_text

        )
        jd_json = normalize_jd(jd_json)

        job_id = save_job_description(

            role_id,

            jd_json

        )

        return {

            "message":
            "JD created successfully",

            "job_id":
            job_id,

            "role_id":
            role_id,

            "job_title":
            jd_json.get(
                "job_title",
                ""
            )

        }
    
    except HTTPException:

        raise

    except Exception as e:

        traceback.print_exc()

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )
@app.get("/resumes")
def view_resumes():

    return get_all_resumes()  

@app.get("/resumes/search/{keyword}")
def find_resume(
    keyword:str
):

    resumes = search_resume(
        keyword
    )

    return {
        "count": len(resumes),
        "results": resumes
    }

@app.get("/resumes/{candidate_id}")
def view_resume(
    candidate_id:int
):

    resume = get_resume(
        candidate_id
    )

    if resume is None:

        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    return resume

@app.delete("/resumes/{candidate_id}")
def remove_resume(
    candidate_id:int
):

    rows_deleted = delete_resume(
        candidate_id
    )

    if rows_deleted == 0:

        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    return {

        "message":
        "Resume deleted"

    }


@app.get("/candidates/search/{keyword}")
def find_candidates(
    keyword:str
):

    return search_candidates(
        keyword
    )

@app.get("/candidate/{candidate_id}")
def view_candidate(
    candidate_id:int
):

    candidate = get_candidate(
        candidate_id
    )

    if candidate is None:

        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    return candidate

@app.get("/jobs/{job_id}/candidates")
def view_job_candidates(
    job_id:int
):

    job = get_job(
        job_id
    )

    if job is None:

        raise HTTPException(
            status_code=404,
            detail="JD not found"
        )

    candidates = get_job_candidates(
        job_id
    )

    results = []

    for rank, row in enumerate(candidates, start=1):

        results.append({

            "rank": rank,

            "candidate_id": row[0],

            "candidate_name": row[1],

            "email": row[2],

            "ats_score": row[3],

            "status": row[4]

        })

    return {
        "job_id": job[0],
        "job_title": job[1],
        "count": len(results),
        "results": results
    }

@app.get("/jobs/{job_id}/top-candidates")
def view_job_top_candidates(
    job_id:int
):

    job = get_job(
        job_id
    )

    if job is None:

        raise HTTPException(
            status_code=404,
            detail="JD not found"
        )

    data = get_job_top_candidates(
        job_id
    )

    results = []

    rank = 1

    for row in data:

        results.append({

            "rank": rank,

            "candidate_id": row[0],

            "candidate_name": row[1],

            "email": row[2],

            "ats_score": row[3],

            "status": row[4]

        })

        rank += 1

    return {

        "job_id": job[0],

        "job_title": job[1],

        "role_id":job[2],

        "count": len(results),

        "results": results

    }

@app.post("/jds/{job_id}/resumes")
async def upload_resumes_to_jd(

    job_id:int,

    resume_files:List[UploadFile]=File(...)
):

    job = get_job(
        job_id
    )

    if job is None:

        raise HTTPException(
            status_code=404,
            detail="JD not found"
        )

    uploaded = []

    for resume_file in resume_files:
        
        print("=" * 60)
        print("Processing:", resume_file.filename)
        print("=" * 60)

        resume_path = os.path.join(
            "uploads",
            resume_file.filename
        )

        with open(
            resume_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                resume_file.file,
                buffer
            )
        file_hash = calculate_file_hash(
            resume_path
        )
        print(file_hash)
        resume_text = extract_pdf(
            resume_path
        )

        resume_json = parse_resume(
            resume_text
        )
        resume_json = normalize_resume(resume_json)

        print("Parsed Resume :", resume_json)
        if resume_json is None:
            raise HTTPException(
                status_code=500,
                detail=f"Resume parsing failed for {resume_file.filename}"
            )

        email = resume_json.get(
            "email",
            ""
        )

        phone = resume_json.get(
            "phone",
            ""
        )

        resume_id = get_existing_resume(
            email,
            phone,
            file_hash
        )

        if resume_id is None:
            resume_id = save_resume(
                resume_json,
                file_hash
            )

        if job_resume_exists(
            job_id,
            resume_id
        ):
            uploaded.append({
                "resume_id": resume_id,
                "candidate_name": resume_json.get(
                    "candidate_name",
                    "Unknown"
                ),
                "status": "Already Uploaded",
                "message": "Candidate already uploaded for this job"
            })
            continue

        map_resume_to_job(
            job_id,
            resume_id
        )

        uploaded.append({
            "resume_id": resume_id,
            "candidate_name": resume_json.get(
                "candidate_name",
                "Unknown"
            ),
            "status": "Uploaded",
            "message": "Resume uploaded successfully"
        })

    return {

    "job_id": job_id,

    "uploaded_count": len(

        [
            r
            for r in uploaded
            if r["status"] == "Uploaded"
        ]

    ),

    "duplicate_count": len(

        [
            r
            for r in uploaded
            if r["status"] == "Already Uploaded"
        ]

    ),

    "resumes": uploaded

}

@app.get("/roles/{role_id}/top-candidates")
def view_top_candidates(
    role_id:int
):

    role = get_role(
        role_id
    )

    if role is None:

        raise HTTPException(
            status_code=404,
            detail="Role not found"
        )

    data = get_role_top_candidates(
        role_id
    )

    results = []

    rank = 1

    for row in data:

        results.append({

            "rank": rank,

            "candidate_id": row[0],

            "candidate_name": row[1],

            "email": row[2],

            "ats_score": row[3]

        })

        rank += 1

    return {

        "role_id": role[0],

        "role_name": role[1],

        "count": len(results),

        "results": results

    }

@app.get("/analytics/candidates/{candidate_id}")
def candidate_analytics(
    candidate_id:int
):

    candidate = get_candidate_analytics(
        candidate_id
    )

    if candidate is None:

        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    return {

        "candidate_id": candidate[0],

        "candidate_name": candidate[1],

        "email": candidate[2],

        "phone": candidate[3],

        "current_role": candidate[4],

        "current_company": candidate[5],

        "skill_score": candidate[6],

        "preferred_skill_score": candidate[7],

        "experience_score": candidate[8],

        "project_score": candidate[9],

        "education_score": candidate[10],

        "certification_score": candidate[11],

        "ats_score" : candidate[12],

        "status": candidate[13],

        "missing_required_skills": candidate[14],

        "ai_summary": candidate[15]

    }

@app.post("/jds/{job_id}/analyze")
def analyze_jd(job_id: int):
    job = get_job(job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="JD not found"
        )

    jd_json = get_jd_json(job_id)

    resumes = get_job_resume_jsons(job_id)

    if len(resumes) == 0:
        raise HTTPException(
            status_code=400,
            detail="No resumes uploaded"
        )

    results = []

    agent_logs = []

    agent_logs.append(
        f"📄 Reading Job Description: {job[1]}"
    )

    for item in resumes:

        resume_id = item["resume_id"]

        resume_json = item["resume_json"]

        candidate_name = resume_json.get(
            "candidate_name",
            "Unknown"
        )

        agent_logs.append(
            f"📑 Reading Resume: {candidate_name}"
        )

        '''match_json = match_jd_resume(
            jd_json,
            resume_json
        )'''

        agent_logs.append(
            "🧠 Generating Skill Embeddings"
        )

        agent_logs.append(
            "🔎 Performing Semantic Skill Matching"
        )

        matched_required_skills, missing_required_skills = semantic_match(
            jd_json.get("required_skills",[]),
            resume_json.get("skills",[])
        )
        hierarchy_required_matches, missing_required_skills = hierarchy_matches(
            missing_required_skills,
            resume_json.get("skills",[])
        )

        matched_preferred_skills, missing_preferred_skills = semantic_match(
            jd_json.get("preferred_skills", []),
            resume_json.get("skills", [])
        )
        hierarchy_preferred_matches, missing_preferred_skills = hierarchy_matches(
            missing_preferred_skills,
            resume_json.get("skills", [])

        )
        if len(jd_json.get("required_skills", [])) == 0:
            skill_score = 100
        else:
            semantic_points = len(matched_required_skills)
            hierarchy_points = sum(
                item["score"]
                for item in hierarchy_required_matches
            )
            total_points = semantic_points + hierarchy_points
            skill_score = round(
                total_points
                / len(jd_json.get("required_skills", []))
                * 100,
                2
            )
        if len(jd_json.get("preferred_skills", [])) == 0:
            preferred_skill_score = 100
        else:
            semantic_points = len(matched_preferred_skills)
            hierarchy_points = sum(
                item["score"]
                for item in hierarchy_preferred_matches
            )
            total_points = semantic_points + hierarchy_points
            preferred_skill_score = round(
                total_points
                /len(jd_json.get("preferred_skills", []))
                * 100,
                2
            )
        
        matched_certifications, missing_certifications = semantic_match(
            jd_json.get("certifications", []),
            resume_json.get("certifications", [])
        )

        hierarchy_certification_matches, missing_certifications = hierarchy_matches(
            missing_certifications,
            resume_json.get("certifications", [])
        )

        certification_score = semantic_score(
            matched_certifications,
            hierarchy_certification_matches,
            len(jd_json.get("certifications", []))
        )

        exp_score = experience_score(
            jd_json.get("minimum_experience_years", 0),
            resume_json.get("experience_years", 0)
        )

        project_score = semantic_similarity(
            jd_json.get("responsibilities", []),
            resume_json.get("projects", [])
        )

        education_score = semantic_similarity(
            jd_json.get("education_requirements", []),
            resume_json.get("education", [])
        )

        agent_logs.append(
            "🧠 Calculating ATS Scores"
        )

        final_score = calculate_final_score(
            skill_score,
            exp_score,
            preferred_skill_score,
            project_score,
            education_score,
            certification_score
        )

        status = candidate_status(final_score)

        if status == "QUALIFIED":
            try:
                send_email(resume_json["email"], candidate_name, job[1], final_score)
            except Exception as e:
                print(f"Failed to send email to {candidate_name}:{e}")

            try:
                sid = send_whatsapp(
                    resume_json.get("phone"),
                    candidate_name,
                    job[1],
                    final_score
                )
                agent_logs.append(
                    f"📱 WhatsApp Notification Sent ({sid})"
                )
            except Exception as e:
                agent_logs.append(
                    f"❌ WhatsApp Error: {str(e)}"
                )

        summary = generate_summary(
    candidate_name,
    [item["jd_item"] for item in matched_required_skills],
    missing_required_skills,
    project_score,
    education_score,
    certification_score,
    exp_score,
    final_score,
    status
        )

        agent_logs.append(
            f"📊 ATS Score = {round(final_score, 2)}"
        )

        existing = ats_result_exists(
            resume_id,
            job_id
        )

        if existing:

            agent_logs.append(
                "♻️ Updating Existing ATS Result"
            )

            update_ats_result(
                resume_id,
                job_id,
                skill_score,
                exp_score,
                preferred_skill_score,
                project_score,
                education_score,
                certification_score,
                final_score,
                status,
                str(missing_required_skills),
                summary
            )

        else:

            agent_logs.append(
                "💾 Creating New ATS Result"
            )

            save_ats_result(
                resume_id,
                job_id,
                skill_score,
                exp_score,
                preferred_skill_score,
                project_score,
                education_score,
                certification_score,
                final_score,
                status,
                str(missing_required_skills),
                summary
                )
            

        agent_logs.append(
            f"🏆 Candidate Processed: {candidate_name}"
        )

        results.append({
            "candidate_id": resume_id,
            "candidate_name": candidate_name,
            "ats_score": final_score,
            "status": status
        })

    results.sort(
        key=lambda x: x["ats_score"],
        reverse=True
    )

    agent_logs.append(
        "📈 Ranking Candidates"
    )

    for i, candidate in enumerate(
        results,
        start=1
    ):

        candidate["rank"] = i

        agent_logs.append(
            f"🥇 {candidate['candidate_name']} Ranked #{i}"
        )

    agent_logs.append(
        "✅ Analysis Completed"
    )

    return {
        "job_id": job_id,
        "job_title": job[1],
        "total_candidates": len(results),
        "results": results,
        "agent_logs": agent_logs,
        "test":"Backend updated"
    }

@app.get("/test-email")
def test_email():

    send_email(

        "gayathri32110@gmail.com",

        "Gayathri",

        "Cloud Engineer",

        95

    )

    return {

        "message":"Email Sent Successfully"
    }



















