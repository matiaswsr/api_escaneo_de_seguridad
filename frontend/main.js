const scanBtn = document.querySelector("#scanBtn");
const targetInput = document.querySelector("#targetInput");
const resultsDiv = document.querySelector("#results");

function showInitialMessage() {
    resultsDiv.innerHTML = `
    <div class="p-4 bg-gray-800 rounded col-span-2 text-center text-indigo-400">
      Ingrese una IP o URL y presione "Escanear"
    </div>
  `;
}

// Skeleton loader
function showSkeleton() {
    resultsDiv.innerHTML = `
    <div class="col-span-2 text-center text-green-400 mb-4">
      🔍 Escaneando el objetivo... por favor espere
    </div>
    <div class="skeleton h-40"></div>
    <div class="skeleton h-40"></div>
    <div class="skeleton h-40"></div>
    <div class="skeleton h-40"></div>
  `;
}

function renderResults(data) {
    resultsDiv.innerHTML = `
    <!-- Network -->
    <div class="p-4 bg-gray-800 rounded card-hover">
      <h2 class="text-indigo-500 font-bold mb-2">🌐 Network</h2>
      <p><span class="text-indigo-400 font-semibold">Puertos abiertos:</span> <span class="text-green-300">${JSON.stringify(data.network?.puertos_abiertos || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Protocolos:</span> <span class="text-green-300">${JSON.stringify(data.network?.protocolos || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Sistema operativo:</span> <span class="text-green-300">${data.network?.sistema_operativo || "sin datos"}</span></p>
    </div>

    <!-- Web -->
    <div class="p-4 bg-gray-800 rounded card-hover">
      <h2 class="text-indigo-500 font-bold mb-2">🕸️ Web</h2>
      <p><span class="text-indigo-400 font-semibold">Servidor web:</span> <span class="text-green-300">${data.web?.servidor_web || "sin datos"}</span></p>
      <p><span class="text-indigo-400 font-semibold">Cabeceras HTTP:</span> <span class="text-green-300 card-content">${JSON.stringify(data.web?.cabeceras_http || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Cookies inseguras:</span> <span class="text-green-300">${JSON.stringify(data.web?.cookies_inseguras || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Archivos expuestos:</span> <span class="text-green-300">${JSON.stringify(data.web?.archivos_expuestos || "sin datos")}</span></p>
    </div>

    <!-- SSL -->
    <div class="p-4 bg-gray-800 rounded card-hover">
      <h2 class="text-indigo-500 font-bold mb-2">🔒 SSL</h2>
      <p><span class="text-indigo-400 font-semibold">Certificado válido:</span> <span class="text-green-300">${data.ssl?.certificado_ssl?.valido ? "Sí" : "No"}</span></p>
      <p><span class="text-indigo-400 font-semibold">Expira:</span> <span class="text-green-300">${data.ssl?.certificado_ssl?.expira || "sin datos"}</span></p>
      <p><span class="text-indigo-400 font-semibold">Algoritmo:</span> <span class="text-green-300">${data.ssl?.certificado_ssl?.algoritmo || "sin datos"}</span></p>
    </div>

    <!-- DNS -->
    <div class="p-4 bg-gray-800 rounded card-hover">
      <h2 class="text-indigo-500 font-bold mb-2">📡 DNS</h2>
      <p><span class="text-indigo-400 font-semibold">Registro A:</span> <span class="text-green-300">${JSON.stringify(data.dns?.registro_A || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Registro MX:</span> <span class="text-green-300">${JSON.stringify(data.dns?.registro_MX || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Registro TXT:</span> <span class="text-green-300">${JSON.stringify(data.dns?.registro_TXT || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Registro CNAME:</span> <span class="text-green-300">${JSON.stringify(data.dns?.registro_CNAME || "sin datos")}</span></p>
    </div>

    <!-- Vulnerabilidades -->
    <div class="p-4 bg-gray-800 rounded col-span-2 card-hover">
      <h2 class="text-indigo-500 font-bold mb-2">⚠️ Vulnerabilidades</h2>
      <p><span class="text-indigo-400 font-semibold">Directorios expuestos:</span> <span class="text-green-300">${JSON.stringify(data.vuln?.directorios_expuestos || "sin datos")}</span></p>
      <p><span class="text-indigo-400 font-semibold">Vulnerabilidades detectadas:</span> <span class="text-green-300">${JSON.stringify(data.vuln?.vulnerabilidades_detectadas || "sin datos")}</span></p>
    </div>
  `;
}

async function scanTarget() {
    const target = targetInput.value.trim();
    if (!target) {
        $.notify("Debe ingresar una IP o URL válida", "error");
        return;
    }
    showSkeleton();
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 30000);
    try {
        const response = await fetch("http://192.168.1.2:8001/api/scan", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ target }),
            signal: controller.signal
        });

        clearTimeout(timeoutId);

        if (!response.ok) {
            $.notify("Error en la API: " + response.statusText, "error");
            showInitialMessage();
            return;
        }

        const data = await response.json();
        renderResults(data);
        $.notify("✅ Escaneo completado correctamente", "success");
        targetInput.value = "";
    } catch (error) {
        clearTimeout(timeoutId);
        if (error.name === "AbortError") {
            $.notify("Tiempo de espera agotado", "error");
        } else {
            $.notify("Error de conexión: " + error.message, "error");
        }
        showInitialMessage();
    }
}
scanBtn.addEventListener("click", scanTarget);
showInitialMessage();
