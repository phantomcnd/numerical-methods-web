// Inserta las partes interactivas de una lección a partir de su campo `codigo` del formulario.
// Quien edita la lección no escribe HTML ni JSX: solo elige el archivo de código.
//
// Cada pieza se agrega al FINAL de su sección:
//   "## 4. Míralo"          → gráfico paso a paso   (web/src/data/trazas/<nombre>.json)
//   "## 7. El código mínimo" → bloque de código       (python/examples/<nombre>.py)
//   "## 8. Pruébalo"         → editor ejecutable      (python/examples/<nombre>.py + data/salidas/<nombre>.txt)
//   "## 12. Practica y resume" → videos recomendados  (campo `videos` + public/videos/<id>.webp)
//
// El código y la traza viven en python/ (única fuente) y se prueban con pytest.
// Si falta un archivo, la compilación falla con un mensaje claro.

import fs from 'node:fs';
import path from 'node:path';
import { icono } from './iconos.mjs';

const RAIZ = path.resolve(import.meta.dirname, '../../..');
const DIR_EJEMPLOS = path.join(RAIZ, 'python/examples');
const DIR_TRAZAS = path.join(RAIZ, 'web/src/data/trazas');
const DIR_SALIDAS = path.join(RAIZ, 'web/src/data/salidas');
const DIR_MINIATURAS = path.join(RAIZ, 'web/public/videos');

const escapar = (texto) =>
	String(texto).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

const formato = (v) => (typeof v === 'number' ? String(v).replace('-', '−') : escapar(v));

function htmlExplorador(nombre, traza) {
	const encabezados = traza.columnas.map((c) => `<th scope="col">${escapar(c)}</th>`).join('');
	const filas = traza.pasos
		.map((p) => `<tr>${p.fila.map((v) => (typeof v === 'number' ? `<td class="num">${formato(v)}</td>` : `<td>${formato(v)}</td>`)).join('')}</tr>`)
		.join('');
	// La tabla funciona sin JavaScript; el script agrega el gráfico y los controles.
	return `<explorador-iteraciones data-traza="${escapar(nombre)}">
<figure class="explorador">
<figcaption><span class="chip">${icono('cursor-click')}Interactivo<span class="sr-only">: </span></span>${escapar(traza.titulo)}</figcaption>
<div class="explorador__lienzo"></div>
<div class="explorador__tabla"><table><thead><tr>${encabezados}</tr></thead><tbody>${filas}</tbody></table></div>
</figure>
<script type="application/json">${JSON.stringify(traza).replace(/</g, '\\u003c')}</script>
</explorador-iteraciones>`;
}

function htmlEditor(nombre, codigo, salida) {
	const id = `editor-${nombre}`;
	const estado = salida ? 'Esta es la salida del programa, calculada al publicar. Modifica el código y pulsa Ejecutar para correrlo tú.' : '';
	return `<editor-python>
<div class="editor">
<p class="chip">${icono('play')}Ejecutable aquí</p>
<label for="${id}">Código Python (puedes modificarlo)</label>
<p class="editor__ayuda" id="${id}-ayuda">Tab inserta espacios. Para salir del editor con el teclado, pulsa Esc y luego Tab.</p>
<textarea id="${id}" aria-describedby="${id}-ayuda" spellcheck="false" autocapitalize="off" autocomplete="off" rows="${Math.min(codigo.split('\n').length + 1, 24)}">${escapar(codigo)}</textarea>
<div class="editor__acciones">
<button type="button" data-accion="ejecutar">Ejecutar</button>
<button type="button" data-accion="detener" disabled>Detener</button>
<button type="button" data-accion="restablecer">Restablecer</button>
<progress hidden aria-label="Cargando Python en el navegador"></progress>
</div>
<p class="editor__estado" role="status">${estado}</p>
<pre class="editor__salida" aria-label="Salida del programa">${escapar(salida ?? '')}</pre>
</div>
</editor-python>`;
}

const ICONO_PLAY =
	'<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path fill="currentColor" d="M8 5.5v13l11-6.5z"/></svg>';

// Videos de YouTube como "fachada": una imagen alojada en este sitio con un enlace al video.
// Sin JavaScript el enlace abre YouTube; con JavaScript, al pulsar se reproduce aquí mismo
// (youtube-nocookie). Antes de pulsar, la página no hace ninguna petición a YouTube.
// La miniatura se busca con ruta relativa: las lecciones viven en <base>/lecciones/<nombre>/.
function htmlVideos(videos) {
	const items = videos
		.map(
			(v) => `<li><video-youtube data-id="${escapar(v.id)}">
<a class="video" href="https://www.youtube.com/watch?v=${escapar(v.id)}">
<img src="../../videos/${escapar(v.id)}.webp" alt="" width="480" height="270" loading="lazy" decoding="async">
<span class="video__boton" aria-hidden="true">${ICONO_PLAY}</span>
<span class="video__texto"><span class="sr-only">Reproducir video: </span><span class="video__titulo">${escapar(v.titulo)}</span>
<span class="video__canal">${escapar(v.canal)} · YouTube</span></span>
</a>
</video-youtube></li>`,
		)
		.join('\n');
	return `<aside class="videos" aria-labelledby="videos-titulo">
<p class="videos__titulo" id="videos-titulo">${icono('play-circle')}¿Quieres otra explicación? Mira ${videos.length === 1 ? 'este video' : 'estos videos'}</p>
<p class="videos__nota">De otros canales de YouTube. Explican este mismo método, con su propio ejemplo y notación.</p>
<ul class="videos__lista" role="list">
${items}
</ul>
</aside>`;
}

function leer(archivo, descripcion, leccion) {
	if (!fs.existsSync(archivo)) {
		throw new Error(`La lección "${leccion}" pide ${descripcion} que no existe: ${path.relative(RAIZ, archivo)}`);
	}
	return fs.readFileSync(archivo, 'utf8').replace(/\r\n/g, '\n').trimEnd();
}

const esSeccion = (nodo) => nodo.type === 'heading' && nodo.depth <= 2;

const numeroDeSeccion = (nodo) => {
	if (nodo.type !== 'heading' || nodo.depth !== 2) return null;
	const texto = nodo.children.map((c) => c.value ?? '').join('');
	return Number(texto.match(/^(\d+)\./)?.[1]) || null;
};

export default function remarkLeccion() {
	return (arbol, archivo) => {
		const datos = archivo.data?.astro?.frontmatter ?? {};
		if (!datos.codigo) return;

		const nombre = path.basename(String(datos.codigo), '.py');
		const leccion = datos.title ?? nombre;
		const codigo = leer(path.join(DIR_EJEMPLOS, `${nombre}.py`), 'el código', leccion);
		const rutaTraza = path.join(DIR_TRAZAS, `${nombre}.json`);
		const traza = fs.existsSync(rutaTraza) ? JSON.parse(fs.readFileSync(rutaTraza, 'utf8')) : null;
		const rutaSalida = path.join(DIR_SALIDAS, `${nombre}.txt`);
		const salida = fs.existsSync(rutaSalida) ? fs.readFileSync(rutaSalida, 'utf8').replace(/\r\n/g, '\n').trimEnd() : null;

		const videos = (datos.videos ?? []).filter(Boolean);
		for (const v of videos) {
			if (!fs.existsSync(path.join(DIR_MINIATURAS, `${v.id}.webp`))) {
				throw new Error(`La lección "${leccion}" tiene el video ${v.id} sin miniatura. Ejecuta: npm run miniaturas`);
			}
		}

		const insertar = {
			4: traza && { type: 'html', value: htmlExplorador(nombre, traza) },
			7: { type: 'code', lang: 'python', meta: `title="${nombre}.py"`, value: codigo },
			8: { type: 'html', value: htmlEditor(nombre, codigo, salida) },
			// fueraDeFicha: remark-secciones lo deja después de la ficha de repaso, no dentro.
			12: videos.length > 0 && { type: 'html', value: htmlVideos(videos), data: { fueraDeFicha: true } },
		};

		// Recorre de atrás hacia adelante para que los índices no se desplacen al insertar.
		for (let i = arbol.children.length - 1; i >= 0; i--) {
			const seccion = numeroDeSeccion(arbol.children[i]);
			const nodo = insertar[seccion];
			if (!nodo) continue;
			// Se inserta al final de la sección: primero la explicación escrita, luego la parte interactiva.
			let destino = i + 1;
			while (destino < arbol.children.length && !esSeccion(arbol.children[destino])) destino++;
			arbol.children.splice(destino, 0, nodo);
		}
	};
}
