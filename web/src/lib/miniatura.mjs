// Dibuja la miniatura de una lección (SVG pequeño) a partir de su traza, al compilar.
// Es el mismo dibujo del gráfico paso a paso (sección 4), sin números ni ejes, detenido en un
// paso intermedio: muestra "la forma" del método antes de entrar a la lección.
// Es decorativa (aria-hidden): el título de la lección, al lado, es el texto del enlace.

const ANCHO = 160;
const ALTO = 90;
const MARGEN = 8;
const MAX_PUNTOS = 60; // las curvas se simplifican: la miniatura no necesita cientos de puntos

const n1 = (v) => (Math.round(v * 10) / 10).toString();

/** Deja como mucho MAX_PUNTOS puntos, repartidos a lo largo de la curva (incluye el último). */
function simplificar(xs, ys) {
	if (xs.length <= MAX_PUNTOS) return xs.map((x, i) => [x, ys[i]]);
	const paso = (xs.length - 1) / (MAX_PUNTOS - 1);
	return Array.from({ length: MAX_PUNTOS }, (_, k) => {
		const i = Math.round(k * paso);
		return [xs[i], ys[i]];
	});
}

/**
 * @param {{ ejes: { x: [number, number], y: [number, number] }, curvas: { x: number[], y: number[], estilo?: string }[],
 *           pasos: { marcas: any[] }[] }} traza
 * @returns {string} SVG listo para insertar
 */
export function miniatura(traza) {
	const { x: [x0, x1], y: [y0, y1] } = traza.ejes;
	const X = (v) => MARGEN + ((v - x0) / (x1 - x0)) * (ANCHO - 2 * MARGEN);
	const Y = (v) => ALTO - MARGEN - ((v - y0) / (y1 - y0)) * (ALTO - 2 * MARGEN);
	const linea = (xs, ys, clase) =>
		`<polyline class="${clase}" points="${simplificar(xs, ys).map(([x, y]) => `${n1(X(x))},${n1(Y(y))}`).join(' ')}"/>`;

	const partes = [];
	if (y0 < 0 && y1 > 0) partes.push(`<line class="mini__cero" x1="0" x2="${ANCHO}" y1="${n1(Y(0))}" y2="${n1(Y(0))}"/>`);

	const paso = traza.pasos[Math.floor((traza.pasos.length - 1) / 2)];
	const marcas = paso?.marcas ?? [];
	for (const m of marcas.filter((m) => m.tipo === 'intervalo')) {
		partes.push(`<rect class="mini__intervalo" x="${n1(X(m.desde))}" y="0" width="${n1(X(m.hasta) - X(m.desde))}" height="${ALTO}"/>`);
	}
	for (const c of traza.curvas) partes.push(linea(c.x, c.y, c.estilo === 'referencia' ? 'mini__referencia' : 'mini__curva'));
	for (const m of marcas) {
		if (m.tipo === 'curva') partes.push(linea(m.x, m.y, 'mini__paso'));
		if (m.tipo === 'linea_v') partes.push(`<line class="mini__linea" x1="${n1(X(m.x))}" x2="${n1(X(m.x))}" y1="0" y2="${ALTO}"/>`);
	}
	for (const m of marcas.filter((m) => m.tipo === 'punto')) {
		partes.push(`<circle class="mini__punto" cx="${n1(X(m.x))}" cy="${n1(Y(m.y))}" r="3.5"/>`);
	}
	return `<svg class="mini" viewBox="0 0 ${ANCHO} ${ALTO}" aria-hidden="true" focusable="false">${partes.join('')}</svg>`;
}
