from typing import Dict, Any
from app.utils.logger import get_logger, log_event
import nmap
import subprocess

logger = get_logger("network_service")

# Utilizando subprocess (MAC OS)
def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio network scan", {"target": target})

    result = {
        "puertos_abiertos": "Sin Datos",
        "protocolos": "Sin Datos",
        "Sistema Operativo": "Sin Datos",
    }
    try:
        cmd = ["nmap", "-sV", "-O", "-Pn", "--top-ports", "100", target]
        output = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
        puertos = []
        protocolos = []
        sistema = "Sin Datos"

        for line in output.splitlines():
            if "/tcp" in line or "/upd" in line:
                parts = line.split()
                if len(parts) >= 2:
                    port_proto = parts[0]
                    puertos.append(port_proto)
                    proto = port_proto.split("/")[1]
                    if proto not in protocolos:
                        protocolos.append(proto)
            if "Running" in line:
                sistema = line.replace("Running", "").strip()
        result = {
            "puertos_abiertos": puertos or "Sin Datos",
            "protocolos": protocolos or "Sin Datos",
            "Sistema Operativo": sistema
        }
    except Exception as e:
        log_event(logger, "error", "Error en network scan", {"error": str(e)})
    log_event(logger, "info", "Fin network scan", {"target": target, "result": result})
    return result
    

# Utilizando nmap (Linux), requiere permisos de sudo
"""
def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio network scan", {"target": target})
    nm = nmap.PortScanner()
    try:
        nm.scan(target, arguments="-sV -O -Pn -p 1-1024") # escanea los primeros 1024 puertos
        puertos = []
        protocolos = []
        sistema = "Sin Datos"

        if target in nm.all_hosts():
            for proto in nm[target].all_protocols():
                protocolos.append(proto)
                lport = nm[target][proto].keys()
                puertos.extend(lport)
            # Intento de fingerprint de S.O.
            if "osmatch" in nm[target]:
                sistema = nm[target]["osmatch"][0]["name"]
        result = {
            "puertos_abiertos": puertos or "Sin Datos",
            "protocolos": protocolos or "Sin Datos",
            "Sistema Operativo": sistema
        }
    except Exception as e:
        log_event(logger, "error", "Error en network scan", {"error": str(e)})
        result = {
            "puertos_abiertos": "Sin Datos",
            "protocolos": "Sin Datos",
            "Sistema Operativo": "Sin Datos",
        }
    log_event(logger, "info", "Fin network scan", {"target": target, "result": result})
    return result
"""