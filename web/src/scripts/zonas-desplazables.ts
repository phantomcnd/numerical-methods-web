// Fórmulas y tablas anchas: en pantallas angostas se desplazan de lado (ver componentes.css
// y los estilos de tablas de Starlight). Una zona que se desplaza debe poder recibir el foco
// para moverla con las flechas del teclado (WCAG 2.1.1). Solo las que de verdad no caben
// reciben tabindex, para no llenar la página de paradas de teclado innecesarias.

const ETIQUETA_FORMULA = 'Fórmula ancha: desplázala con las flechas';

function revisar(zona: HTMLElement) {
	const esFormula = zona.classList.contains('katex-display');
	if (zona.scrollWidth > zona.clientWidth + 1) {
		zona.tabIndex = 0;
		// Las tablas conservan su papel de tabla; la fórmula se anuncia como grupo con nombre.
		if (esFormula) {
			zona.setAttribute('role', 'group');
			zona.setAttribute('aria-label', ETIQUETA_FORMULA);
		}
	} else {
		zona.removeAttribute('tabindex');
		if (esFormula) {
			zona.removeAttribute('role');
			zona.removeAttribute('aria-label');
		}
	}
}

const observador = new ResizeObserver((entradas) => {
	for (const entrada of entradas) revisar(entrada.target as HTMLElement);
});

const zonas = document.querySelectorAll<HTMLElement>('.sl-markdown-content :is(.katex-display, table)');
for (const zona of zonas) observador.observe(zona);

// Las fuentes de KaTeX cargan después y pueden ensanchar el contenido sin cambiar el tamaño
// de la caja (que es lo único que vigila ResizeObserver): se revisa otra vez al terminar.
document.fonts?.ready.then(() => zonas.forEach(revisar));
