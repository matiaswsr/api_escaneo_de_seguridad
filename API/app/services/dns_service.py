import dns.resolver
from typing import Dict, Any
from app.utils.logger import get_logger, log_event

logger = get_logger("dns_service")

def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio dns scan", {"target": target})
    result = {"dns": {}}
    try:
        for rtype in ["A", "MX", "TXT", "CNAME"]:
            try:
                answers = dns.resolver.resolve(target, rtype)
                result["dns"][f"registro_{rtype}"] = [str(r) for r in answers]
            except:
                result["dns"][f"registro_{rtype}"] = None
    except Exception as e:
        log_event(logger, "error", "Error en dns scan", {"error": str(e)})
    return result