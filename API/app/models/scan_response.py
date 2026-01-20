from pydantic import BaseModel
from typing import List, Dict, Optional, Any

class SSLInfo(BaseModel):
    valido: Optional[bool] = None
    expira: Optional[str] = None
    algoritmo: Optional[str] = None

class DNSInfo(BaseModel):
    registro_A: Optional[List[str]] = None
    registro_MX: Optional[List[str]] = None
    registro_TXT: Optional[List[str]] = None
    registro_CNAME: Optional[List[str]] = None
    ptr: Optional[str] = None
    asn: Optional[str] = None
    proveedor: Optional[str] = None
    geolocalizacion: Optional[str] = None

class ScanResponse(BaseModel):
    puertos_abiertos: Any = "Sin Datos"
    protocolos: Any = "Sin Datos"
    sistema_operativo: Any = "Sin Datos"
    servidor_web: Any = "Sin Datos"
    certificado_ssl: Optional[SSLInfo] = None
    cabeceras_http: Optional[Dict[str, str]] = None
    cookies_inseguras: Any = "Sin Datos"
    dns: Optional[DNSInfo] = None
    archivos_expuestos: Optional[List[str]] = None
    directorios_expuestos: Any = "Sin Datos"
    vulnerabilidades_detectadas: Optional[List[str]] = None