import { defineCollection, reference } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';
import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';
import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
import { TONOS } from './lib/iconos.mjs';

// Los esquemas validan el contenido: si alguien olvida un campo obligatorio
// o enlaza una unidad que no existe, `npm run build` falla con un mensaje claro.

const yaml = (carpeta: string) => glob({ pattern: '*.{yaml,yml}', base: `./src/content/${carpeta}` });

export const collections = {
	// Textos de la interfaz de Starlight que cambiamos (src/content/i18n/es.json).
	i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),

	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: ({ image }) =>
				z.object({
					// Solo las lecciones usan estos campos; la portada y otras páginas no.
					unidad: reference("unidades").nullish(),
					orden: z.number().int().default(100),
					borrador: z.boolean().default(false),
					idea: z.string().nullish(),
					formula: z.string().nullish(),
					imagen: image().nullish(),
					codigo: z.string().nullish(),
					aplicaciones: z.array(reference('aplicaciones')).default([]),
					referencias: z.array(reference('referencias')).default([]),
					// Videos de YouTube verificados (id de 11 caracteres, título y canal tal como aparecen allí).
					videos: z
						.array(z.object({ id: z.string().regex(/^[\w-]{11}$/), titulo: z.string(), canal: z.string() }))
						.default([]),
				}),
		}),
	}),

	unidades: defineCollection({
		loader: yaml('unidades'),
		schema: z.object({
			titulo: z.string(),
			orden: z.number().int(),
			descripcion: z.string().default(''),
			// Ícono Phosphor (https://phosphoricons.com) y tono de color de la unidad (lista en src/lib/iconos.mjs).
			icono: z.string().default('book-open-text'),
			tono: z.enum(TONOS).default('azul'),
		}),
	}),

	aplicaciones: defineCollection({
		loader: yaml('aplicaciones'),
		schema: z.object({
			titulo: z.string(),
			area: z.string(),
			descripcion: z.string(),
			enlace: z.url().nullish(),
		}),
	}),

	referencias: defineCollection({
		loader: yaml('referencias'),
		schema: z.object({
			autor: z.string(),
			titulo: z.string(),
			edicion: z.string().nullish(),
			anio: z.number().int().nullish(),
		}),
	}),

	glosario: defineCollection({
		loader: yaml('glosario'),
		schema: z.object({
			termino: z.string(),
			definicion: z.string(),
		}),
	}),
};
