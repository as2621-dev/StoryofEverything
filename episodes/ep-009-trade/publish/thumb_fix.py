"""The wisp of breath over the stone goes: thumb_art/stoneman-3.png -> thumb_art/stone.png
uv run --no-project --with numpy --with opencv-python-headless python -X utf8 thumb_fix.py"""
import cv2, numpy as np
im = cv2.imread("thumb_art/stoneman-3.png"); h, w = im.shape[:2]; x0, x1, y0, y1 = 1000, 1212, 402, 585; R = im[y0:y1, x0:x1].copy(); g = cv2.GaussianBlur(cv2.cvtColor(R, cv2.COLOR_BGR2GRAY), (0, 0), 3)
sky = np.median(im[300:400, 1000:1200].reshape(-1, 3), 0); print("sky", sky, g.min(), g.max())
yy, xx = np.mgrid[y0:y1, x0:x1]; stone = yy > np.interp(xx, [1000, 1036, 1120, 1212], [556, 536, 566, 620]) - 5  # the upper edge of the stone
m = ((g > sky.mean() + 2.5) & ~stone).astype(np.uint8) * 255; m = cv2.dilate(m, np.ones((9, 9), np.uint8)); m[stone] = 0; full = np.zeros((h, w), np.uint8); full[y0:y1, x0:x1] = m
o = cv2.inpaint(im, full, 11, cv2.INPAINT_TELEA); r = np.random.default_rng(2); src = im[180:180 + y1 - y0, 1000:1000 + x1 - x0].astype(np.float32); tex = src - cv2.GaussianBlur(src, (0, 0), 9); a = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 3)[..., None]
b = cv2.GaussianBlur(o[y0:y1, x0:x1].astype(np.float32), (0, 0), 7) + tex; o[y0:y1, x0:x1] = np.clip(o[y0:y1, x0:x1] * (1 - a) + b * a, 0, 255).astype(np.uint8); cv2.imwrite("thumb_art/stone.png", o); cv2.imwrite("C:/Users/ash/AppData/Local/Temp/trade9/fx.png", np.hstack([im[330:760, 860:1300], o[330:760, 860:1300]]))
