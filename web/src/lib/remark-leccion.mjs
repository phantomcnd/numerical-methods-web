// Inserta las partes interactivas de una lección a partir de su campo `codigo` del formulario.
// Quien edita la lección no escribe HTML ni JSX: solo elige el archivo de código.
//
// Cada pieza se agrega al FINAL de su sección:
//   "## 4. Míralo"          → gráfico paso a paso   (web/src/data/trazas/<nombre>.json)
//   "## 7. El código mínimo" → bloque de código       (python/examples/<nombre>.py)
//   "## 8. Pruébalo"         → editor ejecutable      (python/examples/<nombre>.py + data/salidas/<nombre>.txt)
//
// El código y la traza viven en python/ (única fuente) y se prueban con pytest.
// Si falta un archivo, la compilación falla con un mensaje claro.

import fs from 'node:fs';
import path from 'node:path';

const RAIZ = path.resolve(import.meta.dirname, '../../..');
const DIR_EJEMPLOS = path.join(RAIZ, 'python/examples');
const DIR_TRAZAS = path.join(RAIZ, 'web/src/data/trazas');
const DIR_SALIDAS = path.join(RAIZ, 'web/src/data/salidas');

const escapar = (texto) =>
	String(texto).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

const formato = (v) => (typeof v === 'number' ? String(v).replace('-', '−') : escapar(v));

function htmlExplorador(nombre, traza) {
	const encabezados = traza.columnas.map((c) => `<th scope="col">${escapar(c)}</th>`).join('');
	const filas = traza.pasos
		.map((p) => `<tr>${p.fila.map((v) => `<td>${formato(v)}</td>`).join('')}</tr>`)
		.join('');
	// La tabla funciona sin JavaScript; el script agrega el gráfico y los controles.
	return `<explorador-iteraciones data-traza="${escapar(nombre)}">
<figure class="explorador">
<figcaption>${escapar(traza.titulo)}</figcaption>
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

		const insertar = {
			4: traza && { type: 'html', value: htmlExplorador(nombre, traza) },
			7: { type: 'code', lang: 'python', meta: `title="${nombre}.py"`, value: codigo },
			8: { type: 'html', value: htmlEditor(nombre, codigo, salida) },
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
