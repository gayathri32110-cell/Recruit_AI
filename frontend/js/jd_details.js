const API =
"http://127.0.0.1:8000"

const params =
new URLSearchParams(
    window.location.search
)

const jobId =
params.get(
    "jobId"
)

async function loadCandidates(){

    try{

        const response =
        await fetch(
            `${API}/jobs/${jobId}/candidates`
        )

        const data =
        await response.json()

        console.log(data)

        document.getElementById(
            "jobTitle"
        ).innerText =
        data.job_title

        document.getElementById(
            "candidateCount"
        ).innerText =
        `Candidates : ${data.count}`

        renderCandidates(
            data.results
        )

    }

    catch(error){

        console.error(
            error
        )

        alert(
            "Failed to load candidates"
        )

    }

}

function renderCandidates(
    candidates
){

    const table =
    document.getElementById(
        "candidateTable"
    )

    table.innerHTML = ""

    candidates.forEach(

        (candidate)=>{

            table.innerHTML += `

            <tr>

                <td>
                    ${candidate.rank}
                </td>

                <td>
                    ${candidate.candidate_name}
                </td>

                <td>
                    ${candidate.email}
                </td>

                <td>
                    ${candidate.ats_score}
                </td>

                <td>${candidate.status}</td>

            </tr>

            `

        }

    )

}

async function uploadResumes(){

    const files =
    document.getElementById(
        "resumeFiles"
    ).files

    if(files.length===0){

        alert(
            "Choose resumes"
        )

        return

    }

    const formData =
    new FormData()

    for(let file of files){

        formData.append(
            "resume_files",
            file
        )

    }

    try{

        const response =
        await fetch(

            `${API}/jds/${jobId}/resumes`,

            {

                method:"POST",

                body:formData

            }

        )

        const data =
        await response.json()

        console.log(document.getElementById("jobTitle"));

        alert(
            `${data.uploaded_count} resumes uploaded`
        )

        loadCandidates()

    }

    catch(error){

        console.error(
            error
        )

        alert(
            "Resume Upload Failed"
        )

    }

}

async function analyzeCandidates(){

    try{

        const activity =
        document.getElementById(
            "agentActivity"
        )

        activity.innerHTML =
        "Running ATS Analysis...<br><br>"

        const response =
        await fetch(

            `${API}/jds/${jobId}/analyze`,

            {
                method:"POST"
            }

        )

        const data =
        await response.json()
        console.log(data)
        console.log(data.test)

        activity.innerHTML = ""

        data.agent_logs.forEach(

            (log,index)=>{

                setTimeout(()=>{

                    activity.innerHTML +=
                    log + "<br>"

                    activity.scrollTop =
                    activity.scrollHeight

                },

                index * 1000)

            }

        )
        setTimeout(()=>{

            loadCandidates();

        },

        data.agent_logs.length * 1000);

    }

    catch(error){

        console.error(
            error
        )

        document.getElementById(
            "agentActivity"
        ).innerHTML =
        "Analysis Failed"

    }

}
