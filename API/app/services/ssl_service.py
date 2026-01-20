import ssl, socket
from typing import Dict, Any
from app.utils.logger import get_logger, log_event
from cryptography import x509
from cryptography.hazmat.backends import default_backend

logger = get_logger("ssl_service")

def scan(target: str) -> Dict[str, Any]:
    log_event(logger, "info", "Inicio ssl scan", {"target": target})
    result = {
        "certificado_ssl": {
            "valido": None,
            "expira": None,
            "algoritmo": None
        }
    }
    try:
        hostname = target.replace("http://", "").replace("https://", "").split("/")[0]
        ctx = ssl.create_default_context()
        with socket.create_connection((hostname, 443), timeout=5) as sock:
            with ctx.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert_bin = ssock.getpeercert(True)
                cert = x509.load_der_x509_certificate(cert_bin, default_backend())
                result["certificado_ssl"]["valido"] = True
                result["certificado_ssl"]["expira"] = cert.not_valid_after.isoformat()
                result["certificado_ssl"]["algoritmo"] = cert.signature_hash_algorithm.name
    except Exception as e:
        log_event(logger, "error", "Error en ssl scan", {"error": str(e)})
        result["certificado_ssl"]["valido"] = False
    return result
