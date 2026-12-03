"""B03 start frame: blockout frame 1 redrawn in the comix style with the two approved characters (Nano Banana Pro)."""
import json, pathlib, subprocess, sys, urllib.request
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from prompts import STYLE, AVOID
CLI = "C:/Users/ash/AppData/Roaming/npm/node_modules/@higgsfield/cli/bin/higgsfield.js"
out = HERE / "B03_start.png"
scene = (
 "Image 1 is a grey 3D blockout. Redraw exactly its composition, camera angle, framing and the positions of every figure "
 "and object, but as a finished illustration: no grey, no 3D shapes. Image 2 is the master blacksmith and Image 3 is his "
 "apprentice: keep their faces, hair, clothes, build and drawing style exactly as shown.\n\n"
 "Inside a dim timber blacksmith's shop, seen from the back of the shop looking out through the wide open front to a bright, "
 "dusty frontier street. In the left foreground, cropped by the frame edge, the back and shoulder of the stout master from "
 "Image 2 (bald pink head, ginger sideburns, leather apron), arms hanging, watching. In the middle of the frame, seen from "
 "behind and a little to the side, the skinny apprentice from Image 3 (messy straw-yellow hair, too-big apron) stands at "
 "the anvil holding a heavy hammer raised in both shaking hands above a glowing orange-white ingot on the anvil. Roof beams "
 "across the top, plank walls, warm forge glow, daylight spilling in from the street. Vertical 9:16.")
prompt = f"{scene}\n\n{STYLE}\n\n{AVOID}"
imgs = [a for r in ("B03_frame1.png", "master.png", "apprentice.png") for a in ("--image", str(HERE / r))]
r = subprocess.run(["node", CLI, "generate", "create", "nano_banana_pro", "--prompt", prompt, "--aspect_ratio", "9:16",
                    "--resolution", "2k", *imgs, "--wait", "--wait-timeout", "10m", "--json"],
                   capture_output=True, text=True, encoding="utf-8")
if r.returncode:
    sys.exit((r.stderr or r.stdout)[-600:])
job = json.loads(r.stdout)[0]
(HERE / "B03_start.json").write_text(json.dumps(job, indent=1))
urllib.request.urlretrieve(job["result_url"], out)
print("saved", out)
