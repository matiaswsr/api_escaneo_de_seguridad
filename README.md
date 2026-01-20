# 🔐 API de Seguridad Educativa

## 📌 Descripción
La **API de Seguridad Educativa** es un proyecto desarrollado con **FastAPI** cuyo objetivo es analizar una **URL o dirección IP** y devolver información relevante sobre su estado de seguridad.

Este proyecto tiene fines **educativos y profesionales**, demostrando cómo:
- Construir una **API modular**
- Integrar distintos **campos de la ciberseguridad**
- Analizar riesgos reales en redes, aplicaciones y servicios

---

## 🎯 Objetivo del Proyecto
Desarrollar una API que permita:
- Identificar **puertos abiertos** y **protocolos**
- Estimar el **sistema operativo**
- Detectar **servidores web**
- Analizar **certificados SSL/TLS**
- Revisar **cabeceras HTTP** y **cookies inseguras**
- Consultar **registros DNS**
- Detectar **directorios y archivos expuestos**

Todo el análisis se devuelve en un **JSON estructurado**, validado y fácil de consumir.

---

## 🗂️ Estructura del Proyecto

<img width="443" height="125" alt="estructura" src="https://github.com/user-attachments/assets/88b1e50d-7099-440e-bb64-228b787c2a71" />

---

## 🌐 Módulo `network_service`

Este módulo se encarga de:
- 🔍 Detección de **puertos abiertos**
- 📡 Identificación de **protocolos**
- 🖥️ Estimación del **sistema operativo**

### 🐧 Implementación en Linux (python-nmap)
En Linux, se utiliza la librería **python-nmap**, que permite parsear resultados directamente.

Notas importantes:
* Para detección de SO (-O), se recomienda ejecutar con sudo
* Alternativamente, se pueden asignar permisos con setcap

### 🍎 Implementación en macOS (subprocess)
En macOS, python-nmap puede ser inestable, por lo que se invoca Nmap directamente usando subprocess.

Notas importantes:
* Ejecutar la API con sudo
* Servidores públicos suelen bloquear escaneos (esta API no esta enfocada a escanear servidores públicos, sino locales)
* El objetivo es uso educativo, preferentemente en redes locales

## 📄 Ejemplo de Respuesta JSON

<img width="397" height="478" alt="json" src="https://github.com/user-attachments/assets/364617da-c600-4811-bd40-46775f067d2b" />

---

## 🛡️ Importancia de Desarrollar APIs Seguras

### Las APIs son el corazón de la comunicación entre aplicaciones modernas:
- 🏦 Sistemas bancarios
- 🌐 Redes sociales
- ☁️ Servicios en la nube

Sin embargo, también son uno de los vectores de ataque más frecuentes.

Una API insegura puede:
- Exponer datos sensibles
- Permitir accesos no autorizados
- Servir como punto de entrada para ataques complejos

### La seguridad en APIs no es opcional, es crítica.

---

## 🔗 Integración con los Campos de la Ciberseguridad

Esta API refleja cómo los distintos dominios de la ciberseguridad trabajan juntos:

### 🌐 Network Security
- Escaneo de puertos y protocolos (network_service)
- Identificación de servicios expuestos

### 🌍 Web Security
- Análisis de cabeceras HTTP y cookies inseguras (web_service)
- Evaluación de HTTPS, HSTS y buenas prácticas

### 🔑 Cryptography & SSL/TLS
- Validación de certificados (ssl_service)
- Verificación de cifrado y vigencia

### 📡 DNS & Infrastructure Security
- Consulta de registros DNS (dns_service)
- Detección de configuraciones débiles

### 🧨 Application Security
- Detección de archivos y directorios expuestos (vuln_service)
- Identificación de posibles puntos de entrada

### 📊 Security Monitoring
- Logging y manejo de errores (logger.py, error_handlers.py)
- Auditoría y respuesta ante incidentes

---

### 🧩 Valor del Análisis Integrado

Al unificar todos los módulos en un solo endpoint (/scan), la API se convierte en una herramienta de auditoría educativa que:

 ✅ Enseña arquitectura modular
 ✅ Demuestra la interdependencia de los dominios de seguridad
 ✅ Refuerza que la seguridad es un ecosistema completo, no un componente aislado

📌 La seguridad debe estar presente en todas las capas: red, aplicación, infraestructura y criptografía.

---

## 📚 Nota Final

Este proyecto está orientado a aprendizaje, práctica y demostración profesional.
No está diseñado para escanear infraestructuras sin autorización.

### Usar siempre de forma ética y responsable.



<img width="1278" height="337" alt="0" src="https://github.com/user-attachments/assets/f57cb25f-414b-4d95-93e4-84e2eacfedbb" />

![1](https://github.com/user-attachments/assets/9d580bc6-8b29-41b2-b300-3d4a395d22fc)

![2](https://github.com/user-attachments/assets/eacf8325-4757-4697-8e14-e4c6869af624)

<img width="1285" height="826" alt="3" src="https://github.com/user-attachments/assets/bd007f71-2ce6-4bdb-94e6-a78c776baff3" />

<img width="1332" height="661" alt="4" src="https://github.com/user-attachments/assets/f1547359-2321-4429-8e0e-79701c0d938f" />

