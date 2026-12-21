import { test } from 'node:test';
import assert from 'node:assert/strict';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkSecciones from '../src/lib/remark-secciones.mjs';

const procesar = (md) => {
	const proc = unified().use(remarkParse).use(remarkSecciones);
	return proc.runSync(proc.parse(md));
};
const props = (n) => n.data?.hProperties ?? {};
const clases = (n) => props(n).className ?? [];

const md =
	'Intro.\n\n## 1. El problema\n\nTexto 1.\n\n## 2. La idea en una frase\n\nIdea.\n\n' +
	'## 9. ¿Cuándo falla?\n\n- caso\n\n## 12. Practica y resume\n\nResumen.\n\n## Notas\n\nFuera.\n';

test('agrupa cada apartado numerado en un <section> con su número y su tipo', () => {
	const hijos = procesar(md).children;
	const secciones = hijos.filter((n) => n.data?.hName === 'section');
	assert.deepEqual(
		secciones.map((s) => [props(s).dataSeccion, props(s).dataTipo]),
		[['1', 'problema'], ['2', 'idea'], ['9', 'falla'], ['12', 'resumen']],
	);
	// Lo que va antes del primer apartado y después de un título sin número queda fuera
	assert.equal(hijos[0].type, 'paragraph');
	assert.equal(hijos.at(-2).type, 'heading');
	assert.equal(hijos.at(-1).type, 'paragraph');
});

test('el número queda en el título para el índice, pero oculto a la vista', () => {
	const seccion = procesar(md).children.find((n) => props(n).dataSeccion === '1');
	const titulo = seccion.children.find((n) => n.type === 'heading');
	assert.deepEqual(clases(titulo.children[0]), ['sr-only']);
	assert.equal(titulo.children[0].children[0].value, '1. ');
	assert.equal(titulo.children[1].value, 'El problema');
	const estacion = seccion.children.find((n) => clases(n).includes('seccion__estacion'));
	assert.equal(estacion.children[0].value, '01');
	assert.equal(props(estacion).ariaHidden, 'true');
});

test('anuncia la fase en su primer apartado', () => {
	const hijos = procesar(md).children;
	const fase = (n) => hijos.find((s) => props(s).dataSeccion === n).children.find((c) => clases(c).includes('seccion__fase'));
	assert.equal(fase('1').children[0].value, 'Entender');
	assert.equal(fase('9').children[0].value, 'Ir más allá');
	assert.equal(fase('2'), undefined);
});

test('idea, falla y resumen van en su ficha; «Cuidado» lleva ícono y texto', () => {
	const hijos = procesar(md).children;
	const ficha = (n) => hijos.find((s) => props(s).dataSeccion === n).children.find((c) => clases(c).includes('destacado'));
	assert.deepEqual(clases(ficha('2')), ['destacado', 'destacado--idea']);
	assert.equal(ficha('2').children[0].type, 'paragraph');
	assert.match(ficha('9').children[0].value, /<svg[^>]*aria-hidden="true".*Cuidado/);
	assert.match(ficha('12').children[0].value, /Ficha de repaso/);
	assert.equal(ficha('1'), undefined);
});

test('una página sin apartados numerados no cambia', () => {
	const arbol = procesar('Hola.\n\n## Unidades\n\nLista.\n');
	assert.deepEqual(arbol.children.map((n) => n.type), ['paragraph', 'heading', 'paragraph']);
});
