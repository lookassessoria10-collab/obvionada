"""Folha de contato: python folha.py saida.png colunas img..."""
import sys
from PIL import Image
o, n, *f = sys.argv[1:]; n = int(n); im = [Image.open(x).convert("RGB") for x in f]; w, h = im[0].size; r = -(-len(im) // n)
s = Image.new("RGB", (w * n, h * r)); [s.paste(x, (i % n * w, i // n * h)) for i, x in enumerate(im)]; s.save(o)
