// Íconos Phosphor (licencia MIT), variante "duotono": trazo en un color y relleno suave del mismo tono.
// Se leen al compilar y se insertan como SVG dentro del HTML: no se descarga nada aparte.
// Todos son decorativos (aria-hidden): el texto al lado siempre dice lo mismo.
// Lista completa de nombres: https://phosphoricons.com
import fs from 'node:fs';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const cache = new Map();

/** SVG del ícono `nombre` (p. ej. "lightbulb"). Falla la compilación si el nombre no existe. */
export function svgIcono(nombre) {
	if (!cache.has(nombre)) {
		let archivo;
		try {
			archivo = require.resolve(`@phosphor-icons/core/duotone/${nombre}-duotone.svg`);
		} catch {
			throw new Error(`No existe el ícono "${nombre}". Búscalo en https://phosphoricons.com`);
		}
		const svg = fs
			.readFileSync(archivo, 'utf8')
			.replace(/ xmlns="[^"]+"/, '')
			.replace('<svg ', '<svg aria-hidden="true" focusable="false" ');
		cache.set(nombre, svg);
	}
	return cache.get(nombre);
}

/** El ícono envuelto en un <span class="ico ...">, listo para poner junto a un texto. */
export const icono = (nombre, clase = '') => `<span class="ico${clase ? ` ${clase}` : ''}" aria-hidden="true">${svgIcono(nombre)}</span>`;

/** Ícono de cada apartado de la lección (plantilla de 12 apartados). */
export const ICONOS_APARTADO = {
	1: 'question', 2: 'lightbulb', 3: 'chats-circle', 4: 'eye', 5: 'pencil-simple-line', 6: 'function',
	7: 'code', 8: 'play', 9: 'warning', 10: 'cpu', 11: 'scales', 12: 'check-circle',
};

/** Tonos disponibles para las unidades (los colores están en tema.css). */
export const TONOS = /** @type {const} */ (['azul', 'violeta', 'naranja', 'verde', 'magenta', 'lima', 'cian', 'coral', 'indigo']);
