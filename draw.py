"""Draw the 4 December 2026 world-news board as one square PNG."""

from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 241, 227)
INK = (23, 23, 23)
RED = (181, 31, 36)
BLUE = (23, 74, 124)
TEAL = (0, 105, 92)
GOLD = (184, 124, 18)
GREY = (92, 88, 80)
LIGHT = (255, 252, 244)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrapped(draw, text, xy, fnt, fill, width_px, leading=4):
    x, y = xy
    lines = []
    current = ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width_px or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def card(draw, box, kicker, headline, body, accent, headline_size=29, body_size=16):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=LIGHT, outline=(205, 196, 178), width=2)
    draw.rectangle((x0, y0, x1, y0 + 8), fill=accent)
    draw.text((x0 + 14, y0 + 16), kicker, font=font(SANS_BOLD, 12), fill=accent)
    text_width = x1 - x0 - 28
    y = wrapped(draw, headline, (x0 + 14, y0 + 38), font(SERIF_BOLD, headline_size), INK, text_width, 2)
    wrapped(draw, body, (x0 + 14, y + 5), font(SANS, body_size), (48, 48, 48), text_width, 3)


def small_block(draw, box, title, items, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=8, fill=(255, 252, 244), outline=(205, 196, 178), width=1)
    draw.rectangle((x0, y0, x1, y0 + 24), fill=accent)
    draw.text((x0 + 10, y0 + 5), title, font=font(SANS_BOLD, 12), fill=(255, 255, 255))
    y = y0 + 32
    for item in items:
        draw.ellipse((x0 + 10, y + 5, x0 + 16, y + 11), fill=accent)
        y = wrapped(draw, item, (x0 + 22, y), font(SANS, 12), INK, x1 - x0 - 32, 1) + 4


def build(path="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 92), fill=INK)
    d.text((28, 14), "THE WORLD IN ONE IMAGE", font=font(SERIF_BOLD, 38), fill=(255, 255, 255))
    d.text((30, 58), "FRIDAY · 4 DECEMBER 2026", font=font(SANS_BOLD, 15), fill=(238, 201, 107))
    d.text((830, 22), "GLOBAL", font=font(SANS_BOLD, 22), fill=(255, 255, 255))
    d.text((830, 50), "EDITION", font=font(SANS_BOLD, 22), fill=(238, 201, 107))

    card(d, (24, 108, 342, 344), "MIDDLE EAST · HORMUZ", "Tanker blast, missile stopped",
         "Iran says an oil tanker exploded east of Hormuz; Saudi-led forces intercepted a Houthi missile aimed at Riyadh. Qatar's emir and President Trump discussed Gaza and maritime security.", RED, 30, 17)
    card(d, (358, 108, 666, 344), "EUROPE · UKRAINE", "Kyiv hit again: 2 dead",
         "Russian ballistic missiles struck homes in Kyiv, killing two people and wounding at least 12, officials said. Moscow also faced a row over an alleged fake Macron–Burnham transcript.", BLUE, 30, 17)
    card(d, (682, 108, 1000, 344), "MARKETS · AI", "Jobs shock, AI slide",
         "US payrolls fell 6,000 in November. Nvidia and OpenAI worries drove a tech selloff; Bitcoin dropped below $50,000 as encryption fears spread.", GOLD, 30, 17)

    card(d, (24, 360, 262, 574), "ASIA", "Kim goes home",
         "Kim Jong Un returned after a China state visit and talks with Xi Jinping on deeper ties.", TEAL, 25, 15)
    card(d, (278, 360, 516, 574), "AMERICAS", "González returns",
         "Venezuela's opposition figure came back after 27 months in exile in Spain.", RED, 25, 15)
    card(d, (532, 360, 770, 574), "CLIMATE", "Record El Niño",
         "The UN calls it the strongest since 1950, set to peak in December–January.", BLUE, 25, 15)
    card(d, (786, 360, 1000, 574), "ISRAEL", "Eisenkot close",
         "Gadi Eisenkot moved nearer to forming a government as Netanyahu's bloc fractured.", GOLD, 25, 15)

    d.text((24, 590), "AROUND THE WORLD", font=font(SANS_BOLD, 17), fill=INK)
    d.line((24, 614, 1000, 614), fill=INK, width=2)
    small_block(d, (24, 626, 262, 982), "EUROPE", [
        "Sarov nuclear-centre blast kills five; officials say no radiation leaked.",
        "London and Paris reject Moscow's alleged Macron–Burnham transcript as fake.",
        "Poland warns NATO air defences are stretched after Russian missile incursions.",
        "France returns remains of six Indigenous people displayed in a Paris 'human zoo'.",
        "UK charges three men over an attempted entry to a Ukraine-linked steel plant.",
        "Britain promotes a 'Be Ready' household preparedness campaign.",
    ], BLUE)
    small_block(d, (278, 626, 516, 982), "ASIA", [
        "India advances women's reservation and delimitation bills in Parliament.",
        "Philippine vice president testifies in an impeachment trial over unexplained wealth.",
        "Indonesia's Papua unrest death toll rises after independence-anniversary clashes.",
        "Bangladesh ex-PM Hasina keeps a possible return date secret.",
        "TikTok removes Senegal migration content after a police request over deadly crossings.",
        "India and Bangladesh discuss border cooperation at a joint boundary conference.",
    ], TEAL)
    small_block(d, (532, 626, 770, 982), "AMERICAS", [
        "Haitian and Salvadoran forces breach a gang stronghold near Port-au-Prince.",
        "US Democrats reach 260 House seats after a Minnesota recount flip.",
        "Canada concedes it will miss climate targets and unveils an investment-led plan.",
        "US Supreme Court clears the way for the Fort Hood shooter's execution.",
        "Trump denies a report that he plans to sack defence chief Pete Hegseth.",
        "A Canadian pilot drops leaflets over Havana calling for free elections.",
    ], RED)
    small_block(d, (786, 626, 1000, 982), "WORLD · SPORT", [
        "UN conference urges human control of nuclear weapons amid AI fears.",
        "Shipping carbon-price talks deadlock, pushing a regime to 2029 at earliest.",
        "New York Times moves to shut APIs to protect content from unauthorised use.",
        "Tiger Woods shoots 75 and stays last in his Hero World Challenge comeback.",
        "Billionaires top 3,000 worldwide as their combined wealth nears $20 trillion.",
        "A Vatican panel criticises the Catholic Church over its treatment of abuse victims.",
    ], GOLD)

    d.text((24, 990), "4 DEC 2026 · WAR · MARKETS · CLIMATE · RETURN · COMEBACK", font=font(SANS_BOLD, 12), fill=GREY)
    img.save(path, optimize=True)


if __name__ == "__main__":
    build()
