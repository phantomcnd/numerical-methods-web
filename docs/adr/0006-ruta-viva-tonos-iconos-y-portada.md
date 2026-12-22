# ADR 0006: «Ruta viva»: tono por unidad, íconos y portada nueva

- Fecha: 2026-12-22
- Estado: aceptada (amplía las ADR 0004 y 0005)

## Contexto
Aun con el color con significado de la ADR 0005, el sitio se veía apagado: casi todo usaba un solo
acento, la portada empezaba con un título suelto y listas, y no había nada que llamara la vista.
Se pidió un sitio que atraiga, con íconos (no emojis) y algunas partes animadas.
Antes de tocar el proyecto se probó un prototipo inyectado sobre el sitio compilado, con capturas
y un video. El usuario lo aprobó.

## Decisión
- **Un tono por unidad.** Hay 9 tonos (azul, violeta, naranja, verde, magenta, lima, cian, coral e
  índigo). Cada uno tiene una versión para el tema claro y otra para el oscuro, con contraste ≥ 5:1
  como texto (`tema.css`).
  - Cada unidad elige su tono en el panel (`tono`) y su ícono (`icono`).
  - Una lección entera toma el tono de su unidad: cabecera, riel, estaciones, enlaces, menú lateral,
    gráfico y barra de lectura. Así se reconoce de un vistazo en qué unidad estás.
  - No usa JavaScript: el chip de la unidad lleva `data-tono`, y
    `:root:has(.leccion__unidad[data-tono='…'])` cambia las variables de la página.
  - El color nunca es la única señal: el chip dice el nombre de la unidad.
- **Íconos Phosphor** (MIT, duotono), con `@phosphor-icons/core` como dependencia de desarrollo.
  - `src/lib/iconos.mjs` los lee al compilar y los inserta en el HTML como SVG. Solo llegan al
    navegador los íconos que se usan, sin ninguna descarga extra.
  - Todos son decorativos (`aria-hidden`) y siempre van junto a un texto.
  - Si el nombre de un ícono no existe, la compilación falla.
- **Estaciones con ícono.** Cada uno de los 12 apartados tiene su ícono (pregunta, foco, ojo, lápiz…).
  El número del apartado pasa a la línea de arriba ("01 · Entender"). Esa línea es decorativa para
  los lectores de pantalla, porque el título ya incluye el número.
- **Etiquetas en las fichas:** "La idea", "Piénsalo así", "Cuidado" y "Ficha de repaso", cada una con
  su ícono. Chips "Interactivo" (gráfico) y "Ejecutable aquí" (editor).
- **Portada** (`Portada.astro` y `Caminos.astro`):
  - una cabecera con el título, la entrada, dos botones ("Empezar desde cero" y "Ver una lección de
    ejemplo") y cifras calculadas desde el contenido;
  - una animación de la bisección: el intervalo se parte a la mitad hasta atrapar la raíz;
  - "Por dónde empezar" en tres tarjetas;
  - las tarjetas de unidad con su tono y su ícono.
- **Movimiento con medida.** Las secciones aparecen al desplazar, la estación "salta" al entrar en
  pantalla, hay una barra de lectura y las cifras de la portada cuentan hacia arriba.
  - Todo se apaga con `prefers-reduced-motion`.
  - Lo que depende del desplazamiento se activa solo si el navegador lo admite
    (`@supports (animation-timeline: …)`).
  - Sin animación, todo se ve en su estado final.
- **Fondo claro más luminoso** (`#fbfcfe`) y sombras con más profundidad en las tarjetas.

## Ampliación (mismo día)
- **Columnas bien repartidas en pantallas anchas.** Starlight centra el contenido respecto de toda la
  pantalla y lo dejaba pegado al índice de la derecha. Ahora el índice tiene ancho fijo y el contenido
  se centra entre el menú y el índice. El ancho del contenido pasa a 48rem: 4rem son del riel, así el
  texto sigue en unos 68 caracteres por línea.
- **Ícono de fondo** de la cabecera: entero y dentro del ancho del contenido. Se oculta por debajo de
  50rem, porque ahí taparía el texto (el chip ya muestra el ícono).
- **Progreso local** (`src/scripts/progreso.ts`): cada lección abierta queda marcada como vista en el
  navegador (localStorage, sin cuentas ni servidor). Se ve una marca ✓ en el menú y en las miniaturas,
  con el texto «vista» para lectores de pantalla, y «Viste N de M» con un anillo en cada unidad de la
  portada.
- **«Siguiente lección»** al final de cada lección: una tarjeta grande con la miniatura y el color de
  la unidad siguiente, y un enlace a la anterior. Reemplaza la paginación de Starlight
  (`pagination: false`).
- **Cabecera de la lección:** qué incluye (gráfico, código, videos) y el tiempo de lectura estimado.
- **Menú lateral** con el color de cada unidad (`attrs: { 'data-tono' }` en sus enlaces).
- **Portada:** la animación rota entre bisección, Newton-Raphson y trapecios. Las tres escenas se
  calculan con la misma función de la lección (u³ + 4u² − 10). Con «menos movimiento» se ve solo
  la bisección.
- **Gráfico paso a paso:** reutiliza las figuras entre pasos, así el intervalo, los puntos y las
  etiquetas se deslizan con CSS.
- **Transición suave entre páginas** (`@view-transition`), solo si no se pidió menos movimiento.
- **Pendiente:** respuestas desplegables para la autoevaluación. Hay que escribir unas 150 respuestas
  y revisarlas antes de publicarlas.

## Verificación
- `npm run check`: 0 errores y 24/24 pruebas. `npm run build`: 51 páginas. pytest: 387 pruebas.
- axe-core (WCAG 2.2 AA) en 11 páginas que cubren los 9 tonos, en claro y oscuro, a 1440 px y 390 px:
  0 problemas, sin desborde horizontal y sin errores de JavaScript.
- Un ajuste salió de axe: en modo claro, el texto del tono sobre su fondo suave daba 4.2–4.5:1. Se
  agregó `--u-texto`, el tono un 18 % más oscuro, que se usa solo en ese caso.

## Consecuencias
- Para agregar una unidad hay que elegir su ícono y su tono en el panel. Si no se eligen, toma
  `book-open-text` y azul.
- Cambiar un tono exige volver a medir el contraste en ambos temas (claro y oscuro).
- El selector `:has()` es Baseline desde 2023. En un navegador sin soporte, la lección se ve con el
  acento general del sitio.
