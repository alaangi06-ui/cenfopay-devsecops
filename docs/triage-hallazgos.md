# Registro de triage de hallazgos · CenfoPay

> Una fila por hallazgo revisado. La **huella** es la columna `huella` de
> `reportes/hallazgos-normalizados.csv` (la genera `tools/security_gate.py`).
> Decisión: **VP** verdadero positivo · **FP** falso positivo · **RA** riesgo aceptado (con excepción y vencimiento).

| # | Huella | Herramienta | Regla / CVE | Ubicación | Severidad | Decisión | Justificación (contexto, explotabilidad, evidencia) | Acción | Responsable | Fecha |
|---|--------|-------------|-------------|-----------|-----------|----------|------------------------------------------------------|--------|-------------|-------|
| 1 |        |             |             |           |           |          |                                                      |        |             |       |
| 2 |        |             |             |           |           |          |                                                      |        |             |       |
| 3 |        |             |             |           |           |          |                                                      |        |             |       |

## Criterios de decisión usados
- **FP**: la regla dispara pero el flujo de datos no es explotable en este contexto (explica por qué).
- **RA**: es real, pero se acepta temporalmente: existe un control compensatorio y una fecha de vencimiento.
- Todo FP o RA se refleja en el código (`# nosemgrep: <regla>` / `# nosec <id>`) **o** en
  `security/politica-umbrales.yml > excepciones`, nunca solo en este documento.
| Herramienta | Regla / ID | Ubicación | Decisión | Justificación |
|---|---|---|---|---|
| Semgrep | subprocess-shell-true | app/cenfopay/__init__.py | Falla real | Se usaba `shell=True` con datos del usuario; se eliminó el uso de shell y se validó la entrada. |
| Semgrep | avoid-pyyaml-load | app/cenfopay/__init__.py | Falla real | `yaml.unsafe_load` permitía deserializar objetos Python; se reemplazó por `yaml.safe_load`. |
| Semgrep | useless-inner-function | app/cenfopay/__init__.py | Falsa alarma | Flask registra esas funciones internas como rutas; la regla no reconoce ese patrón. |
| Bandit | B108 | app/cenfopay/config.py | Falsa alarma | La ruta temporal solo se utiliza en pruebas. |
| Bandit | B324 | app/cenfopay/auth.py | Riesgo aceptado temporal | MD5 se mantiene solo para reconocer contraseñas antiguas y migrarlas a un hash robusto. |