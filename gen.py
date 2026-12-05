#!/usr/bin/env python3
"""Render the 4 Dec 2026 world-news sheet (cobalt/mustard geometry)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
COBALT = (18, 52, 150); COBALT_D = (10, 32, 96); MUSTARD = (232, 172, 32)
CREAM = (250, 246, 233); PAPER = (255, 253, 246); INK = (22, 24, 34)
GREY = (92, 96, 110); RED = (190, 38, 44); TEAL = (0, 128, 128)
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

# n, tag, headline, body, source/status
MAIN = [
 (2, "RUSSIA · NUCLEAR", "5 dead at Sarov weapons centre",
  "Powder charge self-detonated Thu night at conventional ammo site; disclosed Fri. Fire out, radiation normal, no public threat.",
  "Reuters · AP — OFFICIAL, not a nuclear accident"),
 (3, "UKRAINE · WAR", "Ukraine hits Sverdlov plant",
  "Strike overnight into Fri on Dzerzhinsk plant + 53rd GRAU Arsenal; governor: 2 industrial sites damaged by drones.",
  "Reuters · Ukraine General Staff — REPORTED"),
 (4, "GAZA · AID", "Displacement sites 'disaster zones'",
  "Winter Emergency Committee Fri urges move to higher ground. 22,500 tents flooded/damaged (Thu figure).",
  "Anadolu · ANTARA — REPORTED"),
 (5, "IRAN · HORMUZ", "IRGC: 3 tankers hit mines, burning",
  "Claim Fri: 2 north of Khasab, 1 near Musandam, overnight. No ship names/casualties; not independently verified.",
  "AP · Arab News — CLAIM"),
 (6, "RUSSIA · UK/FRANCE", "Call-transcript row escalates",
  "UK envoy Nigel Casey at Russian MFA Fri calls Burnham–Macron transcript fake; France summons senior Russian official.",
  "Reuters · AP — CONFIRMED"),
 (7, "UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
  "Released Fri, vs Reuters forecast +90,000. Jobless rate 4.1% → 4.0% as workforce shrank; Oct revised to +144,000.",
  "Reuters · BLS — OFFICIAL"),
 (8, "INDIA · RATES", "RBI hikes repo rate to 6.00%",
  "+50 bp from 5.50% Fri, MPC vote 5–1. Oct retail inflation 6.09%, above 6% ceiling; 'calibrated tightening' kept.",
  "RBI · Reuters — OFFICIAL"),
 (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
  "Fri snapshot ~$51,100, lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m on Thu.",
  "CoinDesk · Reuters — TODAY snapshot"),
 (10, "TECH · OPENAI", "OpenAI revenue flat ~$50bn/yr",
  "WSJ Fri: annualised revenue to end-Nov flat ~2 months, ~20% below Q4 internal target; Nvidia ~-4% early.",
  "WSJ · Investopedia — REPORTED"),
 (11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 → 23 years",
  "Seoul appeals court Fri, drone-to-North case tied to 2024 martial-law pretext. Kim Yong-hyun 23 yrs, Yeo In-hyung 10.",
  "Reuters · Yonhap — CONFIRMED"),
 (12, "NORTH KOREA · SUBMARINE", "Nuclear sub hull nearing completion",
  "S. Korean military intel disclosed Fri: first nuclear-powered sub, said 8,700t, exterior in final stage; reactor unclear.",
  "Reuters · Yonhap — REPORTED"),
 (13, "SAUDI ARABIA · HOUTHI", "Houthi cruise missile intercepted",
  "Saudi air defences downed missile toward Riyadh region Fri — second straight night. Thu debris injured 4.",
  "Al Jazeera · Gulf News/SPA — REPORTED"),
]

ALSO = [
 (14, "OECD raises world growth to 3.2% in 2026, 3.3% 2027–28 (Fri)", "OECD · Reuters"),
 (15, "EU anti-subsidy duties: China tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs", "Reuters · MLex"),
 (16, "Mercosur leaders meet Montevideo amid Milei–Lula tension, trade-row", "Reuters · CNA"),
 (17, "Abby Choi ex-husband + 2 ex-in-laws guilty in HK, life sentences", "AP · BBC"),
 (18, "Ethiopia parliament: amended constitution effective 8 Dec (amendment Thu)", "Abay Times · EBC"),
 (19, "France/UK lead Paris talks, ~40 states, on Russia 'shadow fleet'", "Reuters · Le Monde"),
 (20, "Estonia FM Tsahkna: would close Baltic to Russia if it attacks EU/NATO", "RND/Spiegel · DW"),
 (21, "Kyiv day of mourning Fri; city sometimes 700 MW of 1,600 MW needed", "Reuters · SRN"),
 (22, "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi", "SANA · MEE"),
 (23, "Trump: Putin not expected at Florida G20 14–15 Dec, Russia sends senior official", "AP · NY Post"),
 (24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m", "Reuters · AP"),
 (25, "Japan weighs ~¥70tn ($439bn) 5-yr defence budget vs ¥43tn plan; undecided", "Reuters · TU"),
 (26, "France to back EU Tesla assisted-driving authorisation, vote 15 Dec", "Reuters · CB"),
 (27, "6 EU public banks plan ≥€500m defence-infrastructure funds, maybe 2027", "Reuters · Euronext"),
 (28, "Tesla starts assisted-driving upgrade rollout to some China models Fri", "Reuters · CNC"),
 (29, "Kioxia files draft US listing; buyback up to 25% for ¥2.2tn", "Reuters · Morningstar"),
 (30, "AirAsia mandatory carbon surcharge RM2–RM15 intl from 15 Jan", "Reuters · AFP"),
 (31, "Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty +50.40", "HBL · TradeBrains"),
 (32, "Europe opens lower Fri: STOXX 600 -0.25% to 654.91 after 6 up sessions", "Reuters · Sharecast"),
 (33, "Brent ~$93, gold ~$3,735/oz Fri snapshot amid US–Iran tension", "Moneycontrol · HBL"),
 (34, "Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254", "BBC · F1i"),
 (35, "Real Madrid extend captain Fede Valverde to 30 June 2031", "Real Madrid · Reuters"),
 (36, "Andhra chase 204/5, beat Punjab 203/8, first Syed Mushtaq Ali final", "IANS · UniqueScores"),
 (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka", "Reuters · ESPNcricinfo"),
 (38, "Capt Amarinder Singh quits BJP, rejoins Congress after 5 years", "HBL · Devdiscourse"),
 (39, "Esther Wanja Muthoni back in Kenya with baby Fri; Saudi lashing verdict quashed 28 Nov", "People Daily · PS office"),
 (40, "M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Is., 10 km deep", "USGS · Earth Alerts"),
 (41, "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; final vs Andhra Sun", "Hollywoodbets · TWN"),
]

def card(d, x, y, w, h, item, dark=False):
    n, tag, head, body, src = item
    bg = COBALT if dark else PAPER
    fg = (255, 255, 255) if dark else INK
    body_fg = (225, 232, 255) if dark else (45, 48, 60)
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=bg, outline=(205, 198, 175), width=1)
    d.ellipse([x + 6, y + 6, x + 30, y + 30], fill=MUSTARD if dark else COBALT)
    fnum = font(FB, 13)
    tw = d.textlength(str(n), font=fnum)
    d.text((x + 18 - tw / 2, y + 10), str(n), font=fnum, fill=INK if dark else (255, 255, 255))
    d.text((x + 36, y + 7), tag, font=font(FB, 10), fill=MUSTARD if dark else RED)
    d.text((x + 36, y + 19), head, font=font(FB, 14.5), fill=fg)
    yy = y + 37
    for line in wrap(d, body, font(FR, 10.5), w - 16)[:3]:
        d.text((x + 8, yy), line, font=font(FR, 10.5), fill=body_fg); yy += 12
    d.text((x + 8, y + h - 14), src, font=font(FB, 9), fill=MUSTARD if dark else TEAL)

def pin(d, x, y, c=RED):
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=c, outline=(255, 255, 255), width=1)
    d.polygon([(x - 4, y + 3), (x + 4, y + 3), (x, y + 11)], fill=c)

def render(path="entry.png"):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # --- top row: mustard map (top-left), cobalt masthead (centre-top), mustard strip (top-right)
    d.rectangle([0, 0, 248, 88], fill=MUSTARD)
    # dotted world map blobs
    blobs = [(28,26,86,52),(70,54,104,80),(118,20,168,44),(150,46,182,76),(188,24,236,50),(196,54,228,78)]
    for (a,b,c,e) in blobs:
        for gx in range(a, c, 7):
            for gy in range(b, e, 7):
                if (gx * gy) % 11 < 8:
                    d.ellipse([gx, gy, gx+3, gy+3], fill=(120, 86, 8))
    for (px, py) in [(205,34),(168,30),(140,38),(122,58),(88,40),(196,62)]:
        pin(d, px, py)
    d.text((8, 72), "PINS: PAPUA · SAROV · HORMUZ · KYIV · SEOUL · RIYADH", font=font(FB, 8), fill=INK)
    d.rectangle([248, 0, 760, 88], fill=COBALT)
    d.text((262, 6), "FRIDAY 4 DECEMBER 2026", font=font(FS, 31), fill=(255, 255, 255))
    d.text((264, 46), "WORLD NEWS IN ONE IMAGE — 41 STORIES, TWO SOURCES EACH", font=font(FB, 13), fill=MUSTARD)
    d.text((264, 66), "13 lead stories numbered 1–13 · also 14–41 at right · date-checked below", font=font(FR, 11), fill=(215, 225, 255))
    d.rectangle([760, 0, 1024, 88], fill=COBALT_D)
    d.text((772, 8), "DAY IN NUMBERS", font=font(FB, 11), fill=MUSTARD)
    d.text((772, 26), "64 dead Papua/Kendari · -6,000 US jobs", font=font(FB, 12.5), fill=(255, 255, 255))
    d.text((772, 45), "BTC ~$51,100 · RBI 6.00% · Brent ~$93", font=font(FB, 12.5), fill=(255, 255, 255))
    d.text((772, 64), "5 dead Sarov · Yoon 23 yrs · gold $3,735", font=font(FB, 12.5), fill=(255, 255, 255))
    # --- 12 lead cards 2-13, two columns
    cw, ch, gap, x0, y0 = 300, 88, 8, 8, 96
    for i, item in enumerate(MAIN):
        cx = x0 + (i % 2) * (cw + gap); cy = y0 + (i // 2) * (ch + gap)
        card(d, cx, cy, cw, ch, item, dark=(((i // 2) + (i % 2)) % 2 == 1) ^ (i < 2))
    # --- hero story 1, bottom-left, cobalt panel with scene
    hx, hy, hw, hh = 8, 660, 608, 140
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], 9, fill=COBALT_D)
    # scene: highland ridges + rooftops + smoke, right side of hero
    sx = hx + 392
    d.polygon([(sx, hy+118),(sx+70, hy+52),(sx+140, hy+118)], fill=(38, 84, 60))
    d.polygon([(sx+80, hy+118),(sx+160, hy+40),(sx+232, hy+118)], fill=(28, 66, 48))
    for i in range(6):
        rx = sx + 14 + i * 38
        d.rectangle([rx, hy+112, rx+26, hy+134], fill=(240, 220, 180))
        d.polygon([(rx-3, hy+112),(rx+29, hy+112),(rx+13, hy+98)], fill=(150, 60, 40))
    for i in range(4):
        d.ellipse([sx+40+i*46, hy+66-i*12, sx+72+i*46, hy+88-i*12], outline=(200,205,220), width=3)
    d.ellipse([hx+10, hy+10, hx+44, hy+44], fill=MUSTARD)
    d.text((hx+21, hy+16), "1", font=font(FB, 20), fill=INK)
    d.text((hx+52, hy+10), "INDONESIA · PAPUA — LEAD STORY", font=font(FB, 12), fill=MUSTARD)
    d.text((hx+52, hy+27), "62 dead in Papua, 2 in Kendari", font=font(FB, 24), fill=(255,255,255))
    hero = ("Police announced Friday: 64 dead in the unrest overall, 69 injured, 11,111 displaced; "
            "Wamena alone 39 dead. Main riots were 1–2 Dec — not all deaths occurred Friday.")
    yy = hy + 62
    for line in wrap(d, hero, font(FR, 13), 368):
        d.text((hx+14, yy), line, font=font(FR, 13), fill=(228, 234, 255)); yy += 17
    d.text((hx+14, hy+hh-20), "Reuters · AP — OFFICIAL", font=font(FB, 11), fill=MUSTARD)
    # --- mustard strip under hero: scoreboard
    sy = 806
    d.rectangle([8, sy, 616, sy+130], fill=COBALT)
    d.text((18, sy+8), "FRIDAY SCOREBOARD — MARKETS & SPORT", font=font(FB, 13), fill=MUSTARD)
    rows = ["Sensex 83,796.94 (+0.52%) · Nifty 25,698.90 · STOXX 600 654.91 (-0.25%)",
            "Brent ~$93 · Gold ~$3,735/oz · BTC ~$51,100 (tests $50k, low since Aug 2024)",
            "Abu Dhabi FP1: Verstappen 1:26.381, Leclerc +0.254, Hamilton +0.292",
            "Cricket: Andhra 204/5 bt Punjab 203/8 · Baroda 167/3 bt Vidarbha 162",
            "Valverde extends at Real Madrid to 2031 · KL Rahul India ODI vice-captain"]
    yy = sy + 30
    for r in rows:
        d.text((18, yy), "> " + r, font=font(FB, 12.5), fill=(255, 255, 255)); yy += 19
    # --- ALSO column, bright right
    ax, ay, aw = 624, 96, 392
    d.rounded_rectangle([ax, ay, ax+aw, 800], 8, fill=(255, 255, 255), outline=(205,198,175), width=1)
    d.rectangle([ax, ay, ax+aw, ay+26], fill=COBALT)
    d.text((ax+10, ay+5), "ALSO TODAY — 14 TO 41", font=font(FB, 14), fill=(255,255,255))
    yy = ay + 30
    for n, head, src in ALSO:
        d.ellipse([ax+6, yy, ax+24, yy+14], fill=MUSTARD)
        t = str(n); tw = d.textlength(t, font=font(FB, 9))
        d.text((ax+15-tw/2, yy+2), t, font=font(FB, 9), fill=INK)
        lines = wrap(d, head + " — " + src, font(FB, 10.5), aw-38)
        for j, line in enumerate(lines[:2]):
            d.text((ax+29, yy + j*11.5), line, font=font(FB, 10.5), fill=INK)
        yy += max(14, len(lines[:2]) * 11.5) + 1.1
    # --- DATE CHECK cobalt bottom-right
    dx, dy = 624, 806
    d.rounded_rectangle([dx, dy, dx+aw, 936], 8, fill=COBALT)
    d.text((dx+10, dy+7), "DATE CHECK — NOT FRIDAY 4 DEC NEWS", font=font(FB, 13), fill=MUSTARD)
    dc = ["Thu 3 Dec quarantine: González back in Venezuela · Carney",
          "2030 emissions miss · Kyiv mall attack kills 4 · Nepal 3,915",
          "missing declared dead · WMO El Niño · Kim Jong Un leaves",
          "China · Syrian officers killed in Saudi · Huang testimony ·",
          "1-tanker Hormuz claim (also 1 Dec) · Houthi debris injures 4 ·",
          "22,500 Gaza tents figure · UBS billionaires · Europa Clipper.",
          "Wed 2 Dec: Gaza child drowns · Thaksin freed. Above = Fri only."]
    yy = dy + 28
    for line in dc:
        d.text((dx+10, yy), line, font=font(FR, 10.5), fill=(235, 240, 255)); yy += 13.5
    # --- ticker bottom
    d.rectangle([0, 944, 1024, 1024], fill=MUSTARD)
    d.rectangle([0, 944, 118, 1024], fill=RED)
    d.text((12, 962), "FRI 4 DEC", font=font(FB, 17), fill=(255,255,255))
    d.text((12, 986), "2026", font=font(FB, 17), fill=(255,255,255))
    tick = ("PAPUA 64 DEAD +++ SAROV 5 DEAD, RADIATION NORMAL +++ HORMUZ 3 TANKERS CLAIMED MINED (UNVERIFIED) +++ "
            "US PAYROLLS -6,000 +++ RBI +50BP TO 6.00% +++ BITCOIN TESTS $50,000 +++ YOON 23 YEARS +++ "
            "OPENAI ~$50BN FLAT +++ SAUDI INTERCEPTS HOUTHI MISSILE +++ VERSTAPPEN FASTEST FP1")
    yy = 952
    for line in wrap(d, tick, font(FB, 15), 884):
        d.text((128, yy), line, font=font(FB, 15), fill=INK); yy += 21
    img.save(path, optimize=True)
    return path

if __name__ == "__main__":
    print(render())
