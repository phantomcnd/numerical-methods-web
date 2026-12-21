import { test } from 'node:test';
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkTablasKeystatic from '../src/lib/remark-tablas-keystatic.mjs';

const arbol = (md) => {
	const proc = unified().use(remarkParse).use(remarkTablasKeystatic);
	return proc.runSync(proc.parse(md), md);
};

test('convierte una tabla del panel en tabla Markdown', () => {
	const t = arbol('antes\n\n{% table %}\n- A\n- B\n---\n- 1\n- 2\n{% /table %}\n\ndespués\n');
	assert.deepEqual(t.children.map((n) => n.type), ['paragraph', 'table', 'paragraph']);
	const [tabla] = t.children.filter((n) => n.type === 'table');
	assert.equal(tabla.children.length, 2);
	assert.equal(tabla.children[1].children[1].children[0].value, '2'); // sin "{% /table %}" pegado
});

test('respeta celdas vacías', () => {
	const t = arbol('{% table %}\n- \n- X\n---\n- a\n- b\n{% /table %}\n');
	const tabla = t.children[0];
	assert.equal(tabla.type, 'table');
	assert.equal(tabla.children[0].children.length, 2);
});

test('no toca el texto normal', () => {
	const t = arbol('- uno\n- dos\n\n---\n\npárrafo\n');
	assert.deepEqual(t.children.map((n) => n.type), ['list', 'thematicBreak', 'paragraph']);
});

test('la primera celda vacía no rompe la tabla y las fórmulas siguen siendo texto de la celda', () => {
	const t = arbol('{% table %}\n- \n- Bisección\n---\n- Velocidad\n- $O(1/2^n)$\n{% /table %}\n');
	assert.equal(t.children.length, 1);
	assert.equal(t.children[0].children[1].children[1].children[0].value, '$O(1/2^n)$');
});
