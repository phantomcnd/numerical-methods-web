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
		processor: unified({ remarkPlugins: [remarkTablasKeystatic, remarkMath, remarkLeccion, remarkSecciones], rehypePlugins: [rehypeKatex] }),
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
			// El menú se arma solo a partir de las unidades y lecciones editadas en el panel.
			sidebar: construirSidebar(),
		}),
		react(),
		...(enDesarrollo ? [keystatic()] : []),
	],
});
