r"""python -X utf8 publish/get_links.py [link of the review page]   the public links of the kit's files -> publish/links.json (C:\Users\ash\.claude\tools\drive_link.py; G: there means the personal Drive, H: the channel's)"""
import importlib.util, json, pathlib, sys
s = importlib.util.spec_from_file_location("dl", "C:/Users/ash/.claude/tools/drive_link.py"); dl = importlib.util.module_from_spec(s); s.loader.exec_module(dl); P = "Move to sscyoutube55/Story of Everything/ep-009-trade"; db = dl.open_db("G:")[0]
W = {"stone": "The Trade thumbnail, From Stone to Moon.jpg", "swap": "The Trade thumbnail, Deal.jpg", "full": "The Trade, cut 1, full quality.mp4", "video": "The Trade, cut 1, viewing copy.mp4", "srt": "The Trade subtitles, English.srt", "script": "The Trade script.txt", "text": "The Trade upload text.md", "folder": ""}
L = {k: dl.link(db, (P + ("/" + v if v else "")).split("/"))[0] for k, v in W.items()}; miss = [k for k, v in L.items() if not v]
if miss: sys.exit(f"not synced yet: {miss}")
for k in ("full", "srt", "script"): L[k] = "https://drive.usercontent.google.com/download?id=" + L[k].split("/d/")[1].split("/")[0] + "&export=download&confirm=t"  # starts the download at once, no login
if len(sys.argv) > 1: L["review"] = sys.argv[1]
pathlib.Path(__file__).with_name("links.json").write_text(json.dumps(L, indent=1), encoding="utf-8"); print(json.dumps(L, indent=1))
