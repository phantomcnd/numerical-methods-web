// Convierte las tablas que guarda el panel Keystatic (sintaxis Markdoc) en tablas Markdown normales.
//
// El editor de Keystatic guarda las tablas así (la primera fila es el encabezado):
//
//   {% table %}
//   - Encabezado A
//   - Encabezado B
//   ---
//   - celda 1
//   - celda 2
//   {% /table %}
//
// Markdown no entiende esa sintaxis. Este plugin busca cada bloque en el texto original,
// lo lee línea por línea y lo reemplaza por una tabla. Las celdas admiten fórmulas ($...$),
// negritas, enlaces, etc. Ver docs/adr/0002-tablas-keystatic.md.

const BLOQUE = /^\{% table %\}[ \t]*\r?\n([\s\S]*?)^\{% \/table %\}[ \t]*$/gm;

/** Divide el texto interno del bloque en filas y celdas (texto Markdown de cada celda). */
export function leerFilas(interno) {
	const filas = [[]];
	for (const linea of interno.split(/\r?\n/)) {
		if (linea.trim() === '---') filas.push([]);
		else if (/^-( |$)/.test(linea)) filas.at(-1).push(linea.slice(2));
		else if (linea.trim() && filas.at(-1).length) filas.at(-1)[filas.at(-1).length - 1] += `\n${linea.trim()}`;
	}
	return filas.filter((fila) => fila.length > 0);
}

export default function remarkTablasKeystatic() {
	const procesador = this;
	const celda = (texto) => {
		const hijos = texto.trim() ? procesador.parse(texto).children : [];
		return {
			type: 'tableCell',
			children: hijos.length === 1 && hijos[0].type === 'paragraph' ? hijos[0].children : hijos,
		};
	};

	return (arbol, archivo) => {
		const fuente = String(archivo.value ?? '');
		if (!fuente.includes('{% table %}')) return;

		for (const m of fuente.matchAll(BLOQUE)) {
			const inicio = m.index;
			const fin = m.index + m[0].length;
			const dentro = (n) => n.position && n.position.start.offset >= inicio && n.position.start.offset < fin;
			const primero = arbol.children.findIndex(dentro);
			if (primero === -1) continue;
			const cantidad = arbol.children.slice(primero).filter(dentro).length;

			const filas = leerFilas(m[1]).map((fila) => ({ type: 'tableRow', children: fila.map(celda) }));
			const columnas = Math.max(0, ...filas.map((f) => f.children.length));
			arbol.children.splice(primero, cantidad, {
				type: 'table',
				align: Array(columnas).fill(null),
				children: filas,
			});
		}
	};
}
