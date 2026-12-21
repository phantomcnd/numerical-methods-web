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

if (errores) process.exit(1);
console.log('✓ Todas las lecciones publicadas tienen sus 12 apartados.');
