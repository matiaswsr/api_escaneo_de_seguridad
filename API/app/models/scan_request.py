from pydantic import BaseModel, Field

class ScanRequest(BaseModel):
    target: str = Field(..., description = "URL o IP a escanear") # URL o IP