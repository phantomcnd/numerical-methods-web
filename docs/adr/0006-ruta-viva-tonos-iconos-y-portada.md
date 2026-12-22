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
