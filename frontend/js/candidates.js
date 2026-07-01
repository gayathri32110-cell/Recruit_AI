const API = "http://127.0.0.1:8000";

const roleSelect = document.getElementById("roleSelect");
const jobSelect = document.getElementById("jobSelect");

const jobTitle = document.getElementById("jobTitle");
const candidateCount = document.getElementById("candidateCount");

const qualifiedCount = document.getElementById("qualifiedCount");
const reviewCount = document.getElementById("reviewCount");
const rejectedCount = document.getElementById("rejectedCount");

const candidateTable = document.getElementById("candidateTable");
const searchInput = document.getElementById("searchInput");

let allCandidates = [];


// ===========================
// Load Roles
// ===========================

window.onload = function(){

    loadRoles();

};


// ===========================
// Get Roles
// ===========================

async function loadRoles(){

    try{

        const response = await fetch(
            `${API}/roles`
        );

        const roles = await response.json();

        roleSelect.innerHTML =
`<option value="">Select Role</option>`;

        roles.results.forEach(role=>{

            roleSelect.innerHTML +=

            `
            <option value="${role[0]}">
                ${role[1]}
            </option>
            `;

        });

    }

    catch(error){

        console.error(error);

        alert("Unable to load roles.");

    }

}


// ===========================
// Load JDs
// ===========================

roleSelect.addEventListener(

    "change",

    async function(){

        const roleId = roleSelect.value;

        jobSelect.innerHTML =
        `<option value="">Select Job Description</option>`;

        if(roleId==="")
            return;

        const response = await fetch(

            `${API}/roles/${roleId}/jds`

        );

        const data = await response.json();

data.results.forEach(job => {

    jobSelect.innerHTML +=

    `
    <option value="${job[0]}">

        ${job[1]}

    </option>
    `;

});

    }

);


// ===========================
// Load Candidates
// ===========================

async function loadCandidates(){

    const jobId = jobSelect.value;

    if(jobId===""){

        alert("Select Job Description");

        return;

    }

    const response = await fetch(

        `${API}/jobs/${jobId}/candidates`

    );

    if(!response.ok){

        alert("Unable to load candidates.");

        return;

    }

    const data = await response.json();

    jobTitle.innerText = data.job_title;

    candidateCount.innerText = data.count;

    allCandidates = data.results;

    renderCandidates(allCandidates);

}


// ===========================
// Render Candidates
// ===========================

function renderCandidates(candidates){

    candidateTable.innerHTML = "";

    let qualified = 0;
    let review = 0;
    let rejected = 0;

    if(candidates.length===0){

        candidateTable.innerHTML =

        `
        <tr>

            <td colspan="5" style="text-align:center;">

                No Candidates Found

            </td>

        </tr>

        `;

        return;

    }

    candidates.forEach(candidate=>{

        if(candidate.status==="QUALIFIED")
            qualified++;

        else if(candidate.status==="REVIEW")
            review++;

        else
            rejected++;

        candidateTable.innerHTML +=

        `
        <tr onclick="viewAnalytics(${candidate.candidate_id})">

            <td>

                ${candidate.candidate_name}

            </td>

            <td>

                <a href="mailto:${candidate.email}">

                    ${candidate.email}

                </a>

            </td>

            <td>

                <div class="progress">

                    <div
                    class="progress-fill"
                    style="width:${candidate.ats_score}%">

                        ${candidate.ats_score}%

                    </div>

                </div>

            </td>

            <td>

                <span class="${candidate.status.toLowerCase()}">

                    ${candidate.status}

                </span>

            </td>

            <td>

                <span class="view-link">

                    View Details →

                </span>

            </td>

        </tr>

        `;

    });

    qualifiedCount.innerText = qualified;

    reviewCount.innerText = review;

    rejectedCount.innerText = rejected;

}


// ===========================
// Interactive Search
// ===========================

searchInput.addEventListener(

    "input",

    function(){

        const keyword =

        searchInput.value

        .toLowerCase()

        .trim();

        const filtered =

        allCandidates.filter(candidate=>

            candidate.candidate_name
            .toLowerCase()
            .includes(keyword)

            ||

            candidate.email
            .toLowerCase()
            .includes(keyword)

            ||

            candidate.status
            .toLowerCase()
            .includes(keyword)

        );

        renderCandidates(filtered);

    }

);


// ===========================
// Analytics
// ===========================

function viewAnalytics(candidateId){

    window.location.href =

    `analytics.html?candidate_id=${candidateId}`;

}