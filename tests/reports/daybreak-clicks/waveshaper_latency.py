"""Measures the latency Chrome adds to a WaveShaperNode at each oversample setting (impulse peak shift, in samples)."""
from playwright.sync_api import sync_playwright
JS="""async()=>{const out={};for(const sr of [44100,48000])for(const os of ['none','2x','4x']){const c=new OfflineAudioContext(1,4096,sr);const b=c.createBuffer(1,4096,sr);b.getChannelData(0)[1000]=0.5;const s=c.createBufferSource();s.buffer=b;const w=c.createWaveShaper();const cv=new Float32Array(1025);for(let i=0;i<1025;i++)cv[i]=i/512-1;w.curve=cv;w.oversample=os;s.connect(w).connect(c.destination);s.start();const r=(await c.startRendering()).getChannelData(0);let m=0,k=0;for(let i=0;i<r.length;i++)if(Math.abs(r[i])>m){m=Math.abs(r[i]);k=i;}out[sr+'_'+os]=k-1000;}return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page();print(pg.evaluate(JS));b.close()
