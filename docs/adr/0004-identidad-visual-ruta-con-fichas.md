# ADR 0004: Identidad visual «Ruta + fichas de cuaderno»

- Fecha: 2026-12-21
- Estado: aceptada (amplía la sección 5.3 de PLAN.md, que usaba el tema de Starlight casi sin cambios)

## Contexto
El sitio funcionaba, pero se veía plano: los 12 apartados de una lección tenían el mismo peso visual
y la portada era una lista numerada. Se prototiparon tres direcciones sobre las páginas reales,
con capturas en modo claro, oscuro y celular: **A · Cuaderno** (papel cálido, serifa), **B · Editorial**
(contraste fuerte, numerales grandes) y **C · Ruta** (la lección como recorrido con estaciones).
Se eligió **C con las fichas de A**.

## Decisión
- **Lección como recorrido.** Cada apartado es una "estación" numerada sobre un riel vertical. El riel
  se colorea al bajar (animación ligada al scroll, solo si el navegador la soporta y no se pidió
  reducir el movimiento; si no, queda fijo). Etiquetas de fase: *Entender* (1–3), *Ver y calcular*
  (4–6), *Programar* (7–8), *Ir más allá* (9–12).
- **Fichas de cuaderno para los apartados especiales.** Idea en una frase = cita grande con serifa;
  analogía = nota en papel con borde punteado; ¿cuándo falla? = recuadro ámbar con ícono y la palabra
  «Cuidado»; practica y resume = ficha de repaso con línea de margen.
- **Portada como línea de metro**, generada desde el contenido (`src/components/Unidades.astro`):
  estación llena = la unidad tiene lecciones; vacía y con borde punteado = «Próximamente».
- **Título de la lección** con la unidad arriba y la descripción como bajada (override de `PageTitle`).

## Cómo se implementa sin que quien edita escriba código
- `src/lib/remark-secciones.mjs` agrupa cada `## N. Título` en un `<section>` con `data-tipo`
  según el número de la plantilla, y envuelve idea, analogía, falla y resumen en su ficha.
- El número "N. " sigue en el texto del título (índice lateral y lectores de pantalla) pero se oculta
  a la vista, porque ya lo muestra la estación (`aria-hidden`).
- Estilos: variables en `tema.css`, componentes en `componentes.css`. No se agregó ninguna librería.

## Accesibilidad (verificado con Edge headless + Playwright + axe-core, 2026-12-21)
- axe (WCAG 2.0/2.1/2.2 A y AA): 0 violaciones en portada y dos lecciones, en claro y oscuro.
- Contraste medido en la página: todo el texto ≥ 4.5:1 y los bordes de las estaciones ≥ 3:1.
- Ningún significado depende solo del color: «Cuidado» y «Ficha de repaso» llevan ícono y texto;
  la estación de falla también cambia de forma; en la portada, lleno/vacío + texto del estado.
- Modo de alto contraste de Windows (`forced-colors`): el riel y las estaciones llenas usan colores del sistema.
- Tarjetas de la portada: un solo enlace estirado (toda la tarjeta lleva a la primera lección) y los
  enlaces a cada lección siguen siendo independientes; foco visible dibujado en la tarjeta.

## Consecuencias
- Si se cambia el orden o el número de apartados de la plantilla, hay que actualizar `TIPOS` y `FASES`
  en `remark-secciones.mjs` (y sus pruebas en `tests/remark-secciones.test.mjs`).
- La portada ya no se edita a mano: aparece una unidad nueva al crearla en el panel, y sus lecciones
  al desmarcar «Borrador».
