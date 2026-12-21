# ADR 0003: Gráfico paso a paso en SVG propio y editor con textarea + Pyodide

- Fecha: 2026-12-21
- Estado: aceptada (reemplaza la idea inicial de usar Plotly y CodeMirror)

## Contexto
La fase 1 necesitaba un gráfico paso a paso y un editor ejecutable. El plan inicial proponía Plotly
(~1 MB) y CodeMirror (~150 KB).

## Decisión
- **Gráfico**: componente `<explorador-iteraciones>` (~200 líneas, SVG, sin dependencias).
  Python genera una **traza genérica** (`python/matg/trazas.py`) con marcas por paso
  (`intervalo`, `linea_v`, `punto`, `curva`). El componente solo dibuja: agregar un método nuevo
  **no requiere JavaScript**, solo una función en `trazas.py`.
- **Editor**: `<editor-python>` con un `<textarea>` nativo (Tab inserta espacios; Esc + Tab sale)
  y Pyodide en un Web Worker cargado al pulsar «Ejecutar». «Detener» termina el worker.
- **Inserción automática**: `src/lib/remark-leccion.mjs` agrega el gráfico, el código y el editor
  al final de las secciones 4, 7 y 8 a partir del campo `codigo`. El contenido sigue siendo Markdown puro.
- Accesibilidad según Modern Web Guidance: `<figure>` + `<figcaption>`, SVG con `role="img"` y `<title>`,
  tabla de datos como alternativa (visible sin JavaScript), `<input type="range">` nativo con
  `aria-valuetext`, una región `aria-live="polite"` para la explicación, `<progress>` al cargar.

## Medido (2026-12-21, build de producción, Edge headless + Playwright)
Celular simulado = 390 px, red "4G lenta" (1,6 Mbps, 150 ms) y CPU 4× más lenta (perfil móvil de Lighthouse).

| | Escritorio | Celular lento | Umbral "bueno" de Google |
|---|---|---|---|
| LCP | 0,7 s | 1,0 s | ≤ 2,5 s |
| CLS | 0 | 0,047 (fuentes de KaTeX) | ≤ 0,1 |
| Peso de la página | 127 KB | 127 KB | |
| JS propio | ~6 KB (+0,7 KB worker) | | |
| Ver la salida del ejemplo | inmediato (precalculada) | inmediato | |
| 1.ª ejecución tocando antes el editor (+15 s de lectura) | 0,3 s | 23,6 s | |
| 1.ª ejecución sin precarga (descarga ~6 MB) | 8,9 s | 42,6 s | |
| Ejecuciones siguientes | 0,1 s | 0,3 s | |
| Usar SymPy (descarga extra ~4,3 MB) | 6,6 s | 35,3 s | |

Mitigaciones aplicadas tras medir:
- **Salida precalculada**: `python -m matg.trazas` ejecuta cada ejemplo y guarda su salida en
  `web/src/data/salidas/`; el editor la muestra desde el inicio (pytest verifica que esté al día).
- **Precarga por intención**: Pyodide empieza a descargarse al enfocar el editor, no al cargar la página.
- **Espacio reservado** para el gráfico (`aspect-ratio`) para que la página no salte al dibujarlo.
- Si la descarga de Pyodide falla, el worker permite reintentar.

Recomendación: en lecciones con SymPy, apoyarse en la salida precalculada; ejecutar SymPy en un
celular con red lenta tarda más de 30 s la primera vez.

## Consecuencias
- Si un día hace falta zoom, ejes logarítmicos o 3D, se reevalúa una librería solo para esa lección.
- Si los estudiantes piden autocompletado o resaltado al escribir, se reevalúa CodeMirror.
- Las trazas se versionan en `web/src/data/trazas/`; pytest falla si están desactualizadas
  (`python -m matg.trazas` las regenera).
