// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import react from '@astrojs/react';
import keystatic from '@keystatic/astro';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import { unified } from '@astrojs/markdown-remark';
import { leerSitio, construirSidebar } from './src/lib/contenido.mjs';
import remarkTablasKeystatic from './src/lib/remark-tablas-keystatic.mjs';
import remarkLeccion from './src/lib/remark-leccion.mjs';
import remarkSecciones from './src/lib/remark-secciones.mjs';
import remarkColoresFormula from './src/lib/remark-colores-formula.mjs';
import remarkTablasLectura from './src/lib/remark-tablas-lectura.mjs';

// KaTeX solo acepta \htmlClass para los colores de términos (mn-t1 … mn-t4) que pone
// remark-colores-formula. Cualquier otro uso se ignora.
/** @type {import('katex').KatexOptions} */
const opcionesKatex = {
	trust: (/** @type {any} */ ctx) => ctx.command === '\\htmlClass' && /^mn-t[1-4]$/.test(ctx.class),
	strict: (/** @type {string} */ codigo) => (codigo === 'htmlExtension' ? 'ignore' : 'warn'),
};

// El panel de edición (Keystatic) solo existe mientras se trabaja en local con `npm run dev`.
// El sitio publicado es 100 % estático.
const enDesarrollo = process.argv.includes('dev');
const sitio = leerSitio();

export default defineConfig({
	// Dirección pública en GitHub Pages: https://phantomcnd.github.io/numerical-methods-web/
	site: 'https://phantomcnd.github.io',
	base: '/numerical-methods-web',
	// Fórmulas: $...$ en línea y $$...$$ en bloque, dibujadas con KaTeX al compilar.
	markdown: {
		processor: unified({
			remarkPlugins: [remarkTablasKeystatic, remarkMath, remarkColoresFormula, remarkTablasLectura, remarkLeccion, remarkSecciones],
			rehypePlugins: [[rehypeKatex, opcionesKatex]],
		}),
	},
	integrations: [
		starlight({
			title: sitio.titulo,
			description: sitio.descripcion,
			defaultLocale: 'root',
			locales: { root: { label: 'Español', lang: 'es' } },
			customCss: ['katex/dist/katex.min.css', './src/styles/tema.css', './src/styles/componentes.css'],
			// Piezas de Starlight reemplazadas: el contenido (scripts del gráfico y del editor)
			// y el título de la página (agrega la unidad y la bajada de cada lección).
			components: {
				MarkdownContent: './src/components/MarkdownContent.astro',
				PageTitle: './src/components/PageTitle.astro',
			},
			lastUpdated: true,
			// «Anterior/Siguiente» lo da la tarjeta de MarkdownContent.astro (con miniatura y color de unidad)
			pagination: false,
			// Bloques de código: las líneas largas saltan de línea (respetando la sangría de Python)
			// en lugar de desplazarse de lado. Así se leen en el celular y no queda una zona con
			// desplazamiento horizontal que no se puede recorrer con el teclado (WCAG 2.1.1).
			expressiveCode: { defaultProps: { wrap: true, preserveIndent: true, hangingIndent: 2 } },
			// El menú se arma solo a partir de las unidades y lecciones editadas en el panel.
			sidebar: construirSidebar(),
		}),
		react(),
		...(enDesarrollo ? [keystatic()] : []),
	],
});
