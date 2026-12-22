import { test } from 'node:test';
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkGfm from 'remark-gfm';
import remarkTablasLectura, { esNumero } from '../src/lib/remark-tablas-lectura.mjs';

const procesar = (md) => {
	const proc = unified().use(remarkParse).use(remarkGfm).use(remarkTablasLectura);
	return proc.runSync(proc.parse(md));
};
const clases = (celda) => celda.data?.hProperties?.className ?? [];

test('reconoce números con signo, decimales, notación científica y porcentaje', () => {
	for (const t of ['2', '−0.5', '1.36523', '1e-6', '12 %', '.5']) assert.ok(esNumero(t), t);
	for (const t of ['Sí', 'x', '1.2.3', '']) assert.ok(!esNumero(t), t);
});

test('alinea a la derecha las columnas numéricas y respeta la alineación elegida', () => {
	const md = '| Paso | x | nota |\n|:---:|---|---|\n| 1 | 2.5 | baja |\n| 2 | −0.25 | sube |\n';
	const tabla = procesar(md).children[0];
	assert.deepEqual(tabla.align, ['center', 'right', null]);
});

test('en "Compáralo" marca la columna del método de la lección (la cabecera sin enlace)', () => {
	const md = '## 11. Compáralo\n\n| | [Bisección](../biseccion/) | Newton |\n|---|---|---|\n| Iteraciones | 10 | 4 |\n';
	const tabla = procesar(md).children.find((n) => n.type === 'table');
	for (const fila of tabla.children) {
		assert.deepEqual(clases(fila.children[2]), ['es-actual']);
		assert.deepEqual(clases(fila.children[1]), []);
	}
});

test('fuera de "Compáralo" no marca columnas', () => {
	const md = '## 5. A mano\n\n| | [Bisección](../biseccion/) | Newton |\n|---|---|---|\n| a | 1 | 2 |\n';
	const tabla = procesar(md).children.find((n) => n.type === 'table');
	assert.deepEqual(clases(tabla.children[0].children[2]), []);
});

test('si la primera cabecera está vacía, la primera columna son encabezados de fila', () => {
	const md = '| | A | B |\n|---|---|---|\n| Iteraciones | 10 | 4 |\n';
	const tabla = procesar(md).children[0];
	const celda = tabla.children[1].children[0];
	assert.equal(celda.data.hName, 'th');
	assert.equal(celda.data.hProperties.scope, 'row');
	// Con cabecera escrita no cambia nada
	const otra = procesar('| Paso | x |\n|---|---|\n| 1 | 2 |\n').children[0];
	assert.equal(otra.children[1].children[0].data?.hName, undefined);
});
