const API = "http://127.0.0.1:8000";

const roleSelect = document.getElementById("roleSelect");
const jobSelect = document.getElementById("jobSelect");

const jobTitle = document.getElementById("jobTitle");
const candidateCount = document.getElementById("candidateCount");

const qualifiedCount = document.getElementById("qualifiedCount");
const reviewCount = document.getElementById("reviewCount");
const rejectedCount = document.getElementById("rejectedCount");

const rankingTable = document.getElementById("rankingTable");


// ============================
// Load Roles
// ============================

window.onload = function () {

    loadRoles();

};


// ============================
// Get Roles
// ============================

async function loadRoles() {

    try {

        const response = await fetch(
            `${API}/roles`
        );
        console.log("Status:",response.status);

        const roles = await response.json();

        console.log("Roles Response:", roles);

        roleSelect.innerHTML =`<option value="">Select Role</option>`;

        roles.results.forEach(role => {

             roleSelect.innerHTML +=

             `
             <option value="${role[0]}">

                  ${role[1]}

             </option>
             `;

        });
    }

    catch (error) {

        console.error(error);

        alert(error);

    }

}


// ============================
// Load JDs
// ============================

roleSelect.addEventListener(

    "change",

    async function () {

        const roleId = roleSelect.value;

        jobSelect.innerHTML =
            `<option value="">Select Job Description</option>`;

        if (roleId === "")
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


// ============================
// Ranking
// ============================

async function loadRanking() {

    const jobId = jobSelect.value;

    if (jobId === "") {

        alert("Select Job Description");

        return;

    }

    const response = await fetch(
        `${API}/jobs/${jobId}/top-candidates`
    );

    if (!response.ok) {

         alert("Unable to load rankings.");

         return;

    }

    const data = await response.json();

    jobTitle.innerText = data.job_title;

    candidateCount.innerText = data.count;

    rankingTable.innerHTML = "";

    let qualified = 0;
    let review = 0;
    let rejected = 0;

    data.results.forEach(candidate => {

        if (candidate.status === "QUALIFIED")
            qualified++;

        else if (candidate.status === "REVIEW")
            review++;

        else
            rejected++;

        let medal = candidate.rank;

        if (candidate.rank === 1)
            medal = "🥇";

        else if (candidate.rank === 2)
            medal = "🥈";

        else if (candidate.rank === 3)
            medal = "🥉";

        rankingTable.innerHTML +=

            `
            <tr onclick="viewAnalytics(${candidate.candidate_id})">

                <td>

                    ${medal}

                </td>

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

<div class="progress-fill"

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



// ============================
// Analytics
// ============================

function viewAnalytics(candidateId) {

    window.location.href =

        `analytics.html?candidate_id=${candidateId}`;

}