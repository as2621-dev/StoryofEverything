### 1. Scores
- **Visual Interest:** **6/10**
- **Professional Finish:** **7/10**

---

### 2. `critique_v2` Audit

**New Problems:**
- **Cropped labels at full zoom/pan:** **PARTLY FIXED** — Fixed in `KF 010`, `020–022`, `030–031`, `047`, `083`, `127`, `146–148`, `157`, but `HMS A` (`KF 111`) and `VALENTIA, IRELAN` (`KF 130`) still clip at the right edge.
- **Chrome colliding with content:** **FIXED** — Top-right chapter icons and bottom-right watermark no longer collide with coastlines or labels (`KF 018`, `032`, `095`, `138`, `148`, `157`).
- **Ghosting and layer collisions:** **PARTLY FIXED** — `4b-4` (`KF 117`) clears the map labels, but `4b-1` (`KF 105`) still bleeds the `THE STORY / Day 1` ghost box behind the sails.
- **Empty/broken card states:** **PARTLY FIXED** — `2a-3` (`KF 048`) now draws the flattened `ARRIVES IN NEWFOUNDLAND` waveform; `6a-1` (`KF 144`) still drops the cross-section over a stranded horizontal cable.

**Top 8 Fixes:**
1. **5% title-safe margin on every camera move:** **PARTLY FIXED** — `KF 111` (`HMS A`) and `KF 130` (`VALENTIA, IRELAN`) still cross the right edge.
2. **Delete `3b-1` blank frame & animate screw press (`KF 080–083`):** **FIXED** — `KF 081` animates the screw press and `KF 083` centers both Siemens cards inside the safe zone.
3. **Reframe `6b-3` (`KF 159–162`) & animate `1b-6` (`KF 033–035`):** **PARTLY FIXED** — `6b-3` pushes in to fill the lower-middle 60%; `1b-6` remains a locked 1.0x frame.
4. **Fix `2b-4` & `2b-5` dead holds (`KF 063–067`):** **NOT FIXED** — `2b-4` (`KF 063–064`) is still a static hold on two cards; `2b-5` (`KF 065–067`) still cuts to a static `?`.
5. **Animate `1b-1` (`KF 016–018`) & `3a-3` (`KF 075–077`):** **PARTLY FIXED** — `1b-1` stays a locked 1.0x map; `3a-3` pops the parcel open (`KF 077`) without tracking the route.
6. **Finish missing payoffs (`1b-4`, `2a-3`, `3a-2`):** **PARTLY FIXED** — `2a-3` (`KF 048`) waveform is fixed; `1b-4` (`KF 029`) Justice only tilts without dropping and `3a-2` (`KF 074`) machete handle never bends.
7. **Clean up layer collisions (`4b-1`, `4b-4`, `5a-1`):** **PARTLY FIXED** — `4b-4` (`KF 117`) and `5a-1` (`KF 121`) are clean; `4b-1` (`KF 105`) `Day 1` ghost box remains.
8. **Add vertical crane-down to `5b-1` (`KF 126–128`) & dim `1b-5` (`KF 032`):** **NOT FIXED** — `5b-1` stays a locked wide shot and `1b-5` keeps the Atlantic map bright.

---

### 3. Remaining Clipped Labels, Chrome Collisions & Amateur Frames
- **`KF 029` (`1b-4`):** Justice tilts atop the dome with no drop or smoke puff.
- **`KF 058` (`2b-2`):** The white measurement scale cuts across the bottom of Thomson's portrait, slicing `William Thomson` into `William Thomso`.
- **`KF 070` (`3a-1`):** Seawater tank shows a static cable above empty water with no leak bubbles.
- **`KF 074` (`3a-2`):** Machete handle stays rigid and unbent above the hot water bowl.
- **`KF 076` (`3a-3`):** Semi-transparent square parcel (`SAMPLES • LONDON`) ghost-blends awkwardly over India mid-map.
- **`KF 105` (`4b-1`):** `THE STORY / Day 1` dark semi-transparent box bleeds behind `HMS Agamemnon`'s sails.
- **`KF 111` (`4b-2`):** `HMS AGAMEMNON` clips at the right edge to `HMS A`.
- **`KF 120` (`5a-1`):** `Great Eastern` passenger ticket parks directly over the dimmed ship's masts and funnels.
- **`KF 130` (`5b-2`):** `VALENTIA, IRELAND` clips at the right edge to `VALENTIA, IRELAN`.
- **`KF 016–018`, `033–035`, `063–067`, `088–090`, `113–115`, `126–128`:** Dead-hold static frames with zero camera motion.

*Reviewed: [keyframes.mp4](file:///C:/Users/ash/StoryofEverything/episodes/ep-004-cable/review/gemini_v2b/kfdir/keyframes.mp4), [critique_v2.md](file:///C:/Users/ash/StoryofEverything/episodes/ep-004-cable/review/gemini_v2b/kfdir/critique_v2.md), [shots.md](file:///C:/Users/ash/StoryofEverything/episodes/ep-004-cable/review/gemini_v2b/kfdir/shots.md).*
