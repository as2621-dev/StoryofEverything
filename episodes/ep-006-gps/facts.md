# ep-006 The Dot (GPS): fact sheet

Researched 2026-12-24 by agy (gemini-4-neon-medium): prompt `agy/research_1.md`, full answer with quotes `agy/research_1.out.md`.
**Checked by code:** the quotes marked ✔ were looked up on the source page itself (`agy/check_quotes.py`, see the count at the end of this file).
Confidence: **solid** (good source read, or two that agree), **weak** (one source, or sources differ; hedge it on air),
**wrong** (do not say it), **open** (not checked yet; check before the script uses it).

## 1. Do the satellites track you?

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F1 | No. GPS satellites only send. They "are one-way beacons that cannot track you or anything on the ground". ✔ GPS.gov also calls them "simply beacons, like lighthouses, broadcasting one-way reference signals". ✔ | solid | https://archive.gps.gov/policy/privacy/ ; https://archive.gps.gov/support/faq/ |
| F2 | Any number of receivers can listen at once, because the satellites hear nothing back. | solid (follows from F1) | as F1 |
| F3 | Your phone works out its own place. Someone else learns it only when an app or service you allow sends it on, over the phone network or Wi-Fi. ✔ | solid | https://support.apple.com/en-us/102515 ; https://support.google.com/android/answer/3467281?hl=en |
| F4 | A GPS tracker (car, parcel, animal collar) is a GPS receiver plus a radio or a memory that passes the place on. GPS.gov: devices "with communication or recording features can help users keep track of everything from vehicles and cargo to people and animals". ✔ | solid | https://archive.gps.gov/policy/privacy/ |
| F5 | The phone company can tell roughly where a switched-on phone is from the towers it talks to, without GPS. ✔ | solid | https://www.eff.org/files/2017/10/30/cell_phone_location_information_one_pager_0.pdf |
| F6 | An Apple AirTag has no GPS. It sends a Bluetooth signal; Apple devices that pass by report where they heard it. ✔ | solid | https://www.apple.com/airtag/ ; https://support.apple.com/en-us/104978 |
| F7 | Indoors and between tall buildings the satellites are blocked, and phones use Wi-Fi and phone towers instead. ✔ | solid | https://support.apple.com/en-us/102515 |
| F8 | "The dot still works in airplane mode." True on most phones by many user reports, but no Apple or Google page says so. Test on a real phone before the script uses it. | open | none official |
| F9 | People on the ground track the satellites, ✔ not the other way round: 16 monitoring stations around the world (the same GPS.gov page also says 17), run from Schriever Space Force Base, Colorado. ✔ They work out where each satellite is, and the satellites are sent corrections. Stations include Hawaii, Ascension Island, Diego Garcia and Kwajalein. | solid (say "about sixteen") | https://www.gps.gov/control-segment ; https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/gps/controlsegments |

## 2. The star

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F10 | North of the equator, the height of the Pole Star above the horizon is close to your latitude: on the horizon at the equator, overhead at the North Pole, gone from sight further south. ✔ | solid | https://science.nasa.gov/learn/basics-of-space-flight/chapter2-1/ ; https://pwg.gsfc.nasa.gov/stargaze/Scelsph.htm |
| F11 | The Earth turns 15 degrees an hour, one degree every four minutes. ✔ So the sky alone cannot tell you how far east or west you are: you also need the time somewhere else. | solid | https://www.rmg.co.uk/stories/time/what-longitude |
| F12 | At the equator, a clock that is one minute wrong puts you about 17 miles out (our arithmetic: 69.2 miles a degree, four minutes a degree). | solid | F11 ; NASA as F10 |
| F13 | Before sea clocks, sailors worked out east and west from the ship's speed, its direction and the time run ("dead reckoning"), "the only routine method of determining longitude until the end of the eighteenth century". ✔ Each estimate starts from the last one, so the errors add up. ✔ | solid | https://www.rmg.co.uk/stories/maritime-history/traditional-ways-determine-ships-position ; https://en.wikipedia.org/wiki/Dead_reckoning |
| F14 | 22 October 1707 (old calendar), at night: ✔ four ships of a British fleet coming home from the Mediterranean ✔ hit the rocks of the Isles of Scilly. Days of bad weather had stopped them taking sights of the sun and stars. ✔ They believed they were off Brittany, in France. ✔ More than 1,300 men died; some sources say up to 2,000. ✔ | solid | https://www.rmg.co.uk/collections/objects/rmgc-object-140657 ; https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/ |
| F15 | "They were wrecked because they did not know their longitude", and "the wreck led to the 1714 prize". Historians dispute both, and Greenwich says the fleet was further north than it thought ✔ (a north–south mistake). Say only that they were not where they thought they were. | wrong as a flat statement | as F14 ; https://historyofparliament.com/2014/07/03/finding-latitude-in-longitude-parliamentary-funding-of-early-modern-science-and-technology/ |

## 3. The clock

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F16 | Carry a clock that keeps the time of home. When the sun is highest, it is noon where you are. The gap between the two gives you east or west: one hour is 15 degrees. | solid | as F11 |
| F17 | A pendulum clock could not keep good time at sea: the ship's motion, damp and changes of temperature upset it. ✔ | solid | http://pro.unibz.it/staff2/fzavatti/corso/harrison.html (National Maritime Museum fact file) |
| F18 | John Harrison was a carpenter who taught himself to make clocks. ✔ | solid | https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem |
| F19 | 1736, coming home from Lisbon on HMS *Orford* with his first sea clock: the officers took a headland for Start Point. Harrison said it was the Lizard, and he was right. They were 60 miles off course and in danger. ✔ | solid | as F18 |
| F20 | His fourth, H4, finished in 1759, ✔ looks like a large pocket watch, about 13 cm (5 inches) across. ✔ | solid | https://www.rmg.co.uk/collections/objects/rmgc-object-79142 ; as F17 |
| F21 | On the 1764 test voyage to Barbados it was 39.2 seconds out after 47 days, ✔ about 10 miles. ✔ Three times better than the top prize asked for. | solid | as F17 ; https://www.lindahall.org/about/news/scientist-of-the-day/john-harrison/ |
| F22 | On the first test, to Jamaica in 1761–62, it was only 5 seconds out, but the Board said it could have been luck ✔ and asked for a second test. Do not use the 5 seconds alone. | solid (as a disputed test) | as F21 |
| F23 | "Harrison won the £20,000 prize." Nobody was ever formally given it; he was paid in stages, the last by Parliament in 1773. | wrong | agy/research_1.out.md H3 (check before use) |
| F24 | Captain Cook, who carried a copy: "our never-failing guide the Watch". ✔ | solid | https://press-files.anu.edu.au/downloads/press/n5464/html/ch05.xhtml |
| F25 | The clock only helps if you can also see the sun or a star, and the horizon. | solid | as F17 |

## 4. The radio

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F26 | From 23 May 1910 the Eiffel Tower sent out the time by radio so ships could set their clocks. ✔ It was not the first: the US Navy began regular time signals in 1904. | solid | https://tf.nist.gov/general/pdf/2131.pdf |
| F27 | Radio travels at the speed of light: about 1,000 feet (984) in a millionth of a second. | solid (physics) | https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf |
| F28 | LORAN, begun in 1940 at MIT: the receiver measures the gap between the arrival of signals from two stations on shore. ✔ The gap puts you somewhere on a curve on the map. A second pair gives a second curve, and you are where they cross. | solid | https://news.mit.edu/2013/commemorating-the-loran |
| F29 | It worked in any weather, by day and by night: it was built "to provide all-weather navigation for aircraft by day and night". ✔ | solid (the makers' own book, MIT, 1948) | https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf |
| F30 | By the end of the war about 70 stations covered three-tenths of the Earth's surface at night, less by day. ✔ (Wikipedia: 72 stations.) | solid | as F29 ; as F28 |
| F31 | Reach over the sea: about 700 nautical miles (800 miles) by day, about 1,400 (1,600 miles) at night. ✔ | solid | as F29 |
| F32 | LORAN put you within a few miles. In the 1943 tests of its night version, hundreds of fixes were out by 1 to 2 miles on average. ✔ (Some later pages say "tens of miles"; the makers' own test wins.) | solid (say "a few miles") | as F29 |

## 5. The satellite

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F33 | Sputnik went up on 4 October 1957 and sent a beep on 20.005 and 40.002 MHz. ✔ | solid | https://www.nasa.gov/history/sputnik/14.html |
| F34 | The Monday after the launch, two physicists, ✔ William Guier and George Weiffenbach, got talking about it over lunch in the cafeteria of their laboratory (Johns Hopkins APL, Maryland). ✔ A two-foot wire was enough of an aerial. ✔ The tone they heard slid from about 1,500 Hz down to about 500 Hz as Sputnik went over. | solid (their own account) | https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf |
| F35 | From that falling tone alone they worked out Sputnik's orbit. ✔ (The tone falls for the same reason a siren drops as it passes you.) | solid | as F34 |
| F36 | Monday 17 March 1958: Frank McClure called them in, asked them to close the door, and asked if they could turn it round: if you know where the satellite is, can you find where you are? ✔ | solid | as F34 |
| F37 | The US Navy needed it for its missile submarines, which had to know where they were without giving themselves away. | solid | as F34 |
| F38 | The result, Transit, was in use from 1964 ✔ and open to civilian ships from 1967. ✔ | solid | https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Pisacane.pdf |
| F39 | It was good to about a tenth of a nautical mile, about 600 feet. ✔ | solid | https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Danchik.pdf |
| F40 | You got a fix only "every hour or more", ✔ and your own speed upset it. Fine for a ship; no use for a fast plane. | solid (wait); weak (planes: one source) | https://en.wikipedia.org/wiki/Transit_(satellite) ; F34 source: "about once an hour" |

## 6. The dot

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F41 | GPS was approved in December 1973, ✔ the first satellite went up on 22 February 1978, and it was declared working in 1995. ✔ It was built for the US military. | solid (years); weak (22 February) | https://www.gps.gov/sites/default/files/2025-06/AdvisoryMeeting_WhitePaper-GPS-50_May2023_0.pdf ; https://archive.gps.gov/support/faq/ |
| F42 | 32 GPS satellites are on the US Coast Guard's list on 24 December 2026 (counted by code). GPS.gov: 24 needed, 31 flown for years. Say "about thirty". | solid (dated) | https://navcen.uscg.gov/gps-constellation ; https://www.gps.gov/space-segment |
| F43 | They fly about 12,550 miles up, twice round the Earth a day, ✔ and at least four are in view from almost anywhere. ✔ | solid | https://www.gps.gov/space-segment |
| F44 | Each one carries atomic clocks and sends out the time the signal left and where the satellite is. ✔ | solid | https://csps.aerospace.org/sites/default/files/2025-09/Weeden_HistoryOfGPSpolicy_20250911.pdf |
| F45 | From straight overhead the signal takes about a fifteenth of a second (our arithmetic: 12,550 miles at 186,282 miles a second is 0.067 s). | solid | F43 |
| F46 | Late by how much gives how far. On a map, with a perfect clock, one satellite puts you somewhere on a circle, a second leaves two crossing points, a third leaves one. | solid (physics) | https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf |
| F47 | Your phone's clock is a cheap one. A thousandth of a second wrong makes every distance 186 miles wrong. So the phone has four things to find, and needs four satellites to find them: how far north, how far east, how high, and the exact time. ✔ (Do not say "three find you, the fourth fixes the clock" over a flat map: there, three circles would already show the clock is wrong.) | solid | https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/gps/howitworks ; as F46 |
| F48 | Until 2000 the public signal was made worse on purpose. It was switched off a few minutes after midnight, US East Coast time, on 2 May 2000. ✔ The promised accuracy went from about 300 feet to about 60 feet. ✔ | solid | https://archive.gps.gov/systems/gps/modernization/sa/faq/ ; https://www.gps.gov/news/civilian-benefits-discontinuing-selective-availability |
| F49 | A phone under open sky is usually right to within 16 feet (4.9 m). ✔ | solid | https://www.gps.gov/gps-accuracy |
| F50 | Phones also listen to the European, Russian and Chinese systems, which work the same way. ✔ | solid | as F44 |
| F51 | "Reagan opened GPS to the public after the Korean airliner was shot down in 1983." Civil use was "planned from the very beginning". ✔ | wrong | as F44 |

## 7. Einstein: a popular claim that does not hold up

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F52 | The clocks in orbit would gain about 38 millionths of a second a day on clocks on the ground. ✔ They were set to run slightly slow before launch to cancel it. ✔ | solid | https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html ; https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf |
| F53 | "Without that correction your position would be wrong by 6 or 7 miles after a day." Said by Ohio State, Physics Today and many others. It is the clock error turned into distance, not the error of the dot: every satellite is wrong by the same amount, and the fourth-satellite step (F47) takes a shared error out. Our calculation (`agy/check_relativity.py`, simple circular orbits): after one day the dot moves about 3 cm; with three satellites and no clock step it would be about 15 km. | wrong as a flat statement | `agy/check_relativity.py` ; https://www.mail-archive.com/time-nuts@febo.com/msg75888.html |
| F54 | The correction still matters: the time GPS gives out would be wrong, and small differences between satellites (up to about 75 billionths of a second, ✔ roughly 70 feet) do not cancel. | solid | https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf |

## 8. How far off could you be?

| When | How far off | From |
|---|---|---|
| 1736, by reckoning (HMS *Orford*) | 60 miles | F19 |
| 1764, Harrison's watch | 10 miles | F21 |
| 1940s, LORAN | a few miles | F32 |
| 1960s, Transit | 600 feet | F39 |
| Before 2 May 2000, GPS for the public | 300 feet | F48 |
| After 2 May 2000 | 60 feet | F48 |
| A phone today | 16 feet | F49 |

## 9. What it is good for, and what comes next (the ending the owner asked for on 2026-12-24)

Researched by agy: prompt `agy/research_2.md`, full answer `agy/research_2.out.md`.

| ID | Safest true wording | Confidence | Source |
|---|---|---|---|
| F55 | When you call 911 from a cell phone, your place is passed on (GPS and Wi-Fi together). FCC: better location "translates to time saved during a response, and that time saved translates to lives saved". ✔ | solid | https://www.govinfo.gov/content/pkg/FR-2025-05-07/html/2025-06865.htm |
| F56 | In poor weather a plane can follow GPS (with the FAA's correction signal) down to 200 feet above the runway, at over 4,000 runway ends in the US. ✔ | solid | https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/waas/benefits |
| F57 | The satellites also give out the time, to within 100 billionths of a second. ✔ Phone networks, power grids and financial networks run on it. ✔ | solid | https://archive.gps.gov/applications/timing/ |
| F58 | With help from a correction station nearby, special GPS gear gets within a few centimeters ✔ (an inch or two). That is how tractors steer themselves. | solid | https://www.gps.gov/gps-accuracy |
| F59 | More than half of America's corn is planted with auto-steer and guidance systems: 58.4 percent of the acres in 2016. ✔ | solid (old year) | https://ers.usda.gov/data-products/charts-of-note/106187 |
| F60 | In California the two sides of the San Andreas fault slide past each other by up to 2 inches a year. ✔ GPS stations fixed to the ground measure it, and since 2024 they are part of the earthquake early warning system. ✔ | solid | https://pubs.usgs.gov/gip/earthq3/move.html ; https://ngf.earthscope.org/news/gps-stations-are-now-part-of-the-shakealertr-earthquake-early-warning-system-network |
| F61 | A day without GPS could cost the United States about 1 billion dollars (estimate, RTI for NIST, 2019). ✔ | solid as an estimate | https://www.rti.org/news/new-report-reveals-economic-benefits-private-sector-use-gps |
| F62 | On city streets a car has to know its place to about 4 inches to stay in its lane ✔ (95 percent of the time). | solid (one peer-reviewed paper) | https://arxiv.org/abs/1906.01061 |
| F63 | An ordinary phone gets to a few inches only in tests: held still, open sky, with corrections. ✔ In daily use it is still a matter of feet or meters. | solid | https://www.mdpi.com/1424-8220/25/14/4452 |
| F64 | On 20 October 2026 the first six satellites of a new, low-flying kind went up ✔ (Xona, Pulsar). About 20 times closer than GPS. First trial service planned for early 2027, more than 250 satellites planned. The company says: up to 100 times stronger, works even indoors, precise to centimeters. ✔ | solid (launch); the company's own claim (strength, precision): say "the company says" | https://www.satellitetoday.com/technology/2026/10/23/xona-prepares-to-start-navigation-service-in-beta-with-recent-launch-and-250m-raise/ ; https://www.xonaspace.com/pulsar |
| F65 | Europe is testing the same idea: two Celeste satellites, up since 28 March 2026. ✔ | solid | https://www.esa.int/articles/about-us/directorates/resilience-navigation-and-connectivity/navigation/celeste/esa-s-celeste-broadcasts-first-navigation-signal-from-low-earth-orbit |
| F66 | On 3 March 2025 a lander on the Moon (Blue Ghost, with the NASA and Italian LuGRE receiver) found its own place from these signals, about 225,000 miles from Earth. ✔ It picked up four satellites, two GPS and two European. ✔ It was the first time on the Moon. | solid | https://www.nasa.gov/directorates/somd/space-communications-navigation-program/nasa-successfully-acquires-gps-signals-on-moon/ ; https://www.asi.it/en/2025/03/lugre-mission-successfully-completed/ |
| F67 | Europe plans four navigation satellites round the Moon: first service by the end of 2028, all of it by 2030. ✔ | solid as a plan | https://www.esa.int/media-advisories/news-media/media/media-advisories/n-60-2024-esa-launches-moonlight-to-establish-lunar-communications-and-navigation-infrastructure |
| F68 | "Driverless cars steer by GPS." No: mostly by cameras, laser scanners and stored maps. | wrong | https://waymo.com/waymo-driver/ |
| F69 | "New GPS satellites are accurate to one inch", "Galileo is 20 centimetres on every phone", "5G gives you centimetres everywhere". | wrong | agy/research_2.out.md D |

**The ladder:** 16 feet: which house (F49). 3 feet: which side of the street. 4 inches: where in the lane (F62). An inch or two: which row of corn (F58). The 3-foot step is common sense, not a measured figure.

## 10. Small facts and comparisons used in the script

| ID | Wording | Source |
|---|---|---|
| F70 | Thunder: count the seconds after the flash; 5 seconds is a mile. ✔ | https://www.weather.gov/safety/lightning-science-thunder |
| F71 | A blink takes 0.1 to 0.4 seconds, ✔ so a fifteenth of a second is shorter than a blink. | https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100706&ver=4&trm=blink&org= |
| F72 | A football field is 300 feet between the goal lines. ✔ | https://en.wikipedia.org/wiki/American_football_field |
| F73 | 12,550 miles is about as far as the other side of the world: half of the way round the Earth is about 12,450 miles (our arithmetic). | F43 |
| F74 | At the laboratory, "apparently no one had come to the Laboratory over the weekend and attempted to receive the signals" of Sputnik. ✔ | F34 source |
| F75 | Early Transit satellites (1961) showed that Hawaii was 1 km (more than half a mile) from where the maps had it. ✔ | F39 source |
| F76 | More than 70 percent of the Earth is ocean. ✔ | https://oceanservice.noaa.gov/facts/oceanwater.html |
| F77 | 16 feet is about the length of a car (a Toyota Camry is about 16 feet). | common knowledge |
| F78 | On a mountain road in Alaska (Thompson Pass), snowplow drivers find the lane by GPS "even in zero-visibility white-out conditions", ✔ on a display in the cab that shows the truck's place against the lane markings. ✔ It is good to within 2 cm (truckinginfo) or 3 to 5 cm (govtech), ✔ so "an inch or two", with a ground station nearby. Minnesota uses the same idea: drivers "stay in the lane where they couldn't even see it before". ✔ | https://www.truckinginfo.com/329914/how-alaska-dot-uses-gps-for-precision-plowing ; https://www.govtech.com/archive/smart-snowplows-keep-the-highway-to-valdez-alaska-clear.html ; https://www.cts.umn.edu/news-pubs/news/2023/november/snowplow |
| F79 | From 1656 until the 1930s the pendulum clock was "the world's most precise type of timekeeper". ✔ | https://en.wikipedia.org/wiki/Pendulum_clock |
| F80 | Harrison's first sea clock had springs instead of a pendulum: "controlled and counterbalanced by springs so that, unlike a pendulum clock, H1 is independent of the direction of gravity". ✔ | http://pro.unibz.it/staff2/fzavatti/corso/harrison.html |
| F81 | The public GPS signal was made worse "for national security reasons". ✔ | https://archive.gps.gov/systems/gps/modernization/sa/ |
| F82 | At lunch "many were buzzing with the appearance of Sputnik" ✔ (so "people were talking about it", not "everyone"). | F34 source |
| F83 | The closer something passes, the more suddenly its tone drops: they read how close Sputnik came from the "maximum slope of the Doppler shift". ✔ | F34 source |
| F84 | "George had a good 20 MHz receiver" ✔ (so "a good radio"). | F34 source |
| F85 | "GPS navigation has made it easier for people who are blind or visually impaired to walk around", ✔ but it cannot yet lead them to the exact door. "At three feet, it could lead a blind person right to the door" is our own reading, said with "could"; the best camera systems indoors are "as good as three feet". ✔ | https://acl.gov/ada/improving-indoor-navigation ; https://www.aph.org/blog/how-goodmaps-is-revolutionizing-accessible-independent-travel/ |
| F86 | A submarine only had to listen: a Transit satellite sends and the submarine sends nothing back, which is why the Navy wanted it (F37). | F34 and F38 sources |

## 11. New in cut v2

| ID | Wording | Status | Source |
|---|---|---|---|
| F87 | Two ships at the same height north, four hours of the Earth's turning apart, have the same star overhead and the same stars around it. Four hours is 60 degrees (F11); at 40 degrees north that is about 3,100 to 3,200 miles (our arithmetic: 60 x 69.2 x cos 40 = 3,180 along the circle, 3,110 in a straight line). "About three thousand miles" is the width of the ocean between Portugal and New Jersey. | solid (arithmetic) | F11 |
| F88 | Sailors fixed their place by "plotting the direction and distance travelled from one point to the next". ✔ Five miles an hour for 24 hours is 120 miles (our example; a usual speed for a sailing ship). | solid | https://www.rmg.co.uk/stories/maritime-history/traditional-ways-determine-ships-position |
| F89 | A current pushes the ship and this way of reckoning does not notice: it "does not account for directional drift during travel through a fluid medium", and the errors add up. ✔ Our picture (cut v2): a push of half a mile an hour, 12 miles a day, for 28 days, about 310 miles; no number on screen (an example, not a record of one voyage; cut v1 used about 4 miles a day). | solid | https://en.wikipedia.org/wiki/Dead_reckoning |
| F90 | The fleet of 1707 was wrong about its place by about a hundred miles, and that cost the sailors their lives: "whose determination of his fleet's position was in error by a hundred miles, thereby costing the lives of so many sailors". ✔ (Say "wrong about where they were", never "wrong about east and west": F15.) | solid | https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/ |
| F91 | In 1714, seven years later, the British Parliament offered up to 20,000 pounds for a way to find how far east or west a ship is, good to half a degree. ✔ Do not say the wreck caused it (F15), and do not say Harrison was handed the prize (F23): he "found a way", which he did. | solid | http://pro.unibz.it/staff2/fzavatti/corso/harrison.html ; https://en.wikipedia.org/wiki/Longitude_Act |
| F92 | Harrison made his first sea clock between 1730 and 1735. ✔ | solid | https://rmg.co.uk/collections/objects/rmgc-object-79139 |
| F93 | The new satellites: Xona Space Systems, Burlingame, California. ✔ Six satellites on SpaceX's Bandwagon-5 flight on 20 October 2026; ✔ first trial service planned for early 2027, ✔ so no phone uses them yet. Xona flew a test satellite in June 2025 and Europe has two of its own (F65), so do not say "the first of their kind". | solid | https://www.xonaspace.com/news/pulsars-first-deployment ; https://aviationweek.com/space/satellites/xona-launches-alt-pnt-sats-readies-2027-commercial-service |

**No longer in the script (cut v2):** F19 (the landfall of 1736), F61 (what a day without GPS costs), F67 (Europe's satellites round the Moon).

**Quotes checked by code on 2026-12-24:** 109 of 109 found on the page they are credited to (`python -I agy/check_quotes.py <empty folder>`): 107 in the last run; the two on satellitetoday.com in the run before it, because that site then refused the program (http 403).

**On screen but not said:** the places of the LORAN stations, the gate numbers, the San Andreas line and the pieces of road are drawn roughly; the sliding of California is drawn much
larger than it is. Satellite orbits, the 16-, 60- and 300-foot circles, the street and the car are drawn to scale where the scene says a size.
