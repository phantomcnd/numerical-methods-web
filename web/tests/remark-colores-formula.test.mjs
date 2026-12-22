import { test } from 'node:test';
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';
import remarkColoresFormula, { colorearFormula } from '../src/lib/remark-colores-formula.mjs';

const procesar = (md) => {
	const proc = unified().use(remarkParse).use(remarkMath).use(remarkColoresFormula);
	return proc.runSync(proc.parse(md));
};

test('une cada término con su explicación y prefiere las piezas a la fracción entera', () => {
	const { formula, colores } = colorearFormula('x_{n+1} = x_n - \\frac{f(x_n)}{f\'(x_n)}', [
		['x_n'], ['f(x_n)'], ["f'(x_n)"], ['\\frac{f(x_n)}{f\'(x_n)}'], ['x_{n+1}'],
	]);
	assert.deepEqual(colores, [1, 2, 3, null, 4]);
	assert.equal(
		formula,
		"\\htmlClass{mn-t4}{x_{n+1}} = \\htmlClass{mn-t1}{x_n} - \\frac{\\htmlClass{mn-t2}{f(x_n)}}{\\htmlClass{mn-t3}{f'(x_n)}}",
	);
});

test('no parte comandos ni variables: "a" no está dentro de \\frac y "x" no es "x_n"', () => {
	const { formula, colores } = colorearFormula('c = \\frac{a+b}{2} + x_n', [['a'], ['x'], ['c']]);
	assert.deepEqual(colores, [1, null, 2]);
	assert.equal(formula, '\\htmlClass{mn-t2}{c} = \\frac{\\htmlClass{mn-t1}{a}+b}{2} + x_n');
});

test('usa el lado izquierdo de "=" y pone llaves tras "_" para no romper el subíndice', () => {
	const { formula } = colorearFormula('f_n + \\lambda', [['n'], ['\\lambda = 2']]);
	assert.equal(formula, 'f_{\\htmlClass{mn-t1}{n}} + \\htmlClass{mn-t2}{\\lambda}');
});

test('los términos que no están en la fórmula quedan sin color; máximo 4 colores', () => {
	const { colores } = colorearFormula('a + b + c + d + e', [['z'], ['a'], ['b'], ['c'], ['d'], ['e']]);
	assert.deepEqual(colores, [null, 1, 2, 3, 4, null]);
});

test('en la lección: colorea la fórmula de la sección 6 y marca los puntos de la lista', () => {
	const md = '## 5. A mano\n\n$$\na + b\n$$\n\n- $a$: no es la sección 6.\n\n## 6. La fórmula\n\n$$\nc = a + b\n$$\n\n' +
		'- $a$ y $b$: los sumandos.\n- **Error**: sin término.\n- $c$: el resultado.\n';
	const arbol = procesar(md);
	const [m5, m6] = arbol.children.filter((n) => n.type === 'math');
	assert.equal(m5.value, 'a + b'); // otras secciones no cambian
	assert.equal(m6.value, '\\htmlClass{mn-t2}{c} = \\htmlClass{mn-t1}{a} + \\htmlClass{mn-t1}{b}');
	const lista = arbol.children.filter((n) => n.type === 'list').at(-1);
	assert.deepEqual(lista.children.map((li) => li.data?.hProperties?.className ?? null), [
		['termino', 'termino--1'], null, ['termino', 'termino--2'],
	]);
	assert.equal(lista.children[0].children[0].children[0].value, '\\htmlClass{mn-t1}{a}');
});

test('en la lista colorea solo el lado izquierdo de una definición', () => {
	const md = '## 6. La fórmula\n\n$$\nu = \\lambda + 1\n$$\n\n- $\\lambda = \\dfrac{a}{b}$: rapidez.\n';
	const lista = procesar(md).children.find((n) => n.type === 'list');
	assert.equal(lista.children[0].children[0].children[0].value, '\\htmlClass{mn-t1}{\\lambda} = \\dfrac{a}{b}');
});
