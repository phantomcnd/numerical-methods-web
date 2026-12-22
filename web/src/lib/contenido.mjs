// Lee el contenido editable (archivos YAML/MDX) para configurar el sitio.
// Así el menú y el título cambian desde el panel de edición, sin tocar código.
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'yaml';

const RAIZ = path.resolve(import.meta.dirname, '../content');
const DIR_UNIDADES = path.join(RAIZ, 'unidades');
const DIR_LECCIONES = path.join(RAIZ, 'docs/lecciones');

function leerYaml(archivo) {
	return parse(fs.readFileSync(archivo, 'utf8')) ?? {};
}

function leerFrontmatter(archivo) {
	const texto = fs.readFileSync(archivo, 'utf8');
	const bloque = texto.match(/^---\r?\n([\s\S]*?)\r?\n---/);
	return bloque ? (parse(bloque[1]) ?? {}) : {};
}

function listar(dir, extensiones) {
	if (!fs.existsSync(dir)) return [];
	return fs
		.readdirSync(dir)
		.filter((nombre) => extensiones.includes(path.extname(nombre)))
		.map((nombre) => ({ id: path.parse(nombre).name, archivo: path.join(dir, nombre) }));
}

export function leerSitio() {
	const archivo = path.join(RAIZ, 'sitio/sitio.yaml');
	return { titulo: 'Métodos Numéricos', descripcion: '', ...leerYaml(archivo) };
}

/** Un grupo por unidad (ordenadas por `orden`) con sus lecciones (ordenadas por `orden`). */
export function construirSidebar() {
	const unidades = listar(DIR_UNIDADES, ['.yaml', '.yml'])
		.map(({ id, archivo }) => ({ id, ...leerYaml(archivo) }))
		.sort((a, b) => (a.orden ?? 0) - (b.orden ?? 0));

	const lecciones = listar(DIR_LECCIONES, ['.mdx', '.md'])
		.map(({ id, archivo }) => ({ id, ...leerFrontmatter(archivo) }))
		.filter((l) => !l.borrador)
		.sort((a, b) => (a.orden ?? 100) - (b.orden ?? 100));

	const grupos = unidades
		.map((unidad) => ({
			label: unidad.titulo ?? unidad.id,
			collapsed: true,
			items: lecciones
				.filter((l) => l.unidad === unidad.id)
				// data-tono: el menú pinta cada unidad con su color (tema.css y componentes.css)
				.map((l) => ({ slug: `lecciones/${l.id}`, attrs: { 'data-tono': unidad.tono ?? 'azul' } })),
		}))
		.filter((grupo) => grupo.items.length > 0);

	return [{ label: 'Inicio', link: '/' }, ...grupos];
}
