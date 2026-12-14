// Carátula del episodio para Spotify e Instagram: la ilustración de siempre del podcast
// (ciudad y globo, «Panorama de IA») con el número en el círculo naranja «EPISODIO N».
// Lee semanal/<FECHA>/spotify.json y la ilustración base de pipeline/assets/podcast/.
// Escribe semanal/<FECHA>/portada-ep<N>.png. Si falta la base, avisa y no genera nada:
// nunca se reemplaza por una carátula de solo texto (pedido de Tom, 14/12/2026).
// Uso: node src/portada-episodio.js <AAAA-MM-DD>
import fs from 'node:fs';
import path from 'node:path';
import { RAIZ, leerJson } from './util.js';

const fecha = process.argv[2];
if (!/^\d{4}-\d{2}-\d{2}$/.test(fecha || '')) { console.error('Uso: node src/portada-episodio.js AAAA-MM-DD'); process.exit(1); }
const sp = leerJson(path.join(RAIZ, 'semanal', fecha, 'spotify.json'));
const dirBase = path.join(RAIZ, 'pipeline', 'assets', 'podcast');
const config = fs.existsSync(path.join(dirBase, 'caratula.json')) ? leerJson(path.join(dirBase, 'caratula.json')) : null;
if (!config || !fs.existsSync(path.join(dirBase, config.base))) {
  console.log(`FALTA LA ILUSTRACIÓN BASE en pipeline/assets/podcast/: no se genera la carátula del Ep. ${sp.episodio}. Seguir sin imagen y avisarlo en el resumen.`);
  process.exit(0);
}
// Con la base cargada, caratula.json define dónde va el número (círculo naranja) y con qué estilo.
const { chromium } = await import('./deps.js');
const base = 'data:image/png;base64,' + fs.readFileSync(path.join(dirBase, config.base)).toString('base64');
const { ancho, alto, circulo } = config; // circulo: { x, y, diametro, color, texto_color, fuente_px }
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0}.c{position:relative;width:${ancho}px;height:${alto}px;background:url(${base}) 0 0/100% 100%}
.n{position:absolute;left:${circulo.x - circulo.diametro / 2}px;top:${circulo.y - circulo.diametro / 2}px;width:${circulo.diametro}px;height:${circulo.diametro}px;border-radius:50%;background:${circulo.color};color:${circulo.texto_color};display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:${circulo.fuente || 'Arial, sans-serif'};font-weight:800;line-height:1}
.n small{font-size:${Math.round(circulo.fuente_px * 0.32)}px;letter-spacing:.08em}.n b{font-size:${circulo.fuente_px}px}
</style></head><body><div class="c"><div class="n"><small>EPISODIO</small><b>${sp.episodio}</b></div></div></body></html>`;
const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: ancho, height: alto } });
await page.setContent(html);
const salida = path.join(RAIZ, 'semanal', fecha, `portada-ep${sp.episodio}.png`);
await page.screenshot({ path: salida });
await browser.close();
console.log(salida);
