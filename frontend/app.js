/*Conectamos la API*/

const API_URL = "https://geartrack-k9le.onrender.com/";

async function loadEquipment() {
    try {
        const response = await fetch(`${API_URL}/equipment/`);
        const items = await response.json();

        const tbody = document.getElementById("equipment-list");
        tbody.innerHTML = ""; // Limpia la tabla.

        const equipmentSelect = document.getElementById("loan-equipment");
        equipmentSelect.innerHTML = '<option value="">Selecciona un Equipo</option>';

        items.forEach(item => {
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${item.id}</td>
                <td>${item.name}</td>
                <td>${item.category}</td>
                <td>${item.serial_number}</td>
                <td>${item.status}</td>
            `;
            tbody.appendChild(row);
            
            if (item.status === "Disponible") {
                const option = document.createElement("option");
                option.value = item.id;
                option.textContent = item.name;
                equipmentSelect.appendChild(option)
            } 
        });
    } catch (error) {
        console.error("Error al cargar equipos:", error);
    }
}

loadEquipment();

// Atrapamos el formulario.
const equipment_form = document.getElementById("equipment-form")
const form_message = document.getElementById("form-message")

equipment_form.addEventListener("submit", async (event) => {
    event.preventDefault()

    const new_equipment = {
    name: document.getElementById("name").value,
    category: document.getElementById("category").value,
    serial_number: document.getElementById("serial_number").value
};
try {
    // Enviamos el post a la API.
    const response = await fetch(`${API_URL}/equipment/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(new_equipment)
    });

    // Evaluamos sin servidor respondió bien. (200-299)
    if (response.ok) {
        form_message.textContent = "Equipo registrado con éxito";
        equipment_form.reset();
        loadEquipment();
    } else {
        // EN caso de error leemos el detalle
        const errorData = await response.json();
        form_message.textContent = `Error: ${errorData.detail}`;
    }
}
catch (error) {
    form_message.textContent = "No se pudo conectar con el servidor.";
    console.error(error)
}
})

// Tabla para los empleados.
async function loadEmployees() {
    try {
        const response = await fetch(`${API_URL}/employees/`);
        const items = await response.json();

        const tbody = document.getElementById("employee-list");
        tbody.innerHTML = "";

        const employeeSelect = document.getElementById("loan-employee");
        employeeSelect.innerHTML = '<option value="">Selecciona un Empleado</option>';

        items.forEach(item => {
            const row = document.createElement("tr");
            row.innerHTML = `
            <td>${item.id}</td>
            <td>${item.name}</td>
            <td>${item.email}</td>
            <td>${item.department}</td>
            <td>${item.active ? "Activo" : "Inactivo"}</td>
            `;
            tbody.appendChild(row)

            if (item.active) {
                const option = document.createElement("option");
                option.value = item.id;
                option.textContent = item.name;
                employeeSelect.appendChild(option)
            } 
        });
        
    } catch (error) {
        console.error("Error al cargar un empleado:", error);
    }
}

loadEmployees();

// Registrar un empleado nuevo (POST).
const employee_form = document.getElementById("employee-form")
const employee_message = document.getElementById("employee-message")

employee_form.addEventListener("submit", async (event) => {
    event.preventDefault()

    const new_employee = {
    name: document.getElementById("emp-name").value,
    email: document.getElementById("emp-email").value,
    department: document.getElementById("emp-department").value
};
try {
    // Enviamos el post a la API.
    const response = await fetch(`${API_URL}/employees/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(new_employee)
    });

    // Evaluamos sin servidor respondió bien. (200-299)
    if (response.ok) {
        employee_message.textContent = "Empleado registrado con éxito";
        employee_form.reset();
        loadEmployees();
    } else {
        // En caso de error leemos el detalle
        const errorData = await response.json();
        employee_message.textContent = `Error: ${errorData.detail}`;
    }
}
catch (error) {
    employee_message.textContent = "No se pudo conectar con el servidor.";
    console.error(error)
}
})

// *********************************
// loadLoans() y el botón devolver.
// *********************************
async function loadLoans() {
    try {
        const response = await fetch(`${API_URL}/loans/`);
        const items = await response.json();

        const tbody = document.getElementById("loan-list");
        tbody.innerHTML = ""; // Limpia la tabla.
        

        items.forEach(item => {
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${item.id}</td>
                <td>${item.equipment_id}</td>
                <td>${item.employee_id}</td>
                <td>${item.loan_date}</td>
                <td>${item.expected_return_date}</td>
                <td>${item.status}</td>
                <td>${item.status === "Activo"
                    ? `<button onclick="returnEquipment(${item.id})">Devolver</button>`
                    : "Cerrado"}</td>
            `;
            tbody.appendChild(row);

        });
    } catch (error) {
        console.error("Error al cargar préstamos", error);
    }
}

loadLoans()

async function returnEquipment(loanID) {
    try {
        const response = await fetch(`${API_URL}/loans/${loanID}/return`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({return_notes: "Devuelto desde el panel"})
        });
        // Si el backend respondió bien (200 - 299)
        if (response.ok) {
            loadLoans();
            loadEquipment();
        } else {
            const errorData = await response.json();
            console.error("Error al devolver", errorData.detail);
        }
    } catch (error) {
        console.error("No se pudo conectar con el servidor", error)
    }
}
// Atrapamos el formaulario.
const loan_form = document.getElementById("loan-form")
const loan_message = document.getElementById("loan-message")

loan_form.addEventListener("submit", async (event) => {
    event.preventDefault()

    const new_loan = {
    equipment_id: Number(document.getElementById("loan-equipment").value),
    employee_id: Number(document.getElementById("loan-employee").value),
    user_id: Number(document.getElementById("loan-user-id").value),
    expected_return_date: document.getElementById("loan-expected-date").value
};
try {
    // Enviamos el post a la API.
    const response = await fetch(`${API_URL}/loans/`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(new_loan)
    });

    // Evaluamos sin servidor respondió bien. (200-299)
    if (response.ok) {
        loan_message.textContent = "Préstamo registrado con éxito";
        loan_form.reset();
        loadLoans();
        loadEquipment();
    } else {
        // En caso de error leemos el detalle
        const errorData = await response.json();
        loan_message.textContent = `Error: ${errorData.detail}`;
    }
}
catch (error) {
    loan_message.textContent = "No se pudo conectar con el servidor.";
    console.error(error)
}
})