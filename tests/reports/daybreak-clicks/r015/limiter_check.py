"""Measures the app's safety limiter settings (index.html 6398-6406: threshold -2 dB, knee 2, ratio 12,
attack 3 ms) on Chrome's DynamicsCompressorNode: static gain at several input levels (sine, 1 kHz, 1 s,
last 0.5 s measured), to show any makeup gain and where gain reduction starts. Numbers only."""
from playwright.sync_api import sync_playwright
JS = """async()=>{const out=[];for(const db of [-30,-20,-10,-6,-4,-3,-2,0,3]){const sr=48000,c=new OfflineAudioContext(1,sr,sr);
const o=c.createOscillator();o.frequency.value=1000;const g=c.createGain();g.gain.value=Math.pow(10,db/20);
const k=c.createDynamicsCompressor();k.threshold.value=-2;k.knee.value=2;k.ratio.value=12;k.attack.value=.003;k.release.value=.1;
o.connect(g).connect(k).connect(c.destination);o.start();const r=(await c.startRendering()).getChannelData(0);let m=0;for(let i=sr/2;i<sr;i++)m=Math.max(m,Math.abs(r[i]));
out.push([db,+(20*Math.log10(m)).toFixed(2)]);}return out;}"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page()
    for i, o in pg.evaluate(JS): print(f"input peak {i:+d} dBFS -> output peak {o:+.2f} dBFS (gain {o-i:+.2f} dB)")
    b.close()
