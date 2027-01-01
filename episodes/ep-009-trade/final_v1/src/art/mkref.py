"""style references: our own cut-out people and things on a plain ground"""
from PIL import Image
A = "E:/Youtube/Story of Everything/episodes/ep-007-freezer/build_r3/shared/assets/"
def sheet(out, names, w=1024, h=1024, bg="#EFE6D0", hh=880):
    im = Image.new("RGB", (w, h), bg); ims = [Image.open(A + n + ".webp").convert("RGBA") for n in names]; k = min(hh / max(i.height for i in ims), (w - 40) / sum(i.width * hh / i.height for i in ims) * 1.0 if False else 9)
    ims = [i.resize((round(i.width * hh / i.height), hh)) for i in ims]; tot = sum(i.width for i in ims); s = min(1, (w - 60) / tot); ims = [i.resize((round(i.width * s), round(i.height * s))) for i in ims]
    x = (w - sum(i.width for i in ims)) // 2
    for i in ims: im.paste(i, (x, (h - i.height) // 2), i); x += i.width
    im.save("ref/" + out)
sheet("people.png", ["v7/island-man", "v7/linde", "v7/island-woman"])
sheet("people2.png", ["v7/captain-1", "v6/traveler", "v7/child-ice"])
sheet("things.png", ["v7/sack", "v7/icebox"], hh=500)
