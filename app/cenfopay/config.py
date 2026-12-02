"""Configuración de CenfoPay.

LÍNEA BASE VULNERABLE — aplicación ficticia, solo para el curso CIB-665
(Automatización y DevSecOps, Universidad Cenfotec). No la despliegues fuera
de tu laboratorio local.
"""
import os

# VULN (CWE-798): secreto embebido en el código fuente.
SECRET_KEY = "${REDACTED}"

# VULN (CWE-798): token de integración embebido (se detecta en el semana 4).
TOKEN_TIPO_CAMBIO = "${REDACTED}"


def cargar():
    """Lee la configuración desde variables de entorno (con valores por defecto)."""
    return {
        "DB_ENGINE": os.getenv("DB_ENGINE", "sqlite"),
        "DB_HOST": os.getenv("DB_HOST", "localhost"),
        "DB_PORT": int(os.getenv("DB_PORT", "5432")),
        "DB_NAME": os.getenv("DB_NAME", "cenfopay"),
        "DB_USER": os.getenv("DB_USER", "cenfopay_app"),
        # VULN (CWE-798): contraseña por defecto embebida.
        "DB_PASSWORD": os.getenv("DB_PASSWORD", "${REDACTED}"),
        # Falso positivo revisado (Bandit B108): SQLite solo se usa en pruebas locales;
        # en el contenedor DB_ENGINE=postgres y esta ruta nunca se abre.
        "SQLITE_PATH": os.getenv("SQLITE_PATH", "/tmp/cenfopay.db"),  # nosec B108
        "REPORTES_DIR": os.getenv(
            "REPORTES_DIR",
            os.path.join(os.path.dirname(__file__), "reportes_publicos"),
        ),
    }
