"""The channel's banner world, taken apart so that it can move: for the channel intro and the closing card (owner notes 5 and 47 on cut v1).
Look: the banner's layered paper, NOT the flat look of the films. Reference: branding/art/v5-01.png (the banner's right coast).
python gen9.py name ... | missing   -> raw/<name>.png"""
import concurrent.futures as cf, pathlib, sys
sys.path.insert(0, r"E:/Youtube/History of Old America/tools")
import agy_images as A
H = pathlib.Path(__file__).resolve().parent; REF = (H.parents[3] / "branding/art/v5-01.png").resolve()
LOOK = ("New loose pieces for the SAME paper diorama as the attached picture, in exactly its look: layered cut paper, every part one muted colour with a fine paper grain, clean scissor-cut edges, thin layers laid over each other with very small soft shadows between them, seen exactly from the side, no perspective. "
        "Do not copy the attached landscape. No text, letters, numbers, logos, flags or border. The background is one perfectly flat, even, pure chroma green (#00FF00), no shadow on it. No green in the subject. ")
KIT = ("Subject: ONE jointed paper puppet, taken apart, its loose pieces laid out neatly side by side like a cut-out sheet for a paper doll. All pieces have the same scale, so that they would fit together at once. Exactly {0} SEPARATE pieces in ONE row from left to right, each with a wide empty gap of the flat background around it; no piece touches another, none is cut off by the image edge. "
       "Where a piece would be pinned to the next one it ends in a smooth ROUND end, with no cut line, no hole, no pin. No complete figure anywhere in the image, no labels, no arrows. ")
P = {
"wr-empty": "Repeat the attached picture as exactly as you can: the same image format, the same places, the same shapes, the same colours and paper look, the same flat pure green ground above the landscape. Change ONLY this: 1) the steam train and its white smoke are gone; the stone viaduct stays with an empty level track on top, and behind it the red bushes and the lilac hill simply go on. 2) The elephant is gone; where it stood, the ochre slope and the red bushes simply go on. 3) The big white pelican is gone, its ledge on the cliff is empty; the small black birds stay. 4) The three wind turbines on the lilac hill are gone, the hill stays. Nothing else is changed, nothing is added. No text.",
"b-pelican": LOOK + KIT.format("THREE") + "The puppet is the big white pelican of the attached picture, but in FLIGHT, in exact side view flying to the LEFT. PIECE 1, the biggest: its BODY with the neck drawn back in a flat S, the head with a round dark eye, the very long yellow-grey beak with its pouch pointing to the LEFT and a little down, CLOSED, the short tail at the right, the dark feet tucked back under the tail; the bird has NO WINGS at all in this piece, its side is smooth and white. PIECE 2: ONE single wing as a separate piece, spread wide open and pointing straight UP: the shoulder end is a rounded stub at the bottom, small white feathers in layers, long feathers fanned towards the top and a little to the right, the outer ones black. PIECE 3: the same wing once more, the same size, but pointing straight DOWN: the rounded shoulder stub at the top, the long black outer feathers at the bottom.",
"b-elephant": LOOK + KIT.format("FIVE") + "The puppet is THE SAME ochre-gold elephant as in the attached picture, with its patterned blanket, in exact side view facing LEFT. PIECE 1, by far the biggest, filling the left half of the image: the BODY with the head, the ear, the white tusk and the patterned blanket, but with NO LEGS AT ALL, NO TRUNK and NO TAIL; the belly is one smooth closed curve, the face ends in a smooth round end where the trunk would begin. PIECE 2: the trunk alone, hanging down, its tip curled a little to the LEFT. PIECE 3: one whole front leg, thick, straight, exactly upright, three pale toenails at the bottom left. PIECE 4: one whole hind leg, thick, exactly upright, a wide round thigh at the top, pale toenails at the bottom left. PIECE 5: the thin tail with its tuft, hanging straight down.",
"b-train": LOOK + "Subject: one old steam train in exact side view, driving to the LEFT, in the dull dark red of the train in the attached picture: a locomotive with a tall funnel, a round boiler with two domes, big spoked driving wheels and a cab, a small tender with coal, and FOUR equal passenger carriages with rows of small square windows in warm pale yellow light. All wheels stand on one level line. No smoke, no track, no bridge. Long and low, centred, filling the whole image width.",
"b-ice": LOOK + "Subject: ONE big block of pale blue-white ice as a paper object, a little rough and crooked, with light and dark facets, tied crosswise with a thin brown string; above the block the string makes one long upright loop as high as the block, as if the block hung from it. Centred, the block and the loop together filling the image height.",
}
def go(n):
    err = ""
    for k in range(2):
        try: return n, A.generate_once(P[n], [REF], H / "raw" / f"{n}.png")
        except Exception as e: err = str(e)[:300]
    return n, "FAILED " + err
if __name__ == "__main__":
    todo = [n for n in P if not (H / "raw" / f"{n}.png").exists()] if sys.argv[1:] == ["missing"] else sys.argv[1:]
    assert A.MODEL == "gemini-4-neon-medium", A.MODEL
    with cf.ThreadPoolExecutor(4) as ex:
        for x in ex.map(go, todo): print(*x, flush=True)
