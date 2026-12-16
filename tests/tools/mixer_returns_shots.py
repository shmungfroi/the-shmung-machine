#!/usr/bin/env python3
"""Mixer returns screenshots (EXP 0.3.42 Returns, visual finish).

  python3 tests/tools/mixer_returns_shots.py OUTDIR PREFIX [look ...] [--sheet] [--root DIR]

Per Look at 1400x900: the console at its start (Main and the start of Returns) and after the Returns button.
Garden also at 390x844 (start, Returns), and the overview at 900, 1000, 1180 and 1400 px.
Also states (Garden, Swiss, Neon): a return muted, soloed and focused, then the Returns group folded. --sheet builds PREFIX-sheet-*.png.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run import Server, ROOT, CHROME, ARGS

LOOKS = ["garden", "pro", "sky", "neon", "dark", "storm", "reggae", "primary", "swiss", "regal"]
NAMES = {"garden": "garden", "pro": "studio", "sky": "sky", "neon": "neon", "dark": "dark", "storm": "storm",
         "reggae": "reggae", "primary": "primary", "swiss": "swiss", "regal": "regal"}


def page(br, url, look, w, h):
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 500 else 1,
                         is_mobile=w < 500, has_touch=w < 500)
    ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    pg = ctx.new_page()
    pg.goto(url + "index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
    if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"):
        pg.evaluate("document.getElementById('workspaceFullBtn').click()"); pg.wait_for_timeout(200)
    pg.evaluate("document.querySelector('.tab[data-tab=\"mixer\"]').click()"); pg.wait_for_timeout(350)
    return ctx, pg


def frame(pg, sel, pad):
    pg.evaluate("document.activeElement&&document.activeElement.blur()")
    pg.evaluate("var t=document.getElementById('toast');if(t)t.style.visibility='hidden'")
    y = pg.evaluate("(()=>{const b=document.querySelector('%s').getBoundingClientRect();return Math.max(0,b.top+scrollY-%d)})()" % (sel, pad))
    pg.evaluate("window.scrollTo(0,%d)" % y); pg.wait_for_timeout(200)


def hscroll(pg, where):
    pg.evaluate("""w=>{const v=document.getElementById('mixerConsoleViewport');v.style.scrollBehavior='auto';
      if(w==='start'){v.scrollLeft=0;return}
      const m=document.getElementById(w),c=document.getElementById('mixerConsole');
      v.scrollLeft+=m.getBoundingClientRect().left-v.getBoundingClientRect().left-6;}""", where)
    pg.wait_for_timeout(250)


def main():
    argv = sys.argv[1:]
    root = ROOT
    if "--root" in argv:
        i = argv.index("--root"); root = Path(argv[i + 1]); del argv[i:i + 2]
    a = [x for x in argv if not x.startswith("--")]
    out = Path(a[0]); out.mkdir(parents=True, exist_ok=True); pre = a[1]
    looks = a[2:] or LOOKS
    srv = Server(root)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for look in looks:
            n = NAMES[look]
            ctx, pg = page(br, srv.url, look, 1400, 900)
            frame(pg, "#mixerConsoleViewport", 60)
            hscroll(pg, "start"); pg.screenshot(path=str(out / f"{pre}-{n}-1400-main.png"))
            hscroll(pg, "mixerReturnsMarker"); pg.screenshot(path=str(out / f"{pre}-{n}-1400-returns.png"))
            if look in ("garden", "swiss", "neon"):
                # states: Reverb Return soloed, Delay Return muted, Chorus Return focused
                pg.evaluate("""()=>{const s=k=>document.querySelector(`.mixer-strip[data-mixer-channel='${k}']`);
                  s('delayReturn')?.querySelector('.mute').click();s('reverbReturn')?.querySelector('.solo').click();}""")
                pg.wait_for_timeout(200)
                pg.evaluate("document.querySelector(`.mixer-strip[data-mixer-channel='chorusReturn'] .mixer-channel-head`)?.click()")
                pg.wait_for_timeout(200)
                hscroll(pg, "mixerReturnsMarker"); pg.screenshot(path=str(out / f"{pre}-{n}-1400-states.png"))
                if pg.evaluate("document.getElementById('mixerReturnsMarker').getAttribute('role')==='button'"):
                    hscroll(pg, "start"); pg.evaluate("document.getElementById('mixerReturnsMarker').click()"); pg.wait_for_timeout(250)
                    pg.screenshot(path=str(out / f"{pre}-{n}-1400-folded.png"))
                    pg.evaluate("document.getElementById('mixerReturnsMarker').click()"); pg.wait_for_timeout(150)
            ctx.close()
            if look == "garden":
                for w in (900, 1000, 1180, 1400):
                    ctx, pg = page(br, srv.url, look, w, 900)
                    frame(pg, ".mixer-console-map", 250)
                    pg.screenshot(path=str(out / f"{pre}-{n}-{w}-overview.png"))
                    ctx.close()
                ctx, pg = page(br, srv.url, look, 390, 844)
                frame(pg, ".mixer-console-map", 70)
                hscroll(pg, "start"); pg.screenshot(path=str(out / f"{pre}-{n}-390-main.png"))
                hscroll(pg, "mixerReturnsMarker"); pg.screenshot(path=str(out / f"{pre}-{n}-390-returns.png"))
                pg.evaluate("""()=>{const v=document.getElementById('mixerConsoleViewport');v.scrollLeft+=260}"""); pg.wait_for_timeout(200)
                pg.screenshot(path=str(out / f"{pre}-{n}-390-returns-2.png"))
                if pg.evaluate("document.getElementById('mixerReturnsMarker').getAttribute('role')==='button'"):
                    hscroll(pg, "mixerReturnsMarker"); pg.evaluate("document.getElementById('mixerReturnsMarker').click()"); pg.wait_for_timeout(250)
                    pg.screenshot(path=str(out / f"{pre}-{n}-390-folded.png"))
                ctx.close()
        br.close()
    srv.stop() if hasattr(srv, "stop") else None
    if "--sheet" in sys.argv:
        from PIL import Image
        for kind in ("main", "returns"):
            files = [out / f"{pre}-{NAMES[l]}-1400-{kind}.png" for l in LOOKS if (out / f"{pre}-{NAMES[l]}-1400-{kind}.png").exists()]
            if not files: continue
            tw, th = 700, 450
            sheet = Image.new("RGB", (tw * 2, th * ((len(files) + 1) // 2)), "#111")
            for i, f in enumerate(files):
                sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS), ((i % 2) * tw, (i // 2) * th))
            sheet.save(out / f"{pre}-sheet-1400-{kind}.png")


if __name__ == "__main__":
    main()
