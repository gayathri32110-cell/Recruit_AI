const API =
"http://127.0.0.1:8000"

async function loadRoles(){

    try{

        const response =
        await fetch(
            `${API}/roles`
        )

        const roles =
        await response.json()
        console.log(roles)
        renderRoles(
            roles.results
        )

    }

    catch(error){

        console.error(
            error
        )

        alert(
            "Failed to load roles"
        )

    }

}

function renderRoles(
    roles
){  
    console.log("render roles =", roles)

    const table =
    document.getElementById(
        "rolesTable"
    )

    table.innerHTML = ""

    roles
    .sort((a,b)=>b[0]-a[0])
    .forEach(

        (role,index)=>{

            table.innerHTML += `

            <tr>

                <td>
                    ${index+1}
                </td>

                <td>
                    ${role[1]}
                </td>

                <td>

                    <button
                    onclick="
                    viewRole(
                    ${role[0]}
                    )">

                    View

                    </button>

                    <button
                    onclick="
                    deleteRole(
                    ${role[0]}
                    )">

                    Delete

                    </button>

                </td>

            </tr>

            `

        }

    )

}

async function createRole(){

    const roleName =
    document.getElementById(
        "roleName"
    ).value

    if(!roleName){

        alert(
            "Enter role name"
        )

        return

    }

    try{

        const response =
        await fetch(

            `${API}/roles`,

            {

                method:"POST",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body:JSON.stringify({

                    role_name:
                    roleName

                })

            }

        )

        const data =
        await response.json()

        alert(
            data.message ||
            "Role Created"
        )

        document.getElementById(
            "roleName"
        ).value = ""

        loadRoles()

    }

    catch(error){

        console.error(
            error
        )

    }

}

async function searchRoles(){

    const keyword =
    document.getElementById(
        "searchInput"
    ).value

    if(!keyword){

        loadRoles()

        return

    }

    try{

        const response =
        await fetch(

            `${API}/roles/search/${keyword}`

        )

        const roles =
        await response.json()
        
        console.log(roles)
        renderRoles(
            roles.results
        )

    }

    catch(error){

        console.error(
            error
        )

    }

}

async function deleteRole(
    roleId
){

    const confirmDelete =
    confirm(
        "Delete this role?"
    )

    if(!confirmDelete){

        return

    }

    try{

        const response =
        await fetch(

            `${API}/roles/${roleId}`,

            {

                method:"DELETE"

            }

        )

        const data =
        await response.json()

        alert(
            data.message
        )

        loadRoles()

    }

    catch(error){

        console.error(
            error
        )

    }

}

function viewRole(
    roleId
){

    window.location =

    `role_details.html?roleId=${roleId}`

}

loadRoles()