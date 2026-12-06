# ScriptHub Languages

Repositorio oficial de idiomas para ScriptHub.

## Idiomas configurados

- `es`: Español — catálogo fuente en español.
- `en`: English — catálogo de referencia en inglés.
- `it`: Italiano — traducción incorporada; revisión lingüística en curso.
- `de`: Deutsch — traducción incorporada; revisión lingüística en curso.
- `es-ES`: Español de España — adaptación incorporada; revisión lingüística en curso.
- `fr`: Français — traducción incorporada; revisión lingüística en curso.
- `pt-BR`: Português do Brasil — traducción incorporada; revisión lingüística en curso.
- `pt-PT`: Português de Portugal — traducción incorporada; revisión lingüística en curso.

Los catálogos conservan las secciones `exact`, `prefix` y `pattern`. Las claves corresponden a los textos originales en español. Se mantienen sin traducir los identificadores técnicos, nombres propios y etiquetas cuyo uso es común en la interfaz.

La revisión lingüística se realiza por separado de la validación estructural. Que un catálogo pase la validación JSON no significa que la traducción esté certificada por hablantes nativos.

## URL para ScriptHub

Usa esta URL como base del catálogo de idiomas:

`https://raw.githubusercontent.com/dorcelyfernando9-byte/ScriptHub-Languages/main/lang`

El índice está en `lang/index.json` y cada catálogo en `lang/<código>.json`.

## Validación

Ejecuta `python scripts/validate_locales.py` para comprobar que todos los catálogos contienen las mismas claves y valores de texto válidos.
