// Verifica que cada lección publicada tenga los 12 apartados de la plantilla, en orden.
import fs from 'node:fs';
import path from 'node:path';
import { parse } from 'yaml';

const DIR = path.resolve(import.meta.dirname, '../src/content/docs/lecciones');
const APARTADOS = 12;
let errores = 0;

for (const nombre of fs.readdirSync(DIR).filter((n) => /\.mdx?$/.test(n))) {
	const texto = fs.readFileSync(path.join(DIR, nombre), 'utf8');
	const fm = parse(texto.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? '') ?? {};
	if (fm.borrador) continue;

	const numeros = [...texto.matchAll(/^## (\d+)\. /gm)].map((m) => Number(m[1]));
	const esperado = Array.from({ length: APARTADOS }, (_, i) => i + 1);
	if (numeros.join() !== esperado.join()) {
		console.error(`✗ ${nombre}: apartados encontrados [${numeros.join(', ')}], se esperan 1 a ${APARTADOS}`);
		errores++;
	}
	for (const campo of ['unidad', 'idea', 'description']) {
		if (!fm[campo]) {
			console.error(`✗ ${nombre}: falta el campo "${campo}"`);
			errores++;
		}
	}
}

// Enlaces internos absolutos ("](/...") se rompen en GitHub Pages, que publica en una subcarpeta.
const DIR_DOCS = path.resolve(import.meta.dirname, '../src/content/docs');
const archivosDocs = fs.readdirSync(DIR_DOCS, { recursive: true }).filter((n) => /\.mdx?$/.test(n));
for (const nombre of archivosDocs) {
	const texto = fs.readFileSync(path.join(DIR_DOCS, nombre), 'utf8');
	for (const [enlace] of texto.matchAll(/\]\(\/[^)]*\)/g)) {
		console.error(`✗ ${nombre}: enlace absoluto ${enlace}. Usa uno relativo, p. ej. ](../otra-leccion/)`);
		errores++;
	}
}

if (errores) process.exit(1);
console.log('✓ Todas las lecciones publicadas tienen sus 12 apartados.');
