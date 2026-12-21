# ADR 0001: Astro + Starlight + Keystatic + Pyodide

- Fecha: 2026-12-21
- Estado: aceptada

## Contexto
Sitio educativo de métodos numéricos, mantenido por una persona, que debe poder editarse sin tocar
código, ser gratuito de alojar y mantenerse durante años.

## Decisión
- **Astro 7 + Starlight**: sitio estático; navegación, búsqueda (Pagefind) y modo oscuro incluidos.
- **Keystatic (modo local)**: panel de formularios que guarda archivos en el repositorio. Sin backend.
- **KaTeX** con el procesador `unified` (Sätteri, el procesador por defecto de Astro 7, no dibuja fórmulas).
- **Pyodide** en un Web Worker, cargado solo al pulsar «Ejecutar» (fase 1).
- **Python + pytest** como única fuente del código de los algoritmos.
- Se descartó Rust para el sitio: el curso enseña Python. Rust→WASM solo ante un cuello de botella medido.

## Consecuencias
- El menú se genera desde `src/content/unidades/*.yaml` y el campo `unidad`/`orden` de cada lección.
- Editar desde cualquier equipo requiere el modo GitHub de Keystatic y un alojamiento con funciones
  (Cloudflare Pages o Netlify). Se puede activar después sin migrar contenido.
- Comparado y validado con una segunda opinión independiente (Codex).
