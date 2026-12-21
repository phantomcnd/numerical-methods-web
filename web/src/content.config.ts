import { defineCollection, reference } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

// Los esquemas validan el contenido: si alguien olvida un campo obligatorio
// o enlaza una unidad que no existe, `npm run build` falla con un mensaje claro.

const yaml = (carpeta: string) => glob({ pattern: '*.{yaml,yml}', base: `./src/content/${carpeta}` });

export const collections = {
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
				}),
		}),
	}),

	unidades: defineCollection({
		loader: yaml('unidades'),
		schema: z.object({
			titulo: z.string(),
			orden: z.number().int(),
			descripcion: z.string().default(''),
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
