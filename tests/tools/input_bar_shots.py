#!/usr/bin/env python3
"""Input bar preview screenshots (EXP 0.3.41 Bar, visual finish).

  python3 tests/tools/input_bar_shots.py OUTDIR [look ...] [--states] [--sheet]

For each Look: 1366 closed/open and 390 closed/open (Full Machine, Daybreak tab); Focus closed/open for garden and swiss.
--states adds the Enable input button states (connecting, on, blocked) for each Look at 1366.
--sheet builds CONTACT-SHEET.png from the files in OUTDIR.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run import Server, ROOT, CHROME, ARGS

LOOKS = ["garden", "pro", "sky", "neon", "dark", "storm", "reggae", "primary", "swiss", "regal"]
NAMES = {"garden": "garden", "pro": "studio", "sky": "sky", "neon": "neon", "dark": "dark", "storm": "storm",
         "reggae": "reggae", "primary": "primary", "swiss": "swiss", "regal": "regal"}
FOCUS = ["garden", "swiss"]


def page(br, url, look, w, h, focus=False):
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 500 else 1)
    ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    pg = ctx.new_page()
    pg.goto(url + "index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
    if not focus:
        if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"):
            pg.click("#workspaceFullBtn"); pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('.tab[data-tab=\"daybreak\"]').click()"); pg.wait_for_timeout(250)
    return ctx, pg


def snap(pg, out, w, h):
    pg.evaluate("document.activeElement&&document.activeElement.blur()")
    pg.evaluate("var t=document.getElementById('toast');if(t)t.style.visibility='hidden'")
    # frame the top of Daybreak: the page line, the bar, and the start of Echo
    y = pg.evaluate("(()=>{const b=document.getElementById('daybreakInputBar').getBoundingClientRect();return Math.max(0,b.top+scrollY-%d)})()" % (250 if w > 500 else 205))
    pg.evaluate("window.scrollTo(0,%d)" % y); pg.wait_for_timeout(250)
    pg.screenshot(path=str(out))


def setopen(pg, want):
    if pg.evaluate("document.getElementById('daybreakInputToggle').getAttribute('aria-expanded')==='true'") != want:
        pg.evaluate("document.getElementById('daybreakInputToggle').click()"); pg.wait_for_timeout(300)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    out = Path(a[0]); out.mkdir(parents=True, exist_ok=True)
    looks = a[1:] or LOOKS
    states = "--states" in sys.argv
    srv = Server(ROOT)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for look in looks:
            n = NAMES[look]
            for w, h in ((1366, 768), (390, 844)):
                ctx, pg = page(br, srv.url, look, w, h)
                setopen(pg, False); snap(pg, out / f"{n}-{w}-closed.png", w, h)
                setopen(pg, True); snap(pg, out / f"{n}-{w}-open.png", w, h)
                if states:
                    # real "on": the test browser's fake microphone
                    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(1500)
                    snap(pg, out / f"{n}-{w}-state-on.png", w, h)
                    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(400)
                    # real "blocked": the app's own refusal path (as test i8 does)
                    pg.evaluate("void(navigator.mediaDevices.getUserMedia=()=>Promise.reject(new DOMException('refused','NotAllowedError')))")
                    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(900)
                    snap(pg, out / f"{n}-{w}-state-blocked.png", w, h)
                    # "connecting": a request that never answers
                    pg.evaluate("void(navigator.mediaDevices.getUserMedia=()=>new Promise(()=>{}))")
                    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(500)
                    snap(pg, out / f"{n}-{w}-state-connecting.png", w, h)
                ctx.close()
            if look in FOCUS:
                ctx, pg = page(br, srv.url, look, 1366, 768, focus=True)
                setopen(pg, False); snap(pg, out / f"{n}-1366-focus-closed.png", 1366, 768)
                setopen(pg, True); snap(pg, out / f"{n}-1366-focus-open.png", 1366, 768)
                ctx.close()
            print("shot", n, flush=True)
        br.close()
    srv.stop()
    if "--sheet" in sys.argv:
        sheet(out)


def sheet(out):
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(str(ROOT / "fonts" / "Outfit-Regular.ttf"), 22)
    LW, LH, PW, PH = 620, 349, 180, 390          # laptop and phone thumbnails
    pad, label = 14, 40
    roww = pad + LW + pad + LW + pad + PW + pad + PW + pad
    rowh = label + PH + pad
    rows = [l for l in LOOKS if (out / f"{NAMES[l]}-1366-closed.png").exists()]
    img = Image.new("RGB", (roww, rowh * len(rows) + pad), "#f3efe6")
    d = ImageDraw.Draw(img)
    for i, look in enumerate(rows):
        n = NAMES[look]; y = pad + i * rowh
        title = {"pro": "Studio"}.get(look, n.capitalize())
        d.text((pad, y + 6), f"{title}   ·   laptop closed, laptop open, phone closed, phone open" + ("" if look == "garden" else "   (phones always wear the Garden Look)"), fill="#2a2216", font=font)
        x = pad
        for f, w, h in ((f"{n}-1366-closed.png", LW, LH), (f"{n}-1366-open.png", LW, LH), (f"{n}-390-closed.png", PW, PH), (f"{n}-390-open.png", PW, PH)):
            im = Image.open(out / f).convert("RGB"); im = im.resize((w, h), Image.LANCZOS)
            img.paste(im, (x, y + label)); d.rectangle((x - 1, y + label - 1, x + w, y + label + h), outline="#a8997a"); x += w + pad
    img.save(out / "CONTACT-SHEET.png")
    print("sheet", img.size)


if __name__ == "__main__":
    main()
