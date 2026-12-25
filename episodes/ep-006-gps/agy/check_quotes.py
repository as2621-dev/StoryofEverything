"""Check that each quote the outline relies on is really on the page it is credited to.

Usage: python -I check_quotes.py <empty scratch folder>
Downloads every page into its own folder there, turns it into plain text, and looks for the quote (ignoring case,
spacing and punctuation). Prints FOUND, MISSING or NOT READ.
"""
import html
import pathlib
import re
import subprocess
import sys

CHECKS = [
    ("one-way", "https://archive.gps.gov/policy/privacy/", "one-way beacons that cannot track you or anything on the ground"),
    ("lighthouses", "https://archive.gps.gov/support/faq/", "They are simply beacons, like lighthouses, broadcasting one-way reference signals"),
    ("pole star", "https://science.nasa.gov/learn/basics-of-space-flight/chapter2-1/", "height of the star Polaris above the horizon results in a fairly close approximation"),
    ("pole star low", "https://pwg.gsfc.nasa.gov/stargaze/Scelsph.htm", "it is no longer visible"),
    ("4 minutes", "https://www.rmg.co.uk/stories/time/what-longitude", "one degree of longitude every four minutes"),
    ("Orford 60 miles", "https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem", "60 miles off course"),
    ("carpenter", "https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem", "John Harrison was a carpenter by trade"),
    ("Scilly 1300", "https://www.rmg.co.uk/collections/objects/rmgc-object-140657", "Over 1300 men were lost"),
    ("Scilly debate", "https://www.rmg.co.uk/collections/objects/rmgc-object-140657", "remains the subject of debate"),
    ("Scilly 2000", "https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/", "at least 1400 in all, and perhaps as high as 2000"),
    ("H4 ten miles", "https://www.lindahall.org/about/news/scientist-of-the-day/john-harrison/", "H4 gave a longitude with an error of 10 miles"),
    ("H4 39 seconds", "http://pro.unibz.it/staff2/fzavatti/corso/harrison.html", "39.2 seconds over a voyage of 47 days"),
    ("pendulum", "http://pro.unibz.it/staff2/fzavatti/corso/harrison.html", "the motions of a ship and changes in humidity and temperature would prevent such a clock"),
    ("Cook", "https://press-files.anu.edu.au/downloads/press/n5464/html/ch05.xhtml", "our never-failing guide the Watch"),
    ("Eiffel 1910", "https://tf.nist.gov/general/pdf/2131.pdf", "began on May 23, 1910"),
    ("LORAN 30%", "https://news.mit.edu/2013/commemorating-the-loran", "covered 30 percent of the earth"),
    ("LORAN timing", "https://news.mit.edu/2013/commemorating-the-loran", "measures the difference in timing between"),
    ("Sputnik", "https://www.nasa.gov/history/sputnik/14.html", "20.005 and 40.002"),
    ("cafeteria", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "we met in the cafeteria for lunch"),
    ("invert", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "asked if we could invert the solution"),
    ("17 March", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "On Monday, 17 March 1958"),
    ("Transit 1964", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Pisacane.pdf", "In 1964, the Transit"),
    ("Transit 0.1 nmi", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Danchik.pdf", "0.1 nmi"),
    ("Transit wait", "https://en.wikipedia.org/wiki/Transit_(satellite)", "a fix only every hour or more"),
    ("Transit 200 m", "https://en.wikipedia.org/wiki/Transit_(satellite)", "roughly 200 metres"),
    ("GPS height", "https://www.gps.gov/space-segment", "20,200 km (12,550 miles)"),
    ("16 stations", "https://www.gps.gov/control-segment", "16 monitoring sites"),
    ("SA before/after", "https://www.gps.gov/news/civilian-benefits-discontinuing-selective-availability", "from within 100 meters (about 300 feet) to within 20 meters (about 60 feet)"),
    ("SA midnight", "https://archive.gps.gov/systems/gps/modernization/sa/faq/", "a few minutes past midnight EDT"),
    ("16 feet", "https://www.gps.gov/gps-accuracy", "accurate to within a 4.9 m (16 ft.) radius under open sky"),
    ("civil use planned", "https://csps.aerospace.org/sites/default/files/2025-09/Weeden_HistoryOfGPSpolicy_20250911.pdf", "civil use of GPS was planned from the very beginning"),
    ("several systems", "https://csps.aerospace.org/sites/default/files/2025-09/Weeden_HistoryOfGPSpolicy_20250911.pdf", "many modern smartphones receive and use signals from all these constellations"),
    ("relativity 38", "https://www.astronomy.ohio-state.edu/pogge.1/Ast162/Unit5/gps.html", "about 38 microseconds per day"),
    ("factory offset", "https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf", "factory frequency offset"),
    ("AirTag", "https://www.apple.com/airtag/", "secure Bluetooth signal that can be detected by nearby devices"),
    ("towers", "https://www.eff.org/files/2017/10/30/cell_phone_location_information_one_pager_0.pdf", "information cell phones convey to nearby cell towers"),
    ("indoors", "https://support.apple.com/en-us/102515", "can block line of sight to GPS satellites"),
    ("reckoning", "https://www.rmg.co.uk/stories/maritime-history/traditional-ways-determine-ships-position", "the only routine method of determining longitude until the end of the eighteenth century"),
    ("errors add up", "https://en.wikipedia.org/wiki/Dead_reckoning", "errors are cumulative"),
    ("LORAN weather", "https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf", "all-weather navigation for aircraft by day and night"),
    ("LORAN at night", "https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf", "providing nighttime service over 60 million square miles, or three-tenths of the surface of the earth"),
    ("LORAN reach day", "https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf", "used over water out to 700 nautical miles"),
    ("LORAN reach night", "https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf", "fixes are available out to 1400 nautical mile"),
    ("LORAN error", "https://archive.org/download/mit-rad-lab-series-version-3/04%20-%20Loran.pdf", "The average error of hundreds of navigational fixes proved to be between 1 and 2 miles"),
    ("Scilly weather", "https://www.rmg.co.uk/collections/objects/rmgc-object-140657", "Several days of poor weather prevented navigational sights being taken and their position was estimated as further south than it was"),
    ("Scilly night", "https://www.rmg.co.uk/collections/objects/rmgc-object-140657", "during the night of 22 October"),
    ("Scilly homeward", "https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/", "he was returning home with a fleet of 21 ships from engagements in the Mediterranean"),
    ("Scilly Brittany", "https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/", "just west of the coast of Britanny in France"),
    ("physicists", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "Senior Staff Physicist in the Research Center"),
    ("two-foot wire", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "2-ft wire hanging from the receiver was an adequate antenna"),
    ("stations track", "https://www.gps.gov/control-segment", "ground facilities that track the GPS satellites"),
    ("four things", "https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/gps/howitworks", "uses four satellites to compute latitude, longitude, altitude, and time"),
    ("H4 fluke", "https://www.lindahall.org/about/news/scientist-of-the-day/john-harrison/", "the Board claimed the result was a fluke"),
    ("H4 size", "http://pro.unibz.it/staff2/fzavatti/corso/harrison.html", "Just 13 cm in diameter"),
    ("H4 1759", "https://www.rmg.co.uk/collections/objects/rmgc-object-79142", "completed in 1759"),
    ("one pass", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Pisacane.pdf", "from a single pass of Doppler data"),
    ("Transit civilian", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Pisacane.pdf", "operational for civilian use"),
    ("approved 1973", "https://www.gps.gov/sites/default/files/2025-06/AdvisoryMeeting_WhitePaper-GPS-50_May2023_0.pdf", "approval to proceed with the development of the Navstar"),
    ("working 1995", "https://archive.gps.gov/support/faq/", "declared operational in 1995"),
    ("what they send", "https://csps.aerospace.org/sites/default/files/2025-09/Weeden_HistoryOfGPSpolicy_20250911.pdf", "the precise time the signal was sent"),
    ("75 ns", "https://www.aapt.org/doorway/tgru/articles/ashbyarticle.pdf", "as much as 75 ns"),
    ("tracker", "https://archive.gps.gov/policy/privacy/", "communication or recording features can help users keep track"),
    ("apps", "https://support.google.com/android/answer/3467281?hl=en", "Apps with location permission can access"),
    ("four in view", "https://www.gps.gov/space-segment", "at least four satellites from virtually any point"),
    # the ending: what it is good for, a smaller dot, what comes next (research_2)
    ("GPS time", "https://archive.gps.gov/applications/timing/", "within 100 billionths of a second"),
    ("who uses the time", "https://archive.gps.gov/applications/timing/", "Communication systems, electrical power grids, and financial networks all rely on precision timing"),
    ("tractor inches", "https://www.gps.gov/gps-accuracy", "real-time positioning within a few centimeters"),
    ("corn 2016", "https://ers.usda.gov/data-products/charts-of-note/106187", "58.4 percent of acres planted to corn in 2016"),
    ("911 finds you", "https://www.govinfo.gov/content/pkg/FR-2025-05-07/html/2025-06865.htm", "that time saved translates to lives saved"),
    ("land in bad weather", "https://www.faa.gov/about/office_org/headquarters_offices/ato/service_units/techops/navservices/gnss/waas/benefits", "over 4,000 runway ends in poor weather conditions with minimums as low as 200 feet"),
    ("San Andreas", "https://pubs.usgs.gov/gip/earthq3/move.html", "as much as 2 inches per year"),
    ("quake warning", "https://ngf.earthscope.org/news/gps-stations-are-now-part-of-the-shakealertr-earthquake-early-warning-system-network", "GPS sensors are now part of the ShakeAlert"),
    ("a day without", "https://www.rti.org/news/new-report-reveals-economic-benefits-private-sector-use-gps", "economic impact of $1 billion a day"),
    ("lane, city street", "https://arxiv.org/abs/1906.01061", "0.29 m (0.10 m, 95%)"),
    ("phone, best case", "https://www.mdpi.com/1424-8220/25/14/4452", "sub-decimeter accuracy for both devices in optimal conditions"),
    ("Moon", "https://www.nasa.gov/directorates/somd/space-communications-navigation-program/nasa-successfully-acquires-gps-signals-on-moon/", "achieved a navigation fix"),
    ("Moon distance", "https://www.nasa.gov/directorates/somd/space-communications-navigation-program/nasa-successfully-acquires-gps-signals-on-moon/", "225,000 miles away from Earth"),
    ("Moon, four", "https://www.asi.it/en/2025/03/lugre-mission-successfully-completed/", "tracking four satellites"),
    ("Moon satellites", "https://www.esa.int/media-advisories/news-media/media/media-advisories/n-60-2024-esa-launches-moonlight-to-establish-lunar-communications-and-navigation-infrastructure", "initial operations by the end of 2028"),
    ("low satellites", "https://www.xonaspace.com/pulsar", "100x stronger"),
    ("low, October", "https://www.satellitetoday.com/technology/2026/10/23/xona-prepares-to-start-navigation-service-in-beta-with-recent-launch-and-250m-raise/", "a six-satellite launch"),
    ("low, precision", "https://www.satellitetoday.com/technology/2026/10/23/xona-prepares-to-start-navigation-service-in-beta-with-recent-launch-and-250m-raise/", "centimeter-level precision and signals up to 100 times more powerful than GPS"),
    ("mostly water", "https://oceanservice.noaa.gov/facts/oceanwater.html", "more than 70 percent of the surface of our planet"),
    ("ESA low", "https://www.esa.int/articles/about-us/directorates/resilience-navigation-and-connectivity/navigation/celeste/esa-s-celeste-broadcasts-first-navigation-signal-from-low-earth-orbit", "navigation signal from low Earth orbit"),
    # comparisons and story details for the script
    ("thunder", "https://www.weather.gov/safety/lightning-science-thunder", "5 seconds = 1 mile"),
    ("blink", "https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100706&ver=4&trm=blink&org=", "0.1-0.4 sec"),
    ("football field", "https://en.wikipedia.org/wiki/American_football_field", "300 feet (91.44 m) between the goal lines"),
    ("nobody listened", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "no one had come to the Laboratory over the weekend and attempted to receive the signals"),
    ("Hawaii", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Danchik.pdf", "the position of Hawaii was incorrect by 1 km"),
    ("plow whiteout", "https://www.truckinginfo.com/329914/how-alaska-dot-uses-gps-for-precision-plowing", "keeps Alaskan snowplow drivers on the road even in zero-visibility white-out conditions"),
    ("plow display", "https://www.truckinginfo.com/329914/how-alaska-dot-uses-gps-for-precision-plowing", "drivers have a display that shows the truck's position relative to the lane markings on a moving map"),
    ("plow 3 to 5 cm", "https://www.govtech.com/archive/smart-snowplows-keep-the-highway-to-valdez-alaska-clear.html", "with an accuracy of 3 to 5 centimeters"),
    ("plow Minnesota", "https://www.cts.umn.edu/news-pubs/news/2023/november/snowplow", "stay in the lane where they couldn"),
    ("pendulum best", "https://en.wikipedia.org/wiki/Pendulum_clock", "until the 1930s, the pendulum clock was the world's most precise type of timekeeper"),
    ("H1 springs", "http://pro.unibz.it/staff2/fzavatti/corso/harrison.html", "controlled and counterbalanced by springs so that, unlike a pendulum clock, H1 is independent of the direction of gravity"),
    ("blur reason", "https://archive.gps.gov/systems/gps/modernization/sa/", "intentional degradation of public GPS signals implemented for national security reasons"),
    ("lunch buzzing", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "Many were buzzing with the appearance of Sputnik"),
    ("closest = steepest", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "maximum slope of the Doppler shift"),
    ("a good radio", "https://secwww.jhuapl.edu/techdigest/content/techdigest/pdf/V19-N01/19-01-Guier.pdf", "George had a good 20 MHz receiver"),
    ("blind walkers", "https://acl.gov/ada/improving-indoor-navigation", "GPS navigation has made it easier for people who are blind or visually impaired to walk around"),
    ("three feet", "https://www.aph.org/blog/how-goodmaps-is-revolutionizing-accessible-independent-travel/", "provides potential accuracy as good as three feet"),
    # new in cut v2
    ("marks on a chart", "https://www.rmg.co.uk/stories/maritime-history/traditional-ways-determine-ships-position", "plotting the direction and distance travelled from one point to the next"),
    ("drift", "https://en.wikipedia.org/wiki/Dead_reckoning", "does not account for directional drift during travel through a fluid medium"),
    ("hundred miles", "https://www.lindahall.org/about/news/scientist-of-the-day/cloudesley-shovell/", "in error by a hundred miles, thereby costing the lives of so many sailors"),
    ("prize 1714", "http://pro.unibz.it/staff2/fzavatti/corso/harrison.html", "In 1714, the British Government offered, by Act of Parliament"),
    ("prize half a degree", "https://en.wikipedia.org/wiki/Longitude_Act", "if it was not greater than half a degree"),
    ("H1 1730 to 1735", "https://rmg.co.uk/collections/objects/rmgc-object-79139", "in Barrow-on-Humber between 1730 and 1735"),
    ("Xona, California", "https://www.xonaspace.com/news/pulsars-first-deployment", "our growing team in Burlingame, California"),
    ("Xona, 20 October", "https://aviationweek.com/space/satellites/xona-launches-alt-pnt-sats-readies-2027-commercial-service", "Bandwagon-5 rideshare mission on Oct. 20, ahead of its plans to start beta service in early 2027"),
]


def plain(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def read(url, folder):
    folder.mkdir(parents=True, exist_ok=True)
    page = folder / "page"
    code = subprocess.run(["curl", "-sSL", "--max-time", "180", "-A", "Mozilla/5.0", "-o", str(page), "-w", "%{http_code}", url],
                          capture_output=True, text=True).stdout.strip()
    if code != "200" or not page.exists():
        return code, ""
    raw = page.read_bytes()
    if raw[:4] == b"%PDF":
        subprocess.run(["pdftotext", str(page), str(folder / "text.txt")], capture_output=True)
        return code, (folder / "text.txt").read_text("utf-8", "replace") if (folder / "text.txt").exists() else ""
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw.decode("utf-8", "replace"))
    return code, html.unescape(re.sub(r"(?s)<[^>]+>", " ", text))


root = pathlib.Path(sys.argv[1])
pages = {}
tally = {"FOUND": 0, "MISSING": 0, "NOT READ": 0}
for name, url, quote in CHECKS:
    if url not in pages:
        pages[url] = read(url, root / f"p{len(pages):02d}")
    code, text = pages[url]
    verdict = "NOT READ" if not text.strip() else "FOUND" if plain(quote) in plain(text) else "MISSING"
    tally[verdict] += 1
    print(f"{verdict:<9} {name:<18} http {code}  {url}")
print(tally)
