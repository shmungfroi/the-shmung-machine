"""contrast helpers shared by the look probes"""
def lum(c):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(c[0] / 255) + .7152 * f(c[1] / 255) + .0722 * f(c[2] / 255)
def ratio(c1, c2):
    hi, lo = sorted((lum(c1), lum(c2)), reverse=True); return (hi + .05) / (lo + .05)
def text_contrast(im, t, scale=1):
    """contrast of a piece of text as drawn: the pixel in its box furthest from the box's background (its most common colour) against that background"""
    x0, y0, x1, y1 = [int(v * scale) for v in (t["x"] - 1, t["y"] - 1, t["x"] + t["w"] + 1, t["y"] + t["h"] + 1)]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.width, x1), min(im.height, y1)
    if x1 - x0 < 2 or y1 - y0 < 2: return None
    px = list(im.crop((x0, y0, x1, y1)).getdata()); from collections import Counter
    bg = Counter(px).most_common(1)[0][0]; best = max(px, key=lambda q: ratio(q, bg)); return round(ratio(best, bg), 2), bg, best
