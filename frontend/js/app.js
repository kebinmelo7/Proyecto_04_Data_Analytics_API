const API_URL = "https://proyecto-04-data-analytics-api.onrender.com";

window.onload = function () {
    const token = localStorage.getItem("token");
    if (token) {
        mostrarPanel();
    }
};

async function iniciarSesion() {
    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;
    const errorBox = document.getElementById("loginError");
    errorBox.classList.add("d-none");

    try {
        const res = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email, password }),
        });
        const data = await res.json();

        if (!res.ok) {
            errorBox.textContent = data.detail || "Error al iniciar sesion";
            errorBox.classList.remove("d-none");
            return;
        }

        localStorage.setItem("token", data.access_token);
        localStorage.setItem("usuario", data.usuario);
        mostrarPanel();
    } catch (err) {
        errorBox.textContent = "No se pudo conectar con la API. ¿Esta corriendo uvicorn?";
        errorBox.classList.remove("d-none");
    }
}

function cerrarSesion() {
    localStorage.removeItem("token");
    localStorage.removeItem("usuario");
    location.reload();
}

function mostrarPanel() {
    document.getElementById("seccionLogin").classList.add("d-none");
    document.getElementById("seccionPrincipal").classList.remove("d-none");
    document.getElementById("usuarioInfo").classList.remove("d-none");
    document.getElementById("nombreUsuario").textContent = localStorage.getItem("usuario") || "Usuario";
    cargarKpis();
    cargarGraficoVentas();
}

async function cargarKpis() {
    const res = await fetch(`${API_URL}/analytics/kpis`);
    const data = await res.json();

    document.getElementById("kpiVentas").textContent =
        "$" + data.ventas_totales.toLocaleString("en-US", { maximumFractionDigits: 0 });
    document.getElementById("kpiUtilidad").textContent =
        "$" + data.utilidad_total.toLocaleString("en-US", { maximumFractionDigits: 0 });
    document.getElementById("kpiPedidos").textContent = data.pedidos.toLocaleString("en-US");
    document.getElementById("kpiMargen").textContent = data.margen_utilidad + "%";
}

async function cargarGraficoVentas() {
    const res = await fetch(`${API_URL}/analytics/ventas-mensuales`);
    const data = await res.json();

    const etiquetas = data.map((fila) => fila.order_month_name.slice(0, 3) + " " + fila.order_year);
    const ventas = data.map((fila) => fila.ventas);

    const ctx = document.getElementById("graficoVentas");

    new Chart(ctx, {
        type: "line",
        data: {
            labels: etiquetas,
            datasets: [
                {
                    label: "Ventas (USD)",
                    data: ventas,
                    borderColor: "#212529",
                    backgroundColor: "rgba(33,37,41,0.08)",
                    fill: true,
                    tension: 0.3,
                },
            ],
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
        },
    });
}

async function predecirChurn() {
    const token = localStorage.getItem("token");

    const datosCliente = {
        gender: "Female",
        SeniorCitizen: 0,
        Partner: "Yes",
        Dependents: "No",
        tenure: parseInt(document.getElementById("churnTenure").value),
        PhoneService: "Yes",
        MultipleLines: "No",
        InternetService: document.getElementById("churnInternet").value,
        OnlineSecurity: "No",
        OnlineBackup: "No",
        DeviceProtection: "No",
        TechSupport: "No",
        StreamingTV: "Yes",
        StreamingMovies: "Yes",
        Contract: document.getElementById("churnContract").value,
        PaperlessBilling: "Yes",
        PaymentMethod: "Electronic check",
        MonthlyCharges: parseFloat(document.getElementById("churnMonthlyCharges").value),
        TotalCharges: parseFloat(document.getElementById("churnMonthlyCharges").value) *
                      parseInt(document.getElementById("churnTenure").value),
    };

    const res = await fetch(`${API_URL}/churn/predecir`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${token}`,
        },
        body: JSON.stringify(datosCliente),
    });

    const data = await res.json();
    const caja = document.getElementById("resultadoChurn");
    const alerta = document.getElementById("alertaChurn");

    caja.classList.remove("d-none");

    if (!res.ok) {
        alerta.className = "alert alert-danger";
        alerta.textContent = data.detail || "Error al predecir";
        return;
    }

    const colorNivel = { Alto: "danger", Medio: "warning", Bajo: "success" }[data.nivel_riesgo];
    alerta.className = `alert alert-${colorNivel}`;
    alerta.innerHTML = `
        <strong>Prediccion:</strong> ${data.churn_predicho === "Si" ? "Va a cancelar" : "No va a cancelar"}<br>
        <strong>Probabilidad:</strong> ${(data.probabilidad_churn * 100).toFixed(1)}%<br>
        <strong>Nivel de riesgo:</strong> ${data.nivel_riesgo}
    `;
}