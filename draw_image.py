#!/usr/bin/env python3
"""Dense broadsheet: world news of Friday 4 December 2026, one 1024x1024 image."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 248, 240)
INK = (22, 22, 26)
RED = (178, 24, 24)
BLUE = (24, 58, 128)
GRAY = (96, 96, 104)
CARD = (255, 255, 252)
LINE = (190, 186, 172)
GOLD = (146, 104, 8)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def F(sz, bold=False, serif=False):
    if serif:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    else:
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def wrap(txt, font, width):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, txt, font, width, fill=INK, lh=None, max_lines=None):
    lh = lh or font.size + 3
    lines = wrap(txt, font, width)
    if max_lines: lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

# ---------- masthead ----------
d.text((W//2, 8), "THE WORLD IN ONE DAY", font=F(34, True, True), fill=INK, anchor="ma")
d.text((W//2, 48), "FRIDAY 4 DECEMBER 2026  ·  DAY 338 OF 365  ·  39 STORIES  ·  12 REGIONS", font=F(15, True), fill=GRAY, anchor="ma")
d.line([16, 72, W-16, 72], fill=INK, width=3)
d.line([16, 78, W-16, 78], fill=INK, width=1)

# ---------- red strip ----------
d.rectangle([16, 84, W-16, 118], fill=RED)
d.text((W//2, 92), "KYIV DAYLIGHT STRIKES · US JOBS SHOCK −6,000 · GONZÁLEZ COMES HOME", font=F(19, True), fill=(255, 255, 255), anchor="ma")

# ---------- flagships ----------
flags = [
    ("EASTERN EUROPE", "KYIV UNDER DAYLIGHT FIRE, 3RD DAY", "33",
     "killed in 3 days of strikes (UN HRMMU), 217 injured. Oasis mall hit: at least 4 dead, 31 wounded. Germany summons Russia's envoy, pledges IRIS-T missiles.",
     "WHY: daytime strikes on civilian Kyiv escalate as NATO meets and peace talks manoeuvre.",
     "BBC · UN HRMMU · AFP", "CONFIRMED"),
    ("NORTH AMERICA", "US JOBS SHOCK: PAYROLLS FALL", "−6,000",
     "November payrolls vs +90,000 expected. October revised to +144k; 78k of revisions. Jobless rate fell to 4.0% as the labour force shrank. Nasdaq opened −1.3%.",
     "WHY: inflation says hike, jobs say pause — the Fed's December call splits in public.",
     "BLS via Reuters", "OFFICIAL"),
    ("LATIN AMERICA", "GONZÁLEZ RETURNS TO VENEZUELA", "2+ yrs",
     "of Spanish exile ended at 01:16 UTC: the 2024 election winner landed at Maiquetía, met by María Corina Machado and crowds chanting 'elections now'.",
     "WHY: a paper mandate becomes a live test of whether Venezuela can vote freely again.",
     "AP · BBC · Al Jazeera", "CONFIRMED"),
]
fx, fw = 16, (W - 32 - 16) // 3
for i, (reg, head, big, body, why, src, status) in enumerate(flags):
    x = fx + i * (fw + 8)
    d.rectangle([x, 126, x + fw, 322], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, 126, x + fw, 146], fill=BLUE)
    d.text((x + 8, 130), reg, font=F(12, True), fill=(255, 255, 255))
    d.text((x + fw - 8, 130), status, font=F(12, True), fill=(255, 220, 120), anchor="ra")
    y = para(x + 8, 152, head, F(16, True, True), fw - 16, lh=19, max_lines=3)
    d.text((x + 8, 212), big, font=F(30, True), fill=RED)
    y = para(x + 8, 246, body, F(11), fw - 16, lh=13, max_lines=3)
    y = para(x + 8, 288, why, F(10), fw - 16, fill=(60, 60, 70), lh=12, max_lines=2)
    d.text((x + 8, 308), src, font=F(10, True), fill=GRAY)

# ---------- numbers strip ----------
nums = [("US PAYROLLS", "−6k vs +90k exp"), ("US JOBLESS", "4.0%"), ("BITCOIN", "$51,897 −12%"),
        ("GOLD", "$3,729 +1.9%"), ("BRENT", "$92.94 −2.5%"), ("BILLIONAIRES", "$19.7tn · 3,300"),
        ("EU WEATHER BILL", "€112bn"), ("SYDNEY", "39–41°C")]
d.rectangle([16, 330, W - 16, 374], fill=(238, 234, 220), outline=LINE)
nw = (W - 32) // 8
for i, (k, v) in enumerate(nums):
    x = 16 + i * nw
    d.text((x + nw // 2, 336), k, font=F(11, True), fill=GRAY, anchor="ma")
    d.text((x + nw // 2, 352), v, font=F(12, True), fill=INK, anchor="ma")

# ---------- timeline ----------
d.text((16, 382), "THE DAY IN UTC", font=F(14, True), fill=BLUE)
tl = [("01:16", "González lands at Maiquetía, ending 2+ years of exile"),
      ("~05:42", "Strike recorded on Kyiv's Oasis shopping centre"),
      ("07:01", "Seoul court cuts Yoon's drone-case sentence to 23 years"),
      ("13:30", "US jobs report: payrolls −6,000 vs +90,000 expected"),
      ("16:30", "BALAJIS pool finalization (crypto niche; not news-verified)"),
      ("Eve.", "Trump: 'nothing criminal' in Huang's Senate testimony")]
y = 402
for t, s in tl:
    d.text((16, y), t, font=F(12, True), fill=RED)
    d.text((74, y), s, font=F(12), fill=INK)
    y += 16
d.line([16, y + 2, W - 16, y + 2], fill=LINE, width=1)

# ---------- 12 cards ----------
cards = [
    ("SOUTHEAST ASIA", "Papua unrest toll reaches 62 dead", "Police say 62 killed, 69 hurt; 39 dead in Wamena; 11,111 displaced.", "Reuters · AP", "REPORTED"),
    ("MIDDLE EAST", "First Gaza troops within 60 days", "Up to 500 ISF troops to Rafah; Morocco, Kosovo, Albania signed.", "Reuters · Al Jazeera", "CONFIRMED"),
    ("EASTERN EUROPE", "Blast kills 5 at Sarov nuclear centre", "Gunpowder charge detonated; Rosatom: radiation normal, no drone.", "Reuters · AP", "OFFICIAL"),
    ("MIDDLE EAST", "Syrian navy chief killed in Saudi Arabia", "AP: Houthi strike; Damascus/Riyadh: exercise error. Accounts conflict.", "AP", "REPORTED"),
    ("NORTH AMERICA", "Trump defends Huang after Senate grilling", "'Nothing criminal'; Lutnick subpoena set for Dec 17.", "USA Today · Reuters", "CONFIRMED"),
    ("EUROPE", "Moscow summons envoys over 'fake' transcript", "UK: 'of course it's a fake'; no audio; provenance unverified.", "Reuters · AP", "CONFIRMED"),
    ("SOUTHEAST ASIA", "Duterte testifies, impeachment Day 49", "VP refutes wealth charges; conviction needs 14 Senate votes.", "Reuters · BusinessWorld", "CONFIRMED"),
    ("EAST ASIA", "Kim's China visit ends; Yoon cut to 23 years", "First NK state visit in 44 years; Seoul court cuts drone sentence.", "Reuters · Yonhap", "CONFIRMED"),
    ("AFRICA", "Horn of Africa famine warnings flash red", "UN seeks $2.8bn; 19M+ in Sudan face acute hunger; cholera +60%.", "UN · WHO · Reuters", "OFFICIAL"),
    ("EUROPE", "EU solidarity pool cut to 30,000", "30k relocations or €600M; extreme-weather bill €112bn in 2026.", "Euronews · ECB study", "CONFIRMED"),
    ("LATIN AMERICA", "Milei–Lula rift overshadows Mercosur", "Montevideo summit split on solo trade deals; envoy withdrawn.", "Reuters", "CONFIRMED"),
    ("GLOBAL MARKETS", "Bitcoin crashes to 2-year low", "−12% intraday to $51,897 on AI-encryption fears; gold +1.9%.", "Bloomberg · CoinGecko", "CONFIRMED"),
]
cy0 = 508
cw = (W - 32 - 24) // 4
ch = 118
for i, (reg, head, body, src, status) in enumerate(cards):
    x = 16 + (i % 4) * (cw + 8)
    y = cy0 + (i // 4) * (ch + 6)
    d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE, width=1)
    d.text((x + 7, y + 5), reg, font=F(10, True), fill=BLUE)
    d.text((x + cw - 7, y + 5), status, font=F(9, True), fill=GOLD, anchor="ra")
    yy = para(x + 7, y + 20, head, F(13, True, True), cw - 14, lh=15, max_lines=2)
    yy = para(x + 7, y + 52, body, F(10), cw - 14, lh=12, max_lines=4)
    d.text((x + 7, y + ch - 15), src, font=F(9, True), fill=GRAY)

# ---------- also today + date check ----------
ay = cy0 + 3 * (ch + 6) + 4
d.text((16, ay), "ALSO TODAY", font=F(14, True), fill=BLUE)
also = [
    "Hong Kong: Abby Choi's ex-husband, in-laws convicted of murder (BBC)",
    "Billionaires pass 3,000: ~3,300 people hold $19.7tn (UBS)",
    "Gaia maps 2.8bn stars, 23 dormant black holes (ESA)",
    "Canada concedes 2030 climate target will be missed (AP)",
    "Sydney 39–41°C, fire bans; renewables ~30 GW record (Reuters)",
    "Woolworths misled shoppers with fake discounts (Guardian)",
    "Gambia votes Sat: Barrow seeks 3rd term, 1.15M voters (Al Jazeera)",
    "Gaza: winter storms flood 20,000 tents (Al Jazeera)",
    "IMO talks end with no shipping carbon price (Reuters)",
    "F1 Abu Dhabi: Norris tops FP2, 1:25.178 (Reuters)",
    "NBA: Blazers 118–109 Jazz · Cavs 116–104 Bulls",
    "Céline Dion announces first UK concerts in 8 years (BBC)",
]
colw = (W - 32 - 380) // 2
for i, s in enumerate(also):
    x = 16 + (i // 6) * colw
    yy = ay + 20 + (i % 6) * 15
    d.text((x, yy), f"{i+1}.", font=F(10, True), fill=RED)
    para(x + 20, yy, s, F(10), colw - 24, lh=12, max_lines=1)

bx = W - 16 - 372
d.rectangle([bx, ay, W - 16, ay + 112], fill=(255, 250, 230), outline=GOLD, width=2)
d.text((bx + 10, ay + 7), "DATE CHECK — READ BEFORE SHARING", font=F(12, True), fill=GOLD)
checks = [
    "• Kyiv mall toll: 'at least 4' (outlets say 4–5); 33 = 3-day UN toll.",
    "• Papua 62 is a police tally — label 'police say', not verified.",
    "• Bitcoin: −12% intraday vs −10.2% daily close. Both are real.",
    "• Hormuz mine claims and Moscow transcript: unverified claims.",
    "• Status: OFFICIAL = authority · CONFIRMED = multi-outlet fact",
    "  REPORTED = single-source · CLAIM = unverified assertion.",
]
yy = ay + 27
for c in checks:
    d.text((bx + 10, yy), c, font=F(10), fill=INK); yy += 13

d.text((W // 2, H - 22), "Compiled 4 Dec 2026 from Reuters · AP · BBC · UN · BLS · Bloomberg reporting on 4 December 2026. Every figure traces to the outlet named beside it.",
       font=F(10), fill=GRAY, anchor="ma")

img.save("broadsheet.png")
print("saved", img.size, "bytes ok")
