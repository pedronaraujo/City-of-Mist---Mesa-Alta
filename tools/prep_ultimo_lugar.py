"""Converte as artes de Último Lugar à Mesa (pasta do caso) para os assets do módulo.

Uso: python3 tools/prep_ultimo_lugar.py "<pasta Imagens>"
Battlemaps (3:2) vão para assets/ultimo-lugar-a-mesa/mapas. Retratos reaproveitados de outros casos
ficam nas pastas desses casos e não são copiados.
"""
import os, re, sys, unicodedata
from PIL import Image

SRC = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "ultimo-lugar-a-mesa")


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def save(im, path, maxside, q=88):
    im = im.convert("RGB")
    im.thumbnail((maxside, maxside), Image.LANCZOS)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, "WEBP", quality=q, method=6)
    return im.size


RETRATOS = {"ministra-helena-cronidia", "dr-rafael-arauto", "vera-sigal", "livia-nakamura", "jorge-vulcano",
            "bruna-valente", "lucas-laufer"}
RENAME = {"capa-do-documento": "capa-do-caso", "contracapa-do-documento": "contracapa",
          "lucas-laufer-o-dono-da-agencia": "lucas-laufer"}

sizes = {}
for f in sorted(os.listdir(SRC)):
    if not f.startswith("Arte"):
        continue
    s = slug(f.rsplit(".", 1)[0].replace("Arte — ", ""))
    im = Image.open(os.path.join(SRC, f))
    if s.endswith("-battlemap"):
        s = re.sub(r"^\d-\d-", "", s.replace("-battlemap", ""))
        sizes["mapa-" + s] = save(im, f"{OUT}/mapas/{s}.webp", 4096, 90)
        save(im, f"{OUT}/thumbs/mapa-{s}.webp", 400, 80)
        continue
    s = RENAME.get(s, s.replace("-ambientacao", ""))
    if s in RETRATOS:
        save(im, f"{OUT}/retratos/{s}.webp", 1400)
    else:
        sizes[s] = save(im, f"{OUT}/cenas/{s}.webp", 4096)
        save(im, f"{OUT}/thumbs/{s}.webp", 400, 80)

for k, v in sorted(sizes.items()):
    print(k, v)
