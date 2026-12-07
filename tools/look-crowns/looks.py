"""Crowns and line work for every Shmung Machine Look (EXP 0.3.33).
Each Look keeps the Garden structure (crown skyline tabs, module line work behind each page, colour pour, pad figures)
with its own crown. The eight module figures are the Garden's and stay the same in every Look."""
import math,re,urllib.parse
# ---- the Garden of Earthly Sounds module figures (copied from its src/build.py)
def _circ(x, y, r): return f'M{x-r:.1f},{y:.1f}a{r:.1f},{r:.1f} 0 1,0 {2*r:.1f},0a{r:.1f},{r:.1f} 0 1,0 {-2*r:.1f},0'
def _poly(pts): return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'
def figure(f, x, y, R):
    """the family's figure inside a circle of radius R, as path data: (gold lines, family-colour lines)"""
    g, c = [_circ(x, y, R)], []
    P = lambda r, a: (x + r * math.cos(a), y + r * math.sin(a))
    if R < 2.2: return g, c
    if f == 'keyboard':
        r = R / 2; c.append(_circ(x, y, r)); g += [_circ(*P(r, k * math.pi / 3 - math.pi / 2), r) for k in range(6)]
    elif f == 'chamber':
        r = R * .62; g += [_circ(x - r / 2, y, r), _circ(x + r / 2, y, r)]; h = r * math.sqrt(3) / 2
        c.append(f'M{x:.1f},{y-h:.1f}A{r:.1f},{r:.1f} 0 0 1 {x:.1f},{y+h:.1f}A{r:.1f},{r:.1f} 0 0 1 {x:.1f},{y-h:.1f}Z')
    elif f == 'concerto':
        g.append(_poly([P(R * .92, k * 2 * math.pi / 3 - math.pi / 2) for k in range(3)])); c.append(_poly([P(R * .46, k * 2 * math.pi / 3 + math.pi / 2) for k in range(3)])); c.append(_circ(x, y, R * .14))
    elif f == 'sacred':
        r = R / 2; g += [_circ(*P(r, k * math.pi / 6), r) for k in range(12 if R > 5 else 6)]; c.append(_circ(x, y, R * .18))
    elif f == 'song':
        phi = (1 + 5 ** .5) / 2; s0 = R * 1.3; x0, y0 = x - s0 / 2, y - s0 / phi / 2; a = s0 / phi
        g.append(_poly([(x0, y0), (x0 + s0, y0), (x0 + s0, y0 + a), (x0, y0 + a)])); g.append(f'M{x0+a:.1f},{y0:.1f}V{y0+a:.1f}')
        d = f'M{x0:.1f},{y0+a:.1f}'; px, py, sz = x0, y0 + a, a
        for k in range(7 if R > 5 else 3):
            dx, dy = [(1, -1), (1, 1), (-1, 1), (-1, -1)][k % 4]; px, py = px + dx * sz, py + dy * sz; d += f'A{sz:.1f},{sz:.1f} 0 0 1 {px:.1f},{py:.1f}'; sz /= phi
        c.append(d)
    elif f == 'stage':
        s2 = R / math.sqrt(2); c.append(_poly([(x - s2, y - s2), (x + s2, y - s2), (x + s2, y + s2), (x - s2, y + s2)])); g.append(_circ(x, y, s2))
    elif f == 'orch':
        r = R / 3; c.append(_circ(x, y, r))
        rings = [(r, 6, 0), (r * math.sqrt(3), 6, math.pi / 6), (2 * r, 6, 0)] if R > 6 else [(r, 6, 0)]
        for rr, n, o in rings: g += [_circ(*P(rr, k * math.pi / 3 + o - math.pi / 2), r) for k in range(n)]
    elif f == 'commons':
        r = R * .5; c.append(_circ(*P(r * .62, -math.pi / 2), r)); g += [_circ(*P(r * .62, k * 2 * math.pi / 3 - math.pi / 2), r) for k in (1, 2)]
    return g, c
# module -> garden figure (fixed across every Look, so a module is always known by its shape)
FIG={'daybreak':'song','pads':'stage','keyboard':'chamber','synth':'sacred','sequencer':'orch','mixer':'commons','effects':'concerto','guide':'keyboard'}
MODS=list(FIG)
def enc(svg):
    svg=re.sub(r'\s+',' ',svg).strip()
    return 'url("data:image/svg+xml,'+urllib.parse.quote(svg,safe=" =:/,.-;()'")+'")'
def fig_paths(fig,x,y,R,line,col,sw=.9,csw=1.1,lop=1):
    g,c=figure(fig,x,y,R)
    return (f'<path d="{"".join(g)}" fill="none" stroke="{line}" stroke-opacity="{lop}" stroke-width="{sw}"/>'
            f'<path d="{"".join(c)}" fill="none" stroke="{col}" stroke-width="{csw}"/>')

# ---------- STUDIO: the encoder crown — a knob engraved with the module's figure, its LED ring lit in the channel colour, on a channel plate with a meter
def crown_studio(m,col):
    f=FIG[m]; cx,cy,R=75,46,29
    q=[]
    # LED ring: 21 dots, 7 o'clock to 5 o'clock, 15 lit
    n,lit=21,15
    for k in range(n):
        a=math.radians(135+270*k/(n-1)); x,y=cx+37*math.cos(a),cy+37*math.sin(a)
        q.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.1" fill="{col if k<lit else "#3c3c43"}"/>')
    # the knob
    q.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#26262b" stroke="#4a4a52" stroke-width="1.2"/>')
    q.append(f'<circle cx="{cx}" cy="{cy}" r="{R-3.5}" fill="#1b1b1e" stroke="#2e2e33" stroke-width="1"/>')
    q.append(fig_paths(f,cx,cy,R-7,'#d4d4da',col,sw=.8,csw=1.2,lop=.75))
    a=math.radians(135+270*(lit-1)/(n-1))
    q.append(f'<line x1="{cx+(R-3.5)*math.cos(a):.2f}" y1="{cy+(R-3.5)*math.sin(a):.2f}" x2="{cx+(R+.5)*math.cos(a):.2f}" y2="{cy+(R+.5)*math.sin(a):.2f}" stroke="#f4f4f6" stroke-width="2.2" stroke-linecap="round"/>')
    # channel plate: colour stripe and a 16-segment meter
    q.append(f'<rect x="14" y="88" width="122" height="20" rx="3" fill="#1b1b1e" stroke="#3c3c43" stroke-width="1"/>')
    q.append(f'<rect x="14" y="88" width="122" height="3" rx="1.5" fill="{col}"/>')
    for k in range(16):
        x=21+k*6.9; q.append(f'<rect x="{x:.1f}" y="96" width="4.6" height="7" rx=".8" fill="{col if k<11 else "#2e2e33"}" fill-opacity="{1 if k<11 else 1}"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 112">{"".join(q)}</svg>'
def tile_studio(m,col):
    f=FIG[m]; S=104
    q=[f'<path d="M0,.5H{S}M.5,0V{S}" stroke="#ffffff" stroke-opacity=".22" stroke-width="1"/>']
    for x,y in [(0,0),(S,0),(0,S),(S,S)]:
        q.append(f'<path d="M{x-4},{y}H{x+4}M{x},{y-4}V{y+4}" stroke="#ffffff" stroke-opacity=".6" stroke-width="1"/>')
    q.append(fig_paths(f,S/2,S/2,30,'#c4c4cc',col,sw=.8,csw=1,lop=.8))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{"".join(q)}</svg>',S,S

LOOKS={
 'pro':dict(name='Studio',crown=crown_studio,tile=tile_studio,
   cols={'daybreak':'#3d9cf0','pads':'#f0584e','keyboard':'#f08a2e','synth':'#f2c230','sequencer':'#5fcf5a','mixer':'#2fc7b4','effects':'#9b84e8','guide':'#e866b8'},
   bg='#111113',bar='#18181b',line='#2e2e33',panel='rgba(27,27,30,.86)',accent='#f2c230',
   font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.14em',tabweight='600',crownw=96,crownh=72,
   lattice_op=.10,wash=.16,rule='rgba(255,255,255,.035)',glow='0 0 10px',
   pads=['#f0584e','#f08a2e','#3d9cf0','#9b84e8']),
}
def css_for(t):
    L=LOOKS[t]; R=':root[data-theme=""]' if t=='sky' else f':root[data-theme="{t}"]'; C=L['cols']; o=[f'/* ===== {L["name"].upper()} LOOK — crowns and line work after the Garden ===== */']
    for m in MODS:
        sv=with_base(t,L['crown'](m,C[m]),m,C[m]); tl,W,H=L['tile'](m,C[m])
        o.append(f'{R}{{--lc-{m}:{enc(sv)};--lt-{m}:{enc(tl)};--lt-{m}-w:{W}px;--lt-{m}-h:{H}px}}')
        o.append(f'{R} #tab-{m}{{--module:{C[m]}}} {R} .tab[data-tab="{m}"]{{--tab-c:{C[m]};--crown:var(--lc-{m})}}')
        o.append(f'{R}[data-gmod="{m}"]{{--g-mod:{C[m]};--g-tile:var(--lt-{m});--g-tw:var(--lt-{m}-w);--g-th:var(--lt-{m}-h)}}')
    cw,ch=L['crownw'],L['crownh']
    o.append(f'''
{R} #gardenBg{{display:block;position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden;background:{L['bg']}}}
{R} #gardenBg .g-wash{{background:radial-gradient(120% 70% at 50% -10%,color-mix(in srgb,var(--g-mod) {int(L['wash']*100)}%,transparent),transparent 62%)}}
{R} #gardenBg .g-lattice{{opacity:{L['lattice_op']}}}
{R} #gardenBg .g-rule{{background:repeating-linear-gradient(90deg,transparent 0 calc(12.5vw - 1px),{L['rule']} calc(12.5vw - 1px) 12.5vw)}}
{R} body{{background:{L['bg']}!important}}
{R} nav.tabs{{display:grid!important;grid-template-columns:repeat(8,minmax(0,1fr));gap:0;align-items:end;padding:12px 18px 0!important;height:auto!important;background:{L['bar']}!important;border-bottom:1px solid {L['line']}!important;overflow:visible!important}}
{R} nav.tabs .tab{{display:flex!important;flex-direction:column;align-items:center;justify-content:flex-end;gap:0;padding:0 2px 11px!important;margin:0!important;border:0!important;background:none!important;font-family:{L['tabfont']}!important;font-weight:{L['tabweight']}!important;font-size:{L['tabsize']}!important;letter-spacing:{L['tabls']}!important;text-transform:uppercase;color:var(--muted)!important;position:relative;white-space:nowrap;min-width:0}}
{R} nav.tabs .tab::before{{content:"";display:block!important;width:{cw}px!important;height:{ch}px!important;margin:0 0 4px!important;border-radius:0!important;background:var(--crown) no-repeat 50% 0/{cw}px auto!important;opacity:.38;filter:saturate(.15);transition:opacity .2s,filter .2s}}
{R} nav.tabs .tab:hover{{color:var(--ink)!important}}
{R} nav.tabs .tab:hover::before{{opacity:.72;filter:saturate(.7)}}
{R} nav.tabs .tab.active{{color:var(--tab-c)!important;box-shadow:none!important}}
{R} nav.tabs .tab.active::before{{opacity:1;filter:drop-shadow({L['glow']} color-mix(in srgb,var(--tab-c) 45%,transparent))}}
{R} nav.tabs .tab.active::after{{content:"";position:absolute;left:22%;right:22%;bottom:-1px;height:2px;background:var(--tab-c)}}
{R} body.daybreak-focus-mode nav.tabs{{display:none!important}}
{R} .tab-page,{R} .tab-page.active{{background:transparent!important;border:0!important}}
{R} .tab-page.active>.panel:first-of-type{{border-top:2px solid var(--module)!important;background:linear-gradient(180deg,color-mix(in srgb,var(--module) 14%,{L['panel']}) 0,{L['panel']} 340px)!important}}
{R} body.daybreak-focus-mode #gardenFocusCrown{{display:block;height:{int(ch*150/cw)}px;margin:4px auto 4px;width:150px;background:var(--lc-daybreak) no-repeat 50% 0/150px auto;filter:drop-shadow({L['glow']} color-mix(in srgb,{C['daybreak']} 45%,transparent))}}
{R} .pad{{position:relative;isolation:isolate}}
{R} .pad::after{{content:"";position:absolute;left:50%;top:50%;width:min(62%,96px);aspect-ratio:1;transform:translate(-50%,-52%);z-index:-1;pointer-events:none;background:var(--pc);-webkit-mask:var(--pfig) center/contain no-repeat;mask:var(--pfig) center/contain no-repeat;opacity:{L.get('padop',.3)};transition:opacity .12s,transform .12s}}
{R} .pad:hover::after{{opacity:.5}} {R} .pad.selected::after{{opacity:.62}}
{R} .pad:active::after,{R} .pad.playing::after,{R} .pad.hit::after{{opacity:.95;transform:translate(-50%,-52%) scale(1.06)}}
{R} .pad.muted::after{{opacity:.1}}
{R} .pad:nth-child(-n+4){{--pc:{L['pads'][0]}}} {R} .pad:nth-child(n+5){{--pc:{L['pads'][1]}}} {R} .pad:nth-child(n+9){{--pc:{L['pads'][2]}}} {R} .pad:nth-child(n+13){{--pc:{L['pads'][3]}}}
''')
    return '\n'.join(o)

def svg(q,vb="0 0 150 112"): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{"".join(q)}</svg>'
def sq_tile(m,col,S,R,line,lop,extra='',csw=1,sw=.8):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">{extra}{fig_paths(FIG[m],S/2,S/2,R,line,col,sw=sw,csw=csw,lop=lop)}</svg>',S,S
def hex_tile(m,col,line,R=34,sw=.7,csw=.8):
    W=R*2.1; H=W*math.sqrt(3); q=''
    for (x,y) in [(0,0),(W,0),(W/2,H/2),(0,H),(W,H)]: q+=fig_paths(FIG[m],x,y,R,line,col,sw=sw,csw=csw)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.1f}" height="{H:.1f}" viewBox="0 0 {W:.1f} {H:.1f}">{q}</svg>',round(W,1),round(H,1)

# ---------- SKY: the Glasshouse — an airy conservatory dome of mint ribs and gold, the figure in its rose
def crown_sky(m,col):
    q=[]; ax,ay=75,16; bx0,bx1,by=20,130,100
    dome=f'M{bx0},{by} C{bx0},60 40,{ay+6} {ax},{ay} C110,{ay+6} {bx1},60 {bx1},{by} Z'
    q.append(f'<path d="{dome}" fill="{col}" fill-opacity=".10"/>')
    for k in range(-3,4):
        if k==0: continue
        x=ax+k*(bx1-bx0)/7; q.append(f'<path d="M{ax},{ay} Q{ax+k*20:.1f},{ay+30} {x:.1f},{by}" fill="none" stroke="#5fb79c" stroke-width=".8" stroke-opacity=".8"/>')
    for y,ins in [(44,26),(64,12),(84,4)]:
        q.append(f'<path d="M{bx0+ins},{y} Q{ax},{y+7} {bx1-ins},{y}" fill="none" stroke="#5fb79c" stroke-width=".7" stroke-opacity=".7"/>')
    q.append(f'<path d="{dome}" fill="none" stroke="#b8902a" stroke-width="1.3"/>')
    q.append(f'<circle cx="{ax}" cy="64" r="23" fill="#fbfaf5" stroke="#b8902a" stroke-width="1.2"/>')
    q.append(fig_paths(FIG[m],ax,64,19,'#b8902a',col,sw=.75,csw=1.1,lop=.9))
    q.append(f'<line x1="{ax}" y1="{ay}" x2="{ax}" y2="6" stroke="#b8902a" stroke-width="1"/><circle cx="{ax}" cy="5" r="2.6" fill="#b8902a"/>')
    return svg(q)
def tile_sky(m,col): return hex_tile(m,col,'#b8902a')

# ---------- NEON: the Marquee — a dark sign, double neon tubes, a sunset grid
def crown_neon(m,col):
    q=[f'<defs><filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><clipPath id="ac"><path d="M22,108 V60 A53,53 0 0 1 128,60 V108 Z"/></clipPath></defs>']
    arch='M22,108 V60 A53,53 0 0 1 128,60 V108 Z'
    q.append(f'<path d="{arch}" fill="#1c0f28"/>')
    g=f'<g clip-path="url(#ac)" stroke="{col}" stroke-width=".7" stroke-opacity=".7" fill="none">'
    for k in range(-6,7): g+=f'<line x1="75" y1="86" x2="{75+k*22}" y2="110"/>'
    for y in [90,94,100,108]: g+=f'<line x1="0" y1="{y}" x2="150" y2="{y}"/>'
    q.append(g+'</g>')
    q.append(f'<g filter="url(#gl)"><path d="{arch}" fill="none" stroke="{col}" stroke-width="2.2"/>'
             f'<path d="M28,108 V61 A47,47 0 0 1 122,61 V108" fill="none" stroke="#ffffff" stroke-opacity=".75" stroke-width=".9"/>'
             +fig_paths(FIG[m],75,58,23,'#ffffff',col,sw=1,csw=1.6,lop=.85)+'</g>')
    q.append(f'<line x1="22" y1="86" x2="128" y2="86" stroke="{col}" stroke-width="1.2"/>')
    return svg(q)
def tile_neon(m,col):
    S=96; ex=f'<path d="M0,.5H{S}M.5,0V{S}" stroke="{col}" stroke-opacity=".5" stroke-width="1"/>'
    return sq_tile(m,col,S,26,'#9e42e8',.6,ex,csw=1.1)

# ---------- DARK: the Arch — a plain Roman arch in single hairlines
def crown_dark(m,col):
    q=[f'<path d="M26,106 V60 A49,49 0 0 1 124,60 V106" fill="{col}" fill-opacity=".05" stroke="#d6d2c7" stroke-width="1"/>',
       f'<path d="M33,106 V60 A42,42 0 0 1 117,60 V106" fill="none" stroke="#d6d2c7" stroke-opacity=".45" stroke-width=".7"/>',
       f'<path d="M71,11 H79 L80,19 H70 Z" fill="none" stroke="#d6d2c7" stroke-width=".8"/>',
       f'<circle cx="75" cy="66" r="25" fill="none" stroke="#d6d2c7" stroke-opacity=".6" stroke-width=".7"/>',
       fig_paths(FIG[m],75,66,21,'#d6d2c7',col,sw=.7,csw=1.1,lop=.85)]
    return svg(q)
def tile_dark(m,col): return sq_tile(m,col,140,30,'#d6d2c7',.7)

# ---------- STORM: the Lancet — a tall pointed arch, rain hatching, a gold lightning finial
def crown_storm(m,col):
    arch='M38,106 V64 A70,70 0 0 1 75,20 A70,70 0 0 1 112,64 V106 Z'
    q=[f'<defs><clipPath id="lc"><path d="{arch}"/></clipPath></defs>',f'<path d="{arch}" fill="#1c1e27"/>']
    g=f'<g clip-path="url(#lc)" stroke="{col}" stroke-opacity=".4" stroke-width=".6">'+''.join(f'<line x1="{x}" y1="0" x2="{x-30}" y2="112"/>' for x in range(30,190,7))+'</g>'
    q.append(g)
    q.append(f'<path d="{arch}" fill="none" stroke="#e2b74f" stroke-width="1.3"/>')
    q.append(f'<path d="M44,106 V65 A63,63 0 0 1 75,27" fill="none" stroke="#e2b74f" stroke-opacity=".4" stroke-width=".6"/><path d="M106,106 V65 A63,63 0 0 0 75,27" fill="none" stroke="#e2b74f" stroke-opacity=".4" stroke-width=".6"/>')
    q.append(f'<circle cx="75" cy="68" r="23" fill="#111218" stroke="#e2b74f" stroke-width="1.1"/>')
    q.append(fig_paths(FIG[m],75,68,19,'#e2b74f',col,sw=.75,csw=1.1,lop=.9))
    q.append('<path d="M77,1 L70,11 H75 L72,19 L80,8 H75 Z" fill="#e2b74f"/>')
    q.append('<line x1="26" y1="106.5" x2="124" y2="106.5" stroke="#e2b74f" stroke-width="1"/>')
    return svg(q)
def tile_storm(m,col):
    S=110; ex=''.join(f'<line x1="{x}" y1="0" x2="{x-S*.27:.1f}" y2="{S}" stroke="{col}" stroke-opacity=".35" stroke-width=".6"/>' for x in range(0,S+40,22))
    return sq_tile(m,col,S,28,'#e2b74f',.8,ex)

# ---------- REGGAE: the Sound System — a stacked rig, the figure as the speaker cone, red-gold-green plinth
def crown_reggae(m,col):
    q=[f'<rect x="52" y="10" width="46" height="26" rx="2" fill="#173923" stroke="#f8f1d7" stroke-opacity=".55" stroke-width="1"/>',
       f'<path d="M62,17 H88 L84,29 H66 Z" fill="none" stroke="{col}" stroke-width="1.1"/>',
       f'<rect x="28" y="38" width="94" height="58" rx="2.5" fill="#173923" stroke="#f8f1d7" stroke-opacity=".55" stroke-width="1"/>',
       f'<circle cx="75" cy="67" r="26" fill="#0b1710" stroke="{col}" stroke-width="1.6"/>',
       f'<circle cx="75" cy="67" r="22.5" fill="none" stroke="#f8f1d7" stroke-opacity=".35" stroke-width=".7"/>',
       fig_paths(FIG[m],75,67,19,'#f3c63f',col,sw=.75,csw=1.1,lop=.9)]
    for x,y in [(33,43),(117,43),(33,91),(117,91)]: q.append(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#f8f1d7" fill-opacity=".6"/>')
    for i,c in enumerate(['#d84a42','#f3c63f','#3f9f55']): q.append(f'<rect x="20" y="{97+i*3.6:.1f}" width="110" height="3.2" fill="{c}"/>')
    return svg(q)
def tile_reggae(m,col):
    S=120; ex=''.join(f'<line x1="{-S+o}" y1="{S}" x2="{o}" y2="0" stroke="{c}" stroke-opacity=".28" stroke-width="2"/>' for o,c in [(S*1.0,'#d84a42'),(S*1.0+6,'#f3c63f'),(S*1.0+12,'#3f9f55')])
    return sq_tile(m,col,S,30,'#f3c63f',.8,ex)

# ---------- PRIMARY: Bauhaus — circle on square on a black base, flat primaries, thick black line
PRI={'r':'#e33b31','b':'#1464d2','y':'#ffd400'}
def crown_primary(m,col):
    other={'#e33b31':'#ffd400','#1464d2':'#e33b31','#ffd400':'#1464d2','#111111':'#ffd400'}[col]
    q=[f'<rect x="30" y="56" width="90" height="46" fill="{col}" stroke="#111" stroke-width="2.6"/>',
       f'<circle cx="75" cy="50" r="33" fill="{other}" stroke="#111" stroke-width="2.6"/>',
       fig_paths(FIG[m],75,50,26,'#111111','#111111' if other!='#1464d2' else '#ffffff',sw=1.3,csw=1.6),
       '<path d="M68,15 L75,3 L82,15 Z" fill="#111"/>']
    return svg(q)
def tile_primary(m,col):
    S=120; ex=f'<path d="M0,1H{S}M1,0V{S}" stroke="#111" stroke-opacity=".5" stroke-width="2"/><rect x="0" y="0" width="12" height="12" fill="{col}"/>'
    return sq_tile(m,col,S,32,'#111111',.9,ex,csw=1.8,sw=1.4)

# ---------- SWISS: the Grid — a square on a strict grid, red figure, the module number
def crown_swiss(m,col):
    n=MODS.index(m)+1
    q=[f'<rect x="34" y="16" width="82" height="82" fill="#fdfcf8" stroke="#11110f" stroke-width="1.6"/>']
    for k in range(1,4):
        v=34+k*82/4; q.append(f'<line x1="{v:.1f}" y1="16" x2="{v:.1f}" y2="98" stroke="#11110f" stroke-opacity=".18" stroke-width=".7"/><line x1="34" y1="{16+k*82/4:.1f}" x2="116" y2="{16+k*82/4:.1f}" stroke="#11110f" stroke-opacity=".18" stroke-width=".7"/>')
    q.append(f'<rect x="34" y="16" width="20.5" height="20.5" fill="#e52b24"/>')
    q.append(fig_paths(FIG[m],70,52,25,'#11110f','#e52b24',sw=.9,csw=1.6,lop=.85))
    q.append(f'<text x="114" y="95" text-anchor="end" font-family="Helvetica Neue,Helvetica,Arial,sans-serif" font-weight="700" font-size="17" fill="#11110f">{n:02d}</text>')
    return svg(q)
def tile_swiss(m,col):
    S=128; ex=f'<path d="M0,.5H{S}M.5,0V{S}M{S/2},0V{S}M0,{S/2}H{S}" stroke="#11110f" stroke-opacity=".35" stroke-width=".7"/>'
    return sq_tile(m,col,S,26,'#11110f',.8,ex,csw=1.3)

# ---------- REGAL: the Crown — five points with pearls, a jewelled band, the figure set in the centre stone
def crown_regal(m,col):
    body='M22,90 L16,38 L45,64 L58,26 L75,52 L92,26 L105,64 L134,38 L128,90 Z'
    q=[f'<path d="{body}" fill="{col}" fill-opacity=".32" stroke="#d7b45b" stroke-width="1.4" stroke-linejoin="round"/>',
       f'<path d="M26,86 L22,50 L46,70 L58,36 L75,60 L92,36 L104,70 L128,50 L124,86" fill="none" stroke="#d7b45b" stroke-opacity=".45" stroke-width=".7"/>']
    for x,y in [(16,38),(58,26),(92,26),(134,38)]: q.append(f'<circle cx="{x}" cy="{y-3}" r="3.4" fill="#f7eed8" stroke="#d7b45b" stroke-width=".8"/>')
    q.append('<line x1="75" y1="52" x2="75" y2="16" stroke="#d7b45b" stroke-width=".8"/><path d="M75,3 L76.6,8.4 L82,10 L76.6,11.6 L75,17 L73.4,11.6 L68,10 L73.4,8.4 Z" fill="#d7b45b"/>')
    q.append(f'<rect x="20" y="88" width="110" height="16" rx="2" fill="#2a1f3d" stroke="#d7b45b" stroke-width="1.3"/>')
    for x in [32,48,102,118]: q.append(f'<ellipse cx="{x}" cy="96" rx="4" ry="3" fill="{col}" stroke="#d7b45b" stroke-width=".7"/>')
    q.append(f'<circle cx="75" cy="68" r="22" fill="#1d1530" stroke="#d7b45b" stroke-width="1.5"/>')
    q.append(fig_paths(FIG[m],75,68,18,'#d7b45b',col,sw=.75,csw=1.2,lop=.95))
    return svg(q)
def tile_regal(m,col):
    S=110; ex=f'<path d="M{S/2},0 L{S},{S/2} L{S/2},{S} L0,{S/2} Z" fill="none" stroke="#d7b45b" stroke-opacity=".45" stroke-width=".7"/>'
    return sq_tile(m,col,S,22,'#d7b45b',.85,ex)

def C(*v): return dict(zip(MODS,v))
LOOKS.update({
 'sky':dict(name='Sky',crown=crown_sky,tile=tile_sky,cols=C('#6f52cc','#d93a30','#c43c94','#11968a','#1f74d1','#2e9d3a','#df6f12','#b8902a'),
   bg='#f8f7f2',bar='#f1efe5',line='rgba(34,33,37,.14)',panel='rgba(255,255,255,.88)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.14em',tabweight='600',
   crownw=96,crownh=72,padop=.5,lattice_op=.14,wash=.14,rule='rgba(184,144,42,.06)',glow='0 0 8px',pads=['#d93a30','#df6f12','#1f74d1','#6f52cc']),
 'neon':dict(name='Neon',crown=crown_neon,tile=tile_neon,cols=C('#9e42e8','#ee4380','#ff7ad9','#00bcd8','#2f6bff','#19d3a2','#ffb000','#e5c800'),
   bg='#fbf7fc',bar='#f6eff8',line='rgba(61,24,77,.18)',panel='rgba(255,255,255,.9)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.14em',tabweight='700',
   padop=.5,crownw=96,crownh=72,lattice_op=.16,wash=.22,rule='rgba(158,66,232,.06)',glow='0 0 10px',pads=['#ee4380','#ffb000','#00bcd8','#9e42e8']),
 'dark':dict(name='Dark',crown=crown_dark,tile=tile_dark,cols=C('#a99ee0','#e08078','#dc8fb4','#7fc4b8','#86a9de','#9cc48a','#e0a66e','#d6d2c7'),
   bg='#101010',bar='#141414',line='rgba(255,255,255,.12)',panel='rgba(25,25,25,.9)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.16em',tabweight='500',
   crownw=96,crownh=72,lattice_op=.07,wash=.10,rule='rgba(255,255,255,.025)',glow='0 0 6px',pads=['#e08078','#e0a66e','#86a9de','#a99ee0']),
 'storm':dict(name='Storm',crown=crown_storm,tile=tile_storm,cols=C('#ad97dd','#f07c70','#e08bb8','#62cec7','#7aa7e8','#8fc79a','#e8a15f','#e2b74f'),
   bg='#111218',bar='#14161d',line='rgba(255,255,255,.13)',panel='rgba(28,30,39,.9)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.16em',tabweight='600',
   crownw=96,crownh=72,lattice_op=.12,wash=.16,rule='rgba(226,183,79,.04)',glow='0 0 10px',pads=['#f07c70','#e8a15f','#7aa7e8','#ad97dd']),
 'reggae':dict(name='Reggae',crown=crown_reggae,tile=tile_reggae,cols=C('#f3c63f','#e04a3f','#f08a3a','#78c25a','#4fb39a','#c9d84a','#d77aa3','#e9dcb0'),
   bg='#0e1d13',bar='#10221a',line='rgba(248,241,215,.14)',panel='rgba(20,45,29,.9)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.16em',tabweight='700',
   crownw=96,crownh=72,lattice_op=.12,wash=.16,rule='rgba(243,198,63,.04)',glow='0 0 9px',pads=['#e04a3f','#f3c63f','#78c25a','#4fb39a']),
 'primary':dict(name='Primary',crown=crown_primary,tile=tile_primary,cols=C('#1464d2','#e33b31','#ffd400','#1464d2','#e33b31','#ffd400','#1464d2','#111111'),
   bg='#f6f4ec',bar='#f6f4ec',line='#111111',panel='rgba(255,255,255,.94)',font='inherit',tabfont='inherit',tabsize='11px',tabls='.12em',tabweight='800',
   padop=.5,crownw=96,crownh=72,lattice_op=.10,wash=.10,rule='rgba(17,17,17,.0)',glow='0 0 0',pads=['#e33b31','#ffd400','#1464d2','#111111']),
 'swiss':dict(name='Swiss',crown=crown_swiss,tile=tile_swiss,cols=C(*['#e52b24']*8),
   bg='#f3f1ea',bar='#f3f1ea',line='#11110f',panel='rgba(253,252,248,.96)',font='inherit',tabfont='"Helvetica Neue",Helvetica,Arial,sans-serif',tabsize='11px',tabls='.04em',tabweight='700',
   padop=.5,crownw=96,crownh=72,lattice_op=.10,wash=.05,rule='rgba(17,17,15,.0)',glow='0 0 0',pads=['#e52b24','#11110f','#e52b24','#11110f']),
 'regal':dict(name='Regal',crown=crown_regal,tile=tile_regal,cols=C('#9b6fd6','#c0395a','#d77aa8','#3fae86','#4f7fd8','#8fbf4a','#e09a3c','#d7b45b'),
   bg='#171225',bar='#1a1429',line='rgba(247,238,216,.14)',panel='rgba(36,28,54,.9)',font='inherit',tabfont='inherit',tabsize='10.5px',tabls='.18em',tabweight='600',
   crownw=96,crownh=72,lattice_op=.13,wash=.18,rule='rgba(215,180,91,.04)',glow='0 0 10px',pads=['#c0395a','#e09a3c','#4f7fd8','#9b6fd6']),
})

# ---------- STORM v2: a lancet window — storm cloud tracery at the head, fine rain behind the rose, a thin forked spire
def crown_storm(m,col):
    arch='M40,108 V64 A68,68 0 0 1 75,16 A68,68 0 0 1 110,64 V108 Z'
    q=[f'<defs><clipPath id="lc-{m}"><path d="{arch}"/></clipPath><linearGradient id="sg-{m}" x1="0" x2="0" y1="16" y2="108" gradientUnits="userSpaceOnUse">'
       f'<stop offset="0" stop-color="{col}" stop-opacity=".55"/><stop offset=".55" stop-color="#1c1e27"/><stop offset="1" stop-color="#14161d"/></linearGradient></defs>',
       f'<path d="{arch}" fill="url(#sg-{m})"/>']
    g=f'<g clip-path="url(#lc-{m})">'
    # rain: even fine dashes, slightly slanted
    d=''.join(f'M{x},{y}l-1.2,5' for i,x in enumerate(range(36,118,5)) for y in range(44+(i%3)*4,112,11))
    g+=f'<path d="{d}" stroke="{col}" stroke-opacity=".55" stroke-width=".7" stroke-linecap="round"/>'
    # cloud tracery: two scalloped bands
    for y,r,op in [(34,6,.75),(42,7.5,.45)]:
        d=f'M30,{y}'; x=30
        while x<120: d+=f' a{r},{r} 0 0 1 {2*r},0'; x+=2*r
        g+=f'<path d="{d}" fill="none" stroke="#f5f3f8" stroke-opacity="{op}" stroke-width=".8"/>'
    g+='</g>'; q.append(g)
    q.append(f'<path d="{arch}" fill="none" stroke="#e2b74f" stroke-width="1.3"/>')
    q.append('<path d="M46,108 V65 A62,62 0 0 1 75,24 A62,62 0 0 1 104,65 V108" fill="none" stroke="#e2b74f" stroke-opacity=".45" stroke-width=".6"/>')
    q.append(f'<circle cx="75" cy="72" r="22" fill="#111218" stroke="#e2b74f" stroke-width="1.2"/>')
    q.append(fig_paths(FIG[m],75,72,18,'#e2b74f',col,sw=.75,csw=1.15,lop=.9))
    q.append('<path d="M75,16 V11 L72,7 L77,4.5 L74,0" fill="none" stroke="#e2b74f" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/>')
    return svg(q)
def tile_storm(m,col):
    S=110; ex=''
    d=''.join(f'M{x},{y}l-1.4,6' for i,x in enumerate(range(3,S,9)) for y in range((i*7)%11,S,13))
    ex=f'<path d="{d}" stroke="{col}" stroke-opacity=".45" stroke-width=".7" stroke-linecap="round"/>'
    return sq_tile(m,col,S,26,'#e2b74f',.85,ex)

# ---------- REGGAE v2: the speaker — a tall cabinet, tweeter over woofer, the figure in the cone, red-gold-green sound waves pushing out
def crown_reggae(m,col):
    cx,cy=75,70; q=[]
    for i,(r,c) in enumerate([(38,'#d84a42'),(46,'#f3c63f'),(54,'#3f9f55')]):
        for s in (-1,1):
            a0,a1=math.radians(180-38),math.radians(180+38)
            x0,y0=cx+s*-r*math.cos(a0)*-1,0
            p0=(cx+s*r*math.cos(math.radians(38)),cy-r*math.sin(math.radians(38)))
            p1=(cx+s*r*math.cos(math.radians(38)),cy+r*math.sin(math.radians(38)))
            q.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 {1 if s>0 else 0} {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-opacity="{.95-i*.12:.2f}"/>')
    q.append('<rect x="45" y="10" width="60" height="92" rx="5" fill="#173923" stroke="#f8f1d7" stroke-opacity=".6" stroke-width="1.1"/>')
    q.append('<rect x="49" y="14" width="52" height="84" rx="3" fill="none" stroke="#f8f1d7" stroke-opacity=".18" stroke-width=".7"/>')
    q.append(f'<circle cx="75" cy="29" r="9" fill="#0b1710" stroke="{col}" stroke-width="1.3"/><circle cx="75" cy="29" r="3.2" fill="{col}" fill-opacity=".85"/>')
    q.append(f'<circle cx="{cx}" cy="{cy}" r="24" fill="#0b1710" stroke="{col}" stroke-width="1.8"/>')
    q.append(f'<circle cx="{cx}" cy="{cy}" r="20.5" fill="none" stroke="#f8f1d7" stroke-opacity=".3" stroke-width=".7"/>')
    q.append(fig_paths(FIG[m],cx,cy,17.5,'#f3c63f',col,sw=.75,csw=1.15,lop=.9))
    for x,y in [(50,15),(100,15),(50,97),(100,97)]: q.append(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#f8f1d7" fill-opacity=".55"/>')
    return svg(q)
def tile_reggae(m,col):
    S=120; ex=''.join(f'<circle cx="{S/2}" cy="{S/2}" r="{r}" fill="none" stroke="{c}" stroke-opacity=".4" stroke-width="1.2"/>' for r,c in [(36,'#d84a42'),(42,'#f3c63f'),(48,'#3f9f55')])
    return sq_tile(m,col,S,28,'#f3c63f',.8,ex)
LOOKS['storm'].update(crown=crown_storm,tile=tile_storm)
LOOKS['reggae'].update(crown=crown_reggae,tile=tile_reggae)

# ===================================================================================================
# EXP 0.3.39 BASES — every crown stands on something, after the Studio knob's meter plate (Justin, 7 Dec 2026:
# "the studio one looks awesome with a sort of plinth below it ... match this look ... appropriately with all the others").
# The crown art is scaled to sit on top of its base; the base carries a row lit in the module colour, like Studio's meter.
# Inactive tabs are greyed by the tab CSS, so only the active tab's base lights up.
BASE_TOP=95; BASE_S=.86
ART_BOTTOM={'sky':100,'neon':108,'dark':106,'storm':108,'reggae':102,'primary':102,'swiss':98,'regal':104}

def base_sky(m,col):
    q=['<path d="M20,98 H130 L124,110 H26 Z" fill="#f1efe5" stroke="#b8902a" stroke-width="1"/>',
       '<rect x="14" y="94.5" width="122" height="4.5" rx="1.2" fill="#fbfaf5" stroke="#b8902a" stroke-width="1"/>']
    for k in range(11):
        x=33+k*8.4; lit=k<7
        q.append(f'<path d="M{x:.1f},106 q-2.2,-2.6 0,-5.2 q2.2,2.6 0,5.2Z" fill="{col if lit else "#d9d4c2"}" stroke="#b8902a" stroke-width=".4" stroke-opacity=".7"/>')
    return ''.join(q)
def base_neon(m,col):
    q=[f'<line x1="32" y1="93" x2="32" y2="97" stroke="{col}" stroke-width="1.2"/><line x1="118" y1="93" x2="118" y2="97" stroke="{col}" stroke-width="1.2"/>',
       '<rect x="20" y="96.5" width="110" height="13" rx="2.5" fill="#1c0f28" stroke="#3d184d" stroke-width="1"/>']
    g=f'<g filter="url(#gb-{m})">'
    for k in range(12):
        x=27.5+k*8.6; lit=k<8
        g+=f'<circle cx="{x:.1f}" cy="103" r="2.3" fill="{col if lit else "#3a2a48"}"/>'
    q.append(f'<defs><filter id="gb-{m}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="1.3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'+g+'</g>')
    return ''.join(q)
def base_dark(m,col):
    return ('<rect x="22" y="95" width="106" height="6.5" fill="#141414" stroke="#d6d2c7" stroke-width="1"/>'
            '<rect x="12" y="101.5" width="126" height="7.5" fill="#141414" stroke="#d6d2c7" stroke-width="1"/>'
            f'<line x1="36" y1="98.25" x2="114" y2="98.25" stroke="{col}" stroke-width="1.4" stroke-linecap="round"/>')
def base_storm(m,col):
    q=['<path d="M24,94.5 H126 L122,100 H28 Z" fill="#1c1e27" stroke="#e2b74f" stroke-width="1.1" stroke-linejoin="round"/>']
    for x in (40,75,110): q.append(f'<path d="M{x-6},100 H{x+6} L{x+3},104 H{x-3} Z" fill="#1c1e27" stroke="#e2b74f" stroke-width=".8" stroke-opacity=".8"/>')
    for k in range(13):
        x=30+k*7.5; lit=k<9
        q.append(f'<line x1="{x:.1f}" y1="107" x2="{x-1:.1f}" y2="110.5" stroke="{col if lit else "#3a3d4a"}" stroke-width="1.3" stroke-linecap="round"/>')
    return ''.join(q)
def base_reggae(m,col):
    q=['<rect x="30" y="95" width="90" height="16" rx="2" fill="#10221a" stroke="#f8f1d7" stroke-opacity=".55" stroke-width="1"/>']
    for x,y in [(30,95),(116,95),(30,107),(116,107)]: q.append(f'<rect x="{x}" y="{y}" width="4" height="4" fill="none" stroke="#f3c63f" stroke-opacity=".8" stroke-width=".8"/>')
    hs=[4,7,9,6,10,8,5,9,7,4,6,3]; cs=['#d84a42']*4+['#f3c63f']*4+['#3f9f55']*4
    for k,(h,c) in enumerate(zip(hs,cs)):
        x=38+k*6.4; q.append(f'<rect x="{x:.1f}" y="{108.5-h}" width="4.2" height="{h}" rx=".6" fill="{c}"/>')
    return ''.join(q)
def base_primary(m,col):
    return (f'<rect x="30" y="95" width="90" height="4" fill="{col}" stroke="#111" stroke-width="1.6"/>'
            '<rect x="16" y="99" width="118" height="9" fill="#111"/>')
def base_swiss(m,col):
    n=MODS.index(m); q=['<line x1="18" y1="100" x2="132" y2="100" stroke="#11110f" stroke-width="2"/>']
    for k in range(29):
        x=18+k*114/28; major=k%4==0
        q.append(f'<line x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="{106 if major else 103}" stroke="#11110f" stroke-width="{1.2 if major else .7}"/>')
    x=18+n*4*114/28
    q.append(f'<path d="M{x:.1f},101 l-3.5,8 h7 Z" fill="#e52b24"/>')
    return ''.join(q)
def base_regal(m,col):
    pil='M10,100 Q9,89 26,91 H124 Q141,89 140,100 Q141,111 124,109 H26 Q9,111 10,100 Z'
    q=[f'<path d="{pil}" fill="{col}" fill-opacity=".9" stroke="#d7b45b" stroke-width="1.4"/>',
       f'<path d="{pil}" fill="none" stroke="#2a1f3d" stroke-opacity=".35" stroke-width="3" transform="translate(75 99.5) scale(.86 .55) translate(-75 -99.5)"/>',
       '<path d="M30,99.5 H120" stroke="#d7b45b" stroke-opacity=".55" stroke-width=".7" stroke-dasharray="1.5 2"/>']
    for x,s in ((10,-1),(140,1)):
        q.append(f'<path d="M{x},99 l{s*4},2 l{s*-1},7 l{s*2},0" fill="none" stroke="#d7b45b" stroke-width="1"/><circle cx="{x+s*5:.1f}" cy="108.5" r="1.6" fill="#d7b45b"/>')
    return ''.join(q)
BASES={'sky':base_sky,'neon':base_neon,'dark':base_dark,'storm':base_storm,'reggae':base_reggae,'primary':base_primary,'swiss':base_swiss,'regal':base_regal}
BASE_BEHIND={'regal'}

def with_base(t,sv,m,col):
    if t not in BASES: return sv
    a=sv.index('>')+1; b=sv.rindex('</svg>'); inner=sv[a:b]
    ty=BASE_TOP-BASE_S*ART_BOTTOM[t]
    if t=='regal': ty+=2   # the crown sinks into its cushion
    art=f'<g transform="translate(75 {ty:.2f}) scale({BASE_S}) translate(-75 0)">{inner}</g>'
    base=BASES[t](m,col)
    return sv[:a]+(base+art if t in BASE_BEHIND else art+base)+sv[b:]
