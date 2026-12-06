#!/usr/bin/env python3
"""Daybreak screenshots for review (batch 2a). Serves the repo locally, like tests/run.py.

  python3 tests/shots.py OUT.png WIDTH HEIGHT LOOK CHARACTER [folds: 0|1] [test sound: 0|1]

LOOK is a Look id (garden, swiss, ...). CHARACTER is 0-100. The page opens in Full Machine on the Daybreak tab.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import Server, ROOT, CHROME, ARGS

SET = "([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}"


def shot(br, url, out, w, h, look, character, folds=False, sound=True):
    phone = w < 500
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if phone else 1)
    ctx.add_init_script("try{localStorage.setItem('shmungThemeV2','%s');localStorage.setItem('shmungGardenV1','1');localStorage.setItem('shmungTipDismissed','1');%s}catch(e){}"
                        % (look, "localStorage.setItem('shmungDaybreakFolds',JSON.stringify({echo:true,transform:true}));" if folds else ""))
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url + "index.html"); pg.wait_for_function("document.querySelector('#proSaves')!==null"); pg.wait_for_timeout(500)
    if pg.evaluate("document.body.classList.contains('daybreak-focus-mode')"):
        pg.click("#workspaceFullBtn"); pg.wait_for_timeout(200)
    pg.evaluate("document.querySelector('.tab[data-tab=\"daybreak\"]').click()"); pg.wait_for_timeout(200)
    pg.evaluate(SET, ["daybreakCharacter", character])
    if sound:
        pg.evaluate("document.getElementById('daybreakTestBtn').click()"); pg.wait_for_timeout(1500)
        pg.evaluate("document.getElementById('daybreakTestBtn').click()"); pg.wait_for_timeout(2300 if character == 0 else 4500)
    pg.evaluate("document.activeElement&&document.activeElement.blur()")
    pg.evaluate("document.getElementById('toast').style.visibility='hidden'")   # the passing "Delay test played" notice would cover a corner
    pg.screenshot(path=out, full_page=True)
    ctx.close()
    return errs


if __name__ == "__main__":
    a = sys.argv[1:]
    srv = Server(ROOT)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, headless=True, args=ARGS)
        errs = shot(br, srv.url, a[0], int(a[1]), int(a[2]), a[3], int(a[4]), len(a) > 5 and a[5] == "1", not (len(a) > 6 and a[6] == "0"))
        br.close()
    srv.stop()
    print(a[0], errs[:5])
