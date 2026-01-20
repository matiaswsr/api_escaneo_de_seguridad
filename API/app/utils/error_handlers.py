from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

# Handler para error 400, Bad Request
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code = 400,
        content = {
            "error": "Solicitud inválida",
            "details": exc.errors(),
            "body": exc.body
        }
    )

# Handler para errores HTTP (incluye 404, Not Found)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return JSONResponse(
            status_code = 404,
            content = {
                "error": "Ruta no encontrada",
                "path": str(request.url),
            }
        )
    return JSONResponse(
        status_code = exc.status_code,
        content = {
            "error": exc.detail,
            "path": str(request.url),
        }
    )

# Handler para error interno, 500 Internal Server Error
async def internal_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code = 500,
        content = {
            "error": "Error interno del servidor",
            "details": str(exc),
            "path": str(request.url),
        }
    )   