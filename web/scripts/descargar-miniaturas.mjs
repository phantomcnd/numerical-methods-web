// Descarga la miniatura de cada video de las lecciones (campo `videos`) a public/videos/<id>.webp.
// Se aloja en el sitio para que la página no pida nada a YouTube hasta que la persona pulse el video.
// Uso: npm run miniaturas   (solo descarga las que faltan)
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';
import { parse } from 'yaml';

const WEB = path.resolve(import.meta.dirname, '..');
const DIR_LECCIONES = path.join(WEB, 'src/content/docs/lecciones');
const DIR_SALIDA = path.join(WEB, 'public/videos');
fs.mkdirSync(DIR_SALIDA, { recursive: true });

const ids = new Set();
for (const nombre of fs.readdirSync(DIR_LECCIONES).filter((n) => /\.mdx?$/.test(n))) {
	const texto = fs.readFileSync(path.join(DIR_LECCIONES, nombre), 'utf8');
	const fm = parse(texto.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? '') ?? {};
	for (const v of fm.videos ?? []) ids.add(v.id);
}

let nuevas = 0;
for (const id of ids) {
	const destino = path.join(DIR_SALIDA, `${id}.webp`);
	if (fs.existsSync(destino)) continue;
	const respuesta = await fetch(`https://i.ytimg.com/vi/${encodeURIComponent(id)}/hqdefault.jpg`);
	if (!respuesta.ok) {
		console.error(`✗ ${id}: YouTube respondió ${respuesta.status}. ¿Está bien escrito el id?`);
		process.exitCode = 1;
		continue;
	}
	// hqdefault mide 480 × 360 con franjas negras arriba y abajo: se recorta al centro, en 16:9.
	await sharp(Buffer.from(await respuesta.arrayBuffer())).resize(480, 270, { fit: 'cover' }).webp({ quality: 72 }).toFile(destino);
	nuevas++;
}
console.log(`${ids.size} videos, ${nuevas} miniaturas nuevas`);
