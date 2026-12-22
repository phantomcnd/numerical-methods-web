// Panel de edición: http://localhost:4321/keystatic (con `npm run dev`).
// Cada colección de aquí aparece en el panel como un formulario.
// Si agregas un campo aquí, agrégalo también en src/content.config.ts.
import { config, collection, singleton, fields } from '@keystatic/core';

const imagenes = {
	directory: 'src/assets/lecciones',
	publicPath: '../../../assets/lecciones/',
};

export default config({
	storage: { kind: 'local' },
	ui: {
		brand: { name: 'Métodos Numéricos' },
		navigation: {
			Contenido: ['lecciones', 'unidades'],
			Biblioteca: ['aplicaciones', 'referencias', 'glosario'],
			Ajustes: ['sitio'],
		},
	},

	singletons: {
		sitio: singleton({
			label: 'Configuración del sitio',
			path: 'src/content/sitio/sitio',
			format: 'yaml',
			schema: {
				titulo: fields.text({ label: 'Título del sitio' }),
				descripcion: fields.text({ label: 'Descripción', multiline: true }),
			},
		}),
	},

	collections: {
		lecciones: collection({
			label: 'Lecciones',
			path: 'src/content/docs/lecciones/*',
			slugField: 'title',
			format: { contentField: 'contenido' },
			template: 'src/plantillas/leccion.md',
			columns: ['title', 'unidad', 'orden'],
			entryLayout: 'content',
			schema: {
				title: fields.slug({
					name: { label: 'Título', validation: { isRequired: true } },
					slug: { label: 'Nombre en la URL', description: 'Ej.: biseccion. No cambiarlo después de publicar.' },
				}),
				description: fields.text({ label: 'Descripción corta (para buscadores)', multiline: true }),
				unidad: fields.relationship({ label: 'Unidad', collection: 'unidades', validation: { isRequired: true } }),
				orden: fields.integer({ label: 'Orden dentro de la unidad', defaultValue: 1 }),
				borrador: fields.checkbox({ label: 'Borrador (no aparece en el menú)', defaultValue: true }),
				idea: fields.text({ label: 'La idea en una frase' }),
				formula: fields.text({ label: 'Fórmula principal (LaTeX)', multiline: true }),
				imagen: fields.image({ label: 'Imagen principal', ...imagenes }),
				codigo: fields.text({
					label: 'Archivo de código Python',
					description: 'Archivo en python/examples (ej.: u02_biseccion.py). Con él se insertan solos el código (sección 7), el editor (sección 8) y, si existe su traza, el gráfico paso a paso (sección 4).',
				}),
				aplicaciones: fields.array(
					fields.relationship({ label: 'Aplicación', collection: 'aplicaciones' }),
					{ label: 'Aplicaciones en software', itemLabel: (p) => p.value ?? 'Elegir' },
				),
				referencias: fields.array(
					fields.relationship({ label: 'Referencia', collection: 'referencias' }),
					{ label: 'Referencias bibliográficas', itemLabel: (p) => p.value ?? 'Elegir' },
				),
				videos: fields.array(
					fields.object({
						id: fields.text({
							label: 'Id del video de YouTube',
							description: 'Las 11 letras después de "v=" en la dirección (ej.: 9po1Lt0_4lw). Guarda también su miniatura en public/videos/<id>.webp.',
							validation: { isRequired: true, length: { min: 11, max: 11 } },
						}),
						titulo: fields.text({ label: 'Título (copiado de YouTube)', validation: { isRequired: true } }),
						canal: fields.text({ label: 'Canal (copiado de YouTube)', validation: { isRequired: true } }),
					}),
					{ label: 'Videos recomendados (sección 12)', itemLabel: (p) => p.fields.titulo.value || 'Video' },
				),
				contenido: fields.markdoc({
					extension: 'md',
					label: 'Contenido de la lección',
					options: { image: imagenes },
				}),
			},
		}),

		unidades: collection({
			label: 'Unidades',
			path: 'src/content/unidades/*',
			slugField: 'titulo',
			format: 'yaml',
			columns: ['titulo', 'orden'],
			schema: {
				titulo: fields.slug({ name: { label: 'Título' }, slug: { label: 'Identificador', description: 'Ej.: u02-raices' } }),
				orden: fields.integer({ label: 'Orden en el menú', validation: { isRequired: true } }),
				descripcion: fields.text({ label: 'Descripción', multiline: true }),
				icono: fields.text({
					label: 'Ícono',
					description: 'Nombre de un ícono de https://phosphoricons.com (ej.: crosshair, chart-bar). Aparece en la portada y en la cabecera de sus lecciones.',
					defaultValue: 'book-open-text',
				}),
				tono: fields.select({
					label: 'Color de la unidad',
					description: 'Colorea la tarjeta de la portada y las lecciones de la unidad. Cada tono tiene buen contraste en modo claro y oscuro.',
					options: [
						{ label: 'Azul', value: 'azul' },
						{ label: 'Violeta', value: 'violeta' },
						{ label: 'Naranja', value: 'naranja' },
						{ label: 'Verde', value: 'verde' },
						{ label: 'Magenta', value: 'magenta' },
						{ label: 'Lima', value: 'lima' },
						{ label: 'Cian', value: 'cian' },
						{ label: 'Coral', value: 'coral' },
						{ label: 'Índigo', value: 'indigo' },
					],
					defaultValue: 'azul',
				}),
			},
		}),

		aplicaciones: collection({
			label: 'Aplicaciones en software',
			path: 'src/content/aplicaciones/*',
			slugField: 'titulo',
			format: 'yaml',
			schema: {
				titulo: fields.slug({ name: { label: 'Título' } }),
				area: fields.text({ label: 'Área (ej.: Depuración, Videojuegos, Machine learning)' }),
				descripcion: fields.text({ label: 'Explicación', multiline: true }),
				enlace: fields.url({ label: 'Enlace de referencia' }),
			},
		}),

		referencias: collection({
			label: 'Referencias bibliográficas',
			path: 'src/content/referencias/*',
			slugField: 'titulo',
			format: 'yaml',
			schema: {
				titulo: fields.slug({ name: { label: 'Título del libro' } }),
				autor: fields.text({ label: 'Autor(es)' }),
				edicion: fields.text({ label: 'Edición' }),
				anio: fields.integer({ label: 'Año' }),
			},
		}),

		glosario: collection({
			label: 'Glosario',
			path: 'src/content/glosario/*',
			slugField: 'termino',
			format: 'yaml',
			schema: {
				termino: fields.slug({ name: { label: 'Término' } }),
				definicion: fields.text({ label: 'Definición sencilla', multiline: true }),
			},
		}),
	},
});
