#!/usr/bin/env python3
"""Semmelweis Short, first ~11 s (scenes 1-3): stills on Nano Banana Pro, clips on Seedance 2.5, via the Higgsfield CLI.
Prompts are the Production Bible's (Google Doc 10aZYX_5...), verbatim. Run from this folder:
  python gen.py stills | clips | all      (a file that exists is skipped; delete it to redo)
"""
import json
import shutil
import pathlib
import subprocess
import sys
import urllib.request

HERE = pathlib.Path(__file__).parent
STYLE = ("Hybrid 2D-in-3D editorial comic animation style. Characters rendered with bold, slightly uneven hand-drawn "
         "black ink outlines, expressive stylized graphic-novel facial features, flat matte cel-shaded colors, and subtle "
         "dry-brush crosshatch shading on skin and fabric. Environments rendered as richly textured, painterly 3D-lit "
         "cinema sets with volumetric light shafts, floating dust motes, shallow depth-of-field bokeh, and high-contrast "
         "warm amber versus cold slate-blue lighting. 9:16 vertical framing, 35mm cinematic lens, subtle 35mm film grain. "
         "No glossy 3D CGI skin, no anime, no photorealism, no text overlays.")
VIDEO_RES = "480p"  # owner choice 2026-11-24

CH_B = ("Character design turnaround reference sheet on a flat neutral warm-grey studio background. Three full-body views "
        "(front, three-quarter, side profile) plus two close-up expressions (condescending sneer, furious scowl) of Chief "
        "Physician Klein, a pompous late-50s Viennese medical director in 1847. Heavy square jaw, prominent hooked nose, "
        "thick silver-grey mutton-chop sideburns, heavy furrowed brow, arrogant half-lidded eyes. Wearing an immaculate "
        "black Victorian double-breasted tailcoat, crisp white wing-collar shirt, deep burgundy waistcoat with a gold "
        "pocket-watch chain, dark trousers, polished black shoes. Bold uneven hand-drawn black ink outlines, flat matte "
        "cel-shaded colors, subtle dry-brush crosshatch skin texture, graphic-novel editorial proportions, clean character "
        "reference layout, no text labels, no background scenery.")

# name, aspect, refs, prompt
STILLS = [
    ("CH_B_Klein", "16:9", [], CH_B),
    ("S01_Start", "9:16", ["CH_A_Semmelweis"],
     "9:16 vertical cinematic shot inside a dimly lit 19th-century stone asylum corridor. Framing looks past the open edge "
     "of a heavy iron-studded dark oak cell door on the right third of the frame, angled toward the small rectangular "
     "barred iron grate window of the cell. Through the vertical iron bars, aged Dr. Ignaz Semmelweis (gaunt, disheveled "
     "hair, no glasses, coarse grey linen shirt) stands back two feet in the shadows, eyes wide with shock as the door "
     "begins swinging closed. Cold slate-blue moonlight slices across his ink-outlined face from behind; warm flickering "
     "amber corridor lantern glow hits the wooden door studs in the foreground. " + STYLE),
    ("S01_End", "9:16", ["CH_A_Semmelweis", "S01_Start"],
     "Tighter 9:16 vertical close-up pushing right up against the iron grate of the now-slammed-shut heavy oak asylum "
     "door. The massive rusted iron keyhole plate and bolts fill the right edge in shallow foreground focus. Directly "
     "behind the vertical iron bars, Dr. Ignaz Semmelweis grips both bars tightly with white-knuckled ink-outlined hands, "
     "leaning forward into a sharp blue shaft of moonlight, brow furrowed in fierce defiance. Dust particles hang "
     "suspended in the air from the door slam. " + STYLE),
    ("S02_Start", "9:16", ["CH_B_Klein"],
     "Dramatic high-angle top-down 9:16 vertical close-up looking straight down at a crisp, spotless white cotton "
     "hospital bedsheet illuminated by warm golden oil-lamp light from the side. Entering from the top edge of the frame, "
     "two bare ink-outlined Victorian male hands in dark charcoal wool coat sleeves hover six inches above the white "
     "sheet, fingers spread, dark dried grime and faint crimson-brown autopsy smudges staining the knuckles, fingernails, "
     "and white shirt cuffs. Floating dust motes catch the rim light against deep dark vignette corners. " + STYLE),
    ("S02_End", "9:16", ["S02_Start"],
     "Extreme tight macro top-down 9:16 vertical close-up of the exact same stained ink-outlined Victorian hands, now "
     "descended within half an inch of the spotless white cotton sheet. The dark, ominous shadows of the stained fingers "
     "stretch starkly across the crisp white linen, poised right before touching the fabric. High-contrast warm amber "
     "oil-lamp rim glow highlights every dry-brush crosshatch line on the knuckles and soiled cuffs. " + STYLE),
    ("S03_Start", "9:16", ["CH_A_Semmelweis", "CH_B_Klein"],
     "Wide 35mm 9:16 vertical over-the-shoulder cinematic shot inside a grand, shadowy 1847 Vienna hospital stone "
     "corridor lit by flickering wall lanterns and tall arched foggy windows. On the foreground left, young Dr. Ignaz "
     "Semmelweis (wire-rim spectacles, dark charcoal frock coat) stands frozen in three-quarter profile, staring intently "
     "down the hall. In the midground center-right, heavy dark double wooden doors stand open with a weathered brass "
     "plaque above reading 'MORGUE'; Chief Physician Klein and two smug Victorian medical students (dark brown wool "
     "coats, tall collars) are just stepping through the doorway with stained bare hands, walking forward toward the "
     "sunlit maternity ward at the bright far end of the hall. " + STYLE),
    ("S03_End", "9:16", ["CH_A_Semmelweis", "CH_B_Klein", "S03_Start"],
     "Tighter 9:16 vertical medium-wide composition pushed further down the exact same Vienna hospital corridor. Chief "
     "Physician Klein and the two medical students have now strode close past the midground right, carelessly wiping "
     "their bare unwashed hands on the sides of their dark coats as they push open bright sunlit maternity ward double "
     "doors ahead. On the foreground left edge, Semmelweis's ink-outlined face is turned sharply in profile, jaw clenched "
     "in horror behind gleaming round spectacles catching the warm corridor lantern reflection. " + STYLE),
]

# name, first frame, last frame, prompt
CLIPS = [
    ("V01_Scene", "S01_Start", "S01_End",
     "Fast, tense cinematic dolly-in toward the barred cell window as the heavy iron-studded wooden door on the right "
     "swings violently shut with impact. Semmelweis lunges forward to grip the vertical iron bars tightly with both "
     "hands, chest heaving, eyes narrowing into fierce defiance as dust bursts outward into the cold blue moonlight "
     "shaft. Slight 2-frame camera shake as the door slams shut. Preserve exact 2D hand-drawn black ink outlines and "
     "matte cel-shaded character rendering inside the painterly 3D-lit corridor. No spoken dialogue. SFX: massive heavy "
     "oak door slamming shut, loud metallic iron deadbolt clanking locked, echoing stone corridor boom."),
    ("T01_02_Bridge", "S01_End", "S02_Start",
     "Fast whip-pan and tilt downward directly across the dark rusted iron door frame, plunging the lens momentarily "
     "into pitch-black metallic motion blur before snapping smoothly out into a sharp high-angle top-down view hovering "
     "directly above a Victorian doctor's grimy ink-outlined hands hovering over crisp white hospital linen. Continuous "
     "rapid camera momentum with subtle directional motion blur. Preserve bold 2D black ink outlines and warm-versus-cool "
     "painterly lighting. No spoken dialogue. SFX: sharp metallic whoosh transitioning into a deep low sub-bass drop."),
    ("V02_Scene", "S02_Start", "S02_End",
     "Slow, ominous vertical push-in straight downward toward the grimy hands. The Victorian doctor's fingers slowly "
     "flex and descend steadily closer to the spotless white hospital linen, casting creeping dark shadows across the "
     "bright cloth while warm flickering oil-lamp light shifts across the wool sleeves and dust motes drift upward. "
     "Preserve crisp 2D hand-drawn black ink outlines and matte cel shading over the richly textured 3D fabric. No spoken "
     "dialogue. SFX: eerie low cello drone swelling, crisp rustle of heavy wool coat sleeves, slow ominous hospital "
     "wall-clock ticking."),
    ("T02_03_Bridge", "S02_End", "S03_Start",
     "Aggressive kinetic whip-pan sweeping rapidly upward and to the right off the dark wool sleeve, creating a smooth "
     "horizontal painterly motion blur that pulls back and resolves seamlessly into an over-the-shoulder wide shot down "
     "a cavernous 1847 Viennese hospital stone corridor with young Dr. Ignaz Semmelweis standing in foreground left. "
     "Maintain bold 2D ink-outlined comic aesthetics and moody flickering candlelight throughout the camera whip. No "
     "spoken dialogue. SFX: crisp cloth-snap whip-whoosh into echoing stone hallway ambience."),
    ("V03_Scene", "S03_Start", "S03_End",
     "Smooth handheld dolly-push gliding past Semmelweis's shoulder down the stone hospital corridor. Chief Physician "
     "Klein and the two medical students stride briskly out of the morgue doorway without pausing, arrogantly wiping "
     "their bare hands against their wool coats as they push forward toward the bright sunlit ward doors. In the left "
     "foreground, Semmelweis stays rooted in place, slowly turning his head to track them as his jaw tightens in "
     "horrified realization. Preserve exact 2D black ink outlines on every character inside the volumetric 3D-lit stone "
     "corridor. No spoken dialogue. SFX: heavy leather boots marching across stone tiles, swinging wooden door creak, "
     "faint dismissive chuckles echoing down the corridor."),
]


def run(args: list[str], out: pathlib.Path) -> None:
    if out.exists():
        print(f"skip {out.name}")
        return
    print(f"generating {out.name} ...", flush=True)
    # Reason: higgsfield is an npm .cmd shim on Windows; calling node directly avoids cmd.exe quoting of long prompts.
    r = subprocess.run(["node", "C:/Users/ash/AppData/Roaming/npm/node_modules/@higgsfield/cli/bin/higgsfield.js",
                        "generate", "create", *args, "--wait", "--wait-timeout", "25m", "--json"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        print(f"FAILED {out.name}: {(r.stderr or r.stdout)[-600:]}", flush=True)  # keep going; retry later
        return
    job = json.loads(r.stdout)[0]
    if job.get("status") != "completed" or not job.get("result_url"):
        print(f"FAILED {out.name} ended {job.get('status')}: {json.dumps(job)[:800]}")
        return
    out.with_suffix(".json").write_text(json.dumps(job, indent=1), encoding="utf-8")
    urllib.request.urlretrieve(job["result_url"], out)
    print(f"saved {out} (job {job['id']})", flush=True)


def stills() -> None:
    for name, aspect, refs, prompt in STILLS:
        imgs = [a for r in refs for a in ("--image", str(HERE / "stills" / f"{r}.png"))]
        run(["nano_banana_pro", "--prompt", prompt, "--aspect_ratio", aspect, "--resolution", "2k", *imgs],
            HERE / "stills" / f"{name}.png")


def clips() -> None:
    for name, first, last, prompt in CLIPS:
        run(["seedance_2_5", "--prompt", prompt, "--mode", "omni_reference",
             "--start-image", str(HERE / "stills" / f"{first}.png"), "--end-image", str(HERE / "stills" / f"{last}.png"),
             "--duration", "4", "--resolution", VIDEO_RES, "--aspect_ratio", "9:16", "--generate_audio", "true"],
            HERE / "clips" / f"{name}.mp4")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("stills", "all"):
        stills()
    if what in ("clips", "all"):
        clips()
