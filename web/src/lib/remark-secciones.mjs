// Agrupa cada apartado numerado de una lección ("## 1. El problema", "## 2. …") en un <section>
// y le da a algunos un tratamiento propio. Quien edita no escribe HTML: el formato sale del número.
//
//   <section class="seccion" data-seccion="9" data-tipo="falla">
//     <p class="seccion__fase">Ir más allá</p>          ← solo en el primer apartado de cada fase
//     <span class="seccion__estacion">09</span>          ← la "estación" del riel (decorativa)
//     <h2><span class="sr-only">9. </span>¿Cuándo falla?</h2>
//     <div class="destacado destacado--falla">…</div>   ← solo en idea, analogía, falla y resumen
//   </section>
//
// El número "9. " sigue en el texto del título (para el índice lateral y los lectores de pantalla),
// pero se oculta a la vista porque ya lo muestra la estación.

/** Tipo de cada apartado según su número (plantilla de 12 apartados, REQUISITOS.md §3). */
export const TIPOS = {
	1: 'problema', 2: 'idea', 3: 'analogia', 4: 'miralo', 5: 'mano', 6: 'formula',
	7: 'codigo', 8: 'pruebalo', 9: 'falla', 10: 'software', 11: 'compara', 12: 'resumen',
};

/** Fases de la lección: se anuncian en su primer apartado. */
export const FASES = { 1: 'Entender', 4: 'Ver y calcular', 7: 'Programar', 9: 'Ir más allá' };

const ICONO_ALERTA =
	'<svg class="destacado__icono" aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="M12 2.5 1.5 21h21L12 2.5Zm0 4.2 7.1 12.3H4.9L12 6.7ZM11 10v4.5h2V10h-2Zm0 6v2h2v-2h-2Z"/></svg>';
const ICONO_FICHA =
	'<svg class="destacado__icono" aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="currentColor" d="m9.5 16.2-4.2-4.2-1.4 1.4 5.6 5.6 11-11-1.4-1.4z"/></svg>';

/** Apartados que van dentro de un recuadro; la etiqueta es opcional (el título ya dice qué es). */
const DESTACADOS = {
	idea: null,
	analogia: null,
	falla: `${ICONO_ALERTA}Cuidado`,
	resumen: `${ICONO_FICHA}Ficha de repaso`,
};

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
	if (FASES[numero]) hijos.push(elemento('p', ['seccion__fase'], {}, [{ type: 'text', value: FASES[numero] }]));
	hijos.push(
		elemento('span', ['seccion__estacion'], { ariaHidden: 'true', dataPagefindIgnore: '' }, [
			{ type: 'text', value: String(numero).padStart(2, '0') },
		]),
	);
	hijos.push(titulo);

	if (tipo in DESTACADOS && contenido.length > 0) {
		const etiqueta = DESTACADOS[tipo];
		const interior = etiqueta ? [{ type: 'html', value: `<p class="destacado__etiqueta">${etiqueta}</p>` }, ...contenido] : contenido;
		hijos.push(elemento('div', ['destacado', `destacado--${tipo}`], {}, interior));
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
