// <editor-python>: edita y ejecuta Python en el navegador con Pyodide.
//
// La salida del ejemplo ya viene calculada desde la compilación. Pyodide (~6 MB) se descarga
// solo cuando el estudiante muestra intención (toca el editor o pulsa «Ejecutar»), dentro de un
// Web Worker para no congelar la página. «Detener» termina el worker (sirve para bucles infinitos).

type Mensaje = { tipo: 'listo' } | { tipo: 'salida'; texto: string } | { tipo: 'error'; texto: string } | { tipo: 'fin' };

class EditorPython extends HTMLElement {
	#worker: Worker | null = null;
	#original = '';
	#salidaOriginal = '';
	#estadoOriginal = '';
	#area!: HTMLTextAreaElement;
	#salida!: HTMLElement;
	#estado!: HTMLElement;
	#progreso!: HTMLProgressElement;
	#botones!: Record<'ejecutar' | 'detener' | 'restablecer', HTMLButtonElement>;

	connectedCallback() {
		if (this.dataset.listo) return;
		this.dataset.listo = 'true';
		this.#area = this.querySelector('textarea')!;
		this.#salida = this.querySelector('.editor__salida')!;
		this.#estado = this.querySelector('.editor__estado')!;
		this.#progreso = this.querySelector('progress')!;
		this.#original = this.#area.value;
		this.#salidaOriginal = this.#salida.textContent ?? '';
		this.#estadoOriginal = this.#estado.textContent ?? '';
		const boton = (a: string) => this.querySelector<HTMLButtonElement>(`[data-accion="${a}"]`)!;
		this.#botones = { ejecutar: boton('ejecutar'), detener: boton('detener'), restablecer: boton('restablecer') };

		this.#botones.ejecutar.addEventListener('click', () => this.ejecutar());
		this.#botones.detener.addEventListener('click', () => this.detener());
		this.#botones.restablecer.addEventListener('click', () => {
			this.#area.value = this.#original;
			this.#salida.textContent = this.#salidaOriginal;
			this.#estado.textContent = this.#estadoOriginal || 'Código restablecido.';
		});
		this.#area.addEventListener('keydown', (e) => this.#teclas(e));
		// Intención de editar: empieza a descargar Python en segundo plano.
		this.#area.addEventListener('focus', () => this.#precargar(), { once: true });
	}

	/** Tab inserta 4 espacios; Esc libera el foco para que Tab salga del editor. */
	#teclas(e: KeyboardEvent) {
		if (e.key === 'Escape') {
			this.#area.dataset.salir = 'true';
			return;
		}
		if (e.key !== 'Tab' || this.#area.dataset.salir) {
			delete this.#area.dataset.salir;
			return;
		}
		e.preventDefault();
		const { selectionStart: i, selectionEnd: f, value } = this.#area;
		this.#area.value = `${value.slice(0, i)}    ${value.slice(f)}`;
		this.#area.selectionStart = this.#area.selectionEnd = i + 4;
	}

	#crearWorker(): Worker {
		const worker = new Worker(new URL('./pyodide.worker.ts', import.meta.url), { type: 'module' });
		worker.addEventListener('message', (e: MessageEvent<Mensaje>) => {
			const m = e.data;
			if (m.tipo === 'listo') {
				this.#cargando = false;
				this.#progreso.hidden = true;
			}
			if (m.tipo === 'salida') this.#salida.textContent += `${m.texto}\n`;
			if (m.tipo === 'error') this.#salida.textContent += `Error:\n${m.texto}\n`;
			if (m.tipo === 'fin' || m.tipo === 'error') this.#terminar(m.tipo === 'error' ? 'Terminó con un error.' : 'Ejecución terminada.');
		});
		worker.addEventListener('error', () => this.#terminar('No se pudo cargar Python. Revisa tu conexión a internet.'));
		return worker;
	}

	#cargando = false;

	#precargar() {
		if (this.#worker) return;
		this.#worker = this.#crearWorker();
		this.#cargando = true;
		this.#worker.postMessage({ precargar: true });
	}

	ejecutar() {
		const primeraVez = !this.#worker || this.#cargando;
		this.#worker ??= this.#crearWorker();
		this.#salida.textContent = '';
		this.#progreso.hidden = !primeraVez;
		this.#estado.textContent = primeraVez
			? 'Descargando Python en el navegador (unos 6 MB, solo la primera vez; en el celular puede tardar más de 30 s)…'
			: 'Ejecutando…';
		this.#botones.ejecutar.disabled = true;
		this.#botones.detener.disabled = false;
		this.#worker.postMessage({ codigo: this.#area.value });
	}

	detener() {
		this.#worker?.terminate();
		this.#worker = null;
		this.#cargando = false;
		this.#terminar('Ejecución detenida.');
	}

	#terminar(mensaje: string) {
		this.#progreso.hidden = true;
		this.#estado.textContent = mensaje;
		this.#botones.ejecutar.disabled = false;
		this.#botones.detener.disabled = true;
	}
}

customElements.define('editor-python', EditorPython);
