// Backend URLs
const API_URL = "http://127.0.0.1:8000/students";
const AUTH_URL = "http://127.0.0.1:8000";

// JWT Token
let token = localStorage.getItem("token");

// -------------------- SIGNUP --------------------

async function signup() {

    const username = document.getElementById("signupUsername").value;
    const password = document.getElementById("signupPassword").value;

    const response = await fetch(`${AUTH_URL}/signup`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username,
            password
        })
    });

    const data = await response.json();

    alert(data.message);
}

// -------------------- LOGIN --------------------

async function login() {

    const username = document.getElementById("loginUsername").value;
    const password = document.getElementById("loginPassword").value;

    const response = await fetch(`${AUTH_URL}/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username,
            password
        })
    });

    const data = await response.json();

    if (data.access_token) {

        token = data.access_token;

        localStorage.setItem("token", token);

        document.getElementById("authSection").style.display = "none";
        document.getElementById("studentSection").style.display = "block";
        document.getElementById("logoutBtn").style.display = "inline";

        loadStudents();

    } else {

        alert("Login Failed");

    }
}

// -------------------- LOGOUT --------------------

function logout() {

    localStorage.removeItem("token");

    token = null;

    document.getElementById("authSection").style.display = "block";
    document.getElementById("studentSection").style.display = "none";
    document.getElementById("logoutBtn").style.display = "none";

}

// -------------------- LOAD STUDENTS --------------------

async function loadStudents() {

    try {

        document.getElementById("message").innerText = "Loading...";

        const response = await fetch(API_URL, {

            headers: {
                "Authorization": `Bearer ${token}`
            }

        });

        const students = await response.json();

        const table = document.getElementById("studentTable");

        table.innerHTML = "";

        students.forEach(student => {

            table.innerHTML += `
                <tr>
                    <td>${student.id}</td>
                    <td>${student.name}</td>
                    <td>${student.age}</td>
                    <td>${student.course}</td>

                    <td>

                        <button class="edit-btn"
                        onclick="editStudent(${student.id},
                        '${student.name}',
                        ${student.age},
                        '${student.course}')">

                        Edit

                        </button>

                        <button class="delete-btn"
                        onclick="deleteStudent(${student.id})">

                        Delete

                        </button>

                    </td>

                </tr>
            `;

        });

        document.getElementById("message").innerText = "";

    }
    catch {

        document.getElementById("message").innerText =
            "Unable to connect to API";

    }

}

// -------------------- SAVE STUDENT --------------------

async function saveStudent() {

    const id = document.getElementById("studentId").value;

    const student = {

        name: document.getElementById("name").value,
        age: Number(document.getElementById("age").value),
        course: document.getElementById("course").value

    };

    if (id == "") {

        await fetch(API_URL, {

            method: "POST",

            headers: {

                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`

            },

            body: JSON.stringify(student)

        });

    }

    else {

        await fetch(`${API_URL}/${id}`, {

            method: "PUT",

            headers: {

                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`

            },

            body: JSON.stringify(student)

        });

    }

    clearForm();

    loadStudents();

}

// -------------------- EDIT --------------------

function editStudent(id, name, age, course) {

    document.getElementById("studentId").value = id;
    document.getElementById("name").value = name;
    document.getElementById("age").value = age;
    document.getElementById("course").value = course;

    document.getElementById("saveBtn").innerText = "Update Student";
    document.getElementById("cancelBtn").style.display = "inline";

}

// -------------------- DELETE --------------------

async function deleteStudent(id) {

    if (!confirm("Are you sure?"))
        return;

    await fetch(`${API_URL}/${id}`, {

        method: "DELETE",

        headers: {

            "Authorization": `Bearer ${token}`

        }

    });

    loadStudents();

}

// -------------------- CLEAR FORM --------------------

function clearForm() {

    document.getElementById("studentId").value = "";
    document.getElementById("name").value = "";
    document.getElementById("age").value = "";
    document.getElementById("course").value = "";

    document.getElementById("saveBtn").innerText = "Save Student";
    document.getElementById("cancelBtn").style.display = "none";

}

// -------------------- PAGE LOAD --------------------

window.onload = function () {

    if (token) {

        document.getElementById("authSection").style.display = "none";
        document.getElementById("studentSection").style.display = "block";
        document.getElementById("logoutBtn").style.display = "inline";

        loadStudents();

    }

};