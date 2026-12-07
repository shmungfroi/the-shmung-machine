"""python3 tools/look-crowns/build.py index.html  — inserts or replaces the <style id="look-crowns"> block"""
import re,sys,os; sys.path.insert(0,os.path.dirname(__file__)); import looks
p=sys.argv[1]; s=open(p).read()
old=re.search(r'<style id="look-crowns">.*?</style>\n',s,flags=re.S)  # EXP 0.3.39: replace in place, keep the cascade order
pf=re.findall(r':root\[data-theme="garden"\] (\.pad\[data-pad="\d+"\])\{(--pfig:[^}]*)\}',s); assert len(pf)==16
css=['/* ===== EXP 0.3.33 LOOKS — every Look gets the Garden treatment with its own crowns ===== */',
     '/* the sixteen pad figures, available to every Look */']+[f':root {sel}{{{v}}}' for sel,v in pf]
for t in ['pro','sky','neon','dark','storm','reggae','primary','swiss','regal']: css.append(looks.css_for(t))
css.append('''@media (max-width:760px){
  :root:not([data-theme="garden"]) nav.tabs{display:flex!important;overflow-x:auto!important;overflow-y:hidden!important;padding:8px 6px 0!important;scrollbar-width:none}
  :root:not([data-theme="garden"]) nav.tabs::-webkit-scrollbar{display:none}
  :root:not([data-theme="garden"]) nav.tabs .tab{flex:0 0 84px;font-size:9px!important;letter-spacing:.1em!important;padding-bottom:8px!important}
  :root:not([data-theme="garden"]) nav.tabs .tab::before{width:58px!important;height:44px!important;background-size:58px auto!important}
}''')
blk='<style id="look-crowns">\n'+'\n'.join(css)+'\n</style>\n'
if old: s=s[:old.start()]+blk+s[old.end():]
else:
    k=s.rindex('</head>'); s=s[:k]+blk+s[k:]
open(p,'w').write(s); print('ok',len(s))
