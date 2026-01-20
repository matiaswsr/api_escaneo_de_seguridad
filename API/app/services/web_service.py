import requests
from typing import Dict, Any
from app.utils.logger import get_logger, log_event

logger = get_logger("web_service")

def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio web scan", {"target": target})

    result = {
        "servidor_web": "Sin Datos",
        "cabeceras_http": {},
        "cookies_inseguras": [],
        "archivos_expuestos": [],
    }

    try:
        resp = requests.get(target, timeout=5)
        headers = dict(resp.headers)
        result["cabeceras_http"] = headers
        result["servidor_web"] = headers.get("Server", "Sin Datos")

        # Detectar cookies inseguras
        inseguras = []
        for cookie in resp.cookies:
            if not cookie.secure or not cookie.has_nonstandard_attr("HttpOnly"):
                inseguras.append(cookie.name)
        result["cookies_inseguras"] = inseguras or "Sin Datos"

        # Archivos comunes
        for path in ["/robots.txt", "/sitemap.xml"]:
            try:
                r = requests.get(target.rstrip("/") + path, timeout=3)
                if r.status_code == 200:
                    result["archivos_expuestos"].append(path)
            except:
                pass
    except Exception as e:
        log_event(logger, "error", "Error en web scan", {"error": str(e)})
    log_event(logger, "info", "Fin web scan", {"target": target, "result": result})
    return result