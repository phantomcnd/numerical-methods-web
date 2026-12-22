// <explorador-iteraciones>: gráfico paso a paso + tabla sincronizada.
//
// Recibe una traza genérica (ver python/matg/trazas.py) y la dibuja en SVG.
// Sin JavaScript, la tabla de iteraciones sigue visible (mejora progresiva).

type Marca =
	| { tipo: 'intervalo'; desde: number; hasta: number }
	| { tipo: 'linea_v'; x: number; etiqueta?: string }
	| { tipo: 'punto'; x: number; y: number; etiqueta?: string }
	| { tipo: 'curva'; x: number[]; y: number[]; etiqueta?: string };

interface Traza {
	titulo: string;
	ejes: { x: [number, number]; y: [number, number] };
	curvas: { etiqueta: string; x: number[]; y: number[]; estilo?: 'referencia' }[];
	columnas: string[];
	pasos: { fila: (number | string)[]; explicacion: string; marcas: Marca[] }[];
}

const SVG = 'http://www.w3.org/2000/svg';
const ANCHO = 640;
const ALTO = 360;
const MARGEN = { izq: 48, der: 16, arr: 16, aba: 32 };

function crear<K extends keyof SVGElementTagNameMap>(etiqueta: K, atributos: Record<string, string | number>) {
	const el = document.createElementNS(SVG, etiqueta);
	for (const [k, v] of Object.entries(atributos)) el.setAttribute(k, String(v));
	return el;
}

/** Marcas "bonitas" para un eje: 1, 2 o 5 × potencia de 10. */
function marcasEje(min: number, max: number, cantidad = 6): number[] {
	const crudo = (max - min) / cantidad;
	const potencia = 10 ** Math.floor(Math.log10(crudo));
	const paso = [1, 2, 5, 10].map((m) => m * potencia).find((p) => p >= crudo) ?? crudo;
	const valores: number[] = [];
	for (let v = Math.ceil(min / paso) * paso; v <= max + 1e-9; v += paso) valores.push(Number(v.toPrecision(12)));
	return valores;
}

class ExploradorIteraciones extends HTMLElement {
	#traza!: Traza;
	#paso = 0;
	#capaFondo!: SVGGElement;
	#capaMarcas!: SVGGElement;
	#deslizador!: HTMLInputElement;
	#explicacion!: HTMLElement;
	#filas!: HTMLTableRowElement[];
	#x!: (v: number) => number;
	#y!: (v: number) => number;
	#reproducir!: HTMLButtonElement;
	#temporizador: number | undefined;

	connectedCallback() {
		const datos = this.querySelector('script[type="application/json"]');
		if (!datos?.textContent || this.dataset.listo) return;
		this.#traza = JSON.parse(datos.textContent);
		this.dataset.listo = 'true';

		const { x: [x0, x1], y: [y0, y1] } = this.#traza.ejes;
		this.#x = (v) => MARGEN.izq + ((v - x0) / (x1 - x0)) * (ANCHO - MARGEN.izq - MARGEN.der);
		this.#y = (v) => ALTO - MARGEN.aba - ((v - y0) / (y1 - y0)) * (ALTO - MARGEN.arr - MARGEN.aba);

		const figura = this.querySelector('figure')!;
		// El lienzo ya ocupa su espacio en el HTML: dibujar no hace saltar la página.
		const lienzo = figura.querySelector('.explorador__lienzo') ?? figura;
		lienzo.append(this.#crearGrafico());
		figura.insertBefore(this.#crearLeyenda(), figura.querySelector('.explorador__tabla'));
		figura.insertBefore(this.#crearControles(), figura.querySelector('.explorador__tabla'));
		this.#filas = [...this.querySelectorAll<HTMLTableRowElement>('tbody tr')];
		this.#filas.forEach((fila, i) =>
			fila.addEventListener('click', () => {
				this.#pausar();
				this.irA(i);
			}),
		);
		this.irA(0);
	}

	#crearGrafico(): SVGSVGElement {
		const { ejes, curvas, titulo } = this.#traza;
		const svg = crear('svg', { viewBox: `0 0 ${ANCHO} ${ALTO}`, class: 'explorador__grafico', role: 'img' });
		const tituloSvg = crear('title', {});
		tituloSvg.textContent = `${titulo}. Los valores de cada paso están en la tabla siguiente.`;
		svg.append(tituloSvg);

		const ejesG = crear('g', { class: 'explorador__ejes' });
		for (const v of marcasEje(...ejes.x)) {
			ejesG.append(crear('line', { x1: this.#x(v), x2: this.#x(v), y1: MARGEN.arr, y2: ALTO - MARGEN.aba, class: 'rejilla' }));
			const t = crear('text', { x: this.#x(v), y: ALTO - 10, 'text-anchor': 'middle' });
			t.textContent = String(v);
			ejesG.append(t);
		}
		for (const v of marcasEje(...ejes.y)) {
			ejesG.append(crear('line', { x1: MARGEN.izq, x2: ANCHO - MARGEN.der, y1: this.#y(v), y2: this.#y(v), class: 'rejilla' }));
			const t = crear('text', { x: MARGEN.izq - 6, y: this.#y(v) + 4, 'text-anchor': 'end' });
			t.textContent = String(v);
			ejesG.append(t);
		}
		if (ejes.y[0] < 0 && ejes.y[1] > 0) {
			ejesG.append(crear('line', { x1: MARGEN.izq, x2: ANCHO - MARGEN.der, y1: this.#y(0), y2: this.#y(0), class: 'cero' }));
		}
		svg.append(ejesG);

		// Orden de dibujo: fondo (intervalos) → curvas → marcas (líneas, puntos, etiquetas).
		this.#capaFondo = crear('g', {});
		svg.append(this.#capaFondo);
		for (const curva of curvas) {
			svg.append(this.#polilinea(curva.x, curva.y, curva.estilo === 'referencia' ? 'curva referencia' : 'curva'));
		}
		this.#capaMarcas = crear('g', {});
		svg.append(this.#capaMarcas);
		return svg;
	}

	/** Leyenda en palabras (no solo colores), generada a partir de la traza. */
	#crearLeyenda(): HTMLElement {
		const { curvas, pasos } = this.#traza;
		const tipos = new Set(pasos.flatMap((p) => p.marcas.map((m) => m.tipo)));
		const items = curvas.map((c) => `${c.etiqueta}: ${c.estilo === 'referencia' ? 'línea punteada' : 'línea continua'}`);
		if (tipos.has('curva')) items.push('paso actual: línea gruesa de color');
		if (tipos.has('intervalo')) items.push('intervalo actual: zona sombreada');
		const lista = document.createElement('ul');
		lista.className = 'explorador__leyenda';
		lista.setAttribute('aria-label', 'Leyenda del gráfico');
		for (const texto of items) {
			const li = document.createElement('li');
			li.textContent = texto;
			lista.append(li);
		}
		return lista;
	}

	#polilinea(xs: number[], ys: number[], clase: string) {
		const puntos = xs.map((x, i) => `${this.#x(x).toFixed(1)},${this.#y(ys[i]).toFixed(1)}`).join(' ');
		return crear('polyline', { points: puntos, class: clase });
	}

	#crearControles(): HTMLElement {
		const total = this.#traza.pasos.length;
		const id = `paso-${this.dataset.traza}`;
		const contenedor = document.createElement('div');
		contenedor.className = 'explorador__controles';
		contenedor.innerHTML = `
			<button type="button" data-accion="reproducir">Reproducir pasos</button>
			<button type="button" data-ir="-1">Anterior</button>
			<label for="${id}">Paso</label>
			<input type="range" id="${id}" min="1" max="${total}" step="1" value="1">
			<button type="button" data-ir="1">Siguiente</button>
			<p class="explorador__explicacion" aria-live="polite"></p>`;
		this.#deslizador = contenedor.querySelector('input')!;
		this.#explicacion = contenedor.querySelector('.explorador__explicacion')!;
		this.#reproducir = contenedor.querySelector('[data-accion="reproducir"]')!;
		this.#deslizador.addEventListener('input', () => {
			this.#pausar();
			this.irA(Number(this.#deslizador.value) - 1);
		});
		contenedor.querySelectorAll<HTMLButtonElement>('[data-ir]').forEach((b) =>
			b.addEventListener('click', () => {
				this.#pausar();
				this.irA(this.#paso + Number(b.dataset.ir));
			}),
		);
		this.#reproducir.addEventListener('click', () => (this.#temporizador ? this.#pausar() : this.#reproducirPasos()));
		return contenedor;
	}

	/** Avanza un paso cada 1.8 s (tiempo para leer la explicación) y se detiene en el último. */
	#reproducirPasos() {
		const total = this.#traza.pasos.length;
		if (this.#paso >= total - 1) this.irA(0); // si ya estaba al final, vuelve a empezar
		this.#reproducir.textContent = 'Pausar';
		// Mientras avanza solo, el lector de pantalla no lee cada paso (hablaría cada 1.8 s sin pausa).
		this.#explicacion.setAttribute('aria-live', 'off');
		this.#temporizador = window.setInterval(() => {
			this.irA(this.#paso + 1);
			if (this.#paso >= total - 1) this.#pausar();
		}, 1800);
	}

	#pausar() {
		if (!this.#temporizador) return;
		window.clearInterval(this.#temporizador);
		this.#temporizador = undefined;
		this.#reproducir.textContent = 'Reproducir pasos';
		// Vuelve a anunciar la explicación (estuvo en silencio mientras avanzaba solo).
		this.#explicacion.setAttribute('aria-live', 'polite');
		this.#explicacion.textContent = this.#traza.pasos[this.#paso].explicacion;
	}

	disconnectedCallback() {
		this.#pausar();
	}

	irA(indice: number) {
		const total = this.#traza.pasos.length;
		this.#paso = Math.max(0, Math.min(total - 1, indice));
		const paso = this.#traza.pasos[this.#paso];

		this.#deslizador.value = String(this.#paso + 1);
		this.#deslizador.style.setProperty('--progreso', `${total > 1 ? (this.#paso / (total - 1)) * 100 : 100}%`);
		this.#deslizador.setAttribute('aria-valuetext', `Paso ${this.#paso + 1} de ${total}`);
		this.#explicacion.textContent = paso.explicacion;
		this.#filas.forEach((fila, i) => (i === this.#paso ? fila.setAttribute('aria-current', 'step') : fila.removeAttribute('aria-current')));

		const esFondo = (m: Marca) => m.tipo === 'intervalo';
		transformar(this.#capaFondo, paso.marcas.filter(esFondo).flatMap((m) => this.#dibujar(m)));
		transformar(this.#capaMarcas, paso.marcas.filter((m) => !esFondo(m)).flatMap((m) => this.#dibujar(m)));
	}

	#dibujar(m: Marca): SVGElement[] {
		const { arr, aba } = MARGEN;
		switch (m.tipo) {
			case 'intervalo':
				return [crear('rect', { x: this.#x(m.desde), y: arr, width: this.#x(m.hasta) - this.#x(m.desde), height: ALTO - arr - aba, class: 'intervalo' })];
			case 'linea_v': {
				// La posición va en transform (no en x1/x2) para que el cambio de paso se pueda animar con CSS.
				const linea = crear('line', { x1: 0, x2: 0, y1: arr, y2: ALTO - aba, class: 'linea-v', style: `transform: translate(${this.#x(m.x).toFixed(1)}px, 0)` });
				return m.etiqueta ? [linea, this.#etiqueta(m.etiqueta, this.#x(m.x), arr + 14)] : [linea];
			}
			case 'punto': {
				const punto = crear('circle', { cx: this.#x(m.x), cy: this.#y(m.y), r: 6, class: 'punto' });
				return m.etiqueta ? [punto, this.#etiqueta(m.etiqueta, this.#x(m.x) + 10, this.#y(m.y) - 10)] : [punto];
			}
			case 'curva':
				return [this.#polilinea(m.x, m.y, 'curva-paso')];
		}
	}

	#etiqueta(texto: string, x: number, y: number) {
		const t = crear('text', { x: 0, y: 0, class: 'etiqueta', 'text-anchor': 'middle', style: `transform: translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)` });
		t.textContent = texto;
		return t;
	}
}

/**
 * Pone en `capa` los elementos `nuevos`. Si el paso anterior tenía las mismas piezas (mismo tipo y clase,
 * en el mismo orden), las reutiliza cambiando solo sus atributos: así CSS puede animar el paso de una
 * posición a otra. Si cambió la forma del dibujo, lo reemplaza entero.
 */
function transformar(capa: SVGGElement, nuevos: SVGElement[]) {
	const viejos = [...capa.children] as SVGElement[];
	const iguales =
		viejos.length === nuevos.length &&
		viejos.every((v, i) => v.tagName === nuevos[i].tagName && v.getAttribute('class') === nuevos[i].getAttribute('class'));
	if (!iguales) {
		capa.replaceChildren(...nuevos);
		return;
	}
	viejos.forEach((v, i) => {
		const n = nuevos[i];
		for (const { name } of [...v.attributes]) if (!n.hasAttribute(name)) v.removeAttribute(name);
		for (const { name, value } of [...n.attributes]) if (v.getAttribute(name) !== value) v.setAttribute(name, value);
		if (v.textContent !== n.textContent) v.textContent = n.textContent;
	});
}

customElements.define('explorador-iteraciones', ExploradorIteraciones);
