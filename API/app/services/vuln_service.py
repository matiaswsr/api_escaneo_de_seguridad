import requests
from typing import Dict, Any
from app.utils.logger import get_logger, log_event

logger = get_logger("vuln_service")

COMMON_PATHS = ["/admin", "/login", "/phpmyadmin"]

def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio vuln scan", {"target": target})
    result = {
        "directorios_expuestos": [],
        "vulnerabilidades_detectadas": [],    
    }
    for path in COMMON_PATHS:
        try:
            r = requests.get(target.rstrip("/") + path, timeout=3)
            if r.status_code in [200, 301, 302]:
                result["directorios_expuestos"].append(path)
        except:
            pass
    if not result["directorios_expuestos"]:
        result["directorios_expuestos"] = "Sin Datos"
    return result