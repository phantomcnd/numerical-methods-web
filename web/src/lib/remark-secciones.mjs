// Agrupa cada apartado numerado de una lección ("## 1. El problema", "## 2. …") en un <section>
// y le da a algunos un tratamiento propio. Quien edita no escribe HTML: el formato sale del número.
//
//   <section class="seccion" data-seccion="9" data-tipo="falla">
//     <p class="seccion__fase"><span class="seccion__num" aria-hidden="true">09</span>Ir más allá</p>
//     <span class="seccion__estacion"><svg>…</svg></span>  ← la "estación" del riel, con el ícono del apartado
//     <h2><span class="sr-only">9. </span>¿Cuándo falla?</h2>
//     <div class="destacado destacado--falla">…</div>      ← solo en idea, analogía, falla y resumen
//   </section>
//
// La fase ("Ir más allá") solo se escribe en el primer apartado de cada fase; los demás muestran solo el número.
// El número "9. " sigue en el texto del título (para el índice lateral y los lectores de pantalla),
// pero se oculta a la vista porque ya lo muestra la línea de arriba.

import { icono, svgIcono, ICONOS_APARTADO } from './iconos.mjs';

/** Tipo de cada apartado según su número (plantilla de 12 apartados, REQUISITOS.md §3). */
export const TIPOS = {
	1: 'problema', 2: 'idea', 3: 'analogia', 4: 'miralo', 5: 'mano', 6: 'formula',
	7: 'codigo', 8: 'pruebalo', 9: 'falla', 10: 'software', 11: 'compara', 12: 'resumen',
};

/** Fases de la lección: se anuncian en su primer apartado. */
export const FASES = { 1: 'Entender', 4: 'Ver y calcular', 7: 'Programar', 9: 'Ir más allá' };

/** Apartados que van dentro de un recuadro, con su etiqueta (ícono + texto corto). */
const DESTACADOS = {
	idea: `${icono('lightbulb')}La idea`,
	analogia: `${icono('chats-circle')}Piénsalo así`,
	falla: `${icono('warning')}Cuidado`,
	resumen: `${icono('check-circle')}Ficha de repaso`,
};

const texto = (value) => ({ type: 'text', value });
const elemento = (tag, clases, props, children) => ({
	type: 'seccionElemento',
	data: { hName: tag, hProperties: { className: clases, ...props } },
	children,
});

const numeroDeSeccion = (nodo) => {
	if (nodo.type !== 'heading' || nodo.depth !== 2) return null;
	const primero = nodo.children[0];
	if (primero?.type !== 'text') return null;
	const m = primero.value.match(/^(\d+)\.\s+/);
	return m ? { numero: Number(m[1]), prefijo: m[0] } : null;
};

function armarSeccion(titulo, { numero, prefijo }, contenido) {
	const tipo = TIPOS[numero] ?? 'otro';
	const [primero, ...resto] = titulo.children;
	// Oculta "9. " a la vista sin quitarlo del texto del título.
	titulo.children = [
		elemento('span', ['sr-only'], {}, [{ type: 'text', value: prefijo }]),
		...(primero.value.length > prefijo.length ? [{ type: 'text', value: primero.value.slice(prefijo.length) }] : []),
		...resto,
	];

	const hijos = [];
	const num = elemento('span', ['seccion__num'], { ariaHidden: 'true' }, [texto(String(numero).padStart(2, '0'))]);
	// Sin fase, la línea solo tiene el número (que el título ya dice): se oculta a los lectores de pantalla.
	hijos.push(
		FASES[numero]
			? elemento('p', ['seccion__fase'], { dataPagefindIgnore: '' }, [num, texto(FASES[numero])])
			: elemento('p', ['seccion__fase'], { ariaHidden: 'true', dataPagefindIgnore: '' }, [num]),
	);
	hijos.push(
		elemento('span', ['seccion__estacion'], { ariaHidden: 'true', dataPagefindIgnore: '' }, [
			{ type: 'html', value: svgIcono(ICONOS_APARTADO[numero] ?? 'circle') },
		]),
	);
	hijos.push(titulo);

	// Piezas marcadas con data.fueraDeFicha (p. ej. los videos) van después del recuadro, no dentro.
	const dentro = contenido.filter((n) => !n.data?.fueraDeFicha);
	const despues = contenido.filter((n) => n.data?.fueraDeFicha);
	if (tipo in DESTACADOS && dentro.length > 0) {
		const interior = [{ type: 'html', value: `<p class="destacado__etiqueta">${DESTACADOS[tipo]}</p>` }, ...dentro];
		hijos.push(elemento('div', ['destacado', `destacado--${tipo}`], {}, interior));
		hijos.push(...despues);
	} else {
		hijos.push(...contenido);
	}
	return elemento('section', ['seccion'], { dataSeccion: String(numero), dataTipo: tipo }, hijos);
}

export default function remarkSecciones() {
	return (arbol) => {
		const salida = [];
		let actual = null; // { titulo, info, contenido }
		const cerrar = () => {
			if (actual) salida.push(armarSeccion(actual.titulo, actual.info, actual.contenido));
			actual = null;
		};
		for (const nodo of arbol.children) {
			const info = numeroDeSeccion(nodo);
			if (info) {
				cerrar();
				actual = { titulo: nodo, info, contenido: [] };
			} else if (actual && nodo.type === 'heading' && nodo.depth <= 2) {
				// Un título de nivel 2 sin número termina la sección y queda fuera de ella.
				cerrar();
				salida.push(nodo);
			} else if (actual) {
				actual.contenido.push(nodo);
			} else {
				salida.push(nodo);
			}
		}
		cerrar();
		arbol.children = salida;
	};
}
