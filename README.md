1. Contexto: en el presente repositorio se han analizado 8 repositorios, 3 de estos ya estaban cargados en el repositorio del módulo, los otros 5 repositorios son repositorios que cotentienen vulnerabilidades de manera intencionada para desarrollar esta actividad.  Con estos 8 repositorios se ejecutaron distintos tipos de procesos para poder generar los SBOMS de cada repositorio, detectar vulnerabilidades y posteriormente analizar estas vulnerabilidades para ofrecer posibles soluciones. 

2. Vulnerabilidades:  
- Dependencias: 5 repositorios con vulnerabilidades detectadas por Grype, principalmente de severidad `low`.
- Código fuente: 3 repositorios con warnings de CodeQL señalando riesgos de XSS, request forgery, sanitización incompleta y prácticas inseguras de archivos temporales.
- CI/CD: 3 repositorios con workflows y acciones de GitHub detectados en el SBOM, incluyendo usos de actions externas y workflows propios.
- Sin hallazgos relevantes: `brokencrystals-demo`, `juice-shop` y `lum1104-understand-anything` mostraron resultados limpios en los análisis automatizados disponibles.

3. Clasificacion según vector de ataque: 

- **Dependencias y código fuente**
  - `claude-code-action`: vulnerabilidades SCA en `undici`; CodeQL advierte sobre XSS, sanitización y archivos temporales.
  - `dvws-node`: 75 vulnerabilidades `low` en dependencias npm frecuentes.
  - `genai-code-review`: 3 vulnerabilidades `low` en `requests`; CodeQL advierte sobre calidad de tests y asserts.
  - `opencode`: 2 vulnerabilidades `low` en GitHub Actions; CodeQL advierte sobre request forgery, sanitización y command injection.
  - `vulnerable-rest-api`: 136 vulnerabilidades `low` en dependencias de backend (por ejemplo `ip`, `mongoose`, `webpack-dev-middleware`, `rollup`).

- **Pipelines de CI/CD**
  - `claude-code-action`: workflows propios y uso de `actions/checkout`, `oven-sh/setup-bun`, `anthropics/claude-code-action`, entre otros.
  - `genai-code-review`: workflow propio `genai_code_review.yml` y uso de action `cirolini/genai-code-review@v2`.
  - `opencode`: múltiples workflows (`deploy`, `test`, `publish`, `review`, etc.) y acciones de terceros con permiso amplio.

- **Humanos**
  - `claude-code-action`: code warnings indican falta de sanitización de entrada, riesgos de inyección y manejo inseguro de archivos temporales.
  - `genai-code-review`: tests con imports no usados y aserciones imprecisas reflejan prácticas de mantenimiento débiles.
  - `opencode`: CodeQL señala request URLs basadas en entrada de usuario y construcciones de comandos dependientes de datos externos.

4. Analisis Ciclo Conozco → Verifico → Evidencio → Decido y Actúo

- **Conozco**: los principales hallazgos ya están resumidos en `data/results/summaries/` y en `evidence/`.
  - `claude-code-action`: 5 vulnerabilidades de dependencia + 16 issues CodeQL.
  - `dvws-node`: 75 vulnerabilidades de dependencia.
  - `genai-code-review`: 3 vulnerabilidades de dependencia + 4 issues CodeQL.
  - `opencode`: 2 vulnerabilidades de dependencia + 218 issues CodeQL.
  - `vulnerable-rest-api`: 136 vulnerabilidades de dependencia.

- **Verifico**: comprobar los archivos de evidencia y reproducir los análisis.
  - Dependencias: se revisa `*-grype.json` y `*-sbom.json`.
  - Código: se revisa `*-codeql.json` y los snippets en `evidence/<repo>/codeql-issues.md`.
  - CI/CD: se revisa `evidence/<repo>/sbom-workflows.md` y los archivos en `data/repos/<repo>/.github/workflows/`.

- **Evidencio**: usar los archivos generados.
  - Datos originales: `data/results/*-grype.json`, `data/results/*-codeql.json`, `data/results/*-sbom.json`.
  - Extractos preparados: `evidence/<repo>/grype-vulnerabilities.md`, `evidence/<repo>/codeql-issues.md`, `evidence/<repo>/sbom-workflows.md`.
  - Resúmenes: `data/results/summaries/summary.md` y `data/results/summaries/<repo>-summary.md`.

- **Decido y Actúo**: aplicar mitigaciones basadas en evidencia.
  - Actualizar dependencias vulnerables y revisar transitive dependencies.
  - Asegurar CI/CD: fijar versiones de acciones, limitar permisos y auditar workflows.
  - Mejorar prácticas humanas: validar entradas, usar sanitización robusta, refactorizar tests y revisar comandos con datos de usuario.

5. Priorización de vulnerabilidades

La priorizacion de vulnerabilidades es la siguiente, este orden se basa en el riesgo que presenta cada tipo de vulnerabilidad para los proyectos en los que se detecta. Tal como se vió en clases las vulnerabilidades de libererías son criticas debido a que exponen de mayor manera nuestros respositorios o aplicaciones. 

1. **`dvws-node`**: muchas vulnerabilidades de dependencia en paquete npm antiguo.
2. **`claude-code-action`**: vulnerabilidades de dependencia + riesgos de código y workflows.
3. **`vulnerable-rest-api`**: mayor número de vulnerabilidades de dependencia y paquetes expuestos en runtime.
4. **`opencode`**: alto volumen de issues de código y uso intenso de workflows/acciones.
5. **`genai-code-review`**: vulnerabilidades en `requests` y problemas de pruebas.
6. **`lum1104-understand-anything`, `juice-shop`, `brokencrystals-demo`**: baja prioridad, sin hallazgos automatizados importantes.

6. Acciones propuestas.

- Dependencias:
  - actualizar `mongoose`, `ip`, `axios`, `webpack-dev-middleware`, `rollup`, `vite`, `undici`, `requests` cuando sea viable.
  - usar pinning y revisión de versiones para bibliotecas de producción.
  - incorporar escaneo SCA recurrente en CI.

- CI/CD:
  - fijar versiones de GitHub Actions (`@v4`, `@v3`, etc.) y evitar `@latest`.
  - reducir permisos de workflows, revisar `actions/checkout`, `actions/upload-artifact`, acceso a secrets y ejecuciones de terceros.
  - auditar `.github/workflows/` para detectar acciones innecesarias o riesgosas.

- Humanos:
  - adoptar listas de verificación de revisión de dependencias y seguridad de código.
  - capacitar al equipo en sanitización, validación de URLs y manejo seguro de archivos temporales.
  - exigir código claro en tests y evitar imports no usados.


7. Evidencia utilizada

Toda la data utilizada para determinar las vulnerabilidades y proponer soluciones antes mencionadas se encuentran en los siguientes directorios:  

- `data/results/summaries/summary.md`
- `data/results/summaries/<repo>-summary.md`
- `data/results/*-grype.json`
- `data/results/*-codeql.json`
- `data/results/*-sbom.json`
- `evidence/<repo>/sbom-workflows.md`
- `evidence/<repo>/grype-vulnerabilities.md`
- `evidence/<repo>/codeql-issues.md`

8. Conclusiones

El uso de SBOMS y las herramientas utilizadas en esta actividad permiten tener un catastro tanto de las dependencias como de las vulnerabilidades presentes en los repositorios, esto facilita de gran manera el conocimiento de los componentes de un proyecto así como las brechas de seguridad que pueda tener el proyecto, respecto al análisis realizado, este muestra que la mayor exposición está en dependencias de backend y en prácticas de código inseguras de tres repositorios clave. La propuesta de mitigación combina actualizaciones de dependencias, endurecimiento de CI/CD y mejoras humanas en revisión y testing. Con esta evidencia, el equipo puede priorizar primero los repositorios con mayor cantidad de vulnerabilidades y luego incorporar controles preventivos en pipelines y prácticas de desarrollo.



