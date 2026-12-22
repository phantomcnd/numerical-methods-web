// Datos de las lecciones que usan varios componentes: el orden del recorrido y la miniatura de cada una.
import { getCollection, type CollectionEntry } from 'astro:content';
import { miniatura } from './miniatura.mjs';

// Trazas de los gráficos paso a paso: de ellas sale la miniatura de cada lección.
const trazas = import.meta.glob<{ default: Parameters<typeof miniatura>[0] }>('../data/trazas/*.json', { eager: true });
const nombre = (codigo: string) => codigo.replace(/\.py$/, '');

/** ¿La lección tiene gráfico paso a paso? */
export const tieneGrafico = (codigo?: string | null) => Boolean(codigo && trazas[`../data/trazas/${nombre(codigo)}.json`]);

/** SVG de la miniatura de la lección (o null si no tiene gráfico). */
export function miniaturaDe(codigo?: string | null): string | null {
	if (!codigo) return null;
	const traza = trazas[`../data/trazas/${nombre(codigo)}.json`];
	return traza ? miniatura(traza.default) : null;
}

export type Leccion = CollectionEntry<'docs'>;
export type Unidad = CollectionEntry<'unidades'>;

/** Unidades en orden y lecciones publicadas en el orden del recorrido (unidad, luego lección). */
export async function recorrido(): Promise<{ unidades: Unidad[]; lecciones: Leccion[] }> {
	const unidades = (await getCollection('unidades')).sort((a, b) => a.data.orden - b.data.orden);
	const orden = new Map(unidades.map((u) => [u.id, u.data.orden]));
	const lecciones = (await getCollection('docs', (e) => Boolean(e.data.unidad) && !e.data.borrador)).sort(
		(a, b) => (orden.get(a.data.unidad!.id) ?? 0) - (orden.get(b.data.unidad!.id) ?? 0) || a.data.orden - b.data.orden,
	);
	return { unidades, lecciones };
}

/** Dirección de una página del sitio, con la base de GitHub Pages. */
export const enlace = (id: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${id}/`;
