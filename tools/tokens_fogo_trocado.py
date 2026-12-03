"""Tokens redondos de Fogo Trocado (usa as funções de tokens_asas_de_cera)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tokens_asas_de_cera as tk

tk.RING['fogo'] = ((232, 120, 40), (80, 25, 5))
tk.RING['chuva'] = ((90, 150, 220), (15, 30, 70))
tk.RING['forja'] = ((190, 140, 90), (60, 35, 15))
tk.RING['naga'] = ((60, 170, 120), (10, 45, 30))
tk.RING['bombeiro'] = ((210, 50, 45), (60, 10, 10))
tk.RING['escuro'] = ((120, 110, 150), (20, 15, 35))
R = 'assets/fogo-trocado/retratos/'; T = 'assets/fogo-trocado/tokens/'
os.makedirs(T, exist_ok=True)
for n, fac, top, size in [('angelo-varma', 'fogo', .05, .72), ('ivo-varma', 'chuva', .05, .72),
                          ('tobias-trindade', 'forja', .05, .72), ('nadja-serpa', 'naga', .2, .72),
                          ('raul-ferraz', 'bombeiro', .05, .72)]:
    tk.portrait(R + n + '.webp', fac, top=top, size=size, out=T + n + '.webp')
tk.emblem('VRITRA', '◐', 'escuro', T + 'vritra.webp', gsize=240)
tk.emblem('VARMA VAJRA', 'ϟ', 'chuva', T + 'equipe-de-choque.webp', gsize=240)
tk.emblem('MESA ALTA', '♛', 'forja', T + 'mesa.webp', gsize=220)
tk.emblem('SAQUEADORES', '✦', 'fogo', T + 'saqueadores.webp')
for k, lab, g, fac in [('perita', 'PERITA DO IML', 'P', 'policia'), ('reporter', 'REPÓRTER', 'R', 'neutro'),
                       ('lojista', 'LOJISTA', 'L', 'neutro'), ('vicente', 'VICENTE', 'V', 'forja')]:
    tk.emblem(lab, g, fac, T + k + '.webp', glyph_font=tk.ANTON)
