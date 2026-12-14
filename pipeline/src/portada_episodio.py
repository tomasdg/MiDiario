# Dibuja el número del episodio en el círculo naranja de la carátula de siempre.
# Uso: python3 portada_episodio.py <base.png> <fuente.ttf> <número> <salida.png>
import sys
from PIL import Image, ImageDraw, ImageFont
base, fuente, n, out = sys.argv[1:5]
im = Image.open(base).convert('RGB')
def cargar(t):
    f = ImageFont.truetype(fuente, t); f.set_variation_by_name('ExtraBold'); return f
# Medidas tomadas de las carátulas originales (1024 × 1024): cifra de 97 px de alto,
# centrada en x = 843, apoyada en y = 910; ancho máximo 150 px para que entren dos cifras.
t = 135
for _ in range(20):
    l, a, r, b = cargar(t).getbbox(n)
    escala = min(97 / (b - a), 150 / (r - l))
    if abs(escala - 1) < 0.01: break
    t = max(10, round(t * escala))
f = cargar(t); l, a, r, b = f.getbbox(n)
ImageDraw.Draw(im).text((843 - (r - l) / 2 - l, 910 - b), n, font=f, fill=(255, 255, 255))
im.save(out)
