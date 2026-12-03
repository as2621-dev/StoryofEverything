"""Comix-style stills test: 6 scenes x (a) text-only, (b) caption-free reference frames attached. Nano Banana Pro via ElevenLabs."""
import subprocess, sys, pathlib
HERE = pathlib.Path(__file__).parent
STYLE = ("STYLE: hand-drawn indie comic illustration in the manner of 1970s underground comix and modern alt-comics, framed like a still from an adult animated series. "
 "Figures are crisp cel-style line art: thin, slightly wobbly warm-charcoal outlines, flat colour fills with at most one hard shadow step, no gradients on figures. "
 "Every character has flat bubblegum-to-raspberry pink skin with coral-red flushed cheeks and noses, textured with short red-brown hatch strokes on hands, forearms and necks and freckle stipple; beards and mustaches are stippled. "
 "Caricatured faces: long or bulbous noses, heavy brows, small eyes, lanky bodies, oversized bony hands. "
 "Behind them, a softer painterly gouache background, muted and grainy with dry-brush streaks and gentle depth blur. "
 "Limited palette: salmon-orange skies and dusty ochre ground by day; deep navy and slate-violet blues at dusk and night; saturated accents of Union blue, mustard yellow and burnt orange. "
 "Fine paper grain over everything. Vertical 9:16 frame.")
AVOID = ("Avoid: captions, subtitles, any text, lettering, logos, watermarks, signatures, speech bubbles, panel borders; 3D, CGI, photorealism, glossy digital painting, "
 "airbrushed skin, realistic skin tones, anime or manga styling, chibi, Pixar/Disney look, vector-flat corporate illustration, heavy black inks, lens flares.")
PRE = ("The attached images are STYLE REFERENCES ONLY. Copy only their rendering style: the thin wobbly warm-charcoal outlines, flat colour fills, flat pink skin with red-brown hatch texture and coral blush, "
 "stippled beards, caricatured faces and oversized hands, the soft grainy painterly backgrounds behind crisp outlined figures, and their colour palette. "
 "Do NOT copy their characters, faces, costumes, horses, buildings, poses, compositions or camera angles, and do NOT add any text. Create a completely new scene with new, original characters, as described below.")
POST = "New original characters and composition; the reference images supply only line, texture, colour and shading style."
SCENES = {
 "P1_wagon": ("Vertical 9:16 illustration. Wide establishing shot of a lone covered wagon pulled by two oxen crossing an endless prairie toward distant flat-topped mesas, late afternoon. The wagon is small in the lower third, a thin dusty trail curving behind it; a gaunt settler walks beside the oxen with a long whip over his shoulder. Huge salmon-orange sky fading to pale peach at the horizon, long violet shadows stretching across dusty ochre grass, a few scrubby sagebrush clumps in the foreground.", [1, 4]),
 "P2_blacksmith": ("Vertical 9:16 illustration. Medium-full shot, eye level, of a stout middle-aged frontier blacksmith standing square to camera outside his open-fronted forge, arms folded, sleeves rolled up. Leather apron in burnt orange-brown, sweat-darkened cream shirt, bald pink head, thick stippled ginger mutton-chop sideburns, bulbous coral-red nose, small suspicious eyes. Huge hatch-textured forearms and bony hands. Behind him, a soft painterly forge interior with a dim orange glow, anvil and hanging tongs, weathered lavender-grey boards. Midday, sandy ground with a short shadow at his feet.", [2, 4]),
 "P3_mother": ("Vertical 9:16 illustration. Tight close-up from the chest up of a weathered frontier mother in her forties, staring past camera with wet, stunned eyes after hearing bad news. Thin pink face with a long nose, sunken cheeks, coral-red flushed eyelids, a single light-blue tear on her cheek, mouth pressed into a trembling line. Greying brown hair pulled back under a faded blue calico bonnet; one oversized bony hand pressed flat against her collarbone, knuckles hatch-textured. Background: soft, out-of-focus dusk-blue cabin wall with a pale diagonal shaft of window light.", [3, 2]),
 "P4_telegraph": ("Vertical 9:16 illustration. Two-shot in profile, slightly low angle: a lanky young telegraph operator in a mustard-yellow vest and sleeve garters hands a folded paper message across a wooden counter to a towering grizzled rancher in a long tan duster and battered black hat. The operator leans in nervously, big round eyes; the rancher, cropped at the right edge, glares down with a long hooked nose and a stippled grey beard. Their large pink hands meet over the paper in the centre of the frame. Behind them, a soft painterly depot office: lavender-grey boards, a wall clock, a window showing a hazy salmon sky.", [4, 1]),
 "P5_homestead": ("Vertical 9:16 illustration. Night interior of a one-room sod-and-timber homestead. A lean farmer in a cream nightshirt and grey trousers sits hunched at a rough table, head in his oversized pink hands, a single oil lamp casting a small warm amber pool on the table and his knuckles. Everything else falls into deep navy and slate-violet blues: a stove, a rifle on pegs, a ladder to a loft, a small child peeking from the loft edge with round worried eyes. Grainy painterly background, crisp outlined figures, a faint cream rim separating them from the darkness.", [3, 2]),
 "P6_watch": ("Vertical 9:16 illustration. Extreme close-up, top-down, of a battered pocket watch lying open in a large weathered pink palm, the hand filling most of the frame. The watch case is dented brass in mustard yellow with simple dark outlines, the cracked face cream with thin black numerals drawn as small marks (not readable text), a broken chain trailing off the bottom edge. The palm is textured with red-brown hatch lines and creases, a coral-red scrape across the thumb. Background: soft, blurred dusty ochre ground with a few pebbles and a long violet shadow.", [4, 3]),
}
def main(variants):
    tool = HERE.parents[1] / "tools" / "eleven_media.py"
    for name, (scene, refs) in SCENES.items():
        for v in variants:
            if v == "a":
                prompt, extra = f"{scene}\n\n{STYLE}\n\n{AVOID}", []
            else:
                prompt = f"{PRE}\n\n{scene}\n\n{STYLE}\n\n{AVOID}\n\n{POST}"
                extra = ["--refs", *[str(HERE / "refs" / f"ref{r}.png") for r in refs]]
            out = f"{name}_{v}"
            if (HERE / "stills" / f"{out}.png").exists():
                continue
            subprocess.run(["uv", "run", "--with", "requests", "python", str(tool), "image", str(HERE), out, prompt,
                            "--aspect", "9:16", "--resolution", "2K", *extra], check=False)
if __name__ == "__main__":
    main(sys.argv[1:] or ["a", "b"])
