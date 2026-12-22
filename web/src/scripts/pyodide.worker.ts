// Web Worker que ejecuta Python con Pyodide.
// Versión fijada: actualizarla aquí (y probar) cuando Dependabot avise de una nueva.
const VERSION_PYODIDE = '314.0.8';
const URL_PYODIDE = `https://cdn.jsdelivr.net/pyodide/v${VERSION_PYODIDE}/full/`;

type Pyodide = {
	setStdout(o: { batched: (s: string) => void }): void;
	setStderr(o: { batched: (s: string) => void }): void;
	loadPackagesFromImports(
		codigo: string,
		opciones?: { messageCallback?: (m: string) => void; errorCallback?: (m: string) => void },
	): Promise<void>;
	runPythonAsync(codigo: string, opciones?: { globals?: unknown }): Promise<unknown>;
	globals: { get(nombre: string): () => unknown };
};

let pyodide: Promise<Pyodide> | null = null;

async function cargar(): Promise<Pyodide> {
	const modulo = await import(/* @vite-ignore */ `${URL_PYODIDE}pyodide.mjs`);
	const py: Pyodide = await modulo.loadPyodide({ indexURL: URL_PYODIDE });
	py.setStdout({ batched: (texto) => postMessage({ tipo: 'salida', texto }) });
	py.setStderr({ batched: (texto) => postMessage({ tipo: 'salida', texto }) });
	postMessage({ tipo: 'listo' });
	return py;
}

/** Deja solo la parte útil del error de Python (sin las líneas internas de Pyodide). */
function limpiarError(error: unknown): string {
	const texto = String((error as Error)?.message ?? error);
	const inicio = texto.indexOf('File "<exec>"');
	return (inicio >= 0 ? texto.slice(inicio) : texto).trim();
}

addEventListener('message', async (e: MessageEvent<{ codigo?: string; precargar?: boolean }>) => {
	try {
		pyodide ??= cargar().catch((error) => {
			pyodide = null; // permite reintentar en la siguiente ejecución (p. ej., si no había internet)
			throw error;
		});
		const py = await pyodide;
		if (e.data.precargar || !e.data.codigo) return;
		// Los avisos de descarga ("Loading numpy") no deben mezclarse con lo que imprime el programa.
		await py.loadPackagesFromImports(e.data.codigo, {
			messageCallback: () => {},
			errorCallback: (texto) => postMessage({ tipo: 'salida', texto }),
		});
		// Cada ejecución empieza con variables limpias.
		await py.runPythonAsync(e.data.codigo, { globals: py.globals.get('dict')() });
		postMessage({ tipo: 'fin' });
	} catch (error) {
		postMessage({ tipo: 'error', texto: limpiarError(error) });
	}
});
