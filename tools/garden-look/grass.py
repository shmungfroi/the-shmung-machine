"""python3 tools/garden-look/grass.py index.html — EXP 0.3.39: the Garden crowns stand on a bank of grass.

Justin, 7 Dec 2026: the Garden crowns looked disembodied; "perhaps the garden look can have a base of grass".
Each --gc-<module> crown image is rewritten in place: the fading pendant under the dome is clipped away, the
viewBox is cropped to the dome plus its grass, and a bank of gold line-work grass is drawn under it, with some
blades in the module's jewel colour (lit on the active tab, greyed on the others by the tab CSS, like Studio's meter).
Safe to run again: a crown that already has grass is rebuilt from its original art.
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
    rnd = random.Random("garden-grass-" + mod)
    back, front, heads = [], [], []
    # ground line
    pts = ' '.join(f'{x:.1f},{ground_y(x):.1f}' for x in range(6, 165, 4))
    line = f'<polyline points="{pts}" fill="none" stroke="{GOLD}" stroke-opacity=".9" stroke-width="1.4"/>'
    x = 9.0
    while x < 161:
        g = ground_y(x)
        h = rnd.uniform(12, 22) * (1.0 - 0.3 * abs(x - 85) / 82)
        lean = rnd.uniform(-4.5, 4.5)
        tip = (x + lean, g - h)
        ctrl = (x + lean * 0.1, g - h * 0.6)
        d = f'M{x:.1f},{g:.1f} Q{ctrl[0]:.1f},{ctrl[1]:.1f} {tip[0]:.1f},{tip[1]:.1f}'
        r = rnd.random()
        if r < 0.38:
            back.append(d)
        else:
            front.append(d)
        if r > 0.93 and h > 13:
            heads.append(f'M{tip[0]-2.2:.1f},{tip[1]:.1f}a2.2,2.2 0 1,0 4.4,0a2.2,2.2 0 1,0 -4.4,0')
        x += rnd.uniform(1.6, 2.6)
    return (f'<g id="grass">'
            f'<path d="{"".join(back)}" fill="none" stroke="{col}" stroke-width="1.7" stroke-linecap="round" stroke-opacity=".95"/>'
            f'<path d="{"".join(front)}" fill="none" stroke="{GOLD}" stroke-width="1.4" stroke-linecap="round" stroke-opacity=".95"/>'
            f'<path d="{"".join(heads)}" fill="{col}" stroke="{GOLD_HI}" stroke-width=".4"/>'
            f'{line}</g>')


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
