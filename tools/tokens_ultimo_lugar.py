"""Tokens redondos de Último Lugar à Mesa (usa as funções de tokens_asas_de_cera).

NPCs que voltam de outros casos usam os tokens já gerados nas pastas desses casos.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tokens_asas_de_cera as tk

tk.RING['lei'] = ((222, 190, 110), (70, 50, 10))
tk.RING['odin'] = ((150, 170, 190), (25, 35, 50))
tk.RING['loki'] = ((60, 170, 90), (10, 45, 20))
tk.RING['forja'] = ((190, 140, 90), (60, 35, 15))
R = 'assets/ultimo-lugar-a-mesa/retratos/'; T = 'assets/ultimo-lugar-a-mesa/tokens/'
os.makedirs(T, exist_ok=True)
for n, fac, top, size in [('ministra-helena-cronidia', 'lei', .05, .72), ('dr-rafael-arauto', 'lei', .05, .72),
                          ('lucas-laufer', 'loki', .05, .72), ('vera-sigal', 'loki', .05, .72),
                          ('livia-nakamura', 'neutro', .05, .72), ('jorge-vulcano', 'forja', .05, .72),
                          ('bruna-valente', 'odin', .05, .72)]:
    tk.portrait(R + n + '.webp', fac, top=top, size=size, out=T + n + '.webp')
tk.emblem('TROPA DE ODIN', '⚔', 'odin', T + 'tropa-de-odin.webp', gsize=230)
tk.emblem('CORTE', '⚖', 'lei', T + 'seguranca-da-corte.webp', gsize=230)
tk.emblem('A GUERRA', 'ϟ', 'lei', T + 'a-guerra.webp', gsize=240)
for k, lab, g, fac in [('delegada', 'DELEGADA', 'S', 'policia'), ('garcom', 'GARÇOM', 'G', 'neutro'),
                       ('reporter', 'REPÓRTER', 'R', 'neutro')]:
    tk.emblem(lab, g, fac, T + k + '.webp', glyph_font=tk.ANTON)
