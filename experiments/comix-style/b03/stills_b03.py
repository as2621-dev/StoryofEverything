"""B03 character stills on Nano Banana Pro (Higgsfield): the master (approved blacksmith + moustache) and the apprentice."""
import json, pathlib, subprocess, sys, urllib.request
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from prompts import STYLE, AVOID
CLI = "C:/Users/ash/AppData/Roaming/npm/node_modules/@higgsfield/cli/bin/higgsfield.js"
APPROVED = HERE.parent / "stills" / "P2_blacksmith_b.png"
STILLS = {
 "master": ([APPROVED],
  "Image 1 shows the master blacksmith. Keep him exactly as drawn: the same face, bald pink head, stippled ginger sideburns, "
  "coral-red bulbous nose, cream shirt, burnt-orange leather apron, stout build, and exactly the same drawing style, line work "
  "and colours. Change only three things: give him a big bushy ginger handlebar moustache with curled tips; make his expression "
  "bold, cocky and confident, chin up, eyes narrowed, a sly half-smile under the moustache; and raise one big hatch-textured "
  "hand to twirl the tip of the moustache. Full body, standing square to camera in front of his open forge, as in Image 1. "
  "Vertical 9:16."),
 "apprentice": ([APPROVED, HERE.parent / "refs" / "ref3.png"],
  "Images 1 and 2 are STYLE REFERENCES ONLY: copy their drawing style, line work, flat pink hatched skin and palette, not "
  "their characters. Draw a new character: the blacksmith's apprentice, a skinny, gangly teenage boy of about fifteen in the "
  "same forge as Image 1. Mop of messy straw-yellow hair, big round worried blue eyes, raised eyebrows, freckles, biting his "
  "lower lip, shoulders hunched up to his ears. A leather apron far too big for him over a rolled-sleeve cream shirt and "
  "patched brown trousers. He clutches a heavy hammer against his chest with both bony pink hands, knees slightly together, "
  "timid and scared. Full body, standing square to camera in front of the open forge, warm orange fire glow behind him. "
  "Vertical 9:16."),
}
for name, (refs, scene) in STILLS.items():
    out = HERE / f"{name}.png"
    if out.exists():
        continue
    prompt = f"{scene}\n\n{STYLE}\n\n{AVOID}"
    imgs = [a for r in refs for a in ("--image", str(r))]
    r = subprocess.run(["node", CLI, "generate", "create", "nano_banana_pro", "--prompt", prompt, "--aspect_ratio", "9:16",
                        "--resolution", "2k", *imgs, "--wait", "--wait-timeout", "10m", "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print("FAILED", name, (r.stderr or r.stdout)[-500:]); continue
    job = json.loads(r.stdout)[0]
    (HERE / f"{name}.json").write_text(json.dumps(job, indent=1))
    urllib.request.urlretrieve(job["result_url"], out)
    print("saved", out)
