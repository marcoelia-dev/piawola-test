# Builds the section pages of the Piawola draft site (film-and-frames style).
# Run from anywhere:  python 98_Website_Test/_tools/build_site.py
# Shared look: site/film.css and site/site.js. Pictures: site/img (web copies) plus a few older folders.
# Only out-of-copyright or openly licensed material goes online; anything else is shown as "kept offline".
import os, html, json, pathlib
from PIL import Image

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SECTIONS = [("story", "Story"), ("timeline", "Timeline"), ("land", "Land"), ("maps", "Maps"), ("aerials", "Aerials"),
            ("owners", "Owners"), ("people", "People"), ("journeys", "Journeys"), ("gallery", "Gallery"),
            ("documents", "Documents"), ("questions", "Open questions")]
E = html.escape
LAZY, CUR, LIT, ON = ' loading="lazy"', ' aria-current="page"', ' class="lit"', ' class="on"'

def size(src):
    with Image.open(os.path.join(SITE, src.lstrip("/"))) as im:
        return im.size

def frame(src, alt, cap, cls="", zoom=True, lazy=True):
    """A picture in a film gate. cap may hold <b>; alt is plain text."""
    w, h = size(src)
    img = f'<img src="{src}" alt="{E(alt)}" width="{w}" height="{h}"{LAZY if lazy else ""}>'
    inner = (f'<button class="zoom" type="button" data-src="{src}" data-cap="{E(cap)}" aria-label="Enlarge: {E(alt)}"><span class="g">{img}</span></button>'
             if zoom else f'<span class="g">{img}</span>')
    return f'<figure class="frame {cls}">{inner}<figcaption>{cap}</figcaption></figure>'

def offline(title, why):
    return (f'<figure class="frame offline"><span class="g"><span>Kept offline<br>{E(why)}</span></span>'
            f'<figcaption><b>{E(title)}</b></figcaption></figure>')

def page(slug, title, head, body, css="", js="", scripts=""):
    nav = "".join(f'<li><a href="/{s}/"{CUR if s == slug.split("/")[0] else ""}>{E(l)}</a></li>' for s, l in SECTIONS)
    foot_nav = "".join(f'<a href="/{s}/"{CUR if s == slug else ""}>{E(l)}</a>' for s, l in SECTIONS)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{E(title)} · Piawola</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=Alegreya+Sans:wght@400;500&display=swap">
<link rel="stylesheet" href="/site/film.css">
<style>
{css}
</style>
</head>
<body>
<div class="grain" aria-hidden="true"></div>
<header class="top">
  <a class="home" href="/">Piawola</a>
  <nav aria-label="Sections"><ul>{nav}</ul></nav>
</header>
<main>
{head}
{body}
</main>
<footer class="foot">
  Draft website for the history of 37 Clara Street, Corinda. Pictures are web copies of out-of-copyright or openly licensed material, credited where they appear; tinted for this page, the originals are untouched. Anything private or still in copyright is kept offline.
  <nav aria-label="All sections">{foot_nav}</nav>
  <span class="lbl">Landing page versions</span>
  <nav aria-label="Landing page versions"><a href="/">Main page: film and frames</a><a href="/test1/">Draft 1: the film</a><a href="/test2/">Draft 2: the line</a><a href="/test3/">Draft 3: the album</a><a href="/test4/">Draft 4: the auction poster</a><a href="/test6/">Draft 6: the land</a><a href="/test7/">Draft 7: the people</a><a href="/test8/">Draft 8: the dark reel</a><a href="/plain/">Plain page</a></nav>
</footer>
<script src="/site/site.js"></script>
{scripts}
<script>
{js}
</script>
</body>
</html>
"""

def head(reel, title, text, alt=""):
    a = f'<span class="alt">{alt}</span>' if alt else ""
    return (f'<header class="head"><span class="orn" aria-hidden="true">❦</span><span class="reel">{E(reel)}</span>'
            f'<h1>{E(title)}</h1><p>{text}</p>{a}<span class="orn end" aria-hidden="true">❦</span></header>')

def write(slug, content):
    d = os.path.join(SITE, slug); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", slug)

IMG = "/site/img/"
SLQ = "John Oxley Library, State Library of Queensland"
QI = "State of Queensland, QImagery, CC BY 4.0"

# ---------------------------------------------------------------- STORY
REELS = [
 ("1", "Before 1862", "Country before the grant", [
   "Long before it was a street address, this ground was Yuggera (Jagera) country. The Yerongpan clan held the sandy country between Brisbane and Ipswich. Oxley Creek, a few hundred metres east of the house, was Benarrawa, and early settlers reported a bora ring on the site of Corinda station, about 600 metres away.",
   "In 1823 John Oxley came up the river and described the reaches below Corinda as “low open forest, good Grass and Iron Bark Trees”. On 11 September 1851 Thomas Boyland took the grazing leases of 4,040 acres on and near Oxley's Creek, and the country became known as Boyland's Pocket."],
  [frame(IMG+"maps/1823_oxley_plan_river.jpg", "John Oxley's plan of the Brisbane River, 1823 to 1825", "<b>Plan of the River Brisbane,</b> John Oxley, 1823–25. National Library of Australia.", "doc"),
   frame(IMG+"docs/1823_oxley_field_book.jpg", "A page of John Oxley's field book, December 1823", "<b>Oxley's field book,</b> 2 December 1823, the reach below Corinda. Queensland State Archives.", "doc"),
   frame(IMG+"docs/1851_gazette_boyland_leases.jpg", "NSW Government Gazette page listing the 1851 lease sale results", "<b>Lease sale results,</b> NSW Government Gazette, 9 December 1851: lots 76–80 to Thomas Boyland.", "doc")],
  [("Maps", "/maps/"), ("Land layers", "/land/")]),
 ("2", "1862", "Portion 98 and the Francis family", [
   "After Queensland separated from New South Wales, the government cut the Pocket into farm portions. Portion 98, 33 acres, ran from where the Ipswich railway now runs east towards Oxley Creek. At the Crown land auction at the Brisbane Police Office on 26 February 1862, Arthur Morley Francis bought it for £1 1s an acre, about £35.",
   "Arthur and Angela Francis arrived that year and camped in a tent; in 1863 they set aside an acre as a family cemetery, today's Francis Lookout. By 1864 a steam sawmill, the Oxley Creek Saw Mills, stood at the creek end of the portion. Francis died in 1902, and by 1904 Subdivision A of the portion belonged to C. C. Martindale."],
  [frame(IMG+"docs/1862_courier_land_sale_lot28.jpg", "Newspaper report of the 1862 Crown land sale", "<b>Land sale,</b> the Courier, 27 February 1862: lot 28 to Arthur M. Francis.", "doc"),
   frame("/test4/maps/portion98_1896.jpg", "Portion 98 lettered A. M. Francis 33.0.0 on the c.1896 map", "<b>Portion 98, “A. M. Francis 33.0.0”,</b> Moreton 20-chain map, about 1896. Queensland State Archives.", "doc"),
   frame(IMG+"photos/1894_clewley_martindale_house.jpg", "Clewley, a large verandahed house on stumps in an open paddock, 1894", f"<b>“Clewley”, Corinda, 1894,</b> the home of Charles Clewley Martindale. {SLQ}.")],
  [("Owners", "/owners/"), ("Documents", "/documents/#land")]),
 ("3", "1884", "Railway, junction and suburb", [
   "The railway from Ipswich reached Oxley Point in 1875. In 1884 a branch line made this place South Brisbane Junction; it was renamed Corinda in 1888, and a post office followed in 1889. The Sherwood Division was formed in 1891 and joined Greater Brisbane in 1925.",
   "The great flood of February 1893 covered the Oxley Creek flats, but not the ridge where Clara Street would run."],
  [frame("/test2/corinda_station_bridge_c1890.jpg", "Corinda station about 1890 with its nameboard, footbridge and signals", f"<b>Corinda station and the railway bridge,</b> about 1890. {SLQ}."),
   frame("/test2/corinda_station_c1885.jpg", "The platforms at Corinda station about 1885", f"<b>The platforms at Corinda,</b> about 1885. {SLQ}."),
   frame(IMG+"maps/1884_riverton_estate_corinda.jpg", "Auction plan of the Riverton estate, Corinda, 1884", f"<b>Riverton estate, Corinda,</b> auction plan, 1884. {SLQ}.", "doc")],
  [("Maps", "/maps/")]),
 ("4", "1909–1924", "From farm to house block", [
   "Portion 98 was cut up in layers. On Saturday 18 December 1909 the Martindale Estate, “Resubs. 1 to 28 of Sub. A of Por. 98”, went to auction on the ground at Corinda. Eleven blocks sold that afternoon at an average of £35 10s. The house block's two resubdivisions, 14 and 15, were in the sale; who bought them is not yet known.",
   "By November 1919 Clara Street was laid out and named on the Rodmarton Estate plan. Later, half of Resubdivision 14 and half of 15 were squared into one 99-foot block of 36 perches, on Plan 63238."],
  [frame(IMG+"docs/1909_martindale_estate_ad.jpg", "Newspaper advertisement for the Martindale Estate auction, December 1909", "<b>The Martindale Estate,</b> Telegraph, 15 December 1909.", "doc"),
   frame(IMG+"maps/1919_rodmarton_estate.jpg", "Rodmarton Estate auction poster, 1919, with Clara Street", f"<b>Rodmarton Estate,</b> auction plan, 8 November 1919. {SLQ}.", "doc"),
   frame(IMG+"maps/1919_rodmarton_clara_street_detail.jpg", "Detail of the Rodmarton plan showing Clara Street and R. S. Hodge's land", "<b>Clara Street on the Rodmarton plan,</b> 1919, with R. S. Hodge MLA opposite.", "doc")],
  [("Land layers", "/land/"), ("Maps", "/maps/")]),
 ("5", "1924", "The Lawtons build “Pyawola”", [
   "John “Jack” Lawton was born at Jimboomba in 1885, the son of the sawmiller James Thomas Lawton and Ruth Herbert Lawton. He became a foreman machinist at the Laheys' sawmill at Canungra, where his father was manager. He served four years with the AIF artillery on the Western Front, and in 1920 married Dorothy Mary Stainer, née Dunn, a widowed schoolmistress from Bristol. Their sons Peter and John were born in 1921 and 1923.",
   "The family appears in Clara Street in the 1924 Post Office Directory, the basis for the date of the house, and the electoral rolls list them there from 1926. They called the house “Pyawola”, as John Jr wrote it in 1941; the council's 1950 plan spells it “Piawola”."],
  [frame(IMG+"photos/1908_j_lawton_detail.jpg", "Detail of the 1908 Lahey's Mill photograph: the man captioned J. Lawton", f"<b>“J. Lawton”, probably John,</b> at Lahey's Mill, Canungra, about 1908. {SLQ}, neg. 86245."),
   frame("/film/reel/1913_canungra_dairy_hill.jpg", "Canungra in 1913 from Dairy Hill, Lawton's house in the left foreground", f"<b>Canungra from Dairy Hill, 1913,</b> “Lawton's House” front left. {SLQ}, neg. 195241."),
   frame(IMG+"docs/1926_roll_clara_st.jpg", "Electoral roll pages of 1926 listing the Lawtons at Clara Street", "<b>Electoral roll, 1926,</b> Division of Oxley: John and Dorothy Mary Lawton, “Clara st., Corinda”.", "doc")],
  [("People", "/people/"), ("Journeys", "/journeys/")]),
 ("6", "1939–1945", "War comes to Clara Street", [
   "Dorothy died in 1937, and in January 1938 John married Phyllis Nicholas, a clerk from Oxley who had come from Wales as a child. John Jr, a sawmill hand like his father, enlisted in the RAAF in November 1941 and trained as a pilot. Peter served as a navigator with No. 454 Squadron in the Mediterranean.",
   "On 16 July 1943 John Lawton died as the result of an accident; where it happened is still unclear. On the night of 1 May 1944 John Jr took off from Italy in Wellington HE343 to bomb the marshalling yards at Alessandria. The squadron record says only that “after leaving base nothing further was heard”. He was 21, and has no known grave."],
  [frame(IMG+"photos/1941_john_lawton_jr.jpg", "Portrait of John Lawton junior from his RAAF file", "<b>John Lawton Jr,</b> RAAF 414705. National Archives of Australia."),
   frame(IMG+"photos/iwm_cna2830_70sqn_wellington.jpg", "A No. 70 Squadron Wellington bomber at Tortorella, Italy", "<b>A No. 70 Squadron Wellington</b> at Tortorella, Italy, 1944. Imperial War Museum, CNA 2830.")],
  [("Journeys", "/journeys/"), ("People", "/people/")]),
 ("7", "1948–2002", "Phyllis Lawton's house", [
   "On 2 July 1948 the title passed to “Phyllis Lawton, Widow”. In 1961 she had the single-storey timber house added to and converted into two flats. The rolls of 1959 and 1969 list her at 37 Clara Street, the second time with a tenant of one of the flats.",
   "The January 1974 flood reached only the low southern end of the street; No. 37 was well outside the flood line. Phyllis died on 17 June 2002, aged 91, fifty-four years after taking the title."],
  [frame(IMG+"aerials/1961.jpg", "Aerial photograph of Corinda, June 1961", f"<b>Corinda from the air,</b> 15 June 1961, the month of the flats approval. {QI}."),
   frame(IMG+"maps/1974_flood_map_corinda.jpg", "Survey Office flood map of 1974, detail of Corinda", "<b>The 1974 flood line at Corinda,</b> Survey Office map, February 1974. State Library of Queensland.", "doc"),
   frame("/images/house_1999_CoreLogic.jpg", "The house in August 1999, low-set with a red roof and white verandah", "<b>The house, 24 August 1999,</b> still low-set. Photo: CoreLogic.", "colour")],
  [("Aerials", "/aerials/"), ("Owners", "/owners/")]),
 ("8", "2002–today", "Subdivision, raising and renovation", [
   "The house was sold three months after Phyllis's death. In 2003 the 910 m² block was split in two: the house kept the north half, Lot 2 on SP160849, and the south half became the block next door. In 2005–06 the house was raised and extended underneath.",
   "It has been sold four times since 2002. The owners since then are private people and are not named on this site."],
  [offline("Sale listing photographs, 2012 and 2024", "Real-estate photographs, still in copyright."),
   offline("Aerials 2019 to 2023", "Commercial aerial imagery."),
   offline("Survey plan SP160849, 2003", "Current title records.")],
  [("Land layers", "/land/"), ("Owners", "/owners/")]),
]
story_css = """
.reel{max-width:1260px;margin:0 auto;padding-block:46px 10px;display:grid;grid-template-columns:minmax(0,250px) minmax(0,1fr);gap:20px clamp(22px,4vw,54px);align-items:start}
.reel + .reel{border-top:1px solid var(--line)}
.card{position:sticky;top:16px;text-align:center;background:var(--card);border:3px double var(--rule);padding:18px 14px 16px}
.card .n{display:block;font:italic 16px var(--fell);color:var(--dim)}
.card .y{display:block;font:italic 400 34px/1.05 var(--fell);margin:6px 0 4px}
.card h2{font-size:24px;margin:0}
.reel.lit .card{background:radial-gradient(ellipse at 50% 40%,#F2C97F,#C98E3E 75%,#A06C28);border-color:#7A5426}
.reel.lit .card *{color:#1C130B}
.reel .frames3{grid-column:2;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;align-items:start;margin-top:6px}
.reel .prose{grid-column:2}
.jump{max-width:1260px;margin:26px auto 0}
.jump ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:8px}
.jump a{display:block;text-decoration:none;padding:10px 10px 9px;border-radius:7% / 12%;background:linear-gradient(160deg,#F1E6CF,#DCC7A2);box-shadow:inset 0 0 0 1px #C9B48C;height:100%}
.jump a:hover{background:linear-gradient(160deg,#FBF4E4,#E9D8B8)}
.jump .y{display:block;font:italic 19px/1.1 var(--fell)}
.jump .t{display:block;font:14px/1.3 var(--sans);color:var(--dim);margin-top:4px}
.jump .lit a{background:radial-gradient(ellipse at 50% 40%,#F2C97F,#C98E3E 75%,#A06C28)}
.jump .lit .y,.jump .lit .t{color:#1C130B}
@media (max-width:900px){
  .reel{grid-template-columns:1fr}
  .card{position:static;max-width:420px}
  .reel .frames3,.reel .prose{grid-column:1}
  .jump ol{grid-template-columns:repeat(4,minmax(0,1fr))}
}
@media (max-width:560px){ .reel .frames3{grid-template-columns:1fr} .jump ol{grid-template-columns:repeat(2,minmax(0,1fr))} }
"""
def paras_html(ps): return "".join("<p>" + E(p) + "</p>" for p in ps)
def build_story():
    jump = "".join(f'<li{LIT if n == "5" else ""}><a href="#reel-{n}"><span class="y">{E(y)}</span><span class="t">{E(t)}</span></a></li>' for n, y, t, *_ in REELS)
    body = f'<nav class="jump strip" aria-label="Reels"><ol>{jump}</ol></nav>'
    for n, y, t, paras, frames, links in REELS:
        chips = "".join(f'<li><a href="{h}">{E(l)}</a></li>' for l, h in links)
        body += (f'<section class="reel{" lit" if n == "5" else ""}" id="reel-{n}" aria-labelledby="h-{n}">'
                 f'<div class="card"><span class="n">Reel {n}</span><span class="y">{E(y)}</span><h2 id="h-{n}">{E(t)}</h2></div>'
                 f'<div class="prose">{paras_html(paras)}<ul class="chips" aria-label="More">{chips}</ul></div>'
                 f'<div class="frames3">{"".join(frames)}</div></section>')
    write("story", page("story", "Story", head("The story in eight reels", "Story",
          "From the country before the grant to the house today. Reel 5, the lit one, is 1924, the year the house was built."), body, story_css))

# ---------------------------------------------------------------- TIMELINE
CATS = {"land": ("Land", "var(--c-land)"), "region": ("Corinda", "var(--c-region)"), "family": ("Family", "var(--c-family)"),
        "war": ("War", "var(--c-war)"), "house": ("House", "var(--c-house)"), "title": ("Title", "var(--c-title)"), "sale": ("Sale", "var(--c-sale)")}
ERAS = [("Before the house", 1800, 1923), ("The Lawtons' house", 1924, 1947), ("Phyllis Lawton's house", 1948, 2001), ("Since 2002", 2002, 2100)]
EVENTS = [
 ("before 1823", 1800, "land", "Yuggera country. The Yerongpan clan; Oxley Creek is Benarrawa; a bora ring is reported on the site of Corinda station."),
 ("1823", 1823, "region", "John Oxley comes up the river and reports “rich lands & fine timber”."),
 ("11 Sep 1851", 1851, "land", "Thomas Boyland takes the leases of 4,040 acres on and near Oxley's Creek: Boyland's Pocket."),
 ("26 Feb 1862", 1862, "land", "Arthur Morley Francis buys Portion 98, 33 acres, at £1 1s an acre."),
 ("Jan 1864", 1864, "family", "The Lawtons reach Brisbane on the Light of the Age; John's grandfather has died on the voyage."),
 ("Jul 1864", 1864.5, "land", "The Oxley Creek Saw Mills, on a leasehold at the creek end of Portion 98, offered for sale."),
 ("28 Jun 1869", 1869, "family", "James Thomas Lawton, 12, is pupil no. 1 on the register of the Logan Primary School."),
 ("1875", 1875, "region", "The railway from Ipswich reaches Oxley Point."),
 ("1884", 1884, "region", "A branch line makes South Brisbane Junction; renamed Corinda in 1888."),
 ("Feb 1893", 1893, "region", "The great flood covers the Oxley Creek flats, not the ridge."),
 ("1902", 1902, "land", "Arthur Morley Francis dies; his family returns to Sussex."),
 ("11 Jul 1904", 1904, "land", "C. C. Martindale, owner of Subdivision A of Portion 98, wins a valuation appeal."),
 ("about 1908", 1908, "family", "A “J. Lawton”, probably John, in the workers' photograph at Lahey's Mill, Canungra."),
 ("18 Dec 1909", 1909, "land", "Martindale Estate auction: Resubdivisions 1 to 28, the house block's 14 and 15 among them."),
 ("20 Sep 1915", 1915, "war", "John Lawton enlists in the AIF, No. 21080, foreman machinist."),
 ("11 May 1916", 1916, "war", "He embarks at Sydney on HMAT Argyllshire."),
 ("1917–1918", 1917, "war", "45th Battery, 12th Army Field Artillery Brigade, on the Western Front."),
 ("19 Jul 1919", 1919.5, "war", "Home on the Beltana; discharged in September."),
 ("8 Nov 1919", 1919.8, "land", "Rodmarton Estate auction: Clara Street already laid out and named."),
 ("18 May 1920", 1920.4, "family", "John marries Dorothy Mary Stainer, née Dunn, at Waverley, Sydney."),
 ("27 Aug 1920", 1920.6, "family", "Phyllis Nicholas, aged 9, lands at Brisbane from the Themistocles."),
 ("1921 and 1923", 1921, "family", "Peter and John Jr are born."),
 ("1924", 1924, "house", "The Lawtons appear in Clara Street in the Post Office Directory: the house is built."),
 ("1926", 1926, "house", "First electoral roll at “Clara st., Corinda”: John, sawmill hand, and Dorothy Mary."),
 ("13 Feb 1937", 1937, "family", "Dorothy Mary Lawton dies."),
 ("21 Jan 1938", 1938, "family", "John marries Phyllis Nicholas at St Colomb's, Clayfield."),
 ("2 Jun 1941", 1941.4, "house", "John Jr's air crew application gives his address as “Pyawola”, Clara St, Corinda."),
 ("8 Nov 1941", 1941.8, "war", "John Jr enlists in the RAAF."),
 ("16 Jul 1943", 1943, "family", "John Lawton dies as the result of an accident."),
 ("1 May 1944", 1944.3, "war", "Wellington HE343 is lost on a raid on Alessandria; John Jr is killed."),
 ("2 Jul 1948", 1948, "title", "Title to “Phyllis Lawton, Widow”."),
 ("1950", 1950, "house", "The council's Detail Plan 1511 labels the house “Piawola”."),
 ("7 Aug 1961", 1961, "house", "Approval to convert the house into two flats."),
 ("Jan 1974", 1974, "region", "Flood: the low end of Clara Street goes under; No. 37 stays dry."),
 ("11 Jul 1986", 1986, "title", "Re-described as Lot 2 on RP 63238."),
 ("24 Aug 1999", 1999, "house", "Photograph: still a low-set timber house."),
 ("17 Jun 2002", 2002, "family", "Phyllis Lawton dies, aged 91."),
 ("Sep 2002", 2002.7, "sale", "Sold by private treaty."),
 ("25 Nov 2003", 2003, "title", "SP160849: the block is split; the house keeps Lot 2, 494 m²."),
 ("2005–2006", 2005, "house", "The house is raised and extended underneath."),
 ("2012 and 2024", 2012, "sale", "Sold again, to private owners."),
]
timeline_css = """
.filters{max-width:1260px;margin:30px auto 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.filters .lbl{color:var(--dim);margin-right:4px}
.filters .btn i{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--c);margin-right:7px;vertical-align:1px}
.tl{max-width:980px;margin:10px auto 0;position:relative}
.era{margin-top:34px}
.era h2{font-size:26px;margin:0 0 12px;padding-left:126px}
.era ol{list-style:none;margin:0;padding:0;position:relative}
/* the film strip running down the page */
.era ol::before{content:"";position:absolute;left:100px;top:0;bottom:0;width:18px;background:#43311F;
  box-shadow:inset 0 0 0 1px #2B1D11;
  background-image:repeating-linear-gradient(transparent 0 7px,var(--stock) 7px 15px,transparent 15px 22px);background-size:6px 100%;background-repeat:repeat-y;background-position:6px 0}
.ev{display:grid;grid-template-columns:90px 36px minmax(0,1fr);gap:0 0;align-items:start;padding:7px 0}
.ev .d{font:italic 17px/1.3 var(--fell);color:var(--dim);text-align:right;padding-right:6px}
.ev .dot{width:14px;height:14px;border-radius:50%;background:var(--c);margin:4px 0 0 13px;position:relative;z-index:1;box-shadow:0 0 0 3px var(--stock)}
.ev .t{font:18px/1.45 var(--fell);padding-left:12px}
.ev .t .tag{margin-left:8px;vertical-align:2px}
.ev.house .t{color:var(--amber-2)}
.ev.house .dot{width:18px;height:18px;margin:2px 0 0 11px;box-shadow:0 0 0 3px var(--stock),0 0 18px rgba(201,142,62,.7)}
.ev[hidden]{display:none}
@media (max-width:600px){
  .era h2{padding-left:0}
  .era ol::before{left:6px}
  .ev{grid-template-columns:30px minmax(0,1fr);grid-template-areas:"dot d" "dot t"}
  .ev .dot{grid-area:dot;margin-left:8px}
  .ev .d{grid-area:d;text-align:left;padding:0 0 0 8px;font-size:15.5px}
  .ev .t{grid-area:t;padding-left:8px;font-size:17px}
}
"""
timeline_js = """
const bs=[...document.querySelectorAll('[data-f]')], evs=[...document.querySelectorAll('.ev')];
bs.forEach(b=>b.addEventListener('click',()=>{
  const f=b.dataset.f; bs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
  evs.forEach(e=>e.hidden = f!=='all' && !e.classList.contains(f));
  document.querySelectorAll('.era').forEach(s=>s.hidden=![...s.querySelectorAll('.ev')].some(e=>!e.hidden));
}));
"""
def build_timeline():
    f = '<button class="btn" type="button" data-f="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="btn" type="button" data-f="{k}" aria-pressed="false" style="--c:{c}"><i aria-hidden="true"></i>{E(l)}</button>' for k, (l, c) in CATS.items())
    body = f'<div class="filters" role="group" aria-label="Show"><span class="lbl">Show</span>{f}</div><div class="tl">'
    for name, a, b in ERAS:
        items = [e for e in EVENTS if a <= e[1] <= b + .99]
        lis = "".join(f'<li class="ev {c}" style="--c:{CATS[c][1]}"><span class="d">{E(d)}</span><span class="dot" aria-hidden="true"></span>'
                      f'<span class="t">{E(t)}<span class="tag" style="--c:{CATS[c][1]}">{CATS[c][0]}</span></span></li>' for d, _, c, t in items)
        body += f'<section class="era" aria-label="{E(name)}"><h2>{E(name)}</h2><ol>{lis}</ol></section>'
    body += "</div>"
    write("timeline", page("timeline", "Timeline", head("Every dated event", "Timeline",
          "The main events, from 1823 to today, down one strip of film. The lit frames are the house itself.",
          'Another way to see it: <a href="/timeline/dial/">the projector dial</a>, one year at a time.'), body, timeline_css, timeline_js))

# ---------------------------------------------------------------- TIMELINE: DIAL (alternative)
DIAL = [
 (1823, "1823", "John Oxley comes up the river; the country is Yuggera land, Oxley Creek is Benarrawa.", IMG+"maps/1823_oxley_plan_river.jpg", "Oxley's plan of the river, 1823–25. NLA."),
 (1851, "1851", "Thomas Boyland takes the leases of Boyland's Pocket, 4,040 acres.", IMG+"docs/1851_gazette_boyland_leases.jpg", "NSW Government Gazette, 9 Dec 1851."),
 (1862, "1862", "Arthur Morley Francis buys Portion 98 for £1 1s an acre.", "/test4/maps/portion98_1896.jpg", "Portion 98 on the map of about 1896. QSA."),
 (1884, "1884", "South Brisbane Junction; renamed Corinda in 1888.", "/test2/corinda_station_c1885.jpg", "Corinda station, about 1885. SLQ."),
 (1894, "1894", "“Clewley”, the house of Charles Clewley Martindale.", IMG+"photos/1894_clewley_martindale_house.jpg", "“Clewley”, 1894. SLQ."),
 (1908, "about 1908", "John Lawton at Lahey's Mill, Canungra.", "/film/reel/1908_laheys_mill_workers.jpg", "Lahey's Mill workers. SLQ, neg. 86245."),
 (1909, "1909", "The Martindale Estate auction: Resubdivisions 14 and 15 sold off the farm.", IMG+"docs/1909_martindale_estate_ad.jpg", "Telegraph, 15 Dec 1909."),
 (1916, "1916", "John sails for the war on HMAT Argyllshire.", IMG+"photos/awm_h18784_argyllshire.jpg", "HMAT Argyllshire. AWM H18784."),
 (1918, "1918", "The 45th Battery in action on the Western Front.", IMG+"photos/awm_e02798_45th_battery_1918.jpg", "45th Battery, 31 July 1918. AWM E02798."),
 (1919, "1919", "Clara Street on the Rodmarton Estate plan.", IMG+"maps/1919_rodmarton_estate.jpg", "Rodmarton Estate, 1919. SLQ."),
 (1920, "1920", "Phyllis Nicholas, aged 9, sails from London on the Themistocles.", IMG+"photos/ss_themistocles_bulimba.jpg", "The Themistocles at Bulimba. SLQ."),
 (1924, "1924", "The Lawtons build Pyawola.", IMG+"docs/1926_roll_clara_st.jpg", "Electoral roll, 1926: “Clara st., Corinda”."),
 (1936, "1936", "The earliest aerial photograph of the street.", IMG+"aerials/1936.jpg", "Aerial, 20 April 1936."),
 (1944, "1944", "John Jr is lost over Alessandria, Italy.", IMG+"photos/1941_john_lawton_jr.jpg", "John Lawton Jr. NAA."),
 (1948, "1948", "The title passes to Phyllis Lawton.", IMG+"aerials/1946.jpg", "Aerial, June 1946. Brisbane City Council."),
 (1961, "1961", "The house becomes two flats.", IMG+"aerials/1961.jpg", "Aerial, 15 June 1961. QImagery, CC BY 4.0."),
 (1974, "1974", "The flood stops short of No. 37.", IMG+"maps/1974_flood_map_corinda.jpg", "Flood map, Feb 1974. SLQ."),
 (1999, "1999", "Still a low-set timber house.", "/images/house_1999_CoreLogic.jpg", "The house, 24 Aug 1999. Photo: CoreLogic."),
 (2005, "2005", "The house is raised.", "", "No picture online yet."),
]
dial_css = """
.dial{max-width:1100px;margin:30px auto 0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:24px 40px;align-items:center}
.gate{position:relative;aspect-ratio:4/3;overflow:hidden;border-radius:3.2% / 4.2%;background:#2A1D11;box-shadow:0 0 0 1px #6B5539,0 24px 56px rgba(67,49,31,.36)}
.gate img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:sepia(.6) contrast(1.1) brightness(.9);opacity:0;transition:opacity .8s}
.gate img.on{opacity:1}
.gate::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 52%,rgba(43,29,17,.4) 100%);pointer-events:none}
.gate .empty{position:absolute;inset:0;display:grid;place-items:center;font:italic 20px var(--fell);color:var(--faint)}
.counter{font:italic 400 clamp(64px,9vw,120px)/.9 var(--fell);color:var(--amber-2);font-variant-numeric:lining-nums}
.said{font:22px/1.45 var(--fell);margin:14px 0 8px;min-height:3em}
.cred{font:italic 15px/1.4 var(--fell);color:var(--dim);margin:0}
.knob{max-width:1100px;margin:26px auto 0}
.knob input{width:100%;accent-color:var(--amber)}
.ticks{display:flex;justify-content:space-between;font:13px var(--sans);color:var(--faint);margin-top:4px}
.ctl{display:flex;gap:8px;margin-top:16px}
@media (max-width:800px){ .dial{grid-template-columns:1fr} }
"""
def build_dial():
    data = [{"y": y, "l": l, "t": t, "src": s, "c": c} for y, l, t, s, c in DIAL]
    body = f"""<div class="dial">
  <div class="gate" id="g" aria-live="polite"></div>
  <div><div class="counter" id="yr">1823</div><p class="said" id="said"></p><p class="cred" id="cred"></p>
    <div class="ctl"><button class="btn" id="prev" type="button">Back</button><button class="btn" id="play" type="button" aria-pressed="false">Play</button><button class="btn" id="next" type="button">Forward</button></div></div>
</div>
<div class="knob"><label class="note" for="r">Turn the dial: 1823 to 2005</label><input type="range" id="r" min="0" max="{len(DIAL)-1}" value="0" step="1">
  <div class="ticks" aria-hidden="true"><span>1823</span><span>1862</span><span>1909</span><span>1924</span><span>1948</span><span>2005</span></div></div>"""
    js = "const D=" + json.dumps(data, ensure_ascii=False) + """;
const g=document.getElementById('g'),r=document.getElementById('r'),yr=document.getElementById('yr'),said=document.getElementById('said'),cred=document.getElementById('cred'),pl=document.getElementById('play');
const imgs=D.map(d=>{ if(!d.src){const e=document.createElement('div');e.className='empty';e.textContent='No picture online yet';e.hidden=true;g.appendChild(e);return e;}
  const i=new Image();i.alt='';i.loading='lazy';i.src=d.src;g.appendChild(i);return i;});
let cur=-1,timer=null,anim=null;
function show(k){ k=Math.max(0,Math.min(D.length-1,k)); if(k===cur)return;
  const from=cur<0?D[k].y:D[cur].y, to=D[k].y; cur=k; r.value=k;
  imgs.forEach((im,j)=>{ if(im.tagName==='IMG') im.classList.toggle('on',j===k); else im.hidden=j!==k; });
  said.textContent=D[k].t; cred.textContent=D[k].c;
  cancelAnimationFrame(anim); const t0=performance.now();
  const step=t=>{const p=Math.min(1,(t-t0)/600); yr.textContent=p<1?Math.round(from+(to-from)*p):D[k].l; if(p<1)anim=requestAnimationFrame(step);};
  if(matchMedia('(prefers-reduced-motion: reduce)').matches) yr.textContent=D[k].l; else anim=requestAnimationFrame(step);
}
r.addEventListener('input',()=>show(+r.value));
document.getElementById('prev').onclick=()=>show(cur-1);
document.getElementById('next').onclick=()=>show(cur+1);
pl.onclick=()=>{ if(timer){clearInterval(timer);timer=null;pl.textContent='Play';pl.setAttribute('aria-pressed','false');return;}
  pl.textContent='Pause';pl.setAttribute('aria-pressed','true'); timer=setInterval(()=>show(cur>=D.length-1?0:cur+1),3500); };
show(0);
"""
    write("timeline/dial", page("timeline/dial", "Timeline: the projector dial", head("Timeline, another version", "The projector dial",
          "Turn the dial and the years roll past, one picture for each turning point in the story.",
          'Back to <a href="/timeline/">the full timeline</a>.'), body, dial_css, js))

# ---------------------------------------------------------------- LAND
land_css = """
.stair{max-width:1100px;margin:34px auto 0}
.stair ol{list-style:none;margin:0;padding:0;font:400 clamp(24px,3.3vw,42px)/1.2 var(--fell)}
.stair li{padding-left:calc(var(--i) * clamp(14px,2.6vw,40px))}
.stair li:first-child{color:var(--amber-2)}
.stair p{font:italic 18px/1.4 var(--fell);color:var(--dim);margin:12px 0 0}
.layers ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px 26px}
.layers li{min-width:0}
.layers svg{width:100%;max-width:180px;aspect-ratio:1;display:block;margin-bottom:12px}
.layers .yr{display:block;font:italic 16px var(--fell);color:var(--dim)}
.layers h3{margin:2px 0 6px}
.layers p{margin:0;font-size:16px;color:var(--dim)}
.layers .arp{display:block;margin-top:6px;font-size:15px;color:var(--title)}
.layers li.here h3{color:var(--amber-2)}
.titles{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.titles div{background:var(--panel);border-radius:6px;padding:12px 14px;box-shadow:inset 0 0 0 1px #C9B48C}
.titles .y{display:block;font:italic 18px var(--fell);color:var(--amber-2)}
.titles b{display:block;font:400 17px/1.3 var(--fell);margin:4px 0}
.titles span{font-size:14.5px;color:var(--dim)}
.titles .gap{background:none;box-shadow:inset 0 0 0 1px var(--rule);border:0;outline:1px dashed var(--rule);outline-offset:-5px}
@media (max-width:980px){ .layers ol{grid-template-columns:repeat(2,minmax(0,1fr))} .titles{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:480px){ .layers ol{grid-template-columns:1fr} .titles{grid-template-columns:1fr} }
"""
def sq(inner, dashed=False):
    da = ' stroke-dasharray="4 4"' if dashed else ""
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="1" y="1" width="98" height="98" fill="var(--panel)" stroke="var(--rule)" stroke-width="1.2"{da}/>{inner}</svg>')
A = 'fill="var(--amber)" fill-opacity=".2" stroke="var(--amber-2)" stroke-width="1.4"'
T = 'font-family="IM Fell English,Georgia,serif" font-size="11" fill="var(--dim)" text-anchor="middle"'
LAYERS = [
 ("before 1823", "Yuggera country", "Yerongpan clan land; Oxley Creek was Benarrawa.", "No surveyed boundary",
  sq('<path d="M62 2 C 70 22, 52 36, 66 52 S 58 82, 74 98" fill="none" stroke="#5E7F98" stroke-width="2"/>', True), ""),
 ("1851", "Boyland's Pocket", "Grazing leases taken by Thomas Boyland on 11 September 1851.", "4,040 acres",
  sq(f'<path d="M70 1 C 76 24, 62 40, 74 58 S 66 84, 80 99" fill="none" stroke="#5E7F98" stroke-width="1.6"/><rect x="47" y="40" width="9" height="9" {A}/>'), ""),
 ("1862", "Portion 98, Parish of Oxley", "Bought by Arthur Morley Francis at £1 1s an acre.", "33 acres · 33.0.0",
  sq(f'<rect x="20" y="30" width="11.7" height="11.7" {A}/>'), ""),
 ("by 1904", "Subdivision A", "Held by C. C. Martindale. Its area is not yet known.", "Area not yet found",
  sq(f'<text x="50" y="54" {T} font-style="italic">area unknown</text>', True), ""),
 ("18 Dec 1909", "Resubdivisions 14 and 15", "Quarter-acre blocks in the Martindale Estate auction.", "About 36 perches each · 0.0.36",
  sq(f'<line x1="50" y1="1" x2="50" y2="99" stroke="var(--rule)"/><text x="25" y="14" {T}>14</text><text x="75" y="14" {T}>15</text><rect x="14.6" y="22" width="70.7" height="70.7" {A}/>'), ""),
 ("about 1924", "The house block", "Half of each resubdivision, squared into one 99-foot block on Plan 63238.", "36 perches, about 910 m²",
  sq(f'<rect x="1" y="1" width="98" height="98" fill="var(--amber)" fill-opacity=".12" stroke="var(--amber-2)" stroke-width="1.8"/><rect x="1" y="1" width="98" height="53.2" fill="none" stroke="var(--amber-2)" stroke-dasharray="4 3"/><text x="50" y="31" {T} fill="var(--amber-2)">house</text>'), "here"),
 ("25 Nov 2003", "Lot 2 on SP160849", "The block split in two; the house kept the north half.", "494 m²",
  sq(f'<rect x="1" y="1" width="98" height="53.2" {A}/><text x="50" y="31" {T} fill="var(--amber-2)">Lot 2</text><text x="50" y="80" {T}>Lot 1</text>'), ""),
]
def build_land():
    stair = [("Subdivision 2 of Resubdivision 14", 0), ("and Subdivision 1 of Resubdivision 15", 0), ("of Subdivision A", 1), ("of Portion 98,", 2), ("Parish of Oxley,", 3), ("County of Stanley.", 4)]
    body = ('<section class="stair" aria-label="The legal description"><ol>' +
            "".join(f'<li style="--i:{i}">{E(t).replace(" 1", "&nbsp;1").replace(" 2", "&nbsp;2")}</li>' for t, i in stair) +
            '</ol><p>The land under the house, as the title described it in 1948. Each phrase is an older, larger piece of land.</p></section>')
    lis = "".join(f'<li class="{c}">{svg}<span class="yr">{E(y)}</span><h3>{E(t)}</h3><p>{E(p)}</p><span class="arp">{E(a)}</span></li>' for y, t, p, a, svg, c in LAYERS)
    body += (f'<section class="block layers" aria-labelledby="lh"><h2 id="lh">From country to house block</h2>'
             f'<p class="lede">Each square is one layer of the land; the lit square inside it is the next layer, drawn to the same scale. Areas are to scale, shapes and positions simplified.</p><ol>{lis}</ol></section>')
    body += ('<section class="block" aria-labelledby="th"><h2 id="th">The titles</h2><p class="lede">The paper trail of the land. The dashed frame is the title that would name the first Lawton owner: it has not been seen yet.</p><div class="titles">'
             '<div><span class="y">1862</span><b>Deed of Grant 3820</b><span>Portion 98 to Arthur Morley Francis</span></div>'
             '<div class="gap"><span class="y">c.1924</span><b>Vol 1528 Fol 79</b><span>The title before Phyllis. Not yet seen.</span></div>'
             '<div><span class="y">1948</span><b>Vol 2419 Fol 84</b><span>Certificate of Title 475344, “Phyllis Lawton, Widow”</span></div>'
             '<div><span class="y">1986</span><b>Lot 2 on RP 63238</b><span>Re-described, same shape</span></div>'
             '<div><span class="y">2003</span><b>Lot 2 on SP160849</b><span>The block split in two</span></div></div></section>')
    body += ('<section class="block" aria-labelledby="mh"><h2 id="mh">On the ground</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px">'
             + frame("/test4/maps/corinda_portions_1896.jpg", "The Corinda portions on the c.1896 map", "<b>The Corinda portions,</b> Moreton 20-chain map, about 1896. Queensland State Archives.", "doc")
             + frame(IMG+"maps/1919_rodmarton_clara_street_detail.jpg", "Clara Street on the 1919 Rodmarton Estate plan", "<b>Clara Street, 1919,</b> on the Rodmarton Estate plan. State Library of Queensland.", "doc")
             + offline("BCC Detail Plan 1511, 1950", "Council plan that names the house “Piawola”. Rights to be checked.") + '</div></section>')
    write("land", page("land", "Land", head("How a farm became a house block", "Land",
          "One description, seven layers of land: from Yuggera country to the 494 square metres the house stands on today.",
          'Another version: <a href="/test6/">draft 6, the land</a>, on a survey sheet.'), body, land_css))

# ---------------------------------------------------------------- MAPS
MAPS = [
 (IMG+"maps/1823_oxley_plan_river.jpg", "1823–25", "Plan of the River Brisbane", "John Oxley. National Library of Australia."),
 (IMG+"maps/1884_riverton_estate_corinda.jpg", "1884", "Riverton estate, Corinda", "Auction plan. State Library of Queensland."),
 (IMG+"maps/1896_moreton_20_chain_full.jpg", "about 1896", "Moreton 20-chain map, sheet 4B", "The parish with its owners and the 1893 flood. Queensland State Archives."),
 ("/test4/maps/portion98_1896.jpg", "about 1896", "Portion 98, “A. M. Francis 33.0.0”", "Detail of the same map. Queensland State Archives."),
 (IMG+"maps/1902_local_divisions.jpg", "1902", "Queensland local divisions", "Sherwood is one of them. State Library of Queensland."),
 (IMG+"maps/1919_rodmarton_estate.jpg", "1919", "Rodmarton Estate", "Auction plan, 8 November 1919: Clara Street laid out. State Library of Queensland."),
 (IMG+"maps/1920_donaldson_estate.jpg", "1920", "Donaldson Estate", "Auction plan, 10 July 1920. State Library of Queensland."),
 (IMG+"maps/1923_open_view_estate.jpg", "1923", "Open View Estate", "Auction plan, 5 May 1923. State Library of Queensland."),
 (IMG+"maps/1974_flood_map_corinda.jpg", "1974", "The 1974 flood at Corinda", "Survey Office flood map, February 1974. State Library of Queensland."),
]
maps_css = """
.table{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px 26px}
.plate .frame .g{aspect-ratio:4/3}
.plate .frame img{height:100%;object-fit:cover;filter:sepia(.25) contrast(1.03)}
.plate .y{display:block;font:italic 17px var(--fell);color:var(--amber-2);margin-top:10px}
.plate h3{margin:2px 0 2px}
.plate p{margin:0;font-size:15.5px;color:var(--dim)}
@media (max-width:900px){ .table{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:520px){ .table{grid-template-columns:1fr} }
"""
def build_maps():
    plates = ""
    for src, y, t, c in MAPS:
        w, h = size(src)
        plates += (f'<article class="plate"><figure class="frame"><button class="zoom" type="button" data-src="{src}" data-cap="{E("<b>"+t+",</b> "+y+". "+c)}" aria-label="Open the map: {E(t)}">'
                   f'<span class="g"><img src="{src}" alt="{E(t)}, {E(y)}" width="{w}" height="{h}" loading="lazy"></span></button></figure>'
                   f'<span class="y">{E(y)}</span><h3>{E(t)}</h3><p>{E(c)}</p></article>')
    plates += ('<article class="plate">' + offline("Map 2, Fones 1993", "Aboriginal camping grounds and bora rings. Still in copyright.").replace("<figcaption><b>Map 2, Fones 1993</b></figcaption>", "") +
               '<span class="y">1993</span><h3>Aboriginal camping grounds and bora rings</h3><p>Ralph Fones, Map 2. Still in copyright.</p></article>')
    plates += ('<article class="plate">' + offline("Steele 1984", "Clan map of the Brisbane area. Still in copyright.").replace("<figcaption><b>Steele 1984</b></figcaption>", "") +
               '<span class="y">1984</span><h3>The clans of the Brisbane area</h3><p>J. G. Steele. Still in copyright.</p></article>')
    body = f'<section class="block"><p class="lede">Open any map to look closer: scroll or pinch to zoom, drag to move.</p><div class="table">{plates}</div></section>'
    write("maps", page("maps", "Maps", head("The light table", "Maps",
          "Two hundred years of maps of the same ground, from Oxley's river plan to the 1974 flood line."), body, maps_css))

# ---------------------------------------------------------------- AERIALS
AERIALS = [
 ("1936", "20 April 1936", "The earliest aerial photograph.", "Aerial survey, 1936."),
 ("1944", "May 1944", "RAAF survey, the year John Jr was lost.", QI + "; RAAF 1944."),
 ("1946", "June 1946", "Brisbane City Council series.", "Brisbane City Council."),
 ("1961", "15 June 1961", "The month Phyllis applied to make two flats.", QI + "."),
 ("1974", "January 1974", "The flood, from the RAAF's survey flights.", QI + "; RAAF."),
 ("1975", "22 July 1975", "Rail electrification survey.", QI + "."),
 ("1984", "2 June 1984", "An oblique view of Corinda.", QI + "."),
 ("1985", "15 July 1985", "Corinda rail survey.", QI + "."),
 ("1994", "1994", "The first colour survey here, five years before the 1999 photograph.", QI + "."),
]
aer_css = """
.proj{max-width:min(1100px,calc((100vh - 190px) * 4 / 3));min-width:min(100%,560px);margin:30px auto 0}
.gate{position:relative;aspect-ratio:4/3;overflow:hidden;border-radius:3.2% / 4.2%;background:#2A1D11;box-shadow:0 0 0 1px #6B5539,0 24px 56px rgba(67,49,31,.36)}
.gate img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:sepia(.35) contrast(1.06);opacity:0;transition:opacity 1s}
.gate img.on{opacity:1}
.gate .yr{position:absolute;right:22px;bottom:14px;z-index:2;font:italic 400 clamp(40px,6vw,70px)/1 var(--fell);color:#F7EEDC;text-shadow:0 2px 8px rgba(0,0,0,.9)}
.gate::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at center,transparent 55%,rgba(43,29,17,.38) 100%);pointer-events:none}
.under{display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:space-between;align-items:baseline;margin-top:10px}
.under p{margin:0;font:italic 17px/1.4 var(--fell);color:var(--dim);flex:1 1 300px}
.under p b{font-style:normal;font-weight:400;color:var(--title)}
.years{margin-top:18px}
.years ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:8px}
.years button{all:unset;box-sizing:border-box;display:block;width:100%;cursor:pointer;border-radius:7% / 12%;overflow:hidden;box-shadow:inset 0 0 0 1px #C9B48C;background:var(--panel)}
.years button img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;filter:sepia(.5) brightness(.75)}
.years button span{display:block;text-align:center;font:italic 16px/1.6 var(--fell);color:var(--dim)}
.years button[aria-current="true"]{box-shadow:0 0 0 2px var(--amber)}
.years button[aria-current="true"] img{filter:sepia(.3)}
.years button[aria-current="true"] span{color:var(--amber-2)}
.years button:focus-visible{outline:2px solid var(--amber);outline-offset:3px}
@media (max-width:760px){ .years ol{grid-template-columns:repeat(5,minmax(0,1fr))} }
"""
def build_aerials():
    imgs = "".join(f'<img src="{IMG}aerials/{k}.jpg" alt="Aerial photograph, {E(d)}"{ON if i == 0 else LAZY}>' for i, (k, d, *_ ) in enumerate(AERIALS))
    yrs = "".join(f'<li><button type="button" data-i="{i}" aria-current="{str(i == 0).lower()}"><img src="{IMG}aerials/{k}.jpg" alt="" loading="lazy"><span>{k}</span></button></li>' for i, (k, *_ ) in enumerate(AERIALS))
    data = [{"y": k, "d": d, "t": t, "c": c} for k, d, t, c in AERIALS]
    body = f"""<section class="proj" aria-label="Aerials projector">
  <div class="gate"><span class="yr" id="yr">1936</span>{imgs}</div>
  <div class="under"><p id="cap"></p><div style="display:flex;gap:8px"><button class="btn" id="play" type="button" aria-pressed="false">Play</button><button class="btn" id="big" type="button">Enlarge</button></div></div>
  <nav class="years strip" aria-label="Years"><ol>{yrs}</ol></nav>
  <p class="note" style="margin-top:14px">The photographs are not aligned to each other: each one is shown as it was taken. Later aerials (2019–2023) are commercial imagery and are kept offline.</p>
</section>"""
    js = "const A=" + json.dumps(data, ensure_ascii=False) + """;
const ims=[...document.querySelectorAll('.gate img')], bs=[...document.querySelectorAll('.years button')], cap=document.getElementById('cap'), yr=document.getElementById('yr'), pl=document.getElementById('play');
let i=0,t=null;
function show(k){ i=(k+A.length)%A.length; ims.forEach((m,j)=>m.classList.toggle('on',j===i)); bs.forEach((b,j)=>b.setAttribute('aria-current',String(j===i)));
  yr.textContent=A[i].y; cap.innerHTML='<b>'+A[i].d+'.</b> '+A[i].t+' '+A[i].c; }
bs.forEach(b=>b.onclick=()=>show(+b.dataset.i));
document.addEventListener('keydown',e=>{ if(e.target.closest('input,textarea')||!document.querySelector('.lb[hidden]'))return; if(e.key==='ArrowRight')show(i+1); if(e.key==='ArrowLeft')show(i-1); });
pl.onclick=()=>{ if(t){clearInterval(t);t=null;pl.textContent='Play';pl.setAttribute('aria-pressed','false');return;} pl.textContent='Pause';pl.setAttribute('aria-pressed','true'); t=setInterval(()=>show(i+1),2600); };
document.getElementById('big').onclick=()=>{ const b=document.createElement('button'); b.className='zoom'; b.dataset.src=ims[i].src; b.dataset.cap=cap.innerHTML; b.hidden=true; document.body.appendChild(b); b.click(); b.remove(); };
show(0);
"""
    write("aerials", page("aerials", "Aerials", head("The street from above", "Aerials through time",
          "Nine flights over Corinda, from 1936 to 1994. Pick a year, or press play and watch the suburb fill in."), body, aer_css, js))

# ---------------------------------------------------------------- OWNERS
OWNERS = [
 ("1851–1861", "Thomas Boyland", "Lessee of Boyland's Pocket", "Grazing leases bought at auction, Brisbane, 11 Sep 1851", ""),
 ("1862–about 1900", "Arthur Morley Francis", "Portion 98, 33 acres", "Crown land auction, lot 28, £1 1s an acre. Deed of Grant 3820", ""),
 ("by 1904–1909", "C. C. Martindale", "Subdivision A of Portion 98", "How and when he got it is not yet known", ""),
 ("1909–about 1924", "Not yet known", "Resubdivisions 14 and 15", "Bought at the Martindale Estate auction or privately in 1910", "gap"),
 ("about 1924–1943", "John Lawton", "The house block, 36 perches", "Probably bought by him; the title, Vol 1528 Fol 79, is not yet seen", "lit"),
 ("1943–1948", "Estate of John Lawton", "On his death", "Probate 1943: realty £816", ""),
 ("1948–2002", "Phyllis Lawton", "“Phyllis Lawton, Widow”", "Memorandum of Request A796630, 2 July 1948", "lit"),
 ("2002–today", "Private owners", "Lot 2 on SP160849 from 2003", "Sold four times since 2002. Not named here", "priv"),
]
owners_css = """
.chain{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.chain li{min-width:0}
.chain .f{height:100%;display:flex;flex-direction:column;gap:6px;padding:16px 16px 14px;border-radius:7% / 9%;background:linear-gradient(160deg,#F1E6CF,#DCC7A2);box-shadow:inset 0 0 0 1px #C9B48C;position:relative}
.chain .no{position:absolute;top:8px;right:12px;font:italic 13px var(--fell);color:var(--faint)}
.chain .y{font:italic 19px/1.2 var(--fell);color:var(--dim)}
.chain h3{font-size:24px;margin:2px 0}
.chain .w{font:16px/1.35 var(--fell);color:var(--title)}
.chain .h{margin-top:auto;padding-top:6px;font-size:14.5px;color:var(--dim)}
.chain .lit .f{background:radial-gradient(ellipse at 50% 40%,#F2C97F,#C98E3E 75%,#A06C28);box-shadow:0 0 26px rgba(217,160,78,.3)}
.chain .lit .f *{color:#1C130B}
.chain .gap .f{background:repeating-linear-gradient(135deg,#E2D1B1 0 10px,#EADCC2 10px 20px)}
.chain .gap h3{color:var(--faint);font-style:italic}
.chain .priv .f{background:#E2D1B1}
@media (max-width:900px){ .chain{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:480px){ .chain{grid-template-columns:1fr} }
"""
def build_owners():
    lis = "".join(f'<li class="{c}"><div class="f"><span class="no">{i+1}</span><span class="y">{E(y)}</span><h3>{E(n)}</h3><span class="w">{E(w)}</span><span class="h">{E(h)}</span></div></li>'
                  for i, (y, n, w, h, c) in enumerate(OWNERS))
    body = (f'<section class="block"><div class="strip"><ol class="chain">{lis}</ol></div>'
            '<p class="note" style="margin-top:16px">Lit frames: the Lawton years. Striped frame: a gap in the record. Owners after 2002 are living private people and are left out on purpose.</p></section>')
    body += ('<section class="block" aria-labelledby="dh"><h2 id="dh">Papers of the chain</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px">'
             + frame(IMG+"docs/1862_courier_land_sale_lot28.jpg", "1862 newspaper report of the Crown land sale", "<b>1862,</b> the Courier: lot 28 to Arthur M. Francis.", "doc")
             + frame(IMG+"docs/1904_valuation_appeal_martindale.jpg", "1904 newspaper report of the Sherwood Shire valuation appeals", "<b>1904,</b> Telegraph: C. C. Martindale's appeal, “portion 98, subdivision A”.", "doc")
             + frame(IMG+"docs/1909_land_sale_at_corinda.jpg", "1909 newspaper report: Land sale at Corinda", "<b>1909,</b> Brisbane Courier: “Land Sale at Corinda”, eleven allotments sold.", "doc")
             + offline("Certificate of Title, 1948", "Title search: also shows current owners.") + '</div></section>')
    write("owners", page("owners", "Owners", head("The chain of title", "Owners",
          "Who held this ground, from the first lease in 1851 to Phyllis Lawton's death in 2002. One frame is still missing."), body, owners_css))

# ---------------------------------------------------------------- PEOPLE
people_css = """
.tree{overflow-x:auto;padding-bottom:6px}
.tree ul{list-style:none;margin:0;padding:0}
.tree .gen{display:flex;justify-content:center;gap:14px;flex-wrap:nowrap;min-width:max-content;position:relative;padding-top:22px}
.tree .gen::before{content:"";position:absolute;top:0;left:50%;height:22px;border-left:1px solid var(--rule)}
.tree .gen.first{padding-top:0}.tree .gen.first::before{display:none}
.p{display:inline-block;background:var(--panel);border-radius:6px;padding:8px 12px;box-shadow:inset 0 0 0 1px #C9B48C;text-align:center;min-width:120px}
.p b{display:block;font:400 17px/1.25 var(--fell)}
.p span{font-size:13.5px;color:var(--dim)}
.p.key{background:radial-gradient(ellipse at 50% 40%,#F2C97F,#C98E3E 75%,#A06C28)}
.p.key b,.p.key span{color:#1C130B}
.couple{display:flex;align-items:center;gap:6px}
.couple i{font:italic 18px var(--fell);color:var(--dim)}
@media (max-width:760px){
  /* on a phone each generation folds into rows; John and his two wives come first, on one line each */
  .tree{overflow:visible}
  .tree .gen{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;min-width:0}
  .tree .gen > li{min-width:0;display:flex}
  .tree .gen > li:has(.couple){grid-column:1/-1;order:-1}
  .couple{flex-direction:column;align-items:stretch;gap:2px;width:100%}
  .couple i{text-align:center;font-size:16px}
  .p{display:block;width:100%;min-width:0;padding:7px 8px}
  .p b{font-size:16px}
}
.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.who{min-width:0}
.who .frame .g{aspect-ratio:3/4}
.who .frame img{height:100%;object-fit:cover;object-position:50% 25%}
.who h3{margin:10px 0 2px}
.who .d{font:italic 16px var(--fell);color:var(--dim)}
.who p{margin:6px 0 0;font-size:15.5px;color:var(--dim)}
.names{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:12px 26px;list-style:none;margin:0;padding:0}
.names li{border-top:1px solid var(--line);padding-top:10px}
.names b{font:400 19px var(--fell)}
.names span{display:block;font-size:15px;color:var(--dim)}
@media (max-width:900px){ .cards{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:420px){ .cards{grid-template-columns:1fr} }
"""
def P(name, d, key=False): return f'<span class="p{" key" if key else ""}"><b>{E(name)}</b><span>{E(d)}</span></span>'
def build_people():
    tree = ('<div class="tree" role="img" aria-label="Family tree of the Lawtons of Pyawola">'
            f'<ul class="gen first"><li><span class="couple">{P("James Thomas Lawton","1856–1931")}<i>m.</i>{P("Ruth Herbert Hall","1856–1954")}</span></li></ul>'
            f'<ul class="gen"><li>{P("David","1884–1972")}</li><li><span class="couple">{P("Dorothy Mary Dunn","c.1888–1937")}<i>m.</i>{P("John Lawton","1885–1943", True)}<i>m.</i>{P("Phyllis Nicholas","1911–2002", True)}</span></li>'
            f'<li>{P("William Poole","1886–1929")}</li><li>{P("Ruth Hall","1888–1956")}</li><li>{P("Jennie Leigh","1897–1984")}</li><li>{P("Thomas","1899–1978")}</li></ul>'
            f'<ul class="gen"><li>{P("Peter","1921–2018")}</li><li>{P("John Jr","1923–1944")}</li></ul></div>'
            '<p class="note" style="margin-top:10px">John’s sister Christian died a week old in 1893. Living descendants are not shown.</p>')
    cards = [
     (IMG+"photos/1908_j_lawton_detail.jpg", "John Lawton", "1885–1943", "Foreman machinist and gunner; built the house.", "Detail of the 1908 Lahey's Mill photograph. SLQ."),
     (IMG+"photos/1931_james_thomas_lawton.jpg", "James Thomas Lawton", "1856–1931", "His father: Laheys' sawmill manager at Canungra.", "Brisbane Courier, 16 Feb 1931."),
     (IMG+"photos/1937_ruth_lawton_jervis_bay.jpg", "Ruth Herbert Lawton", "1856–1954", "His mother; sailed alone to England at 81.", "Telegraph, 19 Jul 1937."),
     (IMG+"photos/1918_thomas_lawton.jpg", "Thomas Lawton", "1899–1978", "His youngest brother: gunner, Rhodes Scholar, Wallaby.", "Queenslander Pictorial, 15 Jun 1918. SLQ."),
     (IMG+"photos/1941_john_lawton_jr.jpg", "John Lawton Jr", "1923–1944", "His younger son; RAAF pilot, lost over Italy.", "National Archives of Australia."),
    ]
    c = "".join(f'<article class="who">{frame(s, n, "<b>"+E(n)+".</b> "+E(cr))}<h3>{E(n)}</h3><span class="d">{E(d)}</span><p>{E(t)}</p></article>' for s, n, d, t, cr in cards)
    c += ('<article class="who"><figure class="frame offline"><span class="g"><span>No photograph found yet</span></span></figure><h3>Dorothy Mary Lawton</h3><span class="d">about 1888–1937</span><p>Schoolmistress from Bristol; came out in 1920 to marry John.</p></article>'
          '<article class="who"><figure class="frame offline"><span class="g"><span>No photograph found yet</span></span></figure><h3>Phyllis Lawton</h3><span class="d">1911–2002</span><p>Came from Wales aged nine; owned the house for 54 years.</p></article>'
          '<article class="who"><figure class="frame offline"><span class="g"><span>No photograph found yet</span></span></figure><h3>Peter Lawton</h3><span class="d">1921–2018</span><p>His elder son; RAAF navigator, then a schoolteacher.</p></article>')
    groups = [
     ("Traditional owners", [("Malrobin", "died 1852. Yerongpan leader, as named by the clan's descendants"), ("Billin Billin", "about 1820–1901. Also Bulim Bulim or Kwae Kwae; leader after 1852")]),
     ("The land before the house", [("Thomas Boyland", "Lessee of Boyland's Pocket from 1851"), ("Arthur Morley Francis", "died 1902. First buyer of Portion 98, 1862"), ("Angela Francis", "His wife; the family cemetery at Francis Lookout"), ("Charles Clewley Martindale", "Owner of Subdivision A by 1904; the Martindale Estate"), ("Robert Samuel Hodge MLA", "1866–1924. Lived opposite, on Clara Street")]),
     ("Wellington HE343, 1 May 1944", [("Ronald Frederick Bickford", "Navigator, killed"), ("Norman Edward Fay", "Wireless operator, killed"), ("John Rickerby Johnston", "Rear gunner, killed"), ("John Joseph “Joe” Rey", "Bomb aimer, RCAF: the only survivor, taken prisoner")]),
    ]
    g = "".join(f'<section class="block" aria-label="{E(t)}"><h2>{E(t)}</h2><ul class="names">' + "".join(f'<li><b>{E(n)}</b><span>{E(d)}</span></li>' for n, d in items) + '</ul></section>' for t, items in groups)
    body = (f'<section class="block" aria-labelledby="fh"><h2 id="fh">The Lawtons</h2><p class="lede">The family that built Pyawola and lived in it for 78 years. The lit names lived in the house.</p>{tree}</section>'
            f'<section class="block" aria-labelledby="ch"><h2 id="ch">Faces</h2><div class="cards">{c}</div></section>{g}')
    write("people", page("people", "People", head("The people of the house", "People",
          "The Lawton family, the owners of the land before them, and the crew who flew with John Jr.",
          'Another version: <a href="/test7/">draft 7, the people</a>, through the electoral rolls.'), body, people_css))

# ---------------------------------------------------------------- JOURNEYS
# Coordinates are [longitude, latitude]. Sea routes go through the usual ports of the time; where the
# exact route is not recorded the leg is dashed and says so.
LONDON = [-0.1, 51.5]; PLYM = [-4.1, 50.3]; BRIS = [153.03, -27.47]; SYD = [151.21, -33.87]
VIA_CAPE_OUT = [[-5.5, 49.5], [-17, 28], [-24, 15], [-15, 0], [18.4, -34.4], [60, -38], [100, -38], [116, -36], [130, -38.5], [146.5, -39.5]]
VIA_SUEZ_OUT = [[-5.6, 36], [14, 36.2], [32.3, 31.3], [32.5, 29.9], [38.5, 20], [43.3, 12.6], [52, 12.5], [79.8, 6.9], [95, -10], [115.7, -32], [129, -36], [146.5, -39.5]]
def rev(a): return list(reversed(a))
JOURNEYS = [
 {"id": "lawtons", "y": "1863–64", "who": "The Lawton family", "ship": "Light of the Age", "c": "#B0533A",
  "t": "James Thomas Lawton, about 7, comes from Staffordshire with his parents, brother and sister. His father dies at sea and is buried on the voyage; the family lands at Brisbane in January 1864.",
  "legs": [{"p": [[-2.0, 52.9], LONDON], "k": "land"}, {"p": [LONDON] + VIA_CAPE_OUT + [SYD, BRIS], "k": "sea", "o": -0.5, "n": "Sailing route of the time, via the Cape of Good Hope"}],
  "stops": [[[-2.0, 52.9], "Staffordshire"], [BRIS, "Brisbane, Jan 1864"]]},
 {"id": "francis", "y": "1862", "who": "Arthur and Angela Francis", "ship": "", "c": "#8A6A1E",
  "t": "The first buyers of Portion 98 come out from England in 1862 and camp in a tent at Corinda. After Arthur's death in 1902 the family goes home to West Hoathly, Sussex.",
  "legs": [{"p": [[-0.05, 51.06], LONDON] + VIA_CAPE_OUT + [SYD, BRIS], "k": "sea", "o": -1.5, "n": "Route not recorded: the usual way, via the Cape"}],
  "stops": [[[-0.05, 51.06], "West Hoathly, Sussex"], [[152.97, -27.53], "Corinda, 1862"]]},
 {"id": "john1916", "y": "1916–19", "who": "John Lawton", "ship": "HMAT Argyllshire; home on the Beltana", "c": "#3D6A8E",
  "t": "Gunner No. 21080 embarks at Sydney on 11 May 1916 and joins the 45th Battery, 12th Army Field Artillery Brigade, on the Western Front. The brigade fought at Messines in 1917, in Flanders and on the Somme in 1918. He is home on the Beltana in July 1919.",
  "legs": [{"p": [BRIS, SYD], "k": "land"}, {"p": [SYD] + rev(VIA_SUEZ_OUT) + [PLYM], "k": "sea", "o": -1.5, "n": "Usual troopship route via Colombo and Suez; the exact route is not recorded"},
           {"p": [PLYM, [1.85, 50.95], [2.88, 50.77], [2.53, 50.72], [2.67, 49.88]], "k": "land"},
           {"p": [PLYM] + VIA_SUEZ_OUT + [SYD, BRIS], "k": "unknown", "o": 0.5, "n": "Return on the Beltana, 1919: route not recorded"}],
  "stops": [[SYD, "Sydney, 11 May 1916"], [[2.88, 50.77], "Messines, 1917"], [[2.53, 50.72], "Hazebrouck, 1918"], [[2.67, 49.88], "The Somme, Aug 1918"], [BRIS, "Home, July 1919"]]},
 {"id": "dorothy", "y": "1920", "who": "Dorothy Mary Stainer", "ship": "Euripides", "c": "#B04A72",
  "t": "Widowed in the war, the Bristol schoolmistress sails from London on 31 March 1920. Seven weeks later she marries John Lawton at Waverley, Sydney.",
  "legs": [{"p": [[-2.59, 51.45], LONDON], "k": "land"}, {"p": [LONDON] + VIA_CAPE_OUT + [SYD], "k": "sea", "o": 0.5, "n": "Aberdeen Line, via the Cape"}, {"p": [SYD, [153.07, -28.0]], "k": "land"}],
  "stops": [[[-2.59, 51.45], "Bristol"], [LONDON, "London, 31 Mar 1920"], [SYD, "Waverley, 18 May 1920"], [[153.07, -28.0], "Canungra"]]},
 {"id": "phyllis", "y": "1920", "who": "Phyllis Nicholas", "ship": "Themistocles", "c": "#C07A12",
  "t": "Orphaned at eight, Phyllis, 9, and her brother Oliver, 10, sail alone, third class, from London on 2 July 1920. Their aunt in Oxley has paid £10 for their passages. They land at Brisbane on 27 August.",
  "legs": [{"p": [[-3.34, 51.68], LONDON], "k": "land"}, {"p": [LONDON] + VIA_CAPE_OUT + [SYD, BRIS], "k": "sea", "o": 1.5, "n": "Aberdeen Line, via the Cape"}],
  "stops": [[[-3.34, 51.68], "Mountain Ash, Wales"], [LONDON, "London, 2 Jul 1920"], [BRIS, "Brisbane, 27 Aug 1920"]]},
 {"id": "ruth1937", "y": "1937", "who": "Ruth Herbert Lawton", "ship": "Orama out, Jervis Bay home", "c": "#6E4E9E",
  "t": "At 81, widowed, John's mother travels alone to England for the Coronation and back. She is home in Brisbane on 19 July 1937.",
  "legs": [{"p": [BRIS, SYD] + rev(VIA_SUEZ_OUT) + [PLYM, LONDON], "k": "sea", "o": 0.5, "n": "Out on the Orama, via Suez"}, {"p": [LONDON, PLYM] + VIA_SUEZ_OUT + [SYD, BRIS], "k": "unknown", "o": -1.5, "n": "Home on the Jervis Bay; route not recorded"}],
  "stops": [[BRIS, "Brisbane, March 1937"], [LONDON, "London, the Coronation"], [SYD, "Sydney, 15 Jul 1937"]]},
 {"id": "johnjr", "y": "1941–44", "who": "John Lawton Jr", "ship": "", "c": "#D0661A",
  "t": "He enlists in Brisbane in November 1941, learns to fly at Narromine and Bundaberg, goes to Britain in 1943 and joins No. 70 Squadron in Italy in February 1944. From there he flies night raids on Bulgaria, Hungary and northern Italy. On 1 May 1944 his Wellington leaves Tortorella for Alessandria and does not come back.",
  "legs": [{"p": [BRIS, [148.24, -32.23], [152.35, -24.87]], "k": "land"}, {"p": [[152.35, -24.87], [-1.5, 52.5]], "k": "unknown", "n": "To Britain, 1943: route not recorded"},
           {"p": [[-1.5, 52.5], [15.6, 41.55]], "k": "unknown", "n": "To Italy, February 1944"}, {"p": [[15.6, 41.55], [8.6, 44.9]], "k": "air", "n": "The last flight, 1 May 1944"}],
  "stops": [[BRIS, "Brisbane, Nov 1941"], [[148.24, -32.23], "Narromine"], [[152.35, -24.87], "Bundaberg"], [[-1.5, 52.5], "Britain, 1943"], [[15.6, 41.55], "Tortorella, Foggia"], [[8.6, 44.9], "Alessandria, 1 May 1944"]]},
]
# Shared sea lanes: several journeys followed the same route. Each journey's leg on a lane is drawn as its own
# strand ("o" = which strand, in steps of about 3 px), side by side like cables, over a faint band for the lane.
LANES = [
 {"id": "cape", "name": "The Cape route", "sub": "4 voyages, 1862–1920", "via": "round the Cape", "both": False,
  "p": [LONDON] + VIA_CAPE_OUT + [SYD], "label": [-15, -21], "anchor": "end", "who": ["francis", "lawtons", "dorothy", "phyllis"]},
 {"id": "suez", "name": "The Suez route", "sub": "4 voyages, 1916–1937", "via": "through Suez", "both": True,
  "p": [PLYM] + VIA_SUEZ_OUT + [SYD], "label": [71, -9], "anchor": "middle", "who": ["john1916", "ruth1937"]},
]
def lane_note(jid):
    for L in LANES:
        if jid in L["who"]:
            others = [f'{j["who"].replace("The ", "the ", 1)} in {j["y"]}' for j in JOURNEYS if j["id"] in L["who"] and j["id"] != jid]
            names = others[0] if len(others) == 1 else ", ".join(others[:-1]) + " and " + others[-1]
            return f'Same route, {L["via"]}, as {names}' + (", both ways." if L["both"] else ".")
    return ""
# The vessel for each journey: web copies of out-of-copyright photographs only.
VESSELS = {
 "lawtons": [], "francis": [],
 "john1916": [(IMG+"photos/awm_h18784_argyllshire.jpg", "HMAT Argyllshire", "Out in 1916. Australian War Memorial H18784"),
              (IMG+"photos/awm_h02219_beltana.jpg", "The Beltana", "Home in 1919, here at Pinkenba, Brisbane. Australian War Memorial H02219")],
 "dorothy": [(IMG+"photos/ss_euripides.jpg", "The Euripides", "Aberdeen Line. State Library of Queensland")],
 "phyllis": [(IMG+"photos/ss_themistocles_bulimba.jpg", "The Themistocles", "At Bulimba Wharf, Brisbane. State Library of Queensland")],
 "ruth1937": [(IMG+"photos/1937_ruth_lawton_jervis_bay.jpg", "Ruth on the Jervis Bay", "Home in July 1937. Telegraph, 19 Jul 1937")],
 "johnjr": [(IMG+"photos/iwm_cna2830_70sqn_wellington.jpg", "A No. 70 Squadron Wellington", "Tortorella, 1944; not HE343 itself. Imperial War Museum CNA 2830")],
}
NO_VESSEL = {"lawtons": "No picture of the Light of the Age found yet.", "francis": "Their ship is not recorded."}

# ---- Europe close-ups for the two wars. Places follow John's AIF dossier (NAA B2455, transcribed in D10) and
# John Jr's squadron record (AIR 27/617); "probably" marks places reconstructed from his brigade, not named in the file.
# Each stop: c = [lon, lat]; n = number on the map ("" = not part of the itinerary); t = place; d = when; x = what;
# off = where the numbered badge sits, in px from the place, so close places stay readable.
EUROPE = {
 "john1916": {
  "title": "England, France and Flanders, 1916–1919",
  "box": [[-5.0, 48.6], [6.5, 52.6]], "rot": [-0.75, -50.6], "borders": "1914", "countries": "1914", "focus": [1.0, 50.5],
  "bnote": "Country borders of 1914; colours show the two sides in 1916–18",
  "zones": [{"g": "o", "clip": "France", "p": [[[2.73, 51.15], [2.85, 51.05], [2.88, 50.97], [2.93, 50.9], [2.96, 50.84], [2.91, 50.79], [2.93, 50.73], [2.92, 50.66],
            [2.85, 50.58], [2.78, 50.5], [2.8, 50.4], [2.78, 50.3], [2.75, 50.18], [2.7, 50.06], [2.72, 49.95], [2.8, 49.82], [2.79, 49.7], [2.95, 49.58], [3.2, 49.45],
            [3.5, 49.42], [3.8, 49.42], [4.05, 49.27], [4.6, 49.22], [4.95, 49.2], [5.3, 49.25], [5.45, 49.2], [5.6, 49.08], [5.55, 48.92], [5.75, 48.92], [6.05, 48.88],
            [6.35, 48.75], [6.75, 48.6], [7.0, 48.35], [7.05, 48.05], [7.15, 47.75], [7.17, 47.5], [7.17, 47.3], [9.5, 47.3], [9.5, 51.5], [2.6, 51.5], [2.73, 51.15]]]},
            # Lorraine: the downloaded 1914 borders leave Metz and northern Moselle in France; German from 1871 to 1918 (Treaty of Frankfurt)
            {"g": "X", "clip": "France", "p": [[[5.98, 49.47], [5.93, 49.4], [5.97, 49.3], [5.99, 49.24], [5.96, 49.15], [5.97, 49.05], [6.01, 49.0], [6.06, 48.97], [6.15, 48.93], [6.27, 48.9], [6.36, 48.87], [6.42, 48.82], [6.5, 48.75], [6.6, 48.7], [6.72, 48.67], [6.82, 48.64], [6.92, 48.63], [7.0, 48.6], [7.06, 48.56], [7.119, 48.516], [8.5, 48.5], [8.5, 50.2], [5.98, 50.2], [5.98, 49.47]]],
             "seam": {"c": "#CF8A70", "p": [[6.26, 49.48], [6.26, 49.27], [6.38, 49.05], [6.51, 49.02], [6.49, 48.95], [6.89, 48.67], [7.12, 48.52]]}},
            # Belgium west of the Yser and the Ypres salient (Nieuport, Furnes, Poperinge, Ypres) stayed in Allied hands all war
            {"g": "A", "clip": "Belgium", "p": [[[2.73, 51.15], [2.85, 51.05], [2.88, 50.97], [2.93, 50.9], [2.96, 50.84], [2.91, 50.79], [2.93, 50.73], [2.92, 50.66],
            [2.85, 50.58], [2.78, 50.5], [2.0, 50.5], [2.0, 51.4], [2.6, 51.4], [2.73, 51.15]]]}],
  "fixborders": [[[5.98, 49.47], [5.93, 49.4], [5.97, 49.3], [5.99, 49.24], [5.96, 49.15], [5.97, 49.05], [6.01, 49.0], [6.06, 48.97], [6.15, 48.93], [6.27, 48.9], [6.36, 48.87], [6.42, 48.82], [6.5, 48.75], [6.6, 48.7], [6.72, 48.67], [6.82, 48.64], [6.92, 48.63], [7.0, 48.6], [7.06, 48.56], [7.119, 48.516]]],
  "fronts": [{"p": [[2.73, 51.15], [2.85, 51.05], [2.88, 50.97], [2.93, 50.9], [2.96, 50.84], [2.91, 50.79], [2.93, 50.73], [2.92, 50.66],
                    [2.85, 50.58], [2.78, 50.5], [2.8, 50.4], [2.78, 50.3], [2.75, 50.18], [2.7, 50.06], [2.72, 49.95], [2.8, 49.82],
                    [2.79, 49.7], [2.95, 49.58], [3.2, 49.45], [3.5, 49.42], [3.8, 49.42], [4.05, 49.27], [4.6, 49.22], [4.95, 49.2], [5.3, 49.25], [5.45, 49.2], [5.6, 49.08],
                    [5.55, 48.92], [5.75, 48.92], [6.05, 48.88], [6.35, 48.75], [6.75, 48.6], [7.0, 48.35], [7.05, 48.05], [7.15, 47.75], [7.17, 47.5]],
              "label": "The Western Front, 1915–17", "sub": "approximate line of the trenches", "lp": [3.9, 49.78], "anchor": "start"},
             {"p": [[2.87, 50.83], [2.77, 50.78], [2.69, 50.74], [2.64, 50.69], [2.62, 50.66], [2.56, 50.6], [2.62, 50.56], [2.77, 50.53]], "k": "late",
              "label": "", "sub": "", "lp": [0, 0], "anchor": "start"},
             {"p": [[2.75, 50.25], [2.7, 50.14], [2.64, 50.12], [2.6, 50.0], [2.62, 49.95], [2.55, 49.87], [2.48, 49.78], [2.53, 49.65],
                    [2.84, 49.59], [2.95, 49.55], [2.92, 49.51], [3.2, 49.38], [3.15, 49.25], [3.4, 49.05], [3.64, 49.07], [3.9, 49.2], [4.05, 49.27]], "k": "late",
              "label": "Furthest German advance, 1918", "sub": "March to July; pushed back from 8 August", "lp": [1.6, 48.72], "anchor": "start"}],
  "areas": [["England", [-1.3, 52.35]], ["France", [-0.3, 48.75]], ["Belgium", [4.9, 50.95]], ["German-held", [3.55, 50.2]],
            ["Netherlands, neutral", [5.4, 52.25]], ["German Empire", [7.0, 51.35]], ["Luxembourg", [6.15, 50.15]]],
  "legs": [{"p": [[-4.18, 50.37], [-1.81, 51.2], [-1.4, 50.9]], "k": "land"},
           {"p": [[-1.4, 50.9], [0.6, 50.3], [2.88, 50.69]], "k": "unknown", "n": "Across the Channel, Dec 1916: port not recorded"},
           {"p": [[2.88, 50.69], [2.9, 50.77], [2.98, 50.87], [2.54, 50.72], [2.66, 49.87]], "k": "land"},
           {"p": [[2.66, 49.87], [-0.48, 51.6]], "k": "unknown", "n": "On leave in England, Nov 1918"},
           {"p": [[-0.48, 51.6], [0.11, 49.49]], "k": "unknown", "n": "Back to the brigade in France, then to Le Havre"},
           {"p": [[0.11, 49.49], [-1.4, 50.9], [-2.14, 51.18], [-4.18, 50.37]], "k": "sea"}],
  "stops": [
   {"c": [-4.18, 50.37], "n": "1", "t": "Devonport", "d": "10 Jul 1916", "x": "lands from the Argyllshire.", "off": [-16, -16]},
   {"c": [-1.81, 51.2], "n": "2", "t": "Salisbury Plain", "d": "Jul–Dec 1916", "x": "training in England (probably here: the camp is not named in his file).", "off": [8, -22]},
   {"c": [-1.4, 50.9], "n": "3", "t": "Southampton", "d": "29–31 Dec 1916", "x": "crosses to France.", "off": [16, 16]},
   {"c": [2.88, 50.69], "n": "4", "t": "Armentières", "d": "Jan 1917", "x": "his first weeks at the front, probably in this sector.", "off": [28, 26]},
   {"c": [2.9, 50.77], "n": "5", "t": "Messines", "d": "June 1917", "x": "the battle of 7 June, with the 45th Battery.", "off": [34, 4]},
   {"c": [2.98, 50.87], "n": "6", "t": "Ypres", "d": "Sep–Oct 1917", "x": "Third Ypres (Passchendaele), probably Broodseinde and Poelcappelle.", "off": [28, -22]},
   {"c": [2.54, 50.72], "n": "7", "t": "Hazebrouck", "d": "Apr–Jul 1918", "x": "holding the line after the German spring offensive, now a driver.", "off": [-30, -20]},
   {"c": [2.66, 49.87], "n": "8", "t": "Morcourt, the Somme", "d": "Aug 1918", "x": "the Amiens offensive, which began on 8 August.", "off": [-26, 14]},
   {"c": [-0.48, 51.6], "n": "9", "t": "Harefield", "d": "Nov 1918", "x": "in hospital on leave in England when the war ends on 11 November.", "off": [14, -18]},
   {"c": [0.11, 49.49], "n": "10", "t": "Le Havre", "d": "Apr 1919", "x": "leaves France.", "off": [-18, 18]},
   {"c": [-2.14, 51.18], "n": "11", "t": "Sutton Veny", "d": "Apr–May 1919", "x": "waiting for a ship home.", "off": [-26, -14]},
   {"c": [-4.18, 50.37], "n": "12", "t": "Devonport", "d": "2 Jun 1919", "x": "sails home on the Beltana.", "off": [-16, 18]}],
  "ctx": "From late 1914 the Western Front ran in trenches from the Belgian coast to Switzerland. John's battery fought in Flanders in 1917, helped hold the line near Hazebrouck after the German spring offensive of 1918, and followed the Allied advance that began at Amiens on 8 August 1918 and ended with the Armistice on 11 November."},
 "johnjr": {
  "title": "Italy, Bulgaria and Hungary, 1944",
  "box": [[-3.0, 33.6], [33.0, 60.6]], "rot": [-15, -47.5], "borders": "1938", "countries": "1938", "focus": [16.0, 44.0],
  "bnote": "Country borders of 1938; colours show the sides in April 1944",
  "fronts": [{"p": [[13.76, 41.22], [13.83, 41.49], [13.95, 41.62], [14.1, 41.78], [14.2, 41.95], [14.3, 42.15], [14.4, 42.35]],
              "label": "Gustav Line, May 1944", "sub": "the front across Italy", "lp": [13.55, 40.9], "anchor": "end"},
             {"p": [[12.5, 41.55], [12.62, 41.63], [12.8, 41.6], [12.9, 41.48], [12.82, 41.4], [12.6, 41.43], [12.5, 41.55]],
              "label": "Anzio beachhead", "sub": "", "lp": [12.3, 41.85], "anchor": "end"},
             {"p": [[28.2, 59.38], [27.7, 58.95], [27.5, 58.4], [28.1, 57.9], [28.4, 57.35], [28.9, 56.8], [29.6, 56.2], [30.0, 55.7], [30.4, 55.25],
                    [30.8, 54.6], [31.0, 54.0], [30.6, 53.5], [30.1, 53.0], [29.4, 52.3], [28.3, 52.05], [27.0, 51.9], [25.6, 51.5], [24.9, 51.2], [25.2, 50.6],
                    [25.3, 50.1], [25.0, 49.3], [24.85, 48.85], [25.05, 48.4], [25.4, 47.95], [26.2, 47.55], [26.75, 47.3], [27.05, 47.2],
                    [27.5, 47.3], [27.9, 47.2], [28.3, 47.1], [29.15, 47.27], [29.6, 46.8], [30.1, 46.35]],
              "label": "Eastern Front, April 1944", "sub": "from the Baltic to the Black Sea; approximate", "lp": [31.8, 54.6], "anchor": "start"}],
  "zones": [{"g": "a", "clip": "Italy", "p": [[[13.76, 41.22], [13.0, 40.5], [11.6, 38.4], [11.6, 36.2], [18.9, 36.2], [18.9, 40.6], [16.3, 42.45], [14.45, 42.36],
                  [14.4, 42.35], [14.3, 42.15], [14.2, 41.95], [14.1, 41.78], [13.95, 41.62], [13.83, 41.49], [13.76, 41.22]],
                 [[7.9, 38.7], [10.2, 38.7], [10.2, 41.4], [7.9, 41.4], [7.9, 38.7]]]},
            {"g": "a", "clip": "France", "p": [[[8.4, 41.3], [9.8, 41.3], [9.8, 43.1], [8.4, 43.1], [8.4, 41.3]]]},
            {"g": "o", "clip": "USSR", "p": [[[28.2, 59.38], [27.7, 58.95], [27.5, 58.4], [28.1, 57.9], [28.4, 57.35], [28.9, 56.8], [29.6, 56.2], [30.0, 55.7], [30.4, 55.25],
                    [30.8, 54.6], [31.0, 54.0], [30.6, 53.5], [30.1, 53.0], [29.4, 52.3], [28.3, 52.05], [27.0, 51.9], [25.6, 51.5], [24.9, 51.2], [25.2, 50.6],
                    [25.3, 50.1], [25.0, 49.3], [24.85, 48.85], [25.05, 48.4], [25.4, 47.95], [26.2, 47.55], [26.75, 47.3], [27.05, 47.2],
                    [27.5, 47.3], [27.9, 47.2], [28.3, 47.1], [29.15, 47.27], [29.6, 46.8], [30.1, 46.35], [30.1, 45.6], [21.0, 45.6], [21.0, 60.8], [28.2, 60.8], [28.2, 59.38]]]},
            {"g": "A", "clip": "", "p": [[[28.2, 59.38], [27.7, 58.95], [27.5, 58.4], [28.1, 57.9], [28.4, 57.35], [28.9, 56.8], [29.6, 56.2], [30.0, 55.7], [30.4, 55.25],
                    [30.8, 54.6], [31.0, 54.0], [30.6, 53.5], [30.1, 53.0], [29.4, 52.3], [28.3, 52.05], [27.0, 51.9], [25.6, 51.5], [24.9, 51.2], [25.2, 50.6],
                    [25.3, 50.1], [25.0, 49.3], [24.85, 48.85], [25.05, 48.4], [25.4, 47.95], [26.2, 47.55], [26.75, 47.3], [27.05, 47.2],
                    [27.5, 47.3], [27.9, 47.2], [28.3, 47.1], [29.15, 47.27], [29.6, 46.8], [30.1, 46.35], [31.0, 46.0], [36.0, 45.0], [75.0, 45.0], [75.0, 61.0], [32.0, 61.0], [30.0, 60.15], [28.2, 59.7], [28.2, 59.38]]]}],
  "areas": [["Allied-held", [13.4, 39.3]], ["Hungary", [21.4, 47.0]], ["Bulgaria", [24.6, 43.45]], ["Germany", [10.6, 49.7]],
            ["France", [2.5, 46.8]], ["Yugoslavia", [19.8, 44.0]], ["Greece", [22.6, 38.85]], ["Romania", [25.0, 45.85]], ["Turkey", [31.5, 39.6]],
            ["Spain", [-3.5, 40.2]], ["Slovakia", [19.4, 48.75]], ["Poland", [19.5, 51.8]], ["Tunisia", [9.4, 34.9]], ["Soviet Union", [38.0, 53.5]], ["Sweden", [15.0, 59.6]]],
  "legs": [{"p": [[-1.5, 52.5], [15.62, 41.55]], "k": "unknown", "n": "To Italy, early 1944: route not recorded"},
           {"p": [[15.62, 41.55], [23.32, 42.7]], "k": "air", "o": -0.6, "n": "Sofia raid, night of 15–16 March 1944"},
           {"p": [[15.62, 41.55], [23.32, 42.7]], "k": "air", "o": 0.6, "n": "Sofia raid, night of 29–30 March 1944"},
           {"p": [[15.62, 41.55], [8.83, 45.82]], "k": "air", "n": "Varese raid, night of 1–2 April 1944"},
           {"p": [[15.62, 41.55], [19.07, 47.45]], "k": "air", "o": -0.6, "n": "Budapest raid, night of 3–4 April 1944"},
           {"p": [[15.62, 41.55], [10.31, 43.55]], "k": "air", "n": "Leghorn raid, night of 14–15 April 1944"},
           {"p": [[15.62, 41.55], [19.07, 47.45]], "k": "air", "o": 0.6, "n": "Budapest raid, night of 16–17 April 1944"},
           {"p": [[15.62, 41.55], [8.61, 44.91]], "k": "air", "n": "The last flight, 1 May 1944"}],
  "stops": [
   {"c": [-1.5, 52.5], "n": "", "t": "Britain", "d": "1943", "x": "further training; the places are not recorded.", "off": [0, 0]},
   {"c": [15.62, 41.55], "n": "1", "t": "Tortorella, near Foggia", "d": "Feb 1944", "x": "joins the Wellingtons of No. 70 Squadron RAF. Every raid below starts and ends here.", "off": [12, 18]},
   {"c": [23.32, 42.7], "n": "2", "t": "Sofia, Bulgaria", "d": "15–16 and 29–30 Mar 1944", "x": "his first raid, as second pilot to Flight Lieutenant H. C. Bownas, on the railway yards; then back with his own crew in Wellington \u201cE\u201d, whose incendiaries fell on the town and the yards.", "off": [16, 16]},
   {"c": [9.22, 45.48], "n": "", "t": "Milan", "d": "28–29 Mar 1944", "x": "sets out for the Lambrate railway yards but turns back when the port engine keeps cutting out; the bombs are dropped safe in the sea.", "off": [0, 0], "nomap": True},
   {"c": [8.83, 45.82], "n": "3", "t": "Varese", "d": "1–2 Apr 1944", "x": "captains Wellington \u201cD\u201d on a raid on a factory, with the crew he would die with.", "off": [-18, -14]},
   {"c": [19.07, 47.45], "n": "4", "t": "Budapest, Hungary", "d": "3–4 and 16–17 Apr 1944", "x": "the squadron's first raid on Hungary, on the Manfred Weiss works on Csepel Island (\u201ctwo bursts seen\u201d); two weeks later the railway yards, where the crew saw four very large fires.", "off": [-16, -14]},
   {"c": [10.31, 43.55], "n": "5", "t": "Leghorn (Livorno)", "d": "14–15 Apr 1944", "x": "bombs the docks from 8,500 feet.", "off": [-18, 14]},
   {"c": [8.61, 44.91], "n": "6", "t": "Alessandria", "d": "1 May 1944", "x": "Wellington HE343, one of twelve sent against the railway yards, is shot down. He is 21.", "off": [-20, 14], "end": True},
   {"c": [14.51, 35.9], "n": "", "t": "Malta", "d": "", "x": "his name is on the Malta Memorial; he has no known grave.", "off": [0, 0]}],
  "ctx": "By spring 1944 the Allies held the south of Italy. The front ran across the peninsula on the Gustav Line at Cassino, with a second front at Anzio. From the airfields round Foggia, RAF Wellingtons bombed by night the railways of northern Italy, to cut the German armies' supplies, and the rail centres further east: Sofia, capital of Germany's ally Bulgaria, and Budapest, after Germany occupied Hungary on 19 March 1944 to keep it in the war. Ten days after HE343 was lost the Allies attacked at Cassino; Rome fell on 4 June. In the east the front ran from the Baltic to the Black Sea, and by April the Red Army had reached Romania."},
}
for _e in EUROPE.values():
    _e["borders"] = json.load(open(pathlib.Path(__file__).with_name(f"borders_{_e['borders']}.json"), encoding="utf-8"))["coordinates"]
    _e["borders"] += _e.pop("fixborders", [])
    _e["countries"] = json.load(open(pathlib.Path(__file__).with_name(f"countries_{_e['countries']}.json"), encoding="utf-8"))
def europe_html(jid):
    e = EUROPE.get(jid)
    if not e:
        return ""
    lis = "".join(f'<li{" class=nonum" if not s["n"] else ""}>' + (f'<span class="k">{s["n"]}</span>' if s["n"] else '<span class="k">·</span>')
                  + f'<span><b>{E(s["t"])}</b>{", " + E(s["d"]) if s["d"] else ""}: {E(s["x"])}</span></li>' for s in EUROPE[jid]["stops"])
    return (f'<button class="btn eu-go" type="button" data-eu="{jid}">Close up on Europe</button>'
            f'<ol class="itin" aria-label="In Europe">{lis}</ol><p class="ctx"><b>The war around them.</b> {E(e["ctx"])}</p>')
def vessel_plate(jid):
    v = VESSELS.get(jid, [])
    eu = europe_html(jid)
    if not v:
        return f'<div class="plate">{eu}<p class="none">{E(NO_VESSEL.get(jid, ""))}</p></div>'
    figs = "".join(frame(src, name, f"<b>{E(name)}.</b> {E(cr)}.", "fit") for src, name, cr in v)
    return f'<div class="plate">{eu}<div class="pics">{figs}</div></div>'
jr_css = """
.jr{max-width:1260px;margin:30px auto 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,340px);gap:22px;align-items:start}
.map{position:relative;background:#E4D6BA;border-radius:3.2% / 5%;overflow:hidden;box-shadow:0 0 0 1px #A88A60,0 18px 44px rgba(67,49,31,.25)}
.map svg{display:block;width:100%;height:auto}
.map .sphere{fill:#C3D0CB}
.map .grat{fill:none;stroke:#A9B9B3;stroke-width:.5}
.map .land{fill:#F1E7D1;stroke:#9C8460;stroke-width:.6}
.map.eu .grat{opacity:.5}
.map .lane{fill:none;stroke:#8A6A3A;stroke-width:22;stroke-linecap:round;stroke-linejoin:round;opacity:.1}
.map .lane.hi{opacity:.18}
.map text{paint-order:stroke;stroke:#F6EEDC;stroke-linejoin:round}
.map .lanelabel text{font:italic 17px "IM Fell English",Georgia,serif;fill:var(--title);stroke-width:4px}
.map .lanelabel text.sub{font:13px "Alegreya Sans",system-ui,sans-serif;fill:#6B5539}
.map .route{fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;opacity:.9;transition:opacity .4s}
.map .route.unknown{stroke-dasharray:3 4}
.map .route.air{stroke-dasharray:1 3.5;stroke-width:2.4}
.map .on .route{opacity:1;stroke-width:2.6}
.map .ghost .route{opacity:.2}
.map .ghost .stop{display:none}
.map .stop{opacity:0;transition:opacity .4s}
.map .on .stop{opacity:1}
.map .stop circle{stroke:#F6EEDC;stroke-width:1.5}
.map .stop text{font:italic 12.5px "IM Fell English",Georgia,serif;fill:var(--title);stroke-width:3px}
.map .world,.map .euro{transition:opacity .5s}
.map.eu .world{opacity:0;pointer-events:none}
.map .euro{opacity:0;pointer-events:none}
.map.eu .euro.show{opacity:1}
.map .euro .front{fill:none;stroke:#B4362A;stroke-width:3;stroke-linejoin:round;stroke-dasharray:7 3 2 3;opacity:.95}
.map .euro .front.area{fill:rgba(180,54,42,.14)}
.map .euro .front.late{stroke:#D9772E;stroke-width:2.2;stroke-dasharray:3 3;opacity:.95}
.map .euro .ctry{stroke:none;opacity:.92}
.map .pan{overflow-x:auto;overflow-y:hidden;scrollbar-width:none}
.map .pan::-webkit-scrollbar{display:none}
.map .panhint{display:none;position:absolute;left:10px;bottom:8px;margin:0;font:13px var(--sans);color:var(--dim);background:rgba(246,238,220,.9);padding:2px 8px;border-radius:999px;pointer-events:none}
.legend .sw{display:inline-block;width:14px;height:11px;border-radius:2px;vertical-align:-1px;margin-right:5px;box-shadow:inset 0 0 0 1px rgba(67,49,31,.25)}
.legend .row{flex-basis:100%;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center}
.map .euro .border{fill:none;stroke:#7A6143;stroke-width:1;stroke-dasharray:5 2.5 1.2 2.5;opacity:.75}
.map .euro .ftext{font:italic 15px "IM Fell English",Georgia,serif;fill:#9C2E22;stroke-width:4px}
.map .euro .ftext.sub{font:12.5px "Alegreya Sans",system-ui,sans-serif;fill:#6B5539}
.map .euro .area-t{font:italic 17px "IM Fell English",Georgia,serif;fill:#5E4A33;stroke-width:3px;opacity:.9;font-size:15px}
.map .euro .leg{fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.map .euro .leg.unknown{stroke-dasharray:4 5}
.map .euro .leg.air{stroke-dasharray:1 4.5;stroke-width:3}
.map .euro .pt{stroke:#F6EEDC;stroke-width:1}
.map .euro .lead{stroke:#6B5539;stroke-width:.8;opacity:.7}
.map .euro .badge circle{stroke:#F6EEDC;stroke-width:1.5}
.map .euro .badge text{font:600 11.5px "Alegreya Sans",system-ui,sans-serif;fill:#FFF8EC;stroke:none}
.map .euro .name{font:italic 13.5px "IM Fell English",Georgia,serif;fill:var(--title);stroke-width:3.5px}
.map .euro .cross{stroke:#9C2E22;stroke-width:2.6;stroke-linecap:round}
.map .ttl{position:absolute;left:14px;top:10px;margin:0;font:italic 18px/1.2 var(--fell);color:var(--title);text-shadow:0 0 6px #F6EEDC,0 0 2px #F6EEDC;opacity:0;transition:opacity .5s;pointer-events:none;max-width:60%}
.map.eu .ttl{opacity:1}
.map .ttl small{display:block;font:13px/1.35 var(--sans);color:var(--dim);margin-top:3px}
.map .zc{position:absolute;right:10px;top:10px;display:flex;gap:6px}
.map .zc[hidden]{display:none}
.map .zc .btn{background:rgba(246,238,220,.92);font-size:13.5px;padding:4px 11px}
.map .zc .btn[aria-pressed="true"]{background:var(--amber-2);border-color:var(--amber-2);color:#FFF8EC}
.map .msg{position:absolute;inset:0;display:grid;place-items:center;color:var(--faint);font:italic 18px var(--fell)}
.list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.list li{border-radius:8px}
.list button:not(.btn):not(.zoom){all:unset;box-sizing:border-box;display:block;width:100%;cursor:pointer;padding:12px 14px;border-radius:8px;background:var(--panel);box-shadow:inset 0 0 0 1px #C9B48C;border-left:4px solid var(--c)}
.list button:not(.btn):not(.zoom):hover{background:var(--panel-2)}
.list li:has(> button[aria-pressed="true"]){background:var(--panel-2);box-shadow:inset 0 0 0 1px var(--c)}
.list li:has(> button[aria-pressed="true"]) > button{background:none;box-shadow:none;border-radius:8px 8px 0 0}
.list .plate{display:none;padding:2px 14px 14px;border-left:4px solid var(--c);border-radius:0 0 0 8px}
.list li:has(> button[aria-pressed="true"]) .plate{display:block}
.list .pics{display:grid;gap:12px}
.list .plate figcaption{font-size:14px;line-height:1.4}
.list .plate figcaption b{display:inline;font:inherit;font-style:normal}
.list .eu-go{margin:0 0 10px}
.list .itin{list-style:none;margin:0 0 12px;padding:0;display:flex;flex-direction:column;gap:5px;font:14.5px/1.4 var(--sans);color:var(--dim)}
.list .itin li{display:grid;grid-template-columns:24px minmax(0,1fr);gap:0 6px;border-radius:0}
.list .itin .k{align-self:start;display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--c);color:#FFF8EC;font:600 11px/1 var(--sans);margin-top:1px}
.list .itin .nonum .k{background:none;color:var(--dim);font-size:16px}
.list .itin b{display:inline;font:inherit;color:var(--title)}
.list .ctx{margin:0 0 12px;font:15px/1.5 var(--fell);color:var(--title);padding:10px 12px;background:rgba(200,85,61,.1);border-left:2px solid #B4472F}
.list .ctx b{display:inline;font:inherit;font-style:italic;color:#9C3B26}
.jr > div{min-width:0}
.jr > div:first-child{position:sticky;top:12px}
@media (max-width:900px){ .jr > div:first-child{position:static} }
.list .plate .none{margin:0;font:italic 15px/1.4 var(--fell);color:var(--faint)}
.list .lane-n{display:block;margin-top:10px;padding-top:8px;border-top:1px solid var(--line);font:15px/1.45 var(--sans);color:var(--amber-2)}
.list .y{font:italic 16px var(--fell);color:var(--dim)}
.list button b{display:block;font:400 20px/1.25 var(--fell)}
.list .s{font-size:14px;color:var(--dim)}
.list button p{display:none;margin:8px 0 0;font:16.5px/1.5 var(--fell);color:var(--title)}
.list [aria-pressed="true"] p{display:block}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:10px;font-size:14px;color:var(--dim)}
.legend svg{vertical-align:middle;margin-right:6px}
@media (max-width:900px){ .jr{grid-template-columns:1fr} }
@media (max-width:700px){ .map.eu .pan svg{width:1000px;max-width:none} .map.eu .panhint{display:block} }
@media (max-width:600px){ .map .ttl{font-size:14px} .map .ttl small{display:none} .map .zc .btn{font-size:12.5px;padding:3px 9px} }
"""
def ship(j): return "<span class=\"s\">" + E(j["ship"]) + "</span>" if j["ship"] else ""
def build_journeys():
    def note(j):
        n = lane_note(j["id"])
        return f'<span class="lane-n">{E(n)}</span>' if n else ""
    items = "".join(f'<li style="--c:{j["c"]}"><button type="button" data-j="{j["id"]}" aria-pressed="false"><span class="y">{E(j["y"])}</span><b>{E(j["who"])}</b>'
                    f'{ship(j)}<p>{E(j["t"])}{note(j)}</p></button>{vessel_plate(j["id"])}</li>' for j in JOURNEYS)
    body = f"""<div class="jr">
  <div><div class="map" id="map"><div class="msg" id="msg">Loading the map…</div><p class="ttl" id="ttl"></p>
      <div class="zc" id="zc" hidden><button class="btn" type="button" data-v="world" aria-pressed="true">World</button><button class="btn" type="button" data-v="eu" aria-pressed="false">Europe</button></div></div>
    <div class="legend" aria-hidden="true"><span><svg width="34" height="14"><line x1="7" y1="7" x2="27" y2="7" stroke="#8A6A3A" stroke-opacity=".18" stroke-width="14" stroke-linecap="round"/><line x1="2" y1="5" x2="32" y2="5" stroke="#B0533A" stroke-width="1.6"/><line x1="2" y1="9" x2="32" y2="9" stroke="#3D6A8E" stroke-width="1.6"/></svg>a route shared by several voyages, one strand each</span>
      <span><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="#6B5539" stroke-width="2.4"/></svg>by sea or land</span>
      <span><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="#6B5539" stroke-width="2.4" stroke-dasharray="3 4"/></svg>route not recorded</span>
      <span><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="#6B5539" stroke-width="2.4" stroke-dasharray="1 3"/></svg>by air</span>
      <span><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="#B4362A" stroke-width="3" stroke-dasharray="7 3 2 3"/></svg>front line</span>
      <span><svg width="34" height="6"><line x1="0" y1="3" x2="34" y2="3" stroke="#8A7050" stroke-width="1.4" stroke-dasharray="5 2.5 1.2 2.5"/></svg>country border at the time (close-ups)</span>
      <span class="row">In the close-ups: <span><i class="sw" style="background:#B3C99A"></i>Allies</span><span><i class="sw" style="background:#D5E1C4"></i>held by the Allies</span><span><i class="sw" style="background:#CC8268"></i>Germany</span><span><i class="sw" style="background:#E3AE97"></i>Germany's allies</span><span><i class="sw" style="background:#F3E0D6"></i>occupied by Germany</span><span><i class="sw" style="background:#DDD7C9"></i>neutral</span></span></div>
    <p class="note">Routes follow the usual ports of the time; they are drawn to show the shape of each journey, not the exact track of the ship. Front lines are approximate. Close-up borders: <a href="https://github.com/aourednik/historical-basemaps">historical-basemaps</a>, André Ourednik (GPL-3.0).</p></div>
  <ol class="list" aria-label="Journeys">{items}<li style="--c:var(--rule)"><button type="button" data-j="all" aria-pressed="true"><b>All journeys</b><span class="s">Show every route at once</span></button></li></ol>
</div>"""
    scripts = ('<script src="https://cdn.jsdelivr.net/npm/d3-array@3.2.4/dist/d3-array.min.js"></script>'
               '<script src="https://cdn.jsdelivr.net/npm/d3-geo@3.1.1/dist/d3-geo.min.js"></script>'
               '<script src="https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/dist/topojson-client.min.js"></script>')
    js = ("const J=" + json.dumps(JOURNEYS, ensure_ascii=False) + ";\nconst LANES=" + json.dumps(LANES, ensure_ascii=False)
          + ";\nconst EU=" + json.dumps(EUROPE, ensure_ascii=False) + JOURNEYS_JS)
    write("journeys", page("journeys", "Journeys", head("Across the world to Clara Street", "Journeys",
          "The voyages that brought the family here, and the wars that took the men away. Pick a journey to follow it."), body, jr_css, js, scripts))
JOURNEYS_JS = r""";
const W=960,H=520, NS='http://www.w3.org/2000/svg', RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const proj=d3.geoNaturalEarth1(), path=d3.geoPath(proj);
// the two views: the world, and a close-up for each war journey
function stateFor(rot,fit){ proj.rotate(rot); fit?proj.fitExtent([[24,24],[W-24,H-24]],fit):proj.fitExtent([[6,6],[W-6,H-6]],{type:'Sphere'}); return {r:proj.rotate().slice(0,2),s:proj.scale(),t:proj.translate()}; }
const WORLD=stateFor([-75,0]);
const ZOOM={}; for(const k in EU){ const b=EU[k].box; ZOOM[k]=stateFor(EU[k].rot,{type:'MultiPoint',coordinates:[b[0],[b[1][0],b[0][1]],b[1],[b[0][0],b[1][1]]]}); }
function setState(s){ proj.rotate(s.r).scale(s.s).translate(s.t); }
setState(WORLD);
const el=(n,a={},p)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e;};
let view='world';
const draws=[]; const redraw=()=>draws.forEach(f=>f());
// a route as a projected line; off moves it sideways by off strands (3.4 px each), so voyages on one lane run side by side
function strand(c,off){
  const pts=[];
  for(let i=0;i<c.length-1;i++){ const ip=d3.geoInterpolate(c[i],c[i+1]), n=Math.max(2,Math.ceil(d3.geoDistance(c[i],c[i+1])*90/Math.PI));
    for(let k=i?1:0;k<=n;k++) pts.push(proj(ip(k/n))); }
  const S=3.4*(off||0);
  const out=S?pts.map((p,i)=>{ const a=pts[Math.max(0,i-1)], b=pts[Math.min(pts.length-1,i+1)], dx=b[0]-a[0], dy=b[1]-a[1], L=Math.hypot(dx,dy)||1; return [p[0]-dy/L*S,p[1]+dx/L*S]; }):pts;
  return 'M'+out.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join('L');
}
const pathOf=(e,f)=>{ draws.push(()=>e.setAttribute('d',f())); };
const at=(c,f)=>{ draws.push(()=>{ const [x,y]=proj(c); f(x,y); }); };
const svg=el('svg',{viewBox:`0 0 ${W} ${H}`,role:'img','aria-label':'Map of the family journeys'});
pathOf(el('path',{class:'sphere'},svg),()=>path({type:'Sphere'}));
pathOf(el('path',{class:'grat'},svg),()=>path(d3.geoGraticule10()));
const landP=el('path',{class:'land'},svg); let landGeo=null, land50=null; // Antarctica is left out of the turned globe: rotated far from the pole its ring is read inside out and floods the map
const noAnt=fc=>({type:'Feature',geometry:{type:'MultiPolygon',coordinates:(fc.features||[fc]).flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).filter(p=>Math.max(...p[0].map(c=>c[1]))>-60)}});
let flying=false, landNA=null; pathOf(landP,()=>!landGeo?'':path(view==='eu'||flying?((!flying&&land50)||landNA):landGeo));
const worldG=el('g',{class:'world'},svg), laneG=el('g',{},worldG), routesG=el('g',{},worldG), labelG=el('g',{class:'lanelabel'},worldG), euroG=el('g',{},svg);
const lanes={};
LANES.forEach(L=>{ const p=el('path',{class:'lane'},laneG); lanes[L.id]=p; pathOf(p,()=>strand(L.p,0));
  const t=el('text',{'text-anchor':L.anchor},labelG); t.textContent=L.name;
  const s=el('text',{'text-anchor':L.anchor,class:'sub'},labelG); s.textContent=L.sub;
  at(L.label,(x,y)=>{ t.setAttribute('x',x); t.setAttribute('y',y); s.setAttribute('x',x); s.setAttribute('y',y+17); }); });
const groups={};
J.forEach(j=>{ const g=el('g',{'data-j':j.id},routesG); groups[j.id]=g;
  j.legs.forEach(l=>{ const p=el('path',{class:'route '+l.k,stroke:j.c},g); pathOf(p,()=>strand(l.p,l.o)); if(l.n){const t=el('title',{},p);t.textContent=l.n;} });
  j.stops.forEach(([c,label],k)=>{ const s=el('g',{class:'stop'},g);
    const ci=el('circle',{r:k===0||k===j.stops.length-1?4.5:3.2,fill:j.c},s), t=el('text',{},s); t.textContent=label;
    at(c,(x,y)=>{ ci.setAttribute('cx',x); ci.setAttribute('cy',y); const right=x<W-150; t.setAttribute('x',x+(right?8:-8)); t.setAttribute('y',y+4); t.setAttribute('text-anchor',right?'start':'end'); }); });
});
// the close-ups: front lines, areas, the legs in Europe and numbered places
const euro={};
const GC={A:'#B3C99A',a:'#D5E1C4',X:'#CC8268',x:'#E3AE97',o:'#F3E0D6',n:'#DDD7C9'};
const rewind=poly=>d3.geoArea({type:'Polygon',coordinates:poly})>2*Math.PI?poly.map(r=>r.slice().reverse()):poly;
for(const k in EU){ const e=EU[k], c=J.find(j=>j.id===k).c, g=el('g',{class:'euro'},euroG); euro[k]=g;
  // countries coloured by side, cut to the coastline; drawn only when this close-up is open
  const heavy=f=>draws.push(()=>{ if(flying||view!=='eu'||sel!==k) return; f(); });
  const defs=el('defs',{},g), lc=el('clipPath',{id:'lc-'+k},defs), lcp=el('path',{},lc); heavy(()=>lcp.setAttribute('d',landGeo?path(land50||landNA):''));
  const cg=el('g',{'clip-path':`url(#lc-${k})`},g), byName={};
  e.countries.forEach(c=>{ const geo={type:'MultiPolygon',coordinates:c.c.map(rewind)}; byName[c.n]=byName[c.n]?{type:'MultiPolygon',coordinates:byName[c.n].coordinates.concat(geo.coordinates)}:geo; const p=el('path',{class:'ctry',fill:GC[c.g]},cg); heavy(()=>p.setAttribute('d',path(geo))); });
  (e.zones||[]).forEach((z,i)=>{ const geo={type:'MultiPolygon',coordinates:z.p.map(r=>rewind([r]))}, p=el('path',{class:'ctry',fill:GC[z.g]},cg); heavy(()=>p.setAttribute('d',path(geo)));
    if(z.seam){ const sm=el('path',{fill:'none',stroke:z.seam.c,'stroke-width':2.5,'stroke-linejoin':'round'},cg); heavy(()=>sm.setAttribute('d',path({type:'LineString',coordinates:z.seam.p}))); }
    if(!z.clip) return; const cp=el('clipPath',{id:`zc-${k}-${i}`},defs), cpp=el('path',{},cp); p.setAttribute('clip-path',`url(#zc-${k}-${i})`); heavy(()=>cpp.setAttribute('d',path(byName[z.clip]))); });
  pathOf(el('path',{class:'border'},g),()=>path({type:'MultiLineString',coordinates:e.borders}));
  e.areas.forEach(([name,p])=>{ const t=el('text',{class:'area-t','text-anchor':'middle'},g); t.textContent=name; at(p,(x,y)=>{t.setAttribute('x',x);t.setAttribute('y',y);}); });
  e.fronts.forEach(f=>{ const closed=f.p.length>2&&f.p[0][0]===f.p[f.p.length-1][0]&&f.p[0][1]===f.p[f.p.length-1][1];
    const p=el('path',{class:'front'+(closed?' area':'')+(f.k?' '+f.k:'')},g); pathOf(p,()=>strand(f.p,0)+(closed?'Z':''));
    const t=el('text',{class:'ftext','text-anchor':f.anchor},g); t.textContent=f.label; const s=el('text',{class:'ftext sub','text-anchor':f.anchor},g); s.textContent=f.sub;
    at(f.lp,(x,y)=>{ t.setAttribute('x',x); t.setAttribute('y',y); s.setAttribute('x',x); s.setAttribute('y',y+15); }); });
  e.legs.forEach(l=>{ const p=el('path',{class:'leg '+l.k,stroke:c},g); pathOf(p,()=>strand(l.p,l.o)); if(l.n){const t=el('title',{},p);t.textContent=l.n;} });
  e.stops.forEach(s=>{ if(s.nomap) return; const dot=el('circle',{class:'pt',r:3,fill:c},g), ln=el('line',{class:'lead'},g), b=el('g',{class:'badge'},g);
    const bc=el('circle',{r:s.n?(s.n.length>1?10:8.5):4.5,fill:s.n?c:'#2B1D11'},b), bt=el('text',{'text-anchor':'middle'},b); bt.textContent=s.n;
    const nm=el('text',{class:'name'},g); nm.textContent=s.t; if(s.n==='12'){ nm.textContent=''; }
    let cr=null; if(s.end){ cr=el('path',{class:'cross'},g); }
    at(s.c,(x,y)=>{ const [dx,dy]=s.off, bx=x+dx, by=y+dy; dot.setAttribute('cx',x); dot.setAttribute('cy',y);
      ln.setAttribute('x1',x); ln.setAttribute('y1',y); ln.setAttribute('x2',bx); ln.setAttribute('y2',by); ln.style.display=(dx||dy)?'':'none';
      bc.setAttribute('cx',bx); bc.setAttribute('cy',by); bt.setAttribute('x',bx); bt.setAttribute('y',by+4);
      const right=dx>=0; nm.setAttribute('x',bx+(right?13:-13)); nm.setAttribute('y',by+4.5); nm.setAttribute('text-anchor',right?'start':'end');
      if(cr) cr.setAttribute('d',`M${x-6},${y-6}L${x+6},${y+6}M${x+6},${y-6}L${x-6},${y+6}`); }); });
}
const map=document.getElementById('map'), pan=document.createElement('div'); pan.className='pan'; pan.appendChild(svg); map.appendChild(pan);
const hint=document.createElement('p'); hint.className='panhint'; hint.textContent='Drag sideways to see more'; map.appendChild(hint); redraw();
// on a phone the close-up is drawn wider than the screen: centre it on the places of the journey
const centrePan=()=>{ if(view!=='eu'||!EU[sel]||svg.clientWidth<=pan.clientWidth+2) return; const [fx]=proj(EU[sel].focus); pan.scrollLeft=fx*svg.clientWidth/W-pan.clientWidth/2; };
const ttl=document.getElementById('ttl'), zc=document.getElementById('zc'), zbs=[...zc.querySelectorAll('button')];
fetch('https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/land-110m.json').then(r=>r.json()).then(w=>{
  landGeo=topojson.feature(w,w.objects.land); landNA=noAnt(landGeo); redraw(); document.getElementById('msg').remove();
}).catch(()=>{ document.getElementById('msg').textContent='The coastlines could not be loaded; the routes are still shown.'; });
// finer coastlines for the close-ups, loaded the first time one is opened
let fine=null; const getFine=()=>fine||(fine=fetch('https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/land-50m.json').then(r=>r.json()).then(w=>{ land50=noAnt(topojson.feature(w,w.objects.land)); }).catch(()=>{}));
let cur=WORLD, anim=0, sel='all', timer=null;
function fly(to,done){ flying=false;
  const from={r:proj.rotate().slice(0,2),s:proj.scale(),t:proj.translate()}; cancelAnimationFrame(anim);
  if(RM){ setState(to); cur=to; redraw(); done&&done(); return; }
  flying=true;
  const t0=performance.now(), D=1700, e=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  const step=now=>{ const k=e(Math.min(1,(now-t0)/D));
    setState({r:[from.r[0]+(to.r[0]-from.r[0])*k, from.r[1]+(to.r[1]-from.r[1])*k], s:from.s*Math.pow(to.s/from.s,k), t:[from.t[0]+(to.t[0]-from.t[0])*k, from.t[1]+(to.t[1]-from.t[1])*k]});
    if(k<1){ redraw(); anim=requestAnimationFrame(step); } else { flying=false; cur=to; redraw(); done&&done(); } };
  anim=requestAnimationFrame(step);
}
function drawIn(paths){ if(RM) return; paths.forEach(p=>{ if(p.classList.contains('unknown')||p.classList.contains('air')) return; const L=p.getTotalLength();
  p.style.transition='none'; p.style.strokeDasharray=L; p.style.strokeDashoffset=L; p.getBoundingClientRect();
  p.style.transition='stroke-dashoffset 2.2s ease'; p.style.strokeDashoffset=0; setTimeout(()=>{p.style.strokeDasharray='';p.style.transition='';},2300); }); }
function setView(v){
  view=v; zbs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.v===v)));
  Object.values(euro).forEach(g=>g.classList.remove('show'));
  if(v==='eu' && EU[sel]){ map.classList.add('eu'); ttl.textContent=EU[sel].title; const sm=document.createElement('small'); sm.textContent=EU[sel].bnote; ttl.appendChild(sm); getFine().then(redraw);
    fly(ZOOM[sel],()=>{ redraw(); centrePan(); euro[sel].classList.add('show'); drawIn([...euro[sel].querySelectorAll('.leg')]); }); }
  else { map.classList.remove('eu'); fly(WORLD); }
}
const bs=[...document.querySelectorAll('.list button[data-j]')];
function pick(id){
  sel=id; clearTimeout(timer);
  bs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.j===id)));
  zc.hidden=!EU[id];
  if(view==='eu'){ map.classList.remove('eu'); Object.values(euro).forEach(g=>g.classList.remove('show')); view='world'; zbs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.v==='world'))); cancelAnimationFrame(anim); setState(WORLD); cur=WORLD; redraw(); }
  // the other journeys stay on the map, faint, so a shared route shows as shared
  LANES.forEach(L=>lanes[L.id].classList.toggle('hi',L.who.includes(id)));
  Object.entries(groups).forEach(([k,g])=>{ const on=id==='all'||k===id; g.classList.toggle('on',on && id!=='all'); g.classList.toggle('ghost',!on);
    if(on && id!=='all') drawIn([...g.querySelectorAll('.route')]); });
  if(groups[id]) routesG.appendChild(groups[id]);
  // a war journey: once the route has drawn, close in on Europe
  if(EU[id]) timer=setTimeout(()=>{ if(sel===id && view==='world') setView('eu'); }, RM?600:2900);
}
bs.forEach(b=>b.addEventListener('click',()=>pick(b.dataset.j)));
zbs.forEach(b=>b.addEventListener('click',()=>{ clearTimeout(timer); setView(b.dataset.v); }));
document.querySelectorAll('.eu-go').forEach(b=>b.addEventListener('click',()=>{ clearTimeout(timer); if(sel!==b.dataset.eu) pick(b.dataset.eu); clearTimeout(timer); setView('eu'); document.getElementById('map').scrollIntoView({block:'nearest',behavior:RM?'auto':'smooth'}); }));
pick('all');
"""

# ---------------------------------------------------------------- GALLERY
ROLLS = [
 ("Canungra", [("/film/reel/1908_laheys_mill_workers.jpg", "Workers at Lahey's Mill, Canungra, about 1908", f"{SLQ}, neg. 86245"),
               ("/film/reel/1913_canungra_dairy_hill.jpg", "Canungra from Dairy Hill, 1913", f"{SLQ}, neg. 195241"),
               (IMG+"photos/1915_ambulance_canungra.jpg", "Ambulance officers at Canungra, about 1915; a J. Lawton among them", f"{SLQ}, neg. 47017"),
               ("/film/reel/1918_canungra_mill.jpg", "Canungra Mill, about 1918", f"{SLQ}, neg. 12935")]),
 ("Corinda", [("/test2/corinda_station_c1885.jpg", "Corinda station, about 1885", SLQ), ("/test2/corinda_station_bridge_c1890.jpg", "Corinda station and the bridge, about 1890", SLQ),
              (IMG+"photos/1894_clewley_martindale_house.jpg", "“Clewley”, Corinda, 1894", SLQ), ("/film/reel/1916_corinda_mill_timber.jpg", "Brisbane Timbers mill, Corinda, about 1916", f"{SLQ}, neg. 90731"),
              (IMG+"photos/1925_backyard_shed_corinda.jpg", "Men working on a car in a backyard shed, Corinda, about 1925", SLQ), (IMG+"photos/1931_francis_lookout_panorama.jpg", "From Francis Lookout, Corinda, 1931", SLQ)]),
 ("Ships", [(IMG+"photos/ss_euripides.jpg", "The Euripides, Dorothy's ship in 1920", SLQ), (IMG+"photos/ss_themistocles_bulimba.jpg", "The Themistocles at Bulimba, Phyllis's ship in 1920", SLQ),
            (IMG+"photos/awm_h18784_argyllshire.jpg", "HMAT Argyllshire, John's troopship in 1916", "Australian War Memorial H18784"), (IMG+"photos/awm_h02219_beltana.jpg", "The Beltana, which brought John home in 1919", "Australian War Memorial H02219")]),
 ("War", [(IMG+"photos/awm_e02798_45th_battery_1918.jpg", "The 45th Battery in action, 31 July 1918", "Australian War Memorial E02798"), (IMG+"photos/iwm_cna2830_70sqn_wellington.jpg", "A No. 70 Squadron Wellington at Tortorella, 1944", "Imperial War Museum CNA 2830")]),
 ("Family", [(IMG+"photos/1931_james_thomas_lawton.jpg", "James Thomas Lawton, 1931", "Brisbane Courier"), (IMG+"photos/1937_ruth_lawton_jervis_bay.jpg", "Ruth Herbert Lawton on the Jervis Bay, 1937", "Telegraph"),
             (IMG+"photos/1918_thomas_lawton.jpg", "Thomas Lawton, 1918", "Queenslander Pictorial, SLQ"), (IMG+"photos/1941_john_lawton_jr.jpg", "John Lawton Jr", "National Archives of Australia")]),
 ("The house", [("/images/house_1999_CoreLogic.jpg", "The house, 24 August 1999", "CoreLogic")]),
]
gal_css = """
.roll{margin-top:34px}
.roll h2{display:flex;align-items:baseline;gap:12px}
.roll h2 span{font:15px var(--sans);color:var(--faint)}
.sheet{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:14px}
.sheet li{position:relative;min-width:0}
.sheet .n{position:absolute;top:6px;left:9px;z-index:2;font:12px/1 var(--sans);color:#E8C07A;letter-spacing:.08em;text-shadow:0 1px 2px #000}
.sheet .frame .g{aspect-ratio:4/3;border-radius:6% / 8%}
.sheet .frame img{height:100%;object-fit:cover}
.sheet figcaption{font-size:14.5px}
"""
def build_gallery():
    body, k = "", 0
    for name, items in ROLLS:
        lis = ""
        for s, t, cr in items:
            k += 1
            lis += f'<li><span class="n" aria-hidden="true">{k:02d}A</span>{frame(s, t, "<b>"+E(t)+".</b> "+E(cr)+".", "colour" if "1999" in s else "")}</li>'
        body += f'<section class="roll" aria-label="{E(name)}"><h2>{E(name)} <span>{len(items)} frames</span></h2><div class="strip"><ul class="sheet">{lis}</ul></div></section>'
    body = f'<div class="wrap">{body}</div>'
    write("gallery", page("gallery", "Gallery", head("Contact sheets", "Gallery",
          "Every photograph on the site, by roll. Open one to see it larger."), body, gal_css))

# ---------------------------------------------------------------- DOCUMENTS
DOCS = [
 ("land", "The land", [
   ("img", IMG+"docs/1823_oxley_field_book.jpg", "1823", "John Oxley's field book", "Queensland State Archives"),
   ("img", IMG+"docs/1851_gazette_boyland_leases.jpg", "1851", "Lease sale results, Boyland's Pocket", "NSW Government Gazette"),
   ("img", IMG+"docs/1862_courier_land_sale_lot28.jpg", "1862", "Crown land sale: lot 28 to A. M. Francis", "The Courier, via Trove"),
   ("img", IMG+"docs/1864_oxley_creek_saw_mills.jpg", "1864", "The Oxley Creek Saw Mills for sale", "Brisbane Courier, via Trove"),
   ("img", IMG+"docs/1904_valuation_appeal_martindale.jpg", "1904", "Sherwood Shire valuation appeals", "Telegraph, via Trove"),
   ("img", IMG+"docs/1909_martindale_estate_ad.jpg", "1909", "The Martindale Estate auction", "Telegraph, via Trove"),
   ("img", IMG+"docs/1909_land_sale_at_corinda.jpg", "1909", "Land sale at Corinda: the result", "Brisbane Courier, via Trove")]),
 ("titles", "Titles and council", [
   ("off", "", "1948", "Certificate of Title 475344, Vol 2419 Fol 84", "Title search; shows current owners"),
   ("off", "", "1950", "BCC Detail Plan 1511: “Piawola”", "Brisbane City Council; rights to be checked"),
   ("off", "", "1961", "Approval to convert the house into two flats", "Brisbane City Council records"),
   ("off", "", "2003", "Survey plan SP160849", "Current title records"),
   ("off", "", "2024", "Purchase documents", "Private")]),
 ("family", "The family", [
   ("img", IMG+"docs/1869_school_register_james_thomas.jpg", "1869", "School register: James Thomas Lawton, pupil no. 1", "Queensland State Archives"),
   ("img", IMG+"docs/1912_roll_lawtons_canungra.jpg", "1912", "Electoral roll: the Lawtons at Canungra", "Commonwealth electoral roll"),
   ("img", IMG+"docs/1919_nominated_immigrant_card.jpg", "1919", "Nominated immigrant card: Oliver and Phyllis Nicholas", "Queensland State Archives"),
   ("off", "", "1920", "Marriage register: John Lawton and Dorothy Mary Stainer", "Copy from Ancestry; not for publishing"),
   ("img", IMG+"docs/1926_roll_clara_st.jpg", "1926", "Electoral roll: “Clara st., Corinda”", "Commonwealth electoral roll"),
   ("off", "", "1938", "Marriage certificate: John Lawton and Phyllis Nicholas", "Queensland BDM certificate"),
   ("img", IMG+"docs/1939_roll_clara_st.jpg", "1939", "Electoral roll: John and Phyllis", "Commonwealth electoral roll")]),
 ("war", "The wars", [
   ("img", IMG+"docs/aif_nominal_roll_21080.jpg", "1916", "AIF nominal roll: John Lawton, No. 21080", "Australian War Memorial"),
   ("img", IMG+"docs/1944_orb_he343.jpg", "1944", "No. 70 Squadron record: Wellington HE343, 1 May 1944", "The National Archives (UK), AIR 27"),
   ("off", "", "1945", "Joe Rey's liberation questionnaire", "Kept offline while his family is traced")]),
]
docs_css = """
.dgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px 20px}
.dgrid .frame .g{aspect-ratio:4/3}
.dgrid .frame img{height:100%;object-fit:cover;object-position:50% 0}
.dgrid .y{display:block;font:italic 16px var(--fell);color:var(--amber-2);margin-top:8px}
.dgrid h3{font-size:19px;margin:2px 0}
.dgrid p{margin:0;font-size:14.5px;color:var(--dim)}
.toc{max-width:1260px;margin:26px auto 0;display:flex;flex-wrap:wrap;gap:8px}
@media (max-width:900px){ .dgrid{grid-template-columns:repeat(2,minmax(0,1fr))} }
@media (max-width:440px){ .dgrid{grid-template-columns:1fr} }
"""
def build_documents():
    toc = "".join(f'<a class="btn" href="#{k}">{E(n)}</a>' for k, n, _ in DOCS)
    body = f'<nav class="toc" aria-label="Groups">{toc}</nav>'
    for k, n, items in DOCS:
        cards = ""
        for kind, src, y, t, s in items:
            if kind == "img":
                w, h = size(src)
                fig = (f'<figure class="frame doc"><button class="zoom" type="button" data-src="{src}" data-cap="{E("<b>"+t+",</b> "+y+". "+s+".")}" aria-label="Open: {E(t)}">'
                       f'<span class="g"><img src="{src}" alt="{E(t)}" width="{w}" height="{h}" loading="lazy"></span></button></figure>')
            else:
                fig = f'<figure class="frame offline"><span class="g"><span>Kept offline</span></span></figure>'
            cards += f'<article>{fig}<span class="y">{E(y)}</span><h3>{E(t)}</h3><p>{E(s)}</p></article>'
        body += f'<section class="block" id="{k}" aria-labelledby="h-{k}"><h2 id="h-{k}">{E(n)}</h2><div class="dgrid">{cards}</div></section>'
    write("documents", page("documents", "Documents", head("The paper trail", "Documents",
          "The main records behind the story. The striped frames are documents that stay offline: private, current, or not ours to publish."), body, docs_css))

# ---------------------------------------------------------------- OPEN QUESTIONS
QS = [
 ("Who owned the block before Phyllis, and who built the house?", "The title before 1948, Vol 1528 Fol 79, from Titles Queensland.", "High"),
 ("When were the two half-blocks joined into one?", "Survey plan RP 63238.", "High"),
 ("When did the Lawtons first and last appear in Clara Street?", "Post Office Directories 1920–1949; Brisbane street directories.", "High"),
 ("Are there family photographs of the house?", "Descendants of Peter and Betty Lawton.", "High"),
 ("Was John Lawton killed at the Laheys' Corinda mill in 1943?", "His death certificate; coroner's and inquest files at Queensland State Archives.", "Medium"),
 ("The 1909 auction lithograph of the Martindale Estate", "John Oxley Library; Lindley, Lennon & Collins records.", "Medium"),
 ("Where exactly did Wellington HE343 come down?", "Cascina Aulara, Alessandria: the comune and local archives.", "Medium"),
 ("Is the Corley photograph of about 1970 really No. 37?", "Compare the roof with the 1961 and 1975 aerials.", "Medium"),
 ("How do the Yerongpan descendants want their ancestors' images used?", "The Yerongpan Aboriginal Dancers; State Library First Nations team.", "Medium"),
 ("Where does the name Piawola, or Pyawola, come from?", "Aboriginal house names in Australia; Lauterer's 1891 word lists.", "Low"),
 ("Who was “S. Lawton” in the 1908 mill photograph?", "The original print and caption at the State Library.", "Low"),
 ("Where did the name Clara Street come from?", "The subdivider of Subdivision A; council street-name records.", "Low"),
]
q_css = """
.qs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.qs li{background:var(--panel);border-radius:8px;padding:16px 18px;box-shadow:inset 0 0 0 1px #C9B48C;position:relative}
.qs b{display:block;font:400 21px/1.3 var(--fell);padding-right:80px}
.qs span.w{display:block;margin-top:6px;color:var(--dim);font-size:15.5px}
.qs .pr{position:absolute;top:14px;right:14px}
.qs .High{--c:var(--amber)}.qs .Medium{--c:var(--c-land)}.qs .Low{--c:var(--c-sale)}
@media (max-width:800px){ .qs{grid-template-columns:1fr} }
"""
def build_questions():
    lis = "".join(f'<li><b>{E(q)}</b><span class="w">Where to look: {E(w)}</span><span class="tag pr {p}">{p}</span></li>' for q, w, p in QS)
    body = f'<section class="block"><ol class="qs">{lis}</ol><p class="note" style="margin-top:16px">A selection of the open research leads. Readers who know the answer could write in: a contact form would go here.</p></section>'
    write("questions", page("questions", "Open questions", head("What we still don't know", "Open questions",
          "The gaps in the story, and where the answers might be found."), body, q_css))

if __name__ == "__main__":
    for b in (build_story, build_timeline, build_dial, build_land, build_maps, build_aerials, build_owners, build_people, build_journeys, build_gallery, build_documents, build_questions):
        b()
