import { test } from 'node:test';
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import { VFile } from 'vfile';
import remarkLeccion from '../src/lib/remark-leccion.mjs';

const md = '## 4. Míralo\n\nTexto 4.\n\n## 7. El código mínimo\n\nTexto 7.\n\n## 8. Pruébalo\n\nTexto 8.\n\n## 9. ¿Cuándo falla?\n';

const procesar = (frontmatter) => {
	const proc = unified().use(remarkParse).use(remarkLeccion);
	const archivo = new VFile({ value: md, data: { astro: { frontmatter } } });
	return proc.runSync(proc.parse(archivo), archivo);
};

test('inserta gráfico, código y editor (con su salida) al final de las secciones 4, 7 y 8', () => {
	const tipos = procesar({ title: 'Bisección', codigo: 'u02_biseccion.py' }).children.map((n) =>
		n.type === 'html' ? n.value.match(/<([a-z-]+)/)[1] : n.type,
	);
	assert.deepEqual(tipos, [
		'heading', 'paragraph', 'explorador-iteraciones',
		'heading', 'paragraph', 'code',
		'heading', 'paragraph', 'editor-python',
		'heading',
	]);
});

test('sin campo codigo no cambia nada', () => {
	assert.equal(procesar({ title: 'Sin código' }).children.length, 7);
});

test('si el archivo de código no existe, falla con un mensaje claro', () => {
	assert.throws(() => procesar({ title: 'X', codigo: 'no_existe.py' }), /pide el código que no existe/);
});

test('el editor trae la salida calculada al publicar', () => {
	const editor = procesar({ title: 'Bisección', codigo: 'u02_biseccion.py' }).children.find(
		(n) => n.type === 'html' && n.value.includes('<editor-python'),
	);
	assert.match(editor.value, /raíz aproximada: 1\.36/);
});
