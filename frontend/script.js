const analyzeBtn =
document.getElementById(
    "analyzeBtn"
)

const loaderArea =
document.getElementById(
    "loaderArea"
)

analyzeBtn.addEventListener(
    "click",
    async ()=>{

        const jdFile =
        document.getElementById(
            "jdFile"
        ).files[0]

        const resumeFile =
        document.getElementById(
            "resumeFile"
        ).files[0]

        if(
            !jdFile ||
            !resumeFile
        ){
            alert(
                "Please upload both files"
            )
            return
        }

        try{

            loaderArea.innerHTML =
            "⏳ Reading Job Description..."

            const formData =
            new FormData()

            formData.append(
                "jd_file",
                jdFile
            )

            formData.append(
                "resume_file",
                resumeFile
            )

            setTimeout(()=>{
                loaderArea.innerHTML =
                "📄 Extracting Resume Information..."
            },1000)

            setTimeout(()=>{
                loaderArea.innerHTML =
                "🎯 Matching Candidate Profile..."
            },2000)

            setTimeout(()=>{
                loaderArea.innerHTML =
                "📊 Calculating ATS Score..."
            },3000)

            const response =
            await fetch(
                "http://127.0.0.1:8000/analyze",
                {
                    method:"POST",
                    body:formData
                }
            )

            const data =
            await response.json()

            console.log(
                "Backend Response:",
                data
            )

            loaderArea.innerHTML =
            "✅ Analysis Complete"

            const scoreCircle =
            document.getElementById(
                "scoreCircle"
            )

            if(scoreCircle){
                scoreCircle.innerText =
                Math.round(
                    data.ats_score || 0
                )
            }

            const candidate =
            document.getElementById(
                "candidate"
            )

            if(candidate){
                candidate.innerText =
                data.candidate_name ||
                "Unknown Candidate"
            }

            const email =
            document.getElementById(
                "email"
            )

            if(email){
                email.innerText =
                data.email || ""
            }

            const status =
            document.getElementById(
                "status"
            )

            if(status){
                status.innerText =
                "Status : " +
                (
                    data.status ||
                    "Unknown"
                )

                if(
                    data.status ===
                    "QUALIFIED"
                ){
                    status.style.background =
                    "#dcfce7"

                    status.style.color =
                    "#166534"
                }
                else{
                    status.style.background =
                    "#fee2e2"

                    status.style.color =
                    "#991b1b"
                }
            }

            const requiredScore =
            document.getElementById(
                "requiredScore"
            )

            if(requiredScore){
                requiredScore.innerText =
                (
                    data.required_skills_score ??
                    0
                ) + "%"
            }

            const preferredScore =
            document.getElementById(
                "preferredScore"
            )

            if(preferredScore){
                preferredScore.innerText =
                (
                    data.preferred_skills_score ??
                    0
                ) + "%"
            }

            const experienceScore =
            document.getElementById(
                "experienceScore"
            )

            if(experienceScore){
                experienceScore.innerText =
                (
                    data.experience_score ??
                    0
                ) + "%"
            }

            const projectScore =
            document.getElementById(
                "projectScore"
            )

            if(projectScore){
                projectScore.innerText =
                (
                    data.project_relevance_score ??
                    0
                ) + "%"
            }

            const educationScore =
            document.getElementById(
                "educationScore"
            )

            if(educationScore){
                educationScore.innerText =
                (
                    data.education_relevance_score ??
                    0
                ) + "%"
            }

            const summary =
            document.getElementById(
                "summary"
            )

            if(summary){
                summary.innerText =
                data.summary ||
                "No recommendation available."
            }

        }
        catch(error){

            console.error(
                error
            )

            loaderArea.innerHTML =
            "❌ Error occurred while analyzing candidate"

            alert(
                "Analysis failed. Check browser console."
            )
        }

    }
)