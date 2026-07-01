const API =
"http://127.0.0.1:8000"

const params =
new URLSearchParams(
    window.location.search
)

const roleId =
params.get(
    "roleId"
)

async function loadRoleDetails(){

    try{

        const response =
        await fetch(
            `${API}/roles/${roleId}/jds`
        )

        const data =
        await response.json()

        document.getElementById(
            "roleName"
        ).innerText =
        data.role_name

        document.getElementById(
            "jdCount"
        ).innerText =
        `Total JDs : ${data.count}`

        document.getElementById(
            "summaryRole"
        ).innerText =
        `Role : ${data.role_name}`

        document.getElementById(
            "summaryJDs"
        ).innerText =
        `Total JDs : ${data.count}`

        renderJDs(
            data.results
        )

    }

    catch(error){

        console.error(error)

        alert(
            "Failed to load role details"
        )

    }

}

function renderJDs(
    jds
){

    const table =
    document.getElementById(
        "jdTable"
    )

    table.innerHTML = ""

    jds.forEach(

        (jd,index)=>{

            table.innerHTML += `

            <tr>

                <td>
                    ${index+1}
                </td>

                <td>
                    ${jd[1]}
                </td>

                <td>
                    ${new Date(
                        jd[2]
                    ).toLocaleDateString()}
                </td>

                <td>

                    <button
                    onclick="
                    openJD(
                    ${jd[0]}
                    )">

                    Open

                    </button>

                </td>

            </tr>

            `

        }

    )

}

async function uploadJD(){

    const file =
    document.getElementById(
        "jdFile"
    ).files[0]

    if(!file){

        alert(
            "Choose a JD PDF"
        )

        return

    }

    const formData =
    new FormData()

    formData.append(
        "jd_file",
        file
    )

    try{

        const response =
        await fetch(

            `${API}/roles/${roleId}/jds`,

            {

                method:"POST",

                body:formData

            }

        )

        const data =
        await response.json()

        alert(
            data.message
        )

        loadRoleDetails()

    }

    catch(error){

        console.error(error)

        alert(
            "JD Upload Failed"
        )

    }

}

function openJD(
    jobId
){

    window.location =
    `jd_details.html?jobId=${jobId}`

}

loadRoleDetails()