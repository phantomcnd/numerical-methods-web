# ADR 0002: Lecciones en Markdown (.md) editadas con el editor Markdoc de Keystatic

- Fecha: 2026-12-21
- Estado: aceptada

## Contexto
Se probó en un navegador sin ventana (Edge headless + Playwright) el ciclo completo:
abrir la lección en el panel → editar → guardar → compilar → ver el sitio.

1. Con lecciones `.mdx` y `fields.mdx`, el panel **no abre** la lección: en MDX las llaves `{}` son
   JavaScript y las fórmulas LaTeX (`\frac{a+b}{2}`) están llenas de llaves.
2. Con `fields.markdoc({ extension: 'md' })` el panel abre y guarda, y **conserva intactas** las fórmulas
   (`$...$`, `$$...$$`, subíndices `x_1`, `p_{n+1}`, `^`, `*`). Las listas pasan a numerarse `1. 1. 1.`
   (Markdown válido).
3. Pero guarda las tablas con sintaxis Markdoc (`{% table %}` + listas), que Markdown no entiende.
   Desactivar tablas en el editor (`table: false`) impide abrir lecciones que tengan tablas.

## Decisión
- Las lecciones son `.md` (Markdown + fórmulas). Quien edita nunca escribe JSX.
- Los componentes interactivos (gráfico, editor Python) **no van en el cuerpo**: la plantilla de lección
  los inserta a partir de campos del formulario (`codigo`, `traza`…).
- `src/lib/remark-tablas-keystatic.mjs` traduce al compilar `{% table %}` → tabla Markdown.
  Tiene pruebas en `tests/remark-tablas-keystatic.test.mjs` (`npm test`).

## Consecuencias
- Las tablas escritas a mano en formato `| a | b |` y las guardadas por el panel se ven igual.
- Si Keystatic cambia su formato de tablas, fallarán las pruebas del plugin antes de publicar.
- Tras cambiar `astro.config.mjs` o plugins, reiniciar `npm run dev` (la caché de contenido no se invalida sola).
