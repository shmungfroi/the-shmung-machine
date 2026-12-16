#!/usr/bin/env python3
"""Solo notice screenshots (EXP 0.3.42 Returns, fixes after the independent check).

  python3 tests/tools/mixer_solo_shots.py OUTDIR [look ...]

Reverb Return on solo. Garden at 1400 and 390 px, unfolded and folded; every Look at 1400 px; solo-sheet-looks.png.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from run import Server, ROOT, CHROME, ARGS
from mixer_returns_shots import LOOKS, NAMES, page, frame, hscroll

SOLO = "document.querySelector(`.mixer-strip[data-mixer-channel='reverbReturn'] .solo`).click()"
FOLD = "document.getElementById('mixerReturnsMarker').click()"


def main():
    a = sys.argv[1:]; out = Path(a[0]); out.mkdir(parents=True, exist_ok=True); looks = a[1:] or LOOKS
    srv = Server(ROOT)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        for look in looks:
            n = NAMES[look]
            ctx, pg = page(br, srv.url, look, 1400, 900)
            pg.evaluate(SOLO); pg.wait_for_timeout(250)
            frame(pg, "#mixerConsoleViewport", 60); hscroll(pg, "start")
            pg.screenshot(path=str(out / f"solo-{n}-1400.png"))
            if look == "garden":
                pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(250)
                pg.screenshot(path=str(out / f"solo-{n}-1400-page-top.png"))
                frame(pg, "#mixerConsoleViewport", 60)
                pg.evaluate(FOLD); pg.wait_for_timeout(250); pg.screenshot(path=str(out / f"solo-{n}-1400-folded.png"))
            ctx.close()
            if look == "garden":
                ctx, pg = page(br, srv.url, look, 390, 844)
                pg.evaluate(SOLO); pg.wait_for_timeout(250)
                pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(250)
                pg.screenshot(path=str(out / f"solo-{n}-390-page-top.png"))
                frame(pg, ".mixer-console-map", 70); hscroll(pg, "start")
                pg.screenshot(path=str(out / f"solo-{n}-390.png"))
                pg.evaluate(FOLD); pg.wait_for_timeout(250); hscroll(pg, "start")
                pg.evaluate("document.getElementById('mixerConsoleViewport').scrollLeft+=300"); pg.wait_for_timeout(200)
                pg.screenshot(path=str(out / f"solo-{n}-390-folded.png"))
                ctx.close()
        br.close()
    from PIL import Image
    files = [out / f"solo-{NAMES[l]}-1400.png" for l in LOOKS if (out / f"solo-{NAMES[l]}-1400.png").exists()]
    if len(files) > 1:
        tw, th = 700, 450
        sheet = Image.new("RGB", (tw * 2, th * ((len(files) + 1) // 2)), "#111")
        for i, f in enumerate(files):
            sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS), ((i % 2) * tw, (i // 2) * th))
        sheet.save(out / "solo-sheet-looks.png")


if __name__ == "__main__":
    main()
