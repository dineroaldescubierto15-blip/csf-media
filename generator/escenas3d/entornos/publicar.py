"""Pasa los renders de interiores.py a generator/personaje/fondos/: python publicar.py <nombre> <carpeta>"""
import pathlib,sys
from PIL import Image
n,c=sys.argv[1],pathlib.Path(sys.argv[2]);d=pathlib.Path(__file__).resolve().parents[2]/'personaje'/'fondos';d.mkdir(exist_ok=True)
Image.open(c/f'{n}_sala.png').convert('RGB').save(d/f'{n}.jpg',quality=92);Image.open(c/f'{n}_mesa.png').save(d/f'{n}_mesa.webp',quality=92);print('OK',n)
