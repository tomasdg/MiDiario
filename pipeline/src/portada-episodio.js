// Carátula del episodio para Spotify e Instagram: la ilustración de siempre del podcast
// (ciudad y globo, «Panorama de IA») con el número en el círculo naranja «EPISODIO N».
// Base sin número: pipeline/assets/podcast/caratula-base.png (sacada de la del Ep. 4).
// Escribe semanal/<FECHA>/portada-ep<N>.png. Nunca una carátula de solo texto (pedido de Tom, 14/12/2026).
// Uso: node src/portada-episodio.js <AAAA-MM-DD>
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { RAIZ, leerJson } from './util.js';

const fecha = process.argv[2];
if (!/^\d{4}-\d{2}-\d{2}$/.test(fecha || '')) { console.error('Uso: node src/portada-episodio.js AAAA-MM-DD'); process.exit(1); }
const sp = leerJson(path.join(RAIZ, 'semanal', fecha, 'spotify.json'));
const dir = path.join(RAIZ, 'pipeline', 'assets', 'podcast');
const base = path.join(dir, 'caratula-base.png');
if (!fs.existsSync(base)) {
  console.log(`FALTA pipeline/assets/podcast/caratula-base.png: no se genera la carátula del Ep. ${sp.episodio}. Seguir sin imagen y avisarlo en el resumen.`);
  process.exit(0);
}
const salida = path.join(RAIZ, 'semanal', fecha, `portada-ep${sp.episodio}.png`);
execFileSync('python3', ['-I', path.join(RAIZ, 'pipeline', 'src', 'portada_episodio.py'), base, path.join(dir, 'Montserrat.ttf'), String(sp.episodio), salida], { stdio: 'inherit' });
console.log(salida);
