# ADR 0005: Color con significado, miniaturas y videos

- Fecha: 2026-12-22
- Estado: aceptada (amplía la ADR 0004)

## Contexto
El texto de las lecciones se leía gris y plano. La fórmula y la lista que explica sus símbolos
no estaban unidas visualmente, y las tablas numéricas costaban de comparar. La portada eran
listas de nombres sin imágenes. Se pidió agregar color "que resalte lo específico, no de adorno",
imágenes y videos verificados (sin inventar información).

## Decisión
- **Color solo cuando une algo.** En "6. La fórmula", cada símbolo explicado en la lista toma el
  mismo color en la fórmula y en su explicación (`src/lib/remark-colores-formula.mjs`). Es
  automático: si un término no aparece tal cual en la fórmula, queda sin color. Como máximo 4 colores,
  de una paleta basada en Okabe-Ito (se distingue con los daltonismos más comunes), con contraste
  ≥ 4.6:1 en modo claro y ≥ 8:1 en oscuro. La lista ya nombra cada término, así que el color refuerza
  pero no carga solo el significado. KaTeX acepta `\htmlClass` solo para las clases `mn-t1…4`.
- **Tablas** (`src/lib/remark-tablas-lectura.mjs`): las columnas numéricas se alinean a la derecha
  con cifras del mismo ancho. En "11. Compáralo" se resalta la columna del método de la lección
  (la única cabecera sin enlace).
- **Lectura:** el texto usa el gris más oscuro, las fórmulas en línea tienen el tamaño de la letra y la
  fórmula principal va en una "pizarra" que se puede deslizar en pantallas angostas (con sombra que lo indica).
- **Miniaturas en la portada** (`src/lib/miniatura.mjs`): se dibujan al compilar desde la misma traza
  del gráfico de la sección 4. No hay archivos de imagen que mantener y siempre coinciden con la lección.
- **Botón «Reproducir»** en el gráfico paso a paso: avanza cada 1.8 s y se detiene al final o al usar
  otro control. Solo se mueve si la persona lo pide.
- **Videos recomendados** (campo `videos` de la lección, al final de la sección 12): Codex los buscó en
  la web y cada uno se confirmó con el servicio oEmbed de YouTube (título y canal reales). Se
  descartaron los que no explican el método de la lección. Se muestran como fachada: miniatura
  alojada en el sitio (`npm run miniaturas`) y enlace al video. Al pulsar se carga el reproductor de
  `youtube-nocookie.com`, y antes de eso la página no hace ninguna petición a YouTube.

## Ajustes tras la revisión con las skills de diseño y la guía de Google (mismo día)
- **Sistema de diseño:** solo tres grosores de letra (`--mn-peso-medio/negrita/titulo`), escala de
  espacios 4·8·12·16·24·32·48 (`--mn-esp-2b` = 12 px), radios y colores del botón de video como
  variables, sin `!important`.
- **Accesibilidad:** el deslizador "Paso" y los botones miden 44 px de alto en pantallas táctiles; las
  tarjetas de unidad ya no son un enlace (cada miniatura lo es: 9 paradas de Tab menos); la primera
  columna de las tablas con cabecera vacía es `<th scope="row">`; mientras "Reproducir pasos" avanza
  solo, la explicación no se lee en voz alta (se lee al pausar).
- **Textos:** la frase de la portada se calcula desde el contenido ("9 unidades y 49 lecciones…"),
  el botón del gráfico dice "Reproducir pasos" para no confundirse con los videos y el índice dice
  "Inicio" en vez de "Sinopsis" (`src/content/i18n/es.json`).

## Verificación (Edge headless + Playwright + axe-core)
- axe (WCAG 2.0/2.1/2.2 A y AA): 0 violaciones en portada y 4 lecciones, en claro y oscuro.
- Sin desborde horizontal en el celular; sin peticiones externas antes de pulsar un video.

## Consecuencias
- Para agregar un video: copiar id, título y canal desde YouTube en el panel y ejecutar
  `npm run miniaturas`. Si falta la miniatura, la compilación falla con ese mensaje.
- Si una fórmula de la sección 6 queda sin color, revisar que la lista empiece con el término
  (`- $x_n$: …`) y que esté escrito igual que en la fórmula.
