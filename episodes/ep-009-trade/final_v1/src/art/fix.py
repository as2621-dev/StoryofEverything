"""Small corrections of pictures the model made: the potatoes lose their eyes, the flying axe blade goes.   uv run --no-project --with pillow --with numpy --with opencv-python-headless python -X utf8 fix.py"""
import cv2, numpy as np, pathlib
H = pathlib.Path(__file__).resolve().parent
def rd(n): return cv2.imread(str(H / "raw" / n))
def keep(n): o = H / "raw_old" / n.replace(".png", ".asmade.png"); o.exists() or o.write_bytes((H / "raw" / n).read_bytes()); return cv2.imread(str(o))
im = keep("f-potato.png"); h, w = im.shape[:2]; g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); m = np.zeros((h, w), np.uint8); print(w, h)
# the eyes: round dark spots with a white glint in the upper half of each potato
k = (g < 62).astype(np.uint8); n, lb, st, ce = cv2.connectedComponentsWithStats(k)
for i in range(1, n):
    x, y, bw, bh, a = st[i]
    if a > 120 and .5 < bw / bh < 1.6 and h * .3 < ce[i][1] < h * .6: print("eye at", [int(v) for v in ce[i]], a); cv2.ellipse(m, (int(ce[i][0]), int(ce[i][1]) - 4), (int(bw * .5) + 13, int(bh * .5) + 20), 0, 0, 360, 255, -1)
o = cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA); r = np.random.default_rng(3); no = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 1.1); no = no / no.std() * 3.2; mm = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)[..., None]; o = np.clip(o + no[..., None] * mm, 0, 255).astype(np.uint8); cv2.imwrite(str(H / "raw/f-potato.png"), o)
# the blade that flies beside the raised axe
im = keep("f-venturechop1.png"); bg = np.median(im[:14].reshape(-1, 3), 0); x0, x1, y0, y1 = [int(v) for v in (im.shape[1] * .69, im.shape[1] * .80, im.shape[0] * .04, im.shape[0] * .225)]; print("blade box", x0, x1, y0, y1); m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255; o = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA); o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * .0 + np.median(im[y0 - 20:y0, x0:x1].reshape(-1, 3), 0); cv2.imwrite(str(H / "raw/f-venturechop1.png"), o)
a = np.hstack([cv2.resize(rd("f-potato.png"), (620, 620)), cv2.resize(rd("f-venturechop1.png"), (451, 620))]); cv2.imwrite("C:/Users/ash/AppData/Local/Temp/trade9/fix.png", a)
