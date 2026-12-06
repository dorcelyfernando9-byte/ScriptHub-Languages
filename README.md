# ScriptHub Languages

Repositorio oficial de idiomas para ScriptHub.

## Idiomas configurados

- `es`: Español — catálogo traducido.
- `en`: English — catálogo fuente.
- `it`: Italiano — estructura lista; traducción pendiente.
- `de`: Deutsch — estructura lista; traducción pendiente.
- `es-ES`: Español de España — estructura lista; adaptación pendiente.
- `fr`: Français — estructura lista; traducción pendiente.
- `pt-BR`: Português do Brasil — estructura lista; traducción pendiente.
- `pt-PT`: Português de Portugal — estructura lista; traducción pendiente.

Los catálogos conservan las secciones `exact`, `prefix` y `pattern`. Las claves corresponden a los textos originales en español. Los idiomas marcados como pendientes usan temporalmente los valores ingleses; no deben considerarse traducciones terminadas.

## URL para ScriptHub

Usa esta URL como base del catálogo de idiomas:

`https://raw.githubusercontent.com/dorcelyfernando9-byte/ScriptHub-Languages/main/lang`

El índice está en `lang/index.json` y cada catálogo en `lang/<código>.json`.

## Validación

Ejecuta `python scripts/validate_locales.py` para comprobar que todos los catálogos contienen las mismas claves y valores de texto válidos.
