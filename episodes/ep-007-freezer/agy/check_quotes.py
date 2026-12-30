"""Check that each quote the script relies on is really on the page it is credited to.

Usage: python -I check_quotes.py <empty scratch folder> [another list, e.g. quotes_2.json]
Downloads every page into its own folder there, turns it into plain text, and looks for the quote (ignoring case,
spacing and punctuation). Prints FOUND, MISSING or NOT READ. An abstract from OpenAlex comes as a word list with
positions; it is put back in order first (the publisher's own page refuses programs). PubMed and PMC papers come from
the library's service for programs where it has them; a "Checking your browser" page counts as NOT READ, so open that
page by hand.
"""
import html
import json
import pathlib
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

ALCOR, ALCOR_FAQ = "https://www.alcor.org/", "https://www.alcor.org/faqs/"
TANKS_NEWS = "https://www.wafb.com/2026/11/06/inside-alcors-bid-pause-death-questions-still-unanswered/"
GUINNESS = "https://www.guinnessworldrecords.com/world-records/641719-oldest-human-embryo-used-in-a-successful-pregnancy.html"
POLGE = "https://embryo.asu.edu/pages/ernest-john-christopher-polge-1926-2006"
PAPER_1949 = "https://embryo.asu.edu/pages/revival-spermatozoa-after-dehydration-and-vitrification-low-temperatures-1949-christopher"
LABELS = "https://pmc.ncbi.nlm.nih.gov/articles/PMC3088731/"
HAMSTER_1, HAMSTER_2, HAMSTER_3 = (f"https://api.openalex.org/works/doi:10.1098/rspb.1956.005{n}" for n in (2, 3, 4))
HAMSTER_1957 = "https://api.openalex.org/works/doi:10.1098/rspb.1957.0077"
STRIP = "https://pmc.ncbi.nlm.nih.gov/articles/PMC521029/"
RAT = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&rettype=xml&id=10256770"  # for people: pmc.ncbi.nlm.nih.gov/articles/PMC10256770/
PIG_NEWS = "https://www.technologyreview.com/2026/10/15/1146091/pig-kidneys-that-were-frozen-for-a-year-have-been-brought-back-to-life/"
PIG_UNI = "https://cse.umn.edu/college/news/step-toward-organs-waiting-patients-not-patients-waiting-organs"
KIDNEYS_US = "https://srtr.hrsa.gov/adr/2024/Kidney/"
# the CDC's own page (cdc.gov/nchs/fastats/body-measurements.htm) refuses programs; this one quotes its table
WEIGHT = "https://thecoconutmama.com/how-much-does-the-average-american-weigh-heres-the-cdc-answer/"
ZOE = "https://cartherics.com/the-first-baby-from-a-frozen-embryo-turns-40/"
PAPER_PIG = "https://www.biorxiv.org/content/10.64898/2026.10.07.756990v1.full"
PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id="  # for people: pubmed.ncbi.nlm.nih.gov/<id>/

CHECKS = [
    # the tanks
    ("274 people", ALCOR, "274 Cryopreserved Patients"),
    ("263 on another page", ALCOR + "about/", "263 Cryopreserved Patients"),
    ("-196 C", ALCOR, "Patients are kept in secure, long-term cryogenic dewars at a consistent -196"),
    ("-320 F", TANKS_NEWS, "liquid nitrogen at roughly -320 degrees Fahrenheit"),
    ("South Pole", "https://icecube.wisc.edu/pole/weather/", "The lowest South Pole temperature is from June 23, 1982: -82.8°C (-117.0°F)"),
    ("plain building", TANKS_NEWS, "In an unassuming building tucked inside an industrial section of Scottsdale"),
    ("price", TANKS_NEWS, "Whole-body preservation typically costs about $220,000"),
    ("heads", TANKS_NEWS, "which stores only the head"),
    ("hope", TANKS_NEWS, "with the hope that future medicine may one day be able to repair and revive them"),
    ("antifreeze in them", TANKS_NEWS, "replacing blood with preservation solutions"),
    ("president", TANKS_NEWS, "I am the president and I am telling you that I don’t know if this will ever work"),
    ("dead before", ALCOR_FAQ, "is not reversible with current technology and is only practiced following pronouncement of legal death"),
    ("nobody revived", ALCOR_FAQ, "no person developed beyond the embryo stage has been revived from temperatures far below freezing"),
    ("not even a mouse", "https://www.societyforcryobiology.org/assets/documents/Position_Statement_Cryonics_Nov_18.pdf", "the knowledge necessary for the revival of live or dead whole mammals following cryopreservation does not currently exist"),
    # the boy of 2025
    ("born in Ohio", GUINNESS, "London, Ohio, USA, on 26 July 2025"),
    ("four of 1994", GUINNESS, "one of four created in May 1994"),
    ("girl of 1995", GUINNESS, "One resulted in a daughter born in 1995 and the remaining three were frozen in liquid nitrogen at -196"),
    ("back in 2024", GUINNESS, "On 11 November 2024, two embryos were transferred"),
    ("few cells", GUINNESS, "from 4 cells and 7 cells"),
    ("size of an embryo", "https://www.ehd.org/developmental-stages/stage2.php", "Approximately 0.1 - 0.2 mm in diameter"),
    ("grain of salt", "https://scaleofuniverse.com/en/universe/grain-of-salt", "500 micrometers"),
    # the cell
    ("no sperm before", PAPER_1949, "By 1949, no frozen sperm cell of any species had successfully fertilized an egg"),
    ("ice breaks cells", PAPER_1949, "Formation of ice crystals within and around the cell ruptures the membrane of the cell, resulting in cell death"),
    ("chicken farm", POLGE, "who owned a poultry farm"),
    ("a break of months", POLGE, "after several months' hiatus from the research"),
    ("old bottle", POLGE, "using an old bottle of fructose medium left over from previous experiments"),
    ("egg white", POLGE, "a mixture of egg whites and glycerol"),
    ("on glass slides", POLGE, "typically used to fix samples to microscope slides"),
    ("for farmers", POLGE, "enabled farmers to fertilize livestock with sperm or embryos after long-term storage"),
    ("chicks", POLGE, "the first chicks fertilized with frozen sperm hatched"),
    ("chicks, 1950", "https://en.wikipedia.org/wiki/Christopher_Polge", "In 1950, Polge produced the first chicks from eggs fertilised with frozen sperm"),
    ("labels", LABELS, "a technician had confused some reagent bottle labels which had become unglued in the damp atmosphere of the cold room"),
    ("sugar failed", LABELS, "instead of the intended sugar solutions that did not work"),
    ("less ice", PUBMED + "18080461", "reduce the amount of ice formed at any given temperature"),
    ("strawberry", "https://extension.umn.edu/preserving-and-preparing/freezing-produce", "ice crystals cause the cell walls to rupture, causing the texture of thawed produce to be much softer"),
    # the hamster
    ("hearts stopped", HAMSTER_1, "heart beats were arrested between + 2.5 and + 0.8°C"),
    ("just below freezing", HAMSTER_1, "stabilized at a plateau between — 0.6 and — 1.0°C"),
    ("stiff", HAMSTER_2, "sufficiently rigid to be supported by the neck and tail without collapsing"),
    ("17 of 20", HAMSTER_2, "Seventeen of the twenty hamsters frozen for between 50 and 70 min recovered"),
    ("over 70 minutes", HAMSTER_2, "Animals frozen for longer than 70 min seldom revived fully"),
    ("over a year", HAMSTER_2, "fifty-nine animals which were studied for 100 to 450 days after resuscitation"),
    ("up to half", HAMSTER_3, "one-third of those in which 40 to 50% of the water had been frozen were fully resuscitated"),
    ("over half", HAMSTER_3, "subsequently recovered heart beats and breathing but not consciousness"),
    ("given air", HAMSTER_1957, "warming the whole body with diathermy and simultaneously giving artificial respiration"),
    # the embryo and the ice outside
    ("cold for centuries", PUBMED + "6383068", "Cells can endure storage at low temperatures such as--196 degrees C for centuries"),
    ("salt pulls water", ALCOR_FAQ, "causing water to be pulled from the cell through a process called osmotic dehydration"),
    ("Zoe's birthday", ZOE, "was born on 28 March 1984"),
    ("two months", ZOE, "frozen in a new type of freezer for two months"),
    ("eight cells in 1983", PUBMED + "6633637", "freezing and storage of an eight-cell embryo for 4 months in liquid nitrogen"),
    ("antifreeze again", "https://embryo.asu.edu/pages/human-pregnancy-following-cryopreservation-thawing-and-transfer-eight-cell-embryo-1983-alan", "The team then froze the embryos using either glycerol or DMSO, types of cryoprotectant"),
    ("slowly", PUBMED + "5077328", "Survival required slow cooling"),
    ("ice in organs", PUBMED + "20159009", "extracellular ice can be severely damaging"),
    # the strip
    ("five strips", STRIP, "five biopsy samples (12-15 mm long and 5 mm wide)"),
    ("cancer at 25", STRIP, "In 1997, at the age of 25, she was given a diagnosis of advanced (stage IV) Hodgkin's lymphoma"),
    ("put back", STRIP, "began the ovarian tissue reimplantation procedure in February 2003"),
    ("ovaries stopped", PUBMED + "15488215", "After her cancer treatment, the patient had premature ovarian failure"),
    ("five months", PUBMED + "15488215", "indicated recovery of regular ovulatory cycles"),
    ("daughter", STRIP, "gave birth to a 3.7 kg healthy baby girl"),
    ("strips at -196", STRIP, "cryopreserved in liquid nitrogen at a temperature of almost - 200"),
    ("pieces put back", STRIP, "A large strip and 35 small cubes of the ovarian tissue were transplanted"),
    ("1 mm thick", "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&rettype=xml&id=12698444", "a uniform thickness of 1 mm was maintained for all cortical strips"),
    ("a week without blood", PUBMED + "34384692", "characterized by hypoxia lasting around 7 days"),
    ("new blood vessels", PUBMED + "34384692", "revascularization occurs progressively through new vessel invasion from the host"),
    ("the doubt", "https://retractionwatch.com/2012/07/26/ovarian-transplant-update-authors-of-2004-live-birth-follow-up-letter-ask-lancet-to-retract-it/", "we cannot conclude whether the pregnancy resulted from the transplant or from the in-situ ovary"),
    ("Israel, 2005", "https://www.nbcnews.com/news/amp/wbna8376777", "more convincing because menopause was documented for two years before the transplant"),
    ("kidney, 3 cm thick", "https://training.seer.cancer.gov/anatomy/urinary/components/kidney.html", "each kidney is approximately 3 cm thick, 6 cm wide, and 12 cm long"),
    ("soaks in slowly", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3151356/", "the larger volume of tissue that causes slow penetration of the cryoprotectant"),
    ("over 300 babies", "https://www.mdpi.com/2673-3897/7/2/19", "more than 300 live births have been reported worldwide"),
    ("over 200 babies", PUBMED + "41026645", "with more than 200 newborns worldwide having been delivered"),
    # the rat's kidney
    ("100 days", RAT, "vitrified kidneys can be cryogenically stored (up to 100 days)"),
    ("through the vessels", RAT, "are perfused throughout the organ vasculature along with CPA solutions"),
    ("too slow or uneven", RAT, "ice crystallization if rewarming is too slow or cracking from thermal stress if rewarming is not uniform"),
    ("72 C a minute", RAT, "72.0 ± 8.0 °C/min"),
    ("only kidney", RAT, "both native kidneys were removed at the time of transplant"),
    ("five rats", RAT, "vitrified, nanowarmed and transplanted ( n = 5)"),
    ("all alive", RAT, "all animals survived for the full 30-day study period"),
    ("rabbit once", RAT, "reported a single successful rabbit kidney transplant 31 , but have never reproduced that finding"),
    ("rat's kidney, 1 g", PIG_NEWS, "Rat kidneys weigh around one gram; pig kidneys are around 100"),
    ("our kidney, 129 g", PUBMED + "22182984", "the right kidney was 129 g"),
    ("bigger is slower", PAPER_PIG, "conductive heat transfer limits the cooling rate achievable within the organ core"),
    ("rabbit, 14 g", PAPER_PIG, "long-term survival with recovery of normal renal function after transplantation of a ∼14-g kidney"),
    ("lollipop is glass", "https://en.wikipedia.org/wiki/Hard_candy", "amorphous"),
    ("dollar bill, 1 g", "https://www.bep.gov/currency/faqs", "one gram"),
    # the pig's kidney
    ("as big as ours", PIG_UNI, "pig kidneys comparable in size to human kidneys"),
    ("three years", PIG_NEWS, "That’s why it’s taken us three years"),
    ("new mix", PIG_NEWS, "We had to rediscover and modify the cocktail"),
    ("366 days", PIG_UNI, "with one stored for 366 days"),
    ("year: machine only", PIG_UNI, "One kidney recovered function during laboratory testing after a year in storage"),
    ("year: at once", PIG_NEWS, "they found that it produced urine “immediately.”"),
    ("three in pigs", PIG_UNI, "three preserved kidneys regained blood flow and began producing urine immediately after transplantation into pigs"),
    ("one to seven days", PAPER_PIG, "Although most VNW kidneys in this study were stored for 1–7 days, one kidney was maintained in the vitrified state for 366 days"),
    ("warm blood", PAPER_PIG, "autologous, leukocyte-depleted whole blood"),
    ("color came back", PAPER_PIG, "with restoration of normal gross color and appearance"),
    ("less urine", PAPER_PIG, "it remained lower than in fresh grafts"),
    ("pink", PIG_NEWS, "They pink right up"),
    ("a minute", PIG_NEWS, "They produce urine … within a minute or so"),
    ("two hours", PIG_UNI, "Researchers monitored their function over two hours"),
    ("two-thirds", PIG_NEWS, "they produced around two-thirds of the amount that would normally be expected"),
    ("poison", PIG_UNI, "toxicity from those chemicals remains a key source of injury"),
    ("not checked yet", PIG_UNI, "have not yet been peer reviewed"),
    ("may not last", PIG_NEWS, "We can’t tell from these experiments whether these kidneys might have supported life or not"),
    ("next: longer", PIG_NEWS, "The next step will be to test the kidneys in pigs over longer periods of time"),
    ("next: human", PIG_NEWS, "are also planning experiments with human kidneys"),
    # a whole person, and what it is good for
    ("weight, men", WEIGHT, "Weight: 199.0 pounds"),
    ("weight, women", WEIGHT, "Weight: 171.8 pounds"),
    ("mouse brain", PUBMED + "41774797", "short-term recovery of the adult murine hippocampus after vitrification of brain slices and of the whole brain in situ"),
    ("24 to 36 hours", PIG_NEWS, "within 24 to 36 hours, which is the current limit for preserving human organs"),
    ("day or night", "https://www.kidney.org/kidney-topics/kidney-transplant-waitlist", "The transplant team could call you about an offer at any time, day or night"),
    ("waiting", PIG_NEWS, "instead of the patients waiting for the organ, it’s the organs that are waiting for the patients"),
    ("29.3% unused", KIDNEYS_US, "(nonuse rate) rose to a notable high of 29.3%"),
    ("3,743 died", KIDNEYS_US, "there were 3,743 candidates removed from the waiting list due to death"),
    ("planned, matched", RAT, "Better donor/recipient matching"),
    ("weeks, months", PIG_NEWS, "it can stay there for days, weeks, or even months"),
    ("we know they work", PIG_NEWS, "We know that they work"),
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
    if url.startswith("https://api.openalex.org/"):
        words = json.loads(raw).get("abstract_inverted_index") or {}
        return code, " ".join(w for _, w in sorted((n, w) for w, places in words.items() for n in places))
    text = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw.decode("utf-8", "replace"))
    text = html.unescape(re.sub(r"(?s)<[^>]+>", " ", text))
    if "Checking your browser" in text:  # only where people can see it: litres.com has it in a hidden list of translations
        return "check page", ""
    return code, text


root = pathlib.Path(sys.argv[1])
if len(sys.argv) > 2:
    CHECKS = json.loads(pathlib.Path(sys.argv[2]).read_text("utf-8"))
pages = {}
tally = {"FOUND": 0, "MISSING": 0, "NOT READ": 0}
for name, url, quote in CHECKS:
    if url not in pages:
        pages[url] = read(url, root / f"p{len(pages):02d}")
    code, text = pages[url]
    verdict = "NOT READ" if not text.strip() else "FOUND" if plain(quote) in plain(text) else "MISSING"
    tally[verdict] += 1
    print(f"{verdict:<9} {name:<20} http {code}  {url}")
print(tally)
