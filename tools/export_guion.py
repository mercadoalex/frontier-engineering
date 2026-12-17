#!/usr/bin/env python3
"""Genera GUION.md a partir de las notas (aside.notes) de index.html.
Uso: python3 tools/export_guion.py   (desde la raíz del repositorio)"""
import html, re, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
clean = lambda t: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).strip()

out = ['# Guion · Frontier engineering. ¿Ingeniería de frontera?', '',
       'Generado desde `index.html` (notas del orador). '
       'Los pasos indican qué elemento de la diapositiva se revela al avanzar.', '']
total = 0.0
for i, m in enumerate(re.finditer(r'<section class="slide[^>]*?data-time="([\d.]+)"[^>]*>(.*?)</section>', src, re.S), 1):
    mins, body = float(m.group(1)), m.group(2)
    total += mins
    h = re.search(r'<h[12][^>]*>(.*?)</h[12]>', body, re.S)
    k = re.search(r'class="kicker">(.*?)</div>', body, re.S)
    out += [f'## {i}. {clean(h.group(1)) if h else "Diapositiva"}',
            f'*{clean(k.group(1)) if k else ""}* · {mins:g} min (acumulado {total:g})', '']
    notes = re.search(r'<aside class="notes">(.*?)</aside>', body, re.S)
    for p in re.finditer(r'<p class="(\w+)"(?: data-step="(\d+)")?>(.*?)</p>', notes.group(1) if notes else '', re.S):
        kind, step, text = p.group(1), p.group(2), clean(p.group(3))
        if kind == 'say':
            out += [(f'**[paso {step}]** ' if step else '') + text, '']
        else:
            label = {'tip': 'Tip', 'ask': 'Pregunta', 'go': 'Transición'}[kind]
            out += [f'> **{label}:** {text}', '']
out += ['---', f'Tiempo planeado total: {total:g} min.']
(root / 'GUION.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('GUION.md:', len(out), 'líneas,', round(total, 1), 'min planeados')
