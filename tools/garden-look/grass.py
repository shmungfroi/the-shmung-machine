"""python3 tools/garden-look/grass.py index.html — EXP 0.3.39: the Garden crowns stand on a row of leaf fans.

Justin, 7 Dec 2026: the Garden crowns looked disembodied; "perhaps the garden look can have a base of grass".
He then chose option F of six (D22): a row of gold leaf fans after the Garden's figures, the middle leaf of each
inner fan in the module's jewel colour (lit on the active tab, greyed on the others by the tab CSS, like Studio's meter).
Each --gc-<module> crown image is rewritten in place: the fading pendant under the dome is clipped away and the
viewBox is cropped to the dome plus its turf. Safe to run again: a crown that already has its turf is rebuilt from
its original art. (The function and group keep the name "grass".)
"""
import math, random, re, sys, urllib.parse

GOLD, GOLD_HI = "#c9a24a", "#f0d48a"
COLS = {'daybreak': '#9b7be8', 'pads': '#e0604d', 'keyboard': '#e46d9c', 'synth': '#3fb6a8',
        'sequencer': '#4d8fe0', 'mixer': '#6fbf5a', 'effects': '#ec9640', 'guide': '#e0b44d'}
VIEWBOX = "6 27 158 120"          # dome (27..130) plus the grass (to 147)
GROUND = 142.0                    # where the blades root, at the middle of the bank


def enc(svg):
    svg = re.sub(r'\s+', ' ', svg).strip()
    return 'url("data:image/svg+xml,' + urllib.parse.quote(svg, safe=" =:/,.-;()'") + '")'


def ground_y(x):
    """a low bank: highest in the middle, falling to the edges"""
    u = (x - 85) / 82
    return GROUND + 3.0 * u * u


def grass(mod, col):
    """D22 (Justin chose option F): a row of gold leaf fans after the Garden's figures, the middle leaf of each
    inner fan in the module colour, on a gold ground line."""
    q = []
    for k in range(13):
        x = 13 + k * 12; lit = 2 <= k <= 10
        for a in (-50, -25, 0, 25, 50):
            ra = math.radians(a - 90)
            stroke = col if (lit and a == 0) else GOLD
            q.append(f'<path d="M{x},142 Q{x+6*math.cos(ra+.35):.1f},{142+6*math.sin(ra+.35):.1f} {x+11*math.cos(ra):.1f},{142+11*math.sin(ra):.1f} '
                     f'Q{x+6*math.cos(ra-.35):.1f},{142+6*math.sin(ra-.35):.1f} {x},142Z" fill="none" stroke="{stroke}" stroke-width=".9"/>')
    q.append(f'<line x1="6" y1="142.5" x2="164" y2="142.5" stroke="{GOLD}" stroke-width="1.3"/>')
    return '<g id="grass">' + ''.join(q) + '</g>'


def add_grass(svg, mod):
    if '<g id="grass">' in svg:                      # rebuild from the original art
        a = svg.index('<g id="garden-art"'); b = svg.index('</g><g id="grass">')
        inner = re.sub(r'^<g id="garden-art"[^>]*>', '', svg[a:b])
        head = svg[:svg.index('>') + 1]
    else:
        head = svg[:svg.index('>') + 1]
        inner = svg[svg.index('>') + 1: svg.rindex('</svg>')]
    head = re.sub(r'viewBox="[^"]*"', f'viewBox="{VIEWBOX}"', head)
    clip = (f'<defs><clipPath id="gk-{mod}"><rect x="0" y="0" width="180" height="130.6"/></clipPath></defs>')
    return f'{head}{clip}<g id="garden-art" clip-path="url(#gk-{mod})">{inner}</g>{grass(mod, COLS[mod])}</svg>'


def main(path):
    s = open(path).read()
    n = 0
    for mod in COLS:
        pat = re.compile(r'(--gc-' + mod + r':url\("data:image/svg\+xml,)([^"]*)("\))')
        found = pat.findall(s)
        assert len(found) == 1, (mod, len(found))
        def sub(mm):
            svg = urllib.parse.unquote(mm.group(2))
            return '--gc-' + mod + ':' + enc(add_grass(svg, mod))
        s = pat.sub(sub, s)
        n += 1
    open(path, 'w').write(s)
    print('grass on', n, 'Garden crowns')


if __name__ == '__main__':
    main(sys.argv[1])
