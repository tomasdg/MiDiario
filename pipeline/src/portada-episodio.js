// Imagen del episodio para Spotify: cuadrada, 3000 × 3000 px, monocromo como el diario.
// Lee semanal/<FECHA>/spotify.json (número y titular) y editorial.json (días que cubre) y escribe
// semanal/<FECHA>/portada-ep<N>.png.
// Uso: node src/portada-episodio.js <AAAA-MM-DD>
import fs from 'node:fs';
import path from 'node:path';
import { RAIZ, leerJson, esc, TZ } from './util.js';
import { chromium } from './deps.js';

const fecha = process.argv[2];
if (!/^\d{4}-\d{2}-\d{2}$/.test(fecha || '')) { console.error('Uso: node src/portada-episodio.js AAAA-MM-DD'); process.exit(1); }
const dir = path.join(RAIZ, 'semanal', fecha);
const sp = leerJson(path.join(dir, 'spotify.json'));
const editorial = leerJson(path.join(dir, 'editorial.json'));
const dias = Number(editorial.dias) || 7;

const dia = s => new Date(s + 'T12:00:00-03:00');
const desde = new Date(dia(fecha).getTime() - (dias - 1) * 86400000);
const hasta = dia(fecha);
const f = (d, o) => new Intl.DateTimeFormat('es-AR', { ...o, timeZone: TZ }).format(d);
const mismoMes = f(desde, { month: 'numeric' }) === f(hasta, { month: 'numeric' });
const rango = mismoMes
  ? `${f(desde, { day: 'numeric' })} al ${f(hasta, { day: 'numeric', month: 'long', year: 'numeric' })}`
  : `${f(desde, { day: 'numeric', month: 'long' })} al ${f(hasta, { day: 'numeric', month: 'long', year: 'numeric' })}`;

const fuente = n => 'data:font/woff;base64,' + fs.readFileSync(path.join(RAIZ, 'pipeline', 'assets', 'fonts', n)).toString('base64');
// El titular se achica si es largo, para que entre en cuatro líneas como máximo.
const largo = sp.titular.length;
const cuerpo = largo <= 30 ? 176 : largo <= 42 ? 156 : largo <= 56 ? 132 : 112;

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Lora;src:url(${fuente('lora.woff')})}
@font-face{font-family:Inter;src:url(${fuente('inter.woff')})}
@font-face{font-family:Inter;font-weight:700;src:url(${fuente('inter-bold.woff')})}
html,body{margin:0}
.c{width:1500px;height:1500px;box-sizing:border-box;padding:110px;background:#f3f3f1;color:#151514;display:flex;flex-direction:column;border:28px solid #151514;font-family:Lora,Georgia,serif}
.top{font-family:Inter,Arial,sans-serif;font-size:40px;letter-spacing:.14em;text-transform:uppercase;border-bottom:6px solid #151514;padding-bottom:28px;display:flex;justify-content:space-between}
.ep{margin-top:110px;font-family:Inter,Arial,sans-serif;font-weight:700;font-size:64px;letter-spacing:.12em;text-transform:uppercase}
.t{font-size:${cuerpo}px;line-height:1.04;margin:40px 0 0;font-weight:700;text-wrap:balance}
.f{margin-top:auto;font-family:Inter,Arial,sans-serif;font-size:44px;display:flex;justify-content:space-between;gap:40px;border-top:3px solid #151514;padding-top:28px}
</style></head><body><div class="c">
<div class="top"><span>De Villa Urquiza al Mundo</span><span>Podcast</span></div>
<div class="ep">Episodio ${sp.episodio}${dias > 7 ? ' · doble' : ''}</div>
<p class="t">${esc(sp.titular)}</p>
<div class="f"><span>${esc(rango)}</span><span>IA · Tecnología · Empresas</span></div>
</div></body></html>`;

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage({ viewport: { width: 1500, height: 1500 }, deviceScaleFactor: 2 });
await page.setContent(html);
await page.evaluate(() => document.fonts.ready);
const salida = path.join(dir, `portada-ep${sp.episodio}.png`);
await page.screenshot({ path: salida });
await browser.close();
console.log(salida);
