const API = "http://127.0.0.1:8000";


// ==============================
// Get Candidate ID from URL
// ==============================

const params = new URLSearchParams(window.location.search);

const candidateId = params.get("candidate_id");


// ==============================
// Load Analytics
// ==============================

window.onload = function () {

    if (!candidateId) {

        alert("Candidate not found.");

        return;

    }

    loadAnalytics();

};


// ==============================
// Fetch Candidate Analytics
// ==============================

async function loadAnalytics() {

    try {

        const response = await fetch(

            `${API}/analytics/candidates/${candidateId}`

        );

        if (!response.ok) {

            alert("Unable to load candidate analytics.");

            return;

        }

        const data = await response.json();

        loadProfile(data);

        loadScores(data);

        loadMissingSkills(data);

        loadSummary(data);

    }

    catch (error) {

        console.error(error);

        alert("Something went wrong.");

    }

}


// ==============================
// Candidate Profile
// ==============================

function loadProfile(data) {

    document.getElementById("candidateName").innerText =
        data.candidate_name;

    document.getElementById("candidateEmail").innerText =
        data.email;

    document.getElementById("candidatePhone").innerText =
        data.phone;

    document.getElementById("candidateRole").innerText =
        data.current_role;

    document.getElementById("candidateCompany").innerText =
        data.current_company;

}


// ==============================
// Scores
// ==============================

function loadScores(data) {

    document.getElementById("atsScore").innerText =
        `${data.ats_score}%`;

    const status = document.getElementById("candidateStatus");

    status.innerText = data.status;

    status.className = data.status.toLowerCase();


    setProgress("skillScore", data.skill_score);

    setProgress("preferredScore", data.preferred_skill_score);

    setProgress("experienceScore", data.experience_score);

    setProgress("projectScore", data.project_score);

    setProgress("educationScore", data.education_score);

    setProgress("certificationScore", data.certification_score);

}


// ==============================
// Progress Bar
// ==============================

function setProgress(id, score) {

    const bar = document.getElementById(id);

    bar.style.width = score + "%";

    bar.innerText = score + "%";

}


// ==============================
// Missing Skills
// ==============================

function loadMissingSkills(data) {

    const container = document.getElementById("missingSkills");

    container.innerHTML = "";

    let skills = data.missing_required_skills;

    if (!skills || skills === "[]" || skills.length === 0) {

        container.innerHTML =

        "<span>No Missing Skills 🎉</span>";

        return;

    }

    // Remove brackets and quotes
    skills = skills
        .replace("[", "")
        .replace("]", "")
        .replace(/'/g, "");

    const skillList = skills
        .split(",");

    skillList.forEach(skill => {

        if (skill.trim() !== "") {

            container.innerHTML +=

            `

            <span>

                ${skill.trim()}

            </span>

            `;

        }

    });

}


// ==============================
// AI Summary
// ==============================

function loadSummary(data) {

    document.getElementById("aiSummary").innerText =

        data.ai_summary || "No AI Summary Available.";

}