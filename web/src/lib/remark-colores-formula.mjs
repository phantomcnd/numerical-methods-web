// Colorea los términos de "## 6. La fórmula" para unir cada símbolo con su explicación.
// Quien edita no escribe nada especial: el plugin lee la fórmula y la lista que la explica.
//
//   $$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} $$
//   - $x_n$: la aproximación actual.          ← mismo color en la lista y en la fórmula
//   - $f(x_n)$: cuánto falta para llegar a cero.
//
// Reglas (el color solo aparece cuando une algo; nunca de adorno):
//   - Se mira la primera fórmula en bloque de la sección 6 y la primera lista que la sigue.
//   - El término de cada punto es la fórmula en línea que va antes de los dos puntos ("$a$ y $b$:").
//     Si el término tiene "=", se usa su lado izquierdo ("$\lambda = …$" → \lambda).
//   - Un término se colorea solo si aparece tal cual en la fórmula. Si no aparece, queda sin color.
//   - Los términos compuestos (que contienen dos o más de los otros términos, como una fracción
//     entera) no se colorean: se prefieren sus piezas.
//   - Como máximo 4 colores, en el orden de la lista.
//
// El color se aplica con \htmlClass{mn-tN}{…} de KaTeX (permitido solo para esas clases en
// astro.config.mjs). El significado nunca depende solo del color: la lista ya nombra cada término.

export const MAX_COLORES = 4;

const BIG_OPERADORES = /^\\(sum|prod|int|iint|oint)$/;

const normalizar = (s) => s.replace(/\s+/g, ' ').trim();

/** Fórmulas en línea que van antes del primer ":" del punto de la lista. */
function terminosDelPunto(item) {
	const parrafo = item.children?.[0];
	if (parrafo?.type !== 'paragraph') return [];
	const terminos = [];
	for (const nodo of parrafo.children) {
		if (nodo.type === 'inlineMath') terminos.push(nodo);
		else if (nodo.type === 'text') {
			if (nodo.value.includes(':')) return terminos;
			if (terminos.length === 0 && nodo.value.trim()) return []; // el punto no empieza con un término
		} else return []; // negritas, enlaces, etc. antes de los dos puntos: no es un término simple
	}
	return []; // sin ":" no es la explicación de un término
}

/** Lado izquierdo de "x = …" (o el término entero). */
const ladoIzquierdo = (latex) => normalizar(latex.split(/(?<![<>!\\])=/)[0]);

/** ¿Se puede reemplazar el término en la posición i sin partir un comando o una variable? */
function bordesValidos(formula, i, termino) {
	const antes = formula[i - 1] ?? '';
	const despues = formula[i + termino.length] ?? '';
	const empiezaConLetra = /[A-Za-z]/.test(termino[0]);
	const esComando = /^\\[A-Za-z]+$/.test(termino);
	if (empiezaConLetra && /[A-Za-z\\]/.test(antes)) return false; // "a" dentro de "\frac"
	if (antes === '\\') return false;
	if (/[A-Za-z]$/.test(termino) && /[A-Za-z]/.test(despues)) return false; // "\sum" dentro de "\summa"
	if (!esComando && /[_^']/.test(despues)) return false; // "x" no es "x_n" ni "x'"
	if (/[A-Za-z0-9]$/.test(termino) && /[0-9]/.test(despues)) return false;
	return true;
}

function ocurrencias(formula, termino) {
	const posiciones = [];
	for (let i = formula.indexOf(termino); i !== -1; i = formula.indexOf(termino, i + 1)) {
		if (bordesValidos(formula, i, termino)) posiciones.push(i);
	}
	return posiciones;
}

/**
 * Decide qué términos se colorean y devuelve la fórmula con los colores aplicados.
 * @param {string} formula  LaTeX de la fórmula en bloque
 * @param {string[][]} grupos  términos de cada punto de la lista (en orden)
 * @returns {{ formula: string, colores: (number|null)[] }}  color (1..4) de cada punto, o null
 */
export function colorearFormula(formula, grupos) {
	const candidatos = grupos.map((g) =>
		g.map(ladoIzquierdo).filter((t) => t && !BIG_OPERADORES.test(t) && ocurrencias(formula, t).length > 0),
	);
	const todos = candidatos.flat();
	const compuesto = (t) => todos.filter((o) => o !== t && t.includes(o)).length >= 2;

	// Reemplazos: primero los términos largos, sin pisar zonas ya coloreadas.
	const pendientes = candidatos
		.flatMap((g, punto) => g.filter((t) => !compuesto(t)).map((t) => ({ t, punto })))
		.sort((a, b) => b.t.length - a.t.length);
	const ocupado = [];
	const libres = (i, largo) => ocupado.every(([a, b]) => i + largo <= a || i >= b);
	const hallados = []; // { i, largo, punto }
	for (const { t, punto } of pendientes) {
		for (const i of ocurrencias(formula, t)) {
			if (!libres(i, t.length)) continue;
			ocupado.push([i, i + t.length]);
			hallados.push({ i, largo: t.length, punto });
		}
	}

	// Colores en el orden de la lista, solo para los puntos que quedaron unidos a la fórmula.
	const colores = grupos.map(() => null);
	let siguiente = 1;
	for (let punto = 0; punto < grupos.length && siguiente <= MAX_COLORES; punto++) {
		if (hallados.some((h) => h.punto === punto)) colores[punto] = siguiente++;
	}

	let salida = formula;
	for (const { i, largo, punto } of hallados.sort((a, b) => b.i - a.i)) {
		const color = colores[punto];
		if (!color) continue;
		const pieza = `\\htmlClass{mn-t${color}}{${formula.slice(i, i + largo)}}`;
		// Tras "_" o "^" el reemplazo va entre llaves para que siga siendo un solo subíndice.
		const envuelta = /[_^]$/.test(formula.slice(0, i)) ? `{${pieza}}` : pieza;
		salida = salida.slice(0, i) + envuelta + salida.slice(i + largo);
	}
	return { formula: salida, colores };
}

/** Cambia el LaTeX de un nodo de remark-math (también su copia para HTML). */
function cambiarLatex(nodo, latex) {
	nodo.value = latex;
	// remark-math guarda una copia para el HTML: <code> en línea, <pre><code> en bloque.
	const textos = (hijos = []) => hijos.flatMap((h) => (h.type === 'text' ? [h] : textos(h.children)));
	for (const t of textos(nodo.data?.hChildren)) t.value = latex;
}

/** En la lista se colorea solo lo que está en la fórmula: en "\lambda = …", solo \lambda. */
function colorearTermino(latex, color) {
	const [izquierda] = latex.split(/(?<![<>!\\])=/);
	if (izquierda.length === latex.length) return `\\htmlClass{mn-t${color}}{${latex}}`;
	const inicio = latex.indexOf(izquierda.trim());
	const fin = inicio + izquierda.trim().length;
	return `${latex.slice(0, inicio)}\\htmlClass{mn-t${color}}{${latex.slice(inicio, fin)}}${latex.slice(fin)}`;
}

const esApartado = (n) => n.type === 'heading' && n.depth === 2;
const numeroDeApartado = (n) => {
	if (!esApartado(n)) return null;
	const texto = n.children.map((c) => c.value ?? '').join('');
	return Number(texto.match(/^(\d+)\./)?.[1]) || null;
};

export default function remarkColoresFormula() {
	return (arbol) => {
		const hijos = arbol.children;
		const inicio = hijos.findIndex((n) => numeroDeApartado(n) === 6);
		if (inicio === -1) return;
		let fin = inicio + 1;
		while (fin < hijos.length && !esApartado(hijos[fin])) fin++;

		const seccion = hijos.slice(inicio + 1, fin);
		const iFormula = seccion.findIndex((n) => n.type === 'math');
		if (iFormula === -1) return;
		const lista = seccion.slice(iFormula + 1).find((n) => n.type === 'list');
		if (!lista) return;

		const formula = seccion[iFormula];
		const nodosPorPunto = lista.children.map(terminosDelPunto);
		const { formula: nueva, colores } = colorearFormula(
			formula.value,
			nodosPorPunto.map((nodos) => nodos.map((n) => normalizar(n.value))),
		);
		if (!colores.some(Boolean)) return;
		cambiarLatex(formula, nueva);

		lista.children.forEach((item, punto) => {
			const color = colores[punto];
			if (!color) return;
			for (const nodo of nodosPorPunto[punto]) cambiarLatex(nodo, colorearTermino(nodo.value, color));
			item.data = { ...item.data, hProperties: { ...item.data?.hProperties, className: ['termino', `termino--${color}`] } };
		});
	};
}
