const API = "http://127.0.0.1:8000";

async function loadDashboard() {

    try {

        // =====================
        // Roles
        // =====================

        const rolesResponse = await fetch(`${API}/roles`);
        const rolesData = await rolesResponse.json();

        document.getElementById("rolesCount").innerText =
            rolesData.count;

        const table =
            document.getElementById("rolesTable");

        table.innerHTML = "";

        rolesData.results
            .sort((a, b) => b[0] - a[0])
            .slice(0, 5)
            .forEach((role, index) => {

                table.innerHTML += `

                <tr>

                    <td>${index + 1}</td>

                    <td>${role[1]}</td>

                    <td>

                        <button onclick="location.href='role_details.html?roleId=${role[0]}'">

                            View

                        </button>

                    </td>

                </tr>

                `;

            });

        // =====================
        // Job Descriptions
        // =====================

        let jdCount = 0;

        for (const role of rolesData.results) {

            const roleId = role[0];

            const jdResponse = await fetch(
                `${API}/roles/${roleId}/jds`
            );

            const jdData = await jdResponse.json();

            jdCount += jdData.count;

        }

        document.getElementById("jdsCount").innerText =
            jdCount;

        // =====================
        // Candidates
        // =====================

        let candidateTotal = 0;
        let qualifiedTotal = 0;

        for (const role of rolesData.results) {

            const roleId = role[0];

            const jdResponse = await fetch(
                `${API}/roles/${roleId}/jds`
            );

            const jdData = await jdResponse.json();

            for (const jd of jdData.results) {

                const jobId = jd[0];

                const candidateResponse = await fetch(
                    `${API}/jobs/${jobId}/candidates`
                );

                if (!candidateResponse.ok)
                    continue;

                const candidateData =
                    await candidateResponse.json();

                candidateTotal += candidateData.count;

                candidateData.results.forEach(candidate => {

                    if (candidate.status === "QUALIFIED")
                        qualifiedTotal++;

                });

            }

        }

        document.getElementById("candidateCount").innerText =
            candidateTotal;

        document.getElementById("qualifiedCount").innerText =
            qualifiedTotal;

    }

    catch (error) {

        console.error(error);

        alert("Failed to load dashboard.");

    }

}

loadDashboard();