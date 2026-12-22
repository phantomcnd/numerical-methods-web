# Plan: sitio de Métodos Numéricos (versión mejorada)

Referencia original: https://blog.espol.edu.ec/algoritmos101/mnumericos/ (WordPress 6.8).
Material descargado en `referencia_espol/` (`matg1052.py`, `indice_unidades.txt`).

## 1. Decisión de tecnología

Comparación hecha entre Claude y Codex, cada uno por separado (2026-12-21). Los dos llegaron al mismo resultado.

| Puesto | Stack | Veredicto |
|---|---|---|
| 1 | **Astro + Starlight + Pyodide** | **Elegido.** Menú, búsqueda (Pagefind), modo oscuro y MDX con componentes interactivos. Solo carga JS donde hace falta. |
| 2 | Quarto + JupyterLite | Alternativa si se quiere generar también PDF y libro desde `.qmd`. Es más difícil meter componentes interactivos propios. |
| 3 | Jupyter Book 2 / MyST | Conviene si el curso gira alrededor de notebooks. |
| - | MkDocs Material | Fácil, pero según Codex tiene fin de vida anunciado (por confirmar). No se recomienda para un proyecto nuevo. |
| - | **Rust** (mdBook, Zola, Leptos) | No conviene para el sitio. El curso enseña Python, así que el código que el estudiante lee y ejecuta debe ser Python. Rust→WASM queda solo para un cuello de botella medido, como una EDP grande. |

## 2. Arquitectura

```
metodos-numericos/
├── python/                      # FUENTE DE VERDAD del código
│   ├── matg/                    # librería (evolución de matg1052.py), una sola implementación por algoritmo
│   │   ├── raices.py  sistemas.py  interpolacion.py  integracion.py  edo.py  edp.py  regresion.py
│   ├── examples/                # guiones didácticos por lección (u02_biseccion.py, ...)
│   └── tests/                   # pytest: cada algoritmo y cada ejemplo con tolerancias
├── web/                         # sitio Astro + Starlight
│   ├── astro.config.mjs         # Starlight, remark-math + rehype-katex, Pagefind en español
│   ├── src/content/docs/
│   │   ├── index.mdx            # portada: tarjetas por unidad
│   │   ├── u01-introduccion/ ... u08-regresion/   # una lección .mdx por archivo
│   │   └── recursos/  acerca-de/
│   ├── src/components/
│   │   ├── PythonEditor.astro       # CodeMirror + consola + botones Ejecutar/Detener/Descargar
│   │   ├── IterationExplorer.astro  # tabla + gráfica Plotly + deslizador sincronizados
│   │   ├── LessonTabs.astro         # pestañas reales: Teoría·Ejercicio·Analítico·Algoritmo·Gráfica
│   │   ├── LazyVideo.astro          # YouTube carga al hacer clic
│   │   └── Referencia.astro         # cita al libro (Burden, Chapra...)
│   ├── src/workers/pyodide.worker.ts  # Pyodide bajo demanda, versiones fijadas
│   └── public/matg.zip              # librería descargable
├── scripts/
│   └── gen_trazas.py            # ejecuta examples/ → JSON con iteraciones y salidas estáticas
└── .github/workflows/deploy.yml # tests → generar trazas → build → Pagefind → GitHub Pages
```

### Principios clave
1. **El contenido se lee sin JavaScript.** Teoría, fórmulas (KaTeX al compilar), tablas y gráfica precalculada vienen en el HTML. Pyodide (~10 MB) se descarga solo cuando el estudiante pulsa «Ejecutar».
2. **El código vive en un solo lugar.** El mismo archivo `examples/*.py` se muestra en la lección, se ejecuta en el navegador, se descarga y se prueba en CI. Así no hay código copiado y desactualizado.
3. **Trazas en JSON.** Cada algoritmo devuelve sus iteraciones como datos. `IterationExplorer` dibuja con ellos la tabla, la gráfica y el deslizador, tanto con datos precalculados como con datos ejecutados en vivo.
4. **Pyodide en un Web Worker.** No congela la página, y «Detener» mata el worker para salir de bucles infinitos.

### Plantilla de lección (MDX)
```mdx
---
title: Método de la Bisección
unidad: 2
orden: 1
referencias: ["Burden 2.1 p36", "Chapra 5.2 p124"]
---
<LessonTabs>
  <Tab label="Teoría">  texto + $$|p_n-p| \le \frac{b-a}{2^n}$$  </Tab>
  <Tab label="Ejercicio"> ... </Tab>
  <Tab label="Analítico"> iteraciones paso a paso </Tab>
  <Tab label="Algoritmo"> <PythonEditor src="u02_biseccion.py" /> </Tab>
  <Tab label="Gráfica"> <IterationExplorer traza="u02_biseccion.json" /> </Tab>
</LessonTabs>
```

## 3. Mejoras frente al original

| WordPress ESPOL | Versión nueva |
|---|---|
| ~600 KB de HTML por página | ~50 KB y carga casi instantánea |
| Código estático para copiar | Se edita y se ejecuta en el navegador |
| GIF animados fijos | Gráfica interactiva iteración por iteración |
| Barra de pestañas repetida 8 veces | Pestañas reales + índice lateral |
| Unidad 8 escondida | Navegación completa y buscador |
| Librería en Dropbox, con TAREAS sin terminar | Librería en GitHub, terminada y con tests |
| Sin modo oscuro, poco amigable en móvil | Modo oscuro y diseño adaptable |

## 4. Plan por fases

**Fase 0 – Preparación ✅ (2026-12-21)**
- [x] Node 24, Python 3.12 y Git verificados; `git init` hecho
- [x] Astro 7 + Starlight 0.43 en `web/`, en español, con KaTeX (procesador `unified`)
- [x] Keystatic (modo local) con colecciones: lecciones, unidades, aplicaciones, referencias, glosario, sitio
- [x] Menú generado a partir del contenido; plantilla de 12 apartados; tema sobrio en `tema.css`
- [x] `python/` con `matg.raices`, ejemplo de bisección y pytest (5 pruebas)
- [x] CI (ruff, pytest, astro check, verificación de apartados, build) + publicación en Pages + Dependabot
- [ ] Crear el repositorio en GitHub, activar Pages y completar `site`/`base`
- [x] Panel Keystatic verificado en navegador headless: abre, guarda y conserva fórmulas; tablas resueltas (ADR 0002)

**Fase 1 – Piloto ✅ (2026-12-21)**
- [x] Trazas genéricas en `python/matg/trazas.py` (+ prueba de que las publicadas están al día)
- [x] `<explorador-iteraciones>` (SVG propio) y `<editor-python>` (Pyodide en Worker) — ADR 0003
- [x] Inserción automática desde el campo `codigo` (`remark-leccion.mjs`) — sin JSX en el contenido
- [x] **Bisección** completa, verificada en navegador headless: claro/oscuro, celular, teclado, ejecutar, error, detener
- [x] Lección de **EDP** (ecuación del calor, método explícito): demuestra que el gráfico genérico sirve
      para curvas que cambian en el tiempo, sin JavaScript nuevo (solo una curva de referencia y la leyenda)
- [x] Medido en celular simulado (4G lenta + CPU 4×): LCP 1,0 s, CLS 0,047; SymPy medido como caso pesado (ADR 0003)
- [x] Mitigaciones: salida precalculada de cada ejemplo, precarga de Python al tocar el editor, espacio reservado
- [x] `LessonTabs`: descartado; el índice lateral de Starlight ya permite saltar entre secciones

**Fase 2 – Migración por unidades (4–6 semanas)**
- [x] U2 Raíces → U3 Sistemas → U4 Interpolación → U5 Integración → U6 EDO → U7 EDP → U8 Regresión → U1 Intro → U0 Nivelación
- [x] **U2 Raíces completa (2026-12-21)**: bisección, falsa posición, punto fijo, Newton-Raphson y secante,
      todas sobre $x^3 + 4x^2 - 10$ para poder compararlas (10, 6, 4, 4 y 5 iteraciones con tolerancia 0.001)
- [x] **U3 Sistemas completa (2026-12-21)**: Gauss, Gauss-Jordan, LU, número de condición, Jacobi y
      Gauss-Seidel, todas sobre el mismo sistema 3×3 de solución (1, −2, 3); librería en `matg/sistemas.py`
- [x] **U4 Interpolación completa (2026-12-21)**: Vandermonde, diferencias divididas de Newton, Lagrange,
      trazador lineal, trazador cúbico natural e interpolación paramétrica, todas con los puntos
      (0, 1), (1, 3), (2, 3), (3, 7); librería en `matg/interpolacion.py`
- [x] **U5 Integración y derivación completa (2026-12-21)**: trapecio, Simpson 1/3, Simpson 3/8,
      cuadratura de Gauss, integrales dobles y diferenciación numérica, con la potencia de un panel
      solar P(t) = sen(πt/12); librería en `matg/integracion.py`
- [x] **U6 EDO completa (2026-12-21)**: Euler, Taylor de orden 2, Runge-Kutta 2 y 4, sistemas (modelo
      SIR) y segundo orden (suspensión), con un café que se enfría; librería en `matg/edo.py`
- [x] **U7 EDP completa (2026-12-21)**: calor explícito e implícito (Thomas), Laplace por Liebmann y
      como sistema, y onda (cuerda pulsada); librería en `matg/edp.py`
- [x] **U8 Regresión completa (2026-12-21)**: mínimos cuadrados con r², linealización (exponencial y
      potencia), regresión polinomial y regresión múltiple; librería en `matg/regresion.py`
- [x] **U1 Error y Taylor completa (2026-12-21)**: error absoluto, relativo y aproximado (criterio de
      parada), punto flotante, redondeo contra truncamiento y polinomio de Taylor; librería en
      `matg/errores.py`
- [x] **U0 Nivelación completa (2026-12-21)**: Python mínimo, NumPy mínimo, funciones y gráficas,
      derivada e integral intuitivas, matrices intuitivas y notación matemática; librería en
      `matg/nivelacion.py`. El editor ya no mezcla los avisos de descarga de paquetes con la salida
- [x] Cada lección con su ejemplo probado en CI (hecho para U0 a U8: ejemplo, traza, salida y pytest)
- [ ] Terminar las TAREAS pendientes de la librería (ceros en la diagonal, convergencia...)

**Fase 3 – Valor agregado (2 semanas)**
- [ ] Exploradores especiales: convergencia en raíces, residuo en sistemas, error según el paso h en EDO, estabilidad en EDP
- [ ] Página de comparación de métodos
- [ ] Banco de ejercicios por tema y año
- [ ] Revisión de accesibilidad (teclado, contraste) y modo oscuro — hecha para la identidad visual (ADR 0004); repetir al sumar componentes

## 5. Mantenibilidad y edición sin código (decidido 2026-12-21, Claude + Codex)

### 5.1 Editar sin tocar código: Keystatic
- **Keystatic** (integración oficial con Astro). Abre un panel de formularios en `localhost:4321/keystatic` que guarda los cambios directamente como archivos `.mdx`/`.yaml` en el repositorio. Sin base de datos y sin pagar nada.
- Flujo: `npm run dev` → editar en el panel → commit/push → GitHub Actions publica.
- El panel **no se publica** en GitHub Pages (el sitio es estático); solo existe en tu computadora. Si algún día se quiere editar desde el navegador en cualquier equipo, se activa el modo GitHub de Keystatic.
- Descartados: Decap (OAuth y widgets en JS), TinaCMS (necesita TinaCloud o un backend propio), Pages CMS (MDX en modo código), Sveltia (por verificar con MDX), Front Matter (solo VS Code).

### 5.2 Modelo de contenido (validado con Zod)
**Modelo híbrido** (ajuste de Claude a la propuesta de Codex, que ponía todo el texto en el frontmatter):
- **Frontmatter = datos cortos y estructurados**, editados como campos de formulario: `idea` (1 línea), `formula.latex`, `codigo` (ruta a `python/examples/*.py`), `traza` (JSON), y listas de IDs de `aplicaciones`, `ejercicios` y `referencias`.
- **Cuerpo MDX = las secciones narrativas** (problema, analogía, ejemplo a mano, cuándo falla, comparación, resumen). Keystatic crea cada lección nueva desde una **plantilla con los 12 encabezados ya puestos**, y CI verifica que estén todos.
- **Colecciones de datos separadas (YAML)**: `glosario/`, `aplicaciones/`, `ejercicios/`, `referencias/`. Cada entrada tiene un ID estable y se reutiliza en varias lecciones (por ejemplo, "git bisect" aparece en Bisección y en Búsqueda binaria).
- El orden de las lecciones se guarda en el campo `sidebar.order`, **no en el nombre del archivo**.

Por qué el híbrido: escribir párrafos largos con fórmulas y listas dentro de campos YAML es incómodo y propenso a errores. El cuerpo MDX con plantilla es más natural de editar, y el frontmatter mantiene validados los datos que el sitio necesita.

### 5.3 Diseño sobrio (anti "estilo IA")
- Se usa la estructura de Starlight; el aspecto propio vive en `src/styles/` (`tema.css` = variables, `componentes.css` = componentes).
- Identidad **«Ruta + fichas de cuaderno»** (ADR 0004): la lección como recorrido con estaciones numeradas, fichas para idea, analogía, cuidado y repaso, y la portada como línea de metro generada desde el contenido.
- Tipografía: la del sistema (`system-ui`) a 17 px, interlineado 1.65, ancho de lectura de ~68 caracteres. Código en la monoespaciada del sistema.
- Color: base neutra fría + **un acento** (azul petróleo) para el recorrido; ámbar = cuidado y verde = repaso, siempre con ícono o texto; tono papel para las fichas.
- Tipografía: escala fluida con `clamp()` en `rem`; serifa del sistema solo en la idea en una frase.
- Espaciado: escala fija de 4 · 8 · 16 · 24 · 32 · 48 px.
- **Prohibido**: gradientes morados, efecto vidrio (*glassmorphism*), emojis decorativos, *hero* gigante con lema genérico, cuadrículas de tarjetas repetidas, animaciones de adorno.
- Portada = línea de unidades con su estado (lecciones disponibles o «Próximamente»), generada desde el contenido.
- Microinteracciones solo útiles (riel que avanza al leer, tarjetas que responden al pasar el mouse), y solo si no se pidió reducir el movimiento.
- Accesibilidad WCAG 2.2 AA: contraste 4.5:1, foco visible, todo usable con teclado, y cada gráfica acompañada de su tabla.
- Para HTML/CSS/JS se consulta **Modern Web Guidance** (skill oficial de Google Chrome).

### 5.4 Componentes propios (pocos y sin dependencias)
1. `remark-leccion.mjs` + override de `MarkdownContent`: insertan las piezas interactivas desde el formulario.
   `remark-secciones.mjs` agrupa los apartados y les da su formato; override de `PageTitle` (unidad y bajada);
   `Unidades.astro` arma la portada (ADR 0004).
2. `<explorador-iteraciones>`: tabla + gráfico SVG propio + deslizador (sin dependencias, ADR 0003).
3. `<editor-python>`: textarea + Pyodide en un Web Worker que se carga al pulsar «Ejecutar» (ADR 0003).

Todo lo demás (navegación, búsqueda, modo oscuro, pestañas, avisos) **viene de Starlight**: no se reescribe.

### 5.5 Controles automáticos (en cada PR)
| Área | Herramientas |
|---|---|
| TypeScript/Astro | `strict`, `astro check`, ESLint + Prettier |
| Python | `ruff check`, `ruff format --check`, `pytest` (incluye la regla "código mínimo ≤ 15 líneas") |
| Contenido | Zod (esquemas), verificación de los 12 encabezados, Lychee (enlaces rotos) |
| Calidad web | Lighthouse CI + axe/Playwright en páginas representativas |
| Mantenimiento | Dependabot semanal agrupado, Conventional Commits, decisiones en `docs/adr/` |

### 5.6 Antipatrones (no hacer)
- Copiar un algoritmo en MDX, en JS y en Python → **una sola fuente**: `python/examples/`.
- Que quien edita tenga que escribir JSX o los 12 encabezados a mano.
- Poner el orden en los nombres de archivo (`01-biseccion.mdx`).
- Un esquema distinto por unidad.
- Reescribir la navegación, la búsqueda o el modo oscuro de Starlight.
- Cargar Pyodide o Plotly en todas las páginas.
- Agregar librerías "por si acaso" (Tailwind, React, animaciones) sin una necesidad concreta.

## 6. Riesgos

- **Peso de Pyodide con SymPy.** Se mitiga cargando por demanda, mostrando salidas precalculadas y ofreciendo descargar el `.py`.
- **Derechos de autor.** El contenido original es de ESPOL y su autor. Usarlo como guía de temario está bien, pero conviene redactar teoría y ejercicios propios, o pedir permiso antes de copiar textos e imágenes.
