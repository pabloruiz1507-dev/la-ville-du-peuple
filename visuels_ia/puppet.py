# Marionnette : base + variantes (bouche ouverte, O, yeux fermés) alignées ; masque auto = zone qui change.
import numpy as np
from PIL import Image, ImageFilter
def load(p, size): return Image.open(p).convert('RGB').resize(size, Image.LANCZOS)
def mask(base, var, thr=40, grow=15, blur=9):
    d = np.abs(np.asarray(base, np.int16) - np.asarray(var, np.int16)).max(2)
    m = Image.fromarray(((d > thr) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
    m = m.filter(ImageFilter.MaxFilter(2 * (grow // 2) + 1)).filter(ImageFilter.MaxFilter(2 * (grow // 2) + 1))
    # garder la zone principale (boîte englobante du gros du masque)
    a = np.asarray(m) > 0
    if a.sum():
        ys, xs = np.nonzero(a); y0, y1 = np.percentile(ys, [3, 97]); x0, x1 = np.percentile(xs, [3, 97])
        box = np.zeros_like(a); box[int(y0)-grow:int(y1)+grow, int(x0)-grow:int(x1)+grow] = 1
        a = a & box.astype(bool)
    return Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))
class Puppet:
    def __init__(self, base, size, open=None, O=None, blink=None):
        self.base = load(base, size); self.v = {}
        for k, p in (('open', open), ('O', O), ('blink', blink)):
            if p:
                im = load(p, size); self.v[k] = (im, mask(self.base, im))
    def frame(self, level, t, seed=0):
        """level 0..1 = volume de la voix ; t = temps (s)"""
        fr = self.base.copy()
        bl = (t + seed * 1.3) % 3.4
        if 'blink' in self.v and bl < 0.13:
            im, m = self.v['blink']; fr.paste(im, (0, 0), m)
        if level > 0.25:
            k = 'open' if (level > 0.6 or 'O' not in self.v) else 'O'
            if k in self.v:
                im, m = self.v[k]
                if level < 0.45 and k == 'open': m = m.point(lambda x: x // 2)
                fr.paste(im, (0, 0), m)
        return fr
