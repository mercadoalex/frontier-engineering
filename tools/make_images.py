#!/usr/bin/env python3
"""Genera las ilustraciones SVG de images/ (originales, sin logos ni capturas de terceros).
Uso: python3 tools/make_images.py   (desde la raíz del repositorio)
El QR (images/qr.svg) se genera aparte con la librería npm `qrcode`; ver README de images/."""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / 'images'
OUT.mkdir(exist_ok=True)

BG, CARD, LINE = '#0b1020', '#121a33', '#26325c'
FG, MUTED = '#e8ecf8', '#9aa6c7'
GREEN, BLUE, AMBER, RED = '#6ee7b7', '#60a5fa', '#fbbf24', '#f87171'
FONT = "Inter, 'Segoe UI', system-ui, Roboto, sans-serif"


def svg(body, w=1280, h=720):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
  <radialGradient id="bg" cx="80%" cy="-10%" r="120%"><stop offset="0" stop-color="#1b2a5c"/><stop offset=".6" stop-color="{BG}"/></radialGradient>
  <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker>
</defs>
<rect width="{w}" height="{h}" fill="url(#bg)"/>
{body}
</svg>
'''


def txt(x, y, s, size=56, fill=FG, anchor='middle', weight=700, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def person(cx, cy, color, s=1.0, ring=False):
    r = 34 * s
    g = f'<circle cx="{cx}" cy="{cy - 50 * s}" r="{r}" fill="{color}"/>'
    g += f'<path d="M{cx - 62 * s} {cy + 70 * s} Q{cx - 62 * s} {cy - 6 * s} {cx} {cy - 6 * s} Q{cx + 62 * s} {cy - 6 * s} {cx + 62 * s} {cy + 70 * s}z" fill="{color}"/>'
    if ring:
        g += f'<circle cx="{cx}" cy="{cy - 10 * s}" r="{118 * s}" fill="none" stroke="{color}" stroke-width="4" stroke-dasharray="10 10" opacity=".7"/>'
    return g


def cylinder(cx, cy, w, h, color, fill=CARD, sw=8):
    rx, ry = w / 2, h * 0.14
    return (f'<path d="M{cx - rx} {cy - h / 2 + ry} V{cy + h / 2 - ry} A{rx} {ry} 0 0 0 {cx + rx} {cy + h / 2 - ry} V{cy - h / 2 + ry}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>'
            f'<ellipse cx="{cx}" cy="{cy - h / 2 + ry}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>'
            f'<path d="M{cx - rx} {cy - h / 6 + ry} A{rx} {ry} 0 0 0 {cx + rx} {cy - h / 6 + ry}" fill="none" stroke="{color}" stroke-width="{sw / 2}" opacity=".6"/>'
            f'<path d="M{cx - rx} {cy + h / 6 + ry} A{rx} {ry} 0 0 0 {cx + rx} {cy + h / 6 + ry}" fill="none" stroke="{color}" stroke-width="{sw / 2}" opacity=".6"/>')


def key(x, y, color, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round">'
            f'<circle cx="0" cy="0" r="22"/><path d="M22 0H110M84 0V22M104 0V18"/></g>')


def robot(cx, cy, color, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<rect x="-70" y="-60" width="140" height="110" rx="26" fill="{CARD}" stroke="{color}" stroke-width="8"/>'
            f'<circle cx="-27" cy="-8" r="13" fill="{color}"/><circle cx="27" cy="-8" r="13" fill="{color}"/>'
            f'<path d="M-26 24H26" stroke="{color}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M0 -60V-92" stroke="{color}" stroke-width="8" stroke-linecap="round"/><circle cx="0" cy="-100" r="10" fill="{color}"/></g>')


def doc(cx, cy, color, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-48 -64H20L48 -36V64H-48z" fill="{CARD}" stroke="{color}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M20 -64V-36H48" fill="none" stroke="{color}" stroke-width="8"/>'
            f'<path d="M-26 -8H26M-26 16H26M-26 40H6" stroke="{color}" stroke-width="7" stroke-linecap="round"/></g>')


def box3d(cx, cy, color, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})" fill="{CARD}" stroke="{color}" stroke-width="8" stroke-linejoin="round">'
            f'<path d="M0 -62L56 -32V32L0 62L-56 32V-32z"/><path d="M-56 -32L0 0L56 -32M0 0V62" fill="none"/></g>')


def padlock(cx, cy, color, s=1.0, open_=False):
    sh = f'M-34 -20V-44A34 34 0 0 1 34 -44' if not open_ else f'M-34 -20V-44A34 34 0 0 1 34 -44V-52'
    off = '' if not open_ else ' translate(46 -26) rotate(28)'
    return (f'<g transform="translate({cx} {cy}) scale({s})"><g transform="{off.strip()}"><path d="{sh}" fill="none" stroke="{color}" stroke-width="12" stroke-linecap="round"/></g>'
            f'<rect x="-52" y="-22" width="104" height="84" rx="14" fill="{color}"/><circle cx="0" cy="18" r="11" fill="{BG}"/></g>')


def save(name, content):
    (OUT / f'{name}.svg').write_text(content, encoding='utf-8')
    print('ok', name)


# 1 · portada: lo que el modelo puede hacer llega a la frontera; solo una parte la cruza
def portada():
    rows = [150, 255, 360, 465, 570]
    cross = {150: False, 255: True, 360: True, 465: False, 570: True}   # True = cruza la frontera
    b = f'''<defs>
  <radialGradient id="gl" cx="0" cy="50%" r="75%"><stop offset="0" stop-color="{BLUE}" stop-opacity=".38"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <radialGradient id="gr" cx="100%" cy="50%" r="70%"><stop offset="0" stop-color="{GREEN}" stop-opacity=".22"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
  <linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{AMBER}" stop-opacity="0"/><stop offset=".12" stop-color="{AMBER}"/><stop offset=".88" stop-color="{AMBER}"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
  <linearGradient id="ba" gradientUnits="userSpaceOnUse" x1="180" y1="0" x2="592" y2="0"><stop offset="0" stop-color="{BLUE}" stop-opacity=".25"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>
  <linearGradient id="ok" gradientUnits="userSpaceOnUse" x1="180" y1="0" x2="770" y2="0"><stop offset="0" stop-color="{BLUE}"/><stop offset=".75" stop-color="{BLUE}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>
</defs>
<rect x="0" y="0" width="640" height="720" fill="url(#gl)"/>
<rect x="640" y="0" width="640" height="720" fill="url(#gr)"/>'''
    for y in rows:
        c = cross[y]
        # origen: nodo del modelo
        b += f'<circle cx="150" cy="{y}" r="20" fill="{BLUE}" filter="url(#glow)"/><circle cx="150" cy="{y}" r="8" fill="{BG}"/>'
        if c:
            b += f'<path d="M180 {y}H770" stroke="url(#ok)" stroke-width="10" stroke-linecap="round"/>'
            b += f'<path d="M760 {y - 16}L792 {y}L760 {y + 16}" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        else:
            b += f'<path d="M180 {y}H592" stroke="url(#ba)" stroke-width="10" stroke-linecap="round"/>'
            b += f'<path d="M600 {y - 22}V{y + 22}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>'
        # celdas de la organización
        for k, x in enumerate([820, 960, 1100]):
            if c and k == 0:
                b += f'<rect x="{x}" y="{y - 38}" width="110" height="76" rx="16" fill="{GREEN}" opacity=".22"/><rect x="{x}" y="{y - 38}" width="110" height="76" rx="16" fill="none" stroke="{GREEN}" stroke-width="7"/>'
                b += f'<path d="M{x + 36} {y + 2}L{x + 52} {y + 18}L{x + 78} {y - 14}" fill="none" stroke="{GREEN}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            else:
                b += f'<rect x="{x}" y="{y - 38}" width="110" height="76" rx="16" fill="{CARD}" stroke="{LINE}" stroke-width="5" opacity=".9"/>'
    # la frontera
    b += f'<rect x="632" y="60" width="16" height="610" rx="8" fill="url(#fl)" filter="url(#glow)"/>'
    b += txt(640, 52, 'FRONTERA', 46, AMBER)
    b += txt(330, 680, 'MODELO', 54, BLUE) + txt(960, 680, 'ORGANIZACIÓN', 54, GREEN)
    save('portada', svg(b))


# 2 · pilotos: el valle entre el piloto y producción
def pilotos():
    b = f'<path d="M100 560 C 260 560, 330 220, 500 220 C 640 220, 640 560, 760 580 C 900 600, 980 240, 1180 170" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round"/>'
    b += f'<path d="M560 330 C 640 400, 640 560, 760 580 C 820 590, 860 560, 880 500 Z" fill="{RED}" opacity=".25"/>'
    b += f'<path d="M100 700H1180" stroke="{LINE}" stroke-width="4"/>'
    for x, y, c, t, dy in [(190, 520, BLUE, 'DEMO', 100), (500, 220, BLUE, 'PILOTO', -40), (760, 580, RED, 'VALLE', 90), (1180, 170, GREEN, 'PRODUCCIÓN', -40)]:
        b += f'<circle cx="{x}" cy="{y}" r="20" fill="{c}" filter="url(#glow)"/>' + txt(x if x < 1100 else 1030, y + dy, t, 54, c)
    save('pilotos', svg(b))


# 3 · frontera: lo que el modelo puede vs. lo que la organización permite
def frontera():
    b = f'<circle cx="470" cy="360" r="270" fill="{BLUE}" opacity=".22" stroke="{BLUE}" stroke-width="8"/>'
    b += f'<circle cx="720" cy="360" r="190" fill="{GREEN}" opacity=".25" stroke="{GREEN}" stroke-width="8"/>'
    b += f'<path d="M720 170 A190 190 0 0 0 720 550" fill="none" stroke="{AMBER}" stroke-width="12" stroke-dasharray="22 14" filter="url(#glow)"/>'
    b += txt(330, 350, 'PUEDE', 64, BLUE) + txt(330, 420, 'el modelo', 40, MUTED, weight=500)
    b += txt(850, 350, 'PERMITE', 64, GREEN) + txt(850, 420, 'la organización', 40, MUTED, weight=500)
    b += txt(640, 95, 'FRONTERA', 48, AMBER) + f'<path d="M640 120V210" stroke="{AMBER}" stroke-width="6" marker-end="url(#arr)"/>'
    save('frontera', svg(b))


# 4 · palantir: Dev y Delta (Δ)
def palantir():
    b = f'<rect x="120" y="250" width="260" height="260" rx="22" fill="{CARD}" stroke="{BLUE}" stroke-width="8"/>' + txt(250, 400, '&lt;/&gt;', 90, BLUE) + txt(250, 580, 'DEV', 56, BLUE)
    b += f'<path d="M900 250 L1010 510 H790 Z" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linejoin="round" filter="url(#glow)"/>' + txt(900, 470, 'Δ', 120, GREEN) + txt(900, 580, 'DELTA', 56, GREEN)
    b += f'<rect x="1090" y="300" width="130" height="180" rx="14" fill="{CARD}" stroke="{MUTED}" stroke-width="6"/>'
    b += f'<path d="M1010 400H1085" stroke="{GREEN}" stroke-width="8" marker-end="url(#arr)"/>' + txt(1155, 600, 'CLIENTE', 40, MUTED)
    b += person(640, 350, MUTED, .8) + txt(640, 560, 'Palantir', 40, MUTED, weight=500)
    b += f'<path d="M390 380H560M720 380H790" stroke="{MUTED}" stroke-width="5" stroke-dasharray="12 10"/>'
    save('palantir', svg(b))


# 5 · fde: un ingeniero embebido en el equipo del cliente
def fde():
    b = f'<ellipse cx="640" cy="400" rx="330" ry="150" fill="{CARD}" stroke="{LINE}" stroke-width="6"/>'
    pos = [(300, 300, MUTED), (480, 190, MUTED), (800, 190, MUTED), (980, 300, MUTED), (640, 520, GREEN)]
    for x, y, c in pos:
        b += person(x, y, c, .95 if c == MUTED else 1.15, ring=(c == GREEN))
    b += f'<rect x="595" y="525" width="90" height="56" rx="8" fill="{BG}" stroke="{GREEN}" stroke-width="6"/><path d="M575 598H705" stroke="{GREEN}" stroke-width="8" stroke-linecap="round"/>'
    b += txt(640, 690, 'FDE · embebido con el equipo', 44, GREEN)
    save('fde', svg(b))


# 6 · evolucion: monolito → SPA/API → servicios → full-stack
def evolucion():
    b = f'<path d="M80 600H1200" stroke="{LINE}" stroke-width="5"/>'
    x = 70
    # monolito
    b += f'<rect x="{x + 40}" y="330" width="170" height="250" rx="14" fill="{CARD}" stroke="{BLUE}" stroke-width="8"/>' + txt(x + 125, 470, 'APP', 50, BLUE)
    # spa + api
    x2 = 380
    b += f'<rect x="{x2}" y="400" width="110" height="180" rx="12" fill="{CARD}" stroke="{GREEN}" stroke-width="8"/><rect x="{x2 + 150}" y="400" width="110" height="180" rx="12" fill="{CARD}" stroke="{BLUE}" stroke-width="8"/><path d="M{x2 + 112} 490H{x2 + 148}" stroke="{AMBER}" stroke-width="7"/>'
    b += txt(x2 + 55, 500, 'UI', 40, GREEN) + txt(x2 + 205, 500, 'API', 40, BLUE)
    # servicios
    x3 = 720
    for i in range(3):
        for j in range(3):
            b += f'<rect x="{x3 + i * 85}" y="{320 + j * 90}" width="68" height="68" rx="12" fill="{CARD}" stroke="{BLUE if (i + j) % 2 else GREEN}" stroke-width="6"/>'
    # full-stack
    x4 = 1010
    for k, c in enumerate([GREEN, BLUE, AMBER]):
        b += f'<rect x="{x4}" y="{340 + k * 82}" width="190" height="64" rx="16" fill="{CARD}" stroke="{c}" stroke-width="7"/>'
    for cx, t in [(x + 125, 'MONOLITO'), (x2 + 130, 'SPA + API'), (x3 + 110, 'SERVICIOS'), (x4 + 95, 'FULL-STACK')]:
        b += txt(cx, 670, t, 38, MUTED)
    b += txt(640, 150, 'Cada salto resolvió un problema y creó otro', 50, FG, weight=600)
    save('evolucion', svg(b))


# 7 · replit: una instrucción no es un permiso
def replit():
    b = robot(210, 380, BLUE, 1.5)
    b += f'<path d="M340 400H760" stroke="{RED}" stroke-width="12" marker-end="url(#arr)"/>'
    b += f'<g transform="translate(470 250) rotate(-6)"><rect x="-130" y="-70" width="260" height="140" rx="10" fill="{AMBER}"/><text x="0" y="-12" font-size="34" font-weight="700" fill="#3b2a00" text-anchor="middle">NO TOCAR</text><text x="0" y="34" font-size="34" font-weight="700" fill="#3b2a00" text-anchor="middle">PRODUCCIÓN</text></g>'
    b += txt(470, 520, 'solo una nota', 40, AMBER, weight=500)
    b += cylinder(990, 390, 250, 330, RED) + f'<path d="M900 290L1080 490M1080 290L900 490" stroke="{RED}" stroke-width="16" stroke-linecap="round" filter="url(#glow)"/>'
    b += txt(990, 640, 'BASE DE PRODUCCIÓN', 38, RED) + txt(210, 640, 'AGENTE', 40, BLUE)
    save('replit', svg(b))


# 8 · moltbook: la base de datos sin reglas por usuario
def moltbook():
    b = cylinder(430, 400, 300, 380, BLUE)
    b += padlock(430, 250, AMBER, 1.5, open_=True)
    for i, (x, y, r) in enumerate([(760, 250, -20), (880, 340, 15), (800, 450, -5), (980, 260, 25), (1010, 440, 0), (1120, 350, -25)]):
        b += key(x, y, [RED, AMBER, RED, AMBER, RED, AMBER][i], .75, r)
    b += f'<path d="M600 380H720" stroke="{RED}" stroke-width="9" stroke-dasharray="14 12" marker-end="url(#arr)"/>'
    b += txt(430, 640, 'RLS: APAGADO', 46, RED) + txt(900, 600, 'tokens expuestos', 42, MUTED, weight=500)
    save('moltbook', svg(b))


# 9 · clinejection: la cadena de ataque
def clinejection():
    xs = [140, 390, 640, 890, 1140]
    b = f'<path d="M{xs[0] + 70} 360H{xs[-1] - 70}" stroke="{LINE}" stroke-width="6"/>'
    icons = [(doc, RED, 'ISSUE'), (robot, BLUE, 'AGENTE'), (cylinder, AMBER, 'CACHÉ'), (key, RED, 'TOKENS'), (box3d, RED, 'PAQUETE')]
    for i, (x, (fn, c, label)) in enumerate(zip(xs, icons)):
        b += f'<circle cx="{x}" cy="360" r="104" fill="{CARD}" stroke="{c}" stroke-width="7"/>'
        if fn is robot: b += robot(x, 372, c, .72)
        elif fn is doc: b += doc(x, 360, c, 1.0)
        elif fn is cylinder: b += cylinder(x, 360, 100, 120, c, sw=6)
        elif fn is key: b += key(x - 50, 360, c, 1.0)
        else: b += box3d(x, 360, c, 1.0)
        b += txt(x, 520, label, 40, c)
        if i < 4: b += f'<path d="M{x + 108} 360H{xs[i + 1] - 108}" stroke="{AMBER}" stroke-width="8" marker-end="url(#arr)"/>'
    b += txt(640, 140, 'Un título de issue llegó hasta npm', 54, FG, weight=600) + txt(640, 220, 'entrada no confiable + herramienta con permisos', 36, MUTED, weight=500)
    save('clinejection', svg(b))


# 10 · incidentes: observabilidad y flujo agente / persona / fijo
def incidentes():
    b = f'<rect x="80" y="70" width="1120" height="400" rx="26" fill="{CARD}" stroke="{LINE}" stroke-width="6"/>'
    b += f'<path d="M140 400L260 360L360 380L470 300L560 330L650 160L720 380L840 340L940 360L1060 320L1150 330" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linejoin="round"/>'
    b += f'<circle cx="650" cy="160" r="20" fill="{RED}" filter="url(#glow)"/>' + txt(650, 130, 'INCIDENTE', 36, RED)
    b += f'<path d="M140 440H1150" stroke="{LINE}" stroke-width="4"/>'
    steps = [(BLUE, 'agente'), (BLUE, 'agente'), (BLUE, 'agente'), (GREEN, 'persona'), (AMBER, 'fijo'), (AMBER, 'fijo')]
    for i, (c, t) in enumerate(steps):
        x = 115 + i * 185
        b += f'<rect x="{x}" y="520" width="160" height="110" rx="18" fill="{CARD}" stroke="{c}" stroke-width="7"/>' + txt(x + 80, 590, t, 34, c)
        if i < 5: b += f'<path d="M{x + 163} 575H{x + 182}" stroke="{MUTED}" stroke-width="5" marker-end="url(#arr)"/>'
    save('incidentes', svg(b))


# 11 · kiro: archivos de dirección (steering) que guían a los agentes
def kiro():
    b = ''
    for i, c in enumerate([MUTED, BLUE, GREEN]):
        b += f'<rect x="{110 + i * 40}" y="{150 + i * 60}" width="360" height="300" rx="22" fill="{CARD}" stroke="{c}" stroke-width="7"/>'
    b += f'<path d="M250 410H490M250 460H490M250 510H430" stroke="{GREEN}" stroke-width="8" stroke-linecap="round" opacity=".8"/>' + txt(370, 350, 'steering.md', 48, GREEN)
    ax = [(850, 200), (1060, 320), (850, 440)]
    b += f'<path d="M520 340C640 340 700 240 800 210M520 360C660 380 900 340 1010 330M520 380C640 420 700 450 800 450" fill="none" stroke="{AMBER}" stroke-width="6" stroke-dasharray="12 10" marker-end="url(#arr)"/>'
    for x, y in ax:
        b += robot(x, y + 20, BLUE, .6)
    b += txt(640, 665, 'construyes el sistema que construye el software', 42, MUTED, weight=500)
    save('kiro', svg(b))


# 12 · ejercicio: mapear un proceso con pegatinas
def ejercicio():
    b = f'<rect x="70" y="80" width="1140" height="520" rx="24" fill="#10172e" stroke="{LINE}" stroke-width="8"/>'
    items = [(BLUE, '1'), (BLUE, '2'), (BLUE, '3'), (GREEN, '4'), (AMBER, '5'), (AMBER, '6')]
    for i, (c, n) in enumerate(items):
        x, y = 130 + (i % 3) * 360, 150 + (i // 3) * 220
        b += f'<g transform="rotate({[-3, 2, -2, 3, -1, 2][i]} {x + 110} {y + 70})"><rect x="{x}" y="{y}" width="220" height="150" rx="8" fill="{c}"/><text x="{x + 110}" y="{y + 100}" font-size="90" font-weight="800" fill="{BG}" text-anchor="middle">{n}</text></g>'
        if i % 3 < 2: b += f'<path d="M{x + 232} {y + 75}H{x + 348}" stroke="{MUTED}" stroke-width="6" marker-end="url(#arr)"/>'
    b += txt(260, 665, 'AGENTE', 36, BLUE) + txt(640, 665, 'PERSONA', 36, GREEN) + txt(1020, 665, 'FIJO', 36, AMBER)
    save('ejercicio', svg(b))


if __name__ == '__main__':
    for fn in (portada, pilotos, frontera, palantir, fde, evolucion, replit, moltbook, clinejection, incidentes, kiro, ejercicio):
        fn()
