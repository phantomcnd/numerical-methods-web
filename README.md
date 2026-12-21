# Métodos Numéricos desde cero

Sitio educativo de métodos numéricos con explicaciones para principiantes, gráficos interactivos y código Python simple.

- Qué se construye y por qué: [REQUISITOS.md](REQUISITOS.md)
- Tecnología, arquitectura y fases: [PLAN.md](PLAN.md)
- Decisiones técnicas: [docs/adr/](docs/adr/)

## Estructura

```
├── web/                    Sitio (Astro + Starlight)
│   ├── src/content/        ← TODO EL CONTENIDO EDITABLE
│   │   ├── docs/lecciones/   lecciones (.md)
│   │   ├── unidades/         unidades del menú (.yaml)
│   │   ├── aplicaciones/     aplicaciones en software (.yaml)
│   │   ├── referencias/      libros (.yaml)
│   │   ├── glosario/         términos (.yaml)
│   │   └── sitio/            título y descripción del sitio
│   ├── src/assets/         imágenes subidas desde el panel
│   ├── src/plantillas/     plantilla de lección nueva (12 apartados)
│   ├── src/data/           trazas y salidas generadas por Python (no editar a mano)
│   ├── src/styles/         tema.css (variables: colores, letras, espacios) y componentes.css
│   └── keystatic.config.ts formularios del panel de edición
├── python/                 Código de los algoritmos (única fuente) + pruebas
│   ├── matg/               librería
│   ├── examples/           ejemplos que se muestran en las lecciones
│   └── tests/              pytest
└── .github/workflows/      pruebas automáticas y publicación
```

## Primera vez (instalar)

Requisitos: Node 22+, Python 3.12+, Git.

```bash
cd web
npm install

cd ../python
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
```

## Editar contenido (sin tocar código)

```bash
cd web
npm run dev
```

1. Abre **http://localhost:4321/keystatic** → panel de edición.
2. En paralelo, abre **http://localhost:4321** para ver el sitio: se actualiza solo al guardar.

| Quiero… | En el panel |
|---|---|
| Crear una lección | *Lecciones* → *Agregar*. Ya viene con los 12 apartados. Elige la unidad y el orden. Desmarca *Borrador* para publicarla. |
| Subir o cambiar una imagen | En la lección: campo *Imagen principal*, o el botón de imagen dentro del contenido. |
| Crear una unidad | *Unidades* → *Agregar* (título y orden). Aparece en el menú cuando tenga al menos una lección publicada. |
| Reordenar | Cambia el campo *Orden*. |
| Agregar una aplicación, un libro o un término | *Biblioteca* → su colección → *Agregar*. Luego se elige desde la lección. |
| Cambiar el título del sitio | *Ajustes* → *Configuración del sitio*. |

Para guardar los cambios en el historial y publicarlos:

```bash
git add .
git commit -m "docs: agrega lección de falsa posición"
git push
```

Al hacer *push*, GitHub ejecuta las pruebas y, si todo está bien, publica el sitio.

## Agregar el código y el gráfico de un método nuevo (sí requiere Python)

El código de los algoritmos es la única parte que se mantiene como código, porque se prueba automáticamente.

1. Crea el ejemplo que verán los estudiantes: `python/examples/u02_newton.py` (máximo 15 líneas por función).
2. *(Opcional, para el gráfico paso a paso)* agrega una función en `python/matg/trazas.py` y regístrala en `TRAZAS`
   con el mismo nombre (`"u02_newton"`). Solo describe qué dibujar en cada paso; **no hace falta JavaScript**.
3. Genera las trazas y las salidas de los ejemplos, y prueba:
   ```bash
   cd python
   .venv\Scripts\python -m matg.trazas
   .venv\Scripts\pytest -q
   ```
4. En el panel, en la lección, escribe `u02_newton.py` en el campo **Archivo de código Python**.
   El código (sección 7), el editor ejecutable con su salida ya calculada (sección 8) y el gráfico
   (sección 4) aparecen solos.

`python -m matg.trazas` escribe `web/src/data/trazas/*.json` (gráficos) y `web/src/data/salidas/*.txt`
(lo que imprime cada ejemplo). Si cambias un ejemplo y olvidas regenerarlos, pytest falla y avisa.

> Después de cambiar un archivo de `python/` o la configuración, reinicia `npm run dev` para ver el cambio.

## Verificar antes de publicar

```bash
cd web && npm run check && npm run build      # tipos, 12 apartados, pruebas JS, compilación
cd python && .venv\Scripts\pytest -q          # algoritmos y ejemplos
```

`npm run build` **falla con un mensaje claro** si una lección enlaza una unidad, aplicación o referencia que no existe, o si falta un campo obligatorio.

## Publicación

- Repositorio: https://github.com/phantomcnd/numerical-methods-web
- Sitio: **https://phantomcnd.github.io/numerical-methods-web/**
- Cada `git push` a `main` ejecuta las pruebas y, si pasan, publica el sitio (GitHub Actions).
- Configuración única en GitHub: *Settings → Pages → Source: GitHub Actions*.

> El sitio vive en una subcarpeta (`/numerical-methods-web/`). En las lecciones usa enlaces
> **relativos** (`](../otra-leccion/)`), nunca `](/...)`: `npm run check` rechaza los absolutos.

## Reglas para mantenerlo simple

- Colores, letras y espacios solo como variables en `web/src/styles/tema.css`; `componentes.css` solo usa esas variables.
- El aspecto de cada apartado (riel, fichas) lo da `remark-secciones.mjs` a partir del número del título: no se escribe HTML en las lecciones (ADR 0004).
- No agregar librerías sin una necesidad concreta (anotarla en `docs/adr/`).
- El código de un algoritmo vive solo en `python/`; las lecciones lo referencian.
- Para HTML/CSS/JS se consultan las guías de **Modern Web Guidance** (skill instalada en `.claude/skills/`).
