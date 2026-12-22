// Progreso de quien estudia, guardado SOLO en su navegador (localStorage): sin cuentas ni servidor.
// - Al abrir una lección, queda marcada como vista.
// - En el menú lateral y en las miniaturas de la portada, las lecciones vistas llevan una marca
//   (y el texto «vista» para lectores de pantalla).
// - En la portada, cada unidad muestra «Viste N de M» con un anillo de avance.
// Si el navegador no deja guardar (modo privado estricto), el sitio funciona igual, sin marcas.

const CLAVE = 'mn-lecciones-vistas';
const normalizar = (ruta: string) => (ruta.endsWith('/') ? ruta : `${ruta}/`);

function leer(): Set<string> {
	try {
		return new Set(JSON.parse(localStorage.getItem(CLAVE) ?? '[]'));
	} catch {
		return new Set();
	}
}

function guardar(vistas: Set<string>) {
	try {
		localStorage.setItem(CLAVE, JSON.stringify([...vistas]));
	} catch {
		/* sin almacenamiento: no pasa nada */
	}
}

function marcar(enlace: HTMLAnchorElement, vistas: Set<string>) {
	if (!vistas.has(normalizar(new URL(enlace.href).pathname)) || enlace.dataset.vista !== undefined) return;
	enlace.dataset.vista = '';
	const texto = document.createElement('span');
	texto.className = 'sr-only';
	texto.textContent = ' (vista)';
	enlace.append(texto);
}

function aplicar() {
	const vistas = leer();
	// Esta página es una lección: queda vista.
	if (document.querySelector('.leccion__unidad')) {
		vistas.add(normalizar(location.pathname));
		guardar(vistas);
	}
	if (vistas.size === 0) return;

	document.querySelectorAll<HTMLAnchorElement>('.sidebar-content a[data-tono], a.leccion-mini').forEach((a) => marcar(a, vistas));

	document.querySelectorAll<HTMLElement>('.metro__parada').forEach((parada) => {
		const minis = parada.querySelectorAll<HTMLAnchorElement>('a.leccion-mini');
		const salida = parada.querySelector<HTMLElement>('.tarjeta__progreso');
		if (!salida || minis.length === 0) return;
		const vistasAqui = [...minis].filter((a) => a.dataset.vista !== undefined).length;
		if (vistasAqui === 0) return;
		salida.style.setProperty('--avance', String(Math.round((vistasAqui / minis.length) * 100)));
		salida.textContent = vistasAqui === minis.length ? `Viste las ${minis.length}` : `Viste ${vistasAqui} de ${minis.length}`;
		salida.hidden = false;
	});
}

aplicar();
