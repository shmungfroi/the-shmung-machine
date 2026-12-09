#!/usr/bin/env python3
"""Input bar tidy preview screenshots (EXP 0.3.41.1 Bar tidy, part 2: C1 meter track, C2 trim label, C3 Monitor box).

  python3 tests/tools/input_bar_tidy_shots.py OUTDIR [--shots] [--sheet] [--before OTHER_REPO]

--shots   every Look at 1366 px: closed, open, input on, refused, Focus closed and open; Garden at 390 px (phones always wear
          Garden): closed, open, input on, refused; and the meter moving (Garden and Swiss at 1366, Garden at 390).
--sheet   CONTACT-SHEET.png: one tall image made to be read on a phone. Each Look: the whole closed bar, then the open bar
          in two halves, drawn at double size so it stays sharp when zoomed.
--before  with the folder of an older build (for example a checkout of main): BEFORE-AFTER.png (Garden, Swiss, Primary and the
          phone) and BEFORE-AFTER-C1-meter.png, -C2-trim.png, -C3-monitor.png (all ten Looks).
"""
import io, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run import Server, ROOT, CHROME, ARGS
from PIL import Image, ImageDraw, ImageFont

LOOKS = ["garden", "pro", "sky", "neon", "dark", "storm", "reggae", "primary", "swiss", "regal"]
NAMES = {"pro": "studio"}
PAPER, INK, QUIET, RULE = "#f3efe6", "#2a2216", "#6f6452", "#a8997a"


def name(look): return NAMES.get(look, look)
def title(look): return name(look).capitalize()
def font(size, bold=False): return ImageFont.truetype(str(ROOT / "fonts" / ("Outfit-Bold.ttf" if bold else "Outfit-Regular.ttf")), size)


def page(br, url, look, w, h, focus=False, scale=None):
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=scale or (2 if w < 500 else 1))
    ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');}catch(e){}" % look)
    pg = ctx.new_page()
    pg.goto(url + "index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
    if not focus:
        if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"):
            pg.click("#workspaceFullBtn"); pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('.tab[data-tab=\"daybreak\"]').click()"); pg.wait_for_timeout(250)
    return ctx, pg


def tidy(pg):
    pg.evaluate("document.activeElement&&document.activeElement.blur()")
    pg.evaluate("var t=document.getElementById('toast');if(t)t.style.visibility='hidden'")
    pg.mouse.move(3, 3)


def frame(pg, w):
    """Frame the top of Daybreak: the page line, the bar, and the start of Echo."""
    tidy(pg)
    y = pg.evaluate("(()=>{const b=document.getElementById('daybreakInputBar').getBoundingClientRect();return Math.max(0,b.top+scrollY-%d)})()" % (250 if w > 500 else 205))
    pg.evaluate("window.scrollTo(0,%d)" % y); pg.wait_for_timeout(250)


def snap(pg, out, w):
    frame(pg, w); pg.screenshot(path=str(out))


def setopen(pg, want):
    if pg.evaluate("document.getElementById('daybreakInputToggle').getAttribute('aria-expanded')==='true'") != want:
        pg.evaluate("document.getElementById('daybreakInputToggle').click()"); pg.wait_for_timeout(300)


def input_on(pg):
    pg.evaluate("document.getElementById('daybreakMicBtn').click()")
    pg.wait_for_function("document.getElementById('daybreakInputStatus').textContent==='Input active'", timeout=10000); pg.wait_for_timeout(300)


def refuse(pg):
    """The app's own refusal path (as test i8 does)."""
    pg.evaluate("void(navigator.mediaDevices.getUserMedia=()=>Promise.reject(new DOMException('refused','NotAllowedError')))")
    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(900)


def snap_moving(pg, out, w):
    """Catch the level while the test browser's fake microphone is sounding."""
    frame(pg, w)
    for _ in range(80):
        if pg.evaluate("parseFloat((document.getElementById('micMeter').style.transform.match(/[\\d.]+/)||[0])[0])") > .3:
            break
        pg.wait_for_timeout(40)
    pg.screenshot(path=str(out))


def shots(br, url, out):
    for look in LOOKS:
        n = name(look)
        ctx, pg = page(br, url, look, 1366, 768)
        setopen(pg, False); snap(pg, out / f"{n}-1366-closed.png", 1366)
        setopen(pg, True); snap(pg, out / f"{n}-1366-open.png", 1366)
        input_on(pg); snap(pg, out / f"{n}-1366-state-on.png", 1366)
        if look in ("garden", "swiss"):
            setopen(pg, False); snap_moving(pg, out / f"{n}-1366-meter-moving.png", 1366)
        pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(400)
        refuse(pg); snap(pg, out / f"{n}-1366-state-blocked.png", 1366)
        ctx.close()
        ctx, pg = page(br, url, look, 1366, 768, focus=True)
        setopen(pg, False); snap(pg, out / f"{n}-1366-focus-closed.png", 1366)
        setopen(pg, True); snap(pg, out / f"{n}-1366-focus-open.png", 1366)
        ctx.close()
        print("shot", n, flush=True)
    ctx, pg = page(br, url, "garden", 390, 844)
    setopen(pg, False); snap(pg, out / "garden-390-closed.png", 390)
    setopen(pg, True); snap(pg, out / "garden-390-open.png", 390)
    input_on(pg); snap(pg, out / "garden-390-state-on.png", 390)
    setopen(pg, False); snap_moving(pg, out / "garden-390-meter-moving.png", 390)
    pg.evaluate("document.getElementById('daybreakMicBtn').click()"); pg.wait_for_timeout(400)
    refuse(pg); snap(pg, out / "garden-390-state-blocked.png", 390)
    ctx.close()
    print("shot garden 390", flush=True)


def clip(pg, sel, pad=(0, 0, 0, 0), part=None):
    """A picture of one element (plus padding left, top, right, bottom). part=(from, to) keeps a slice of its width, 0 to 1."""
    tidy(pg); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(150)
    b = pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return [r.left,r.top+scrollY,r.width,r.height]}", sel)
    x, y, w, h = b[0] - pad[0], b[1] - pad[1], b[2] + pad[0] + pad[2], b[3] + pad[1] + pad[3]
    if part: x, w = x + w * part[0], w * (part[1] - part[0])
    return Image.open(io.BytesIO(pg.screenshot(full_page=True, clip={"x": x, "y": y, "width": w, "height": h}))).convert("RGB")


def stack(rows, width, out):
    """rows: ('h1'|'h2'|'note', text) or ('img', Image). One column, on paper."""
    pad = 28
    rows = [("img", r[1].resize((width, round(r[1].height * width / r[1].width)), Image.LANCZOS)) if r[0] == "img" and r[1].width > width else r for r in rows]
    def height(r):
        if r[0] == "img": return r[1].height + 14
        return {"h1": 92, "h2": 70, "note": 44, "tag": 38, "gap": 30}[r[0]]
    img = Image.new("RGB", (width + pad * 2, sum(height(r) for r in rows) + pad * 2), PAPER); d = ImageDraw.Draw(img); y = pad
    for r in rows:
        if r[0] == "img":
            im = r[1]
            img.paste(im, (pad, y)); d.rectangle((pad - 1, y - 1, pad + im.width, y + im.height), outline=RULE)
        elif r[0] == "h1": d.text((pad, y + 18), r[1], fill=INK, font=font(52, True))
        elif r[0] == "h2": d.text((pad, y + 20), r[1], fill=INK, font=font(38, True)); d.line((pad, y + 6, width + pad, y + 6), fill=RULE, width=2)
        elif r[0] == "note": d.text((pad, y + 4), r[1], fill=QUIET, font=font(26))
        elif r[0] == "tag": d.text((pad, y + 4), r[1], fill=QUIET, font=font(26, True))
        y += height(r)
    img.save(out); print("sheet", out.name, img.size, flush=True)


def sheet(br, url, out):
    W = 1366   # each half of the open bar is 683 px of screen, drawn at double size
    rows = [("h1", "Input bar tidy · all ten Looks"), ("note", "EXP 0.3.41.1 Bar tidy. Each Look: the bar closed, then open in two halves (left, right)."),
            ("note", "Laptop, 1366 px. Pinch to zoom; the pictures are double size."), ("gap", "")]
    for look in LOOKS:
        ctx, pg = page(br, url, look, 1366, 900, scale=2)
        setopen(pg, False); closed = clip(pg, "#daybreakInputBar", (8, 8, 8, 8))
        setopen(pg, True); left = clip(pg, "#daybreakInputBar", (8, 8, 8, 8), (0, .5)); right = clip(pg, "#daybreakInputBar", (8, 8, 8, 8), (.5, 1))
        ctx.close()
        rows += [("h2", title(look)), ("img", closed), ("img", left), ("img", right), ("gap", "")]
        print("sheet part", name(look), flush=True)
    ctx, pg = page(br, url, "garden", 390, 844, scale=3)
    setopen(pg, False); closed = clip(pg, "#daybreakInputBar", (9, 9, 9, 9))
    setopen(pg, True); opened = clip(pg, "#daybreakInputBar", (9, 9, 9, 9))
    ctx.close()
    cw = (W - 24) // 2
    c2 = closed.resize((cw, round(closed.height * cw / closed.width)), Image.LANCZOS); o2 = opened.resize((cw, round(opened.height * cw / opened.width)), Image.LANCZOS)
    both = Image.new("RGB", (W, max(c2.height, o2.height)), PAPER); both.paste(c2, (0, 0)); both.paste(o2, (cw + 24, 0))
    rows += [("h2", "Phone, 390 px (phones always wear Garden)"), ("note", "Closed and open."), ("img", both)]
    stack(rows, W, out / "CONTACT-SHEET.png")


# what to cut out for each fix: (state, selector, padding, slice of width)
CUTS = {
    "C1": ("Resting meter: the empty track now reads as a meter", False, ".db-input-head", (6, 4, 6, 4), (0, .56)),
    "C2": ("Input trim label: on the same line as its neighbours", True, "#daybreakInputPanel .daybreak-input-routing", (8, 10, 12, 10), (.42, 1)),
    "C3": ("Monitor box: the same tone as the fields beside it", True, "#daybreakInputPanel .db-input-fields", (10, 10, 0, 10), (0, .44)),
}


def cut(br, url, look, key, w=1366):
    _, opened, sel, pad, part = CUTS[key]
    ctx, pg = page(br, url, look, w, 900, scale=2)
    setopen(pg, opened)
    if w < 500: im = clip(pg, "#daybreakInputBar", (9, 9, 9, 9))
    else:
        im = clip(pg, sel, pad, part)
        if key == "C3":   # keep only up to the first field: crop the helper line away
            im = im.crop((0, 0, im.width, min(im.height, 2 * 80)))
    ctx.close()
    return im


def before_after(br, url, old_url, out):
    W = 1366 * 2 * 56 // 100
    short = [("h1", "Before and after · the three fixes"), ("note", "Before is the live app (EXP 0.3.41 Bar). After is EXP 0.3.41.1 Bar tidy."), ("gap", "")]
    for key in ("C1", "C2", "C3"):
        full = [("h1", f"{key} · before and after, all ten Looks"), ("note", CUTS[key][0] + "."), ("gap", "")]
        short += [("h2", f"{key} · {CUTS[key][0]}")]
        for look in LOOKS:
            b, a = cut(br, old_url, look, key), cut(br, url, look, key)
            part = [("tag", f"{title(look)} · before"), ("img", b), ("tag", f"{title(look)} · after"), ("img", a), ("gap", "")]
            full += part
            if look in ("garden", "swiss", "primary"): short += part
        if key == "C1":
            b, a = cut(br, old_url, "garden", key, 390), cut(br, url, "garden", key, 390)
            pair = Image.new("RGB", (b.width * 2 + 40, b.height), PAPER); pair.paste(b, (0, 0)); pair.paste(a, (b.width + 40, 0))
            part = [("tag", "Phone (Garden) · before on the left, after on the right"), ("img", pair), ("gap", "")]
            full += part; short += part
        stack(full, W, out / {"C1": "BEFORE-AFTER-C1-meter.png", "C2": "BEFORE-AFTER-C2-trim.png", "C3": "BEFORE-AFTER-C3-monitor.png"}[key])
    stack(short, W, out / "BEFORE-AFTER.png")


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    out = Path(a[0]); out.mkdir(parents=True, exist_ok=True)
    srv = Server(ROOT)
    old = Server(Path(a[1])) if "--before" in sys.argv else None
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        if "--shots" in sys.argv: shots(br, srv.url, out)
        if "--sheet" in sys.argv: sheet(br, srv.url, out)
        if old: before_after(br, srv.url, old.url, out)
        br.close()
    srv.stop()
    if old: old.stop()


if __name__ == "__main__":
    main()
