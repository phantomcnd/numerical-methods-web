// Ayuda a leer las tablas de las lecciones, sin que quien edita escriba nada especial:
//
// 1. Columnas numéricas alineadas a la derecha: así las cifras quedan una debajo de la otra
//    (unidades con unidades) y se comparan de un vistazo. Si quien edita eligió una alineación
//    con ":---:" en la tabla, se respeta.
// 2. Si la primera cabecera está vacía, la primera columna nombra cada fila ("Iteraciones",
//    "¿Necesita la derivada?"): sus celdas pasan a ser <th scope="row">. Así el lector de pantalla
//    dice "Iteraciones, Bisección: 10" en vez de leer números sueltos.
// 3. En "## 11. Compáralo", la columna del método de la lección (la única cabecera sin enlace,
//    porque las demás enlazan a otras lecciones) se marca con la clase "es-actual".

/** ¿El texto es un número? Acepta signo (también "−"), decimales, notación científica y %. */
export const esNumero = (texto) => /^[−+-]?(\d+([.,]\d+)?|[.,]\d+)(e[−+-]?\d+)?\s?%?$/i.test(texto.trim());

const textoDe = (nodo) =>
	nodo.type === 'text' || nodo.type === 'inlineMath' || nodo.type === 'inlineCode'
		? nodo.value
		: (nodo.children ?? []).map(textoDe).join('');

const tieneEnlace = (nodo) => nodo.type === 'link' || (nodo.children ?? []).some(tieneEnlace);

const agregarClase = (nodo, clase) => {
	const props = (nodo.data ??= {}).hProperties ??= {};
	props.className = [...(props.className ?? []), clase];
};

function alinearNumeros(tabla) {
	const [, ...filas] = tabla.children;
	if (filas.length === 0) return;
	const columnas = Math.max(...tabla.children.map((f) => f.children.length));
	tabla.align = Array.from({ length: columnas }, (_, c) => tabla.align?.[c] ?? null);
	for (let c = 0; c < columnas; c++) {
		if (tabla.align[c]) continue;
		const celdas = filas.map((f) => f.children[c]).filter(Boolean).map(textoDe).filter((t) => t.trim());
		if (celdas.length > 0 && celdas.every(esNumero)) tabla.align[c] = 'right';
	}
}

function encabezadosDeFila(tabla) {
	const [cabecera, ...filas] = tabla.children;
	if (!cabecera?.children[0] || textoDe(cabecera.children[0]).trim()) return;
	for (const fila of filas) {
		const celda = fila.children[0];
		if (!celda) continue;
		celda.data ??= {};
		celda.data.hName = 'th';
		celda.data.hProperties = { ...celda.data.hProperties, scope: 'row' };
	}
}

function marcarColumnaActual(tabla) {
	const cabecera = tabla.children[0]?.children ?? [];
	const conEnlace = cabecera.filter(tieneEnlace).length;
	const candidatas = cabecera
		.map((celda, c) => ({ c, texto: textoDe(celda).trim(), enlace: tieneEnlace(celda) }))
		.filter((x) => x.texto && !x.enlace);
	// Solo si hay una única cabecera sin enlace y las demás (con texto) sí enlazan.
	if (conEnlace === 0 || candidatas.length !== 1) return;
	const { c } = candidatas[0];
	for (const fila of tabla.children) if (fila.children[c]) agregarClase(fila.children[c], 'es-actual');
}

const numeroDeApartado = (n) => {
	if (n.type !== 'heading' || n.depth !== 2) return undefined;
	const texto = n.children.map((h) => h.value ?? '').join('');
	return Number(texto.match(/^(\d+)\./)?.[1]) || null;
};

export default function remarkTablasLectura() {
	return (arbol) => {
		let apartado = null;
		for (const nodo of arbol.children) {
			const n = numeroDeApartado(nodo);
			if (n !== undefined) apartado = n;
			if (nodo.type !== 'table') continue;
			alinearNumeros(nodo);
			encabezadosDeFila(nodo);
			if (apartado === 11) marcarColumnaActual(nodo);
		}
	};
}
