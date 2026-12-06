# ScriptHub Languages

Repositorio oficial de idiomas para ScriptHub.

## Idiomas configurados

- `es`: Español — catálogo traducido.
- `en`: English — catálogo fuente.
- `it`: Italiano — estructura lista; traducción pendiente.
- `de`: Deutsch — estructura lista; traducción pendiente.
- `es-ES`: Español de España — adaptación incorporada.
- `fr`: Français — traducción incorporada.
- `pt-BR`: Português do Brasil — traducción incorporada.
- `pt-PT`: Português de Portugal — tradução incorporada.

Los catálogos conservan las secciones `exact`, `prefix` y `pattern`. Las claves corresponden a los textos originales en español. Se mantienen sin traducir los identificadores técnicos, nombres propios y algunas etiquetas compartidas. Italiano y alemán siguen pendientes de revisión y finalización.

## URL para ScriptHub

Usa esta URL como base del catálogo de idiomas:

`https://raw.githubusercontent.com/dorcelyfernando9-byte/ScriptHub-Languages/main/lang`

El índice está en `lang/index.json` y cada catálogo en `lang/<código>.json`.

## Validación

Ejecuta `python scripts/validate_locales.py` para comprobar que todos los catálogos contienen las mismas claves y valores de texto válidos.
