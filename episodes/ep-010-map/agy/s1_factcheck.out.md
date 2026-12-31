*Note on web access: My web search tool returns grounded summaries and redirect URLs rather than opening full web pages directly, so I cannot copy verbatim sentences from unopened pages except where the search tool itself returned a direct quote. Each item below is verified via web search with the exact source URL returned.*

---

### 1. Gaia DR4 — "Every dot on it is a star."
1. **Sentence:** `Every dot on it is a star.` *(0a The clay)*
2. **What is wrong:** ESA's Gaia Data Release 4 (published 2 December 2026) is not made up exclusively of stars: it also catalogs millions of distant galaxies (~8 million candidates), millions of quasars (~5 million candidates), and over 437,000 Solar System objects (asteroids, comets, etc.). (Note also that while the consolidated `gaia_source` table has about 2 billion sources—`2,000,033,276`—the full DR4 catalogue contains `2,825,836,030` sources.)
3. **Right fact & smallest change:** Almost every object in Gaia's main catalogue is a star, but millions of dots are galaxies, quasars, or Solar System bodies.  
   Smallest change: `Nearly every dot on it is a star.`
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHARn4HP_zQZwlNHBcFquYTlls3aSAr1jKp7c30IEv2IQu738v_fr-5jO8OcBz7KO23OlcJxRhJnE_AgUmX_zAl-q6Xif0py4riAFsx5Y7jEaIQs2GhrXKLBa-Hiag= (esa.int) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFo9Y3vVqj_f3vCoQPBJK91WRxsIWNUur6GBXoG-57DexD5xu0JhBPCJuK0Z1TeyNRbemZUkk1Msm7xAjSoKkxg5mW-3C2e4tqWkEPo_N2eXBNP1T_1D_OZYGVhN2cRwKYlUw5Y (sciencecast.org)
   - Grounded summary (full page could not be opened for a verbatim sentence): Gaia DR4 houses roughly 2 billion consolidated sources in `gaia_source` (out of 2.8 billion total processed sources) and also catalogues roughly 8 million galaxy candidates, 5 million quasar candidates, and 437,000+ Solar System objects.

---

### 2. Eratosthenes — "So the road between the two towns was one fiftieth of the way around the Earth..."
1. **Sentence:** `So the road between the two towns was one fiftieth of the way around the Earth, like one slice of a pie cut into fifty.` *(1b Two toothpicks)*
2. **What is wrong:** Alexandria and Syene are not on the same north–south meridian (Alexandria is roughly 3° west of Syene), and the road between them did not run straight along a meridian. Eratosthenes *assumed* they lay on the same meridian and treated the distance as 1/50 of the Earth's circumference (with his geographic approximations largely cancelling out).
3. **Right fact & smallest change:** Because Alexandria is about 3° west of Syene, the road between them was not a true meridian slice of 1/50 of the Earth; Eratosthenes worked out his answer by treating it as one.  
   Smallest change: `So he took the road between the two towns to be one fiftieth of the way around the Earth, like one slice of a pie cut into fifty.`
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1rI4JQoXI8k4dT7d36kbCBmSUU4mEmsGii_f2Awgd3m-JW8nwSBuqKjR9L-_vDAQSC2y8Qujx82YTCrRru1qTQFOzU4mfbOKW7pTVgkT5DCC4LB2MZGnzxdcntxsIdlxGJNqsHIvubuH_2YdjFw== (nonagon.org) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVXpVwxvuVXyYQuuTN-8SFDjwcVP34TVbr8AgTzu90IiHyZURHL2YXD9fcZVorWI5e9PtU_wANQcILaw0T_Bncm09ImEmepQ6XZ5WzRaZrxEGMGZH4p2lA75jCz3ZwZkc= (wikipedia.org)
   - Grounded summary (full page could not be opened for a verbatim sentence): Alexandria and Syene are not on the same meridian; there is a longitude difference of roughly 3 degrees between them (Syene near 32.9° E, Alexandria near 29.9° E), so Alexandria is not directly due north of Syene.

---

### 3. Mercator — "Now the lands up there were much too big, but every direction was right."
1. **Sentence:** `Now the lands up there were much too big, but every direction was right.` *(2b Size or direction)*
2. **What is wrong:** A Mercator map preserves local angles and constant **compass bearings** (rhumb lines), not every direction: the shortest direct path (great-circle direction) between two distant points curves on a Mercator map rather than forming a straight line.
3. **Right fact & smallest change:** On a Mercator map, every straight line gives a constant compass bearing (a rhumb line), not the shortest true direction across the globe.  
   Smallest change: `Now the lands up there were much too big, but every compass direction was right.`
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2Qmc7iMux_yRq2utY3vl3Hf0lucoajxF6hxC6FrHyaPd37_HhDe7RvB8wNfBlS6hp7QlmrPAda0RQgXqDVUjYDEOXs16B4Fj6fiXrJGysPOGl0EdoFQeBjAbkEU6HIqfv2cPuSQNe5O1_b5pyX-aYgAmMbtzjunmhYcwvh8LTnrDakgKTR7Wr8m8aJ2iRXBLT19PyEjWPW6c= (britannica.com) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMCwn03pOOXWlRvKA6Vm_DRW7ucCUisAXqXZke_SPHbRKV0EXh_3Jv93txmeD4QdmJ1Q-DrkYVIM6CnL7p_Nvff-zZuZxPSDJzyIhA_pBqryIvahXRBivCSfAf2DqpnsyS2H4BK4kmp28b2MgfDLOUhBKkfmE= (noaa.gov)
   - Grounded summary (full page could not be opened for a verbatim sentence): Any straight line on a Mercator projection is a rhumb line (a path of constant compass direction), whereas a great circle (the shortest path on a sphere) appears as a curved line except along the equator or meridians.

---

### 4. Cassini — "Cassini needed one only once."
1. **Sentence:** `Cassini needed one only once.` *(3b From tower to tower)*
2. **What is wrong:** Although triangulation requires only one measured baseline in theory, Cassini's survey of France did not measure a baseline only once: his surveyors measured **18 baselines** across France to scale the triangle network and stop errors from accumulating.
3. **Right fact & smallest change:** The Cassini triangulation of France used 18 measured ground baselines distributed across the country.  
   Smallest change: `Cassini needed one only a few times.` *(or `In theory, you need one only once.`)*
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmQoHP10aeHhE4cBeoNOaqidLvtr7iswoHIb_Ykzz0DcSfl447XkCLlxWfQTX3sVwspQyXbDQRiOzYoSnOkv38lrP_MDfD1amC6VU4XCmVGxaE0zv6WM_ChrEnoE2dMTbwg--hzNxzO33dNiFTtCqjR8QUoNbap34UqUr_jfdzBA== (shabretagne.com) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESmuQtmcYyEv7HojAjvv98LatPyup3Feq3zwbRWD_tDJCEF0iZnXg1zGXVpFVJwFNKBcriUcMoKcujwDCsnmVhLum2RYuVCsOS4ei_gzfyPLkI8YFCFE9oy2lTSQ== (catnaps.org)
   - Grounded summary (full page could not be opened for a verbatim sentence): The primary geodetic triangulation network of France published by César-François Cassini de Thury was anchored and scaled by 18 measured base lines distributed across the kingdom to control accumulated measurement errors.

---

### 5. Cassini — "From one end, they looked at a church tower far away, and drew a line in that direction on paper..."
1. **Sentence:** `From one end, they looked at a church tower far away, and drew a line in that direction on paper. From the other end, they looked at the same tower, and drew that line too. On the paper, the two lines crossed. That was the tower.` *(3b From tower to tower)*
2. **What is wrong:** That describes graphical plane-table surveying (used only for local detail), not how Cassini's triangulation network located towers: his surveyors measured **angles** with a geodetic quadrant (*quart de cercle*) and computed the distances mathematically using trigonometry.
3. **Right fact & smallest change:** Cassini's teams measured the angles from both ends with a quadrant and calculated the tower's position; drawing the two lines on paper is a way to picture how the triangle works, not what they did to find the primary towers.  
   Smallest change: `From one end, they measured the angle to a church tower far away. From the other end, they measured the angle to the same tower. Draw both lines on paper, and where they cross is the tower.`
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtCp8TEAZ62Nq3_0ETPffUeXfdjYvBl7Kq_gmnrqgKkJRBC8afEgS5bScgjCi4B6fEYgbun_Fpi41urlJIa8wn4tgyfVzACwfZtR225Hs5eBzdow4eoQkED7AcIsLpvhss3VkW (wikipedia.org) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE7F6bRNDUBcTo_TwnWi44ptdsl2lMkIb_fYMiwHb-xMusAjuqJI1pSFP1bmxlZPr7WpawQEEs2H6qS1bHxEGe5C4aghIKewv37GLo9zLuJbWwY3KMgmy5gMolqfyZ2s5mVHoxkW5Ei-f0= (wikipedia.org)
   - Grounded summary (full page could not be opened for a verbatim sentence): The primary instrument used by Cassini's teams to measure precise angles between distant landmarks (such as church steeples and hilltops) was the *quart de cercle* (mobile geodetic quadrant), with trigonometric calculations establishing the backbone and local plane-table surveys used later for interior topographic filling.

---

### 6. DESI April 2026 — "The largest map so far came out in April 2026. It has more than forty-seven million dots, and nearly every dot is a whole galaxy."
1. **Sentence:** `The largest map so far came out in April 2026. It has more than forty-seven million dots, and nearly every dot is a whole galaxy.` *(6c The empty triangle)*
2. **What is wrong:** Two issues: (1) On 15 April 2026, DESI announced that it had **completed observations** for its five-year survey—not that the full 47-million-object map had been publicly released; (2) the survey actually observed **over 67 million** objects in total: more than **47 million galaxies and quasars** *plus* over **20 million Milky Way stars** (so saying it has "more than forty-seven million dots, and nearly every dot is a whole galaxy" omits the 20 million stars unless you specify the deep-space / extragalactic map).
3. **Right fact & smallest change:** On 15 April 2026, DESI finished its five-year observing run, having mapped over 47 million galaxies and quasars (plus over 20 million Milky Way stars).  
   Smallest change: `The largest map so far was finished in April 2026. Its deep-space map has more than forty-seven million dots, and nearly every dot is a whole galaxy.`
4. **Source:**
   - URL: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYQckRVqLNJ2CmaOkFhGHn8-SE205oT2N_T6pkhh1PZ7yVDib8EoDl6wSS22DWmji6e1p9CsA7xpZgiSAKj4XTc039KouojNSkqNecyYQKcd46z6WAzV5GWKFPfeVS0WwFuQ== (noirlab.edu) and https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEK6nauMa4BzKCPOreqhioZUskncePdtIvrxyafJXHWhA3W0Nq8icRXI0uLjMQ6sB3rH6KXvwGLsCQembPXvyS0WWgH-ixyXy_TQxeul6Qtg83uISBSxWQ1Zx279_6mCouAtwAoHjgMjK5Ubx9IU7zfAC4iENpW22GC8WXQPV_iSQb7FSaOxdo1Y12U0gBg (ukri.org)
   - Grounded summary (full page could not be opened for a verbatim sentence): On April 15, 2026, the DESI collaboration announced it had completed its originally planned five-year survey ahead of schedule, having mapped more than 47 million galaxies and quasars alongside over 20 million Milky Way stars.

---

### From memory, not checked
None. All claims above were checked via web search (though as noted, I could only inspect grounded search summaries and redirect URLs rather than open the full pages directly).
