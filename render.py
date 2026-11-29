#!/usr/bin/env python3
"""Render the Sunday 29 November 2026 front-page poster (1024x1024).

Deterministic: same code + same fonts -> byte-identical poster.png.
Build-time only; main.py ships the rendered PNG.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "poster.png"

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (84, 80, 72)
RED = (176, 42, 42)
NAVY = (24, 42, 74)
BLUE = (29, 78, 137)
GOLD = (184, 134, 11)
CARD = (255, 253, 248)
RULE = (60, 56, 48)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"
HEAD_FONT = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, fill, max_w, line_gap=4):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap
    return y


def centered(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def card(draw, box, fill=CARD):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=RULE, width=2)


def section_head(draw, x, y, text, color=RED):
    f = font(SANS_B, 23)
    draw.rectangle((x, y + 3, x + 10, y + 23), fill=color)
    draw.text((x + 18, y), text, font=f, fill=color)
    return y + 28


def story(draw, x, y, w, headline, body, head_size=27, body_size=19):
    head_font = ImageFont.truetype(HEAD_FONT, head_size)
    y = draw_wrapped(draw, x, y, headline, head_font, INK, w, 1)
    y = draw_wrapped(draw, x, y + 1, body, font(SANS, body_size), MUTED, w, 1)
    return y + 4


def skyline(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY)
    # moon
    draw.ellipse((x1 - 92, y0 + 10, x1 - 58, y0 + 44), fill=(240, 230, 190))
    # simple city blocks along the base, scaled to the box height
    scale = (y1 - y0) / 66.0
    heights = [h * scale for h in (34, 52, 40, 62, 30, 48, 38, 56, 33, 45, 60, 36, 50, 42)]
    bw = (x1 - x0) / len(heights)
    for i, h in enumerate(heights):
        bx = x0 + i * bw
        draw.rectangle((bx + 2, y1 - h, bx + bw - 3, y1), fill=(10, 18, 36))
        for wy in range(int(y1 - h + 7), int(y1 - 6), 11):
            for wx in range(int(bx + 6), int(bx + bw - 7), 9):
                if (i * 7 + wy + wx) % 3 == 0:
                    draw.rectangle((wx, wy, wx + 3, wy + 4), fill=(250, 214, 120))


def main() -> None:
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    centered(d, 8, "T H E   W O R L D   I N   O N E   P A G E", font(SANS_B, 18), MUTED)
    centered(d, 30, "SUNDAY 29 NOVEMBER 2026", font(SERIF_B, 47), INK)
    centered(
        d,
        82,
        "World news of one day - events that happened or were first reported this Sunday",
        font(SANS, 19),
        MUTED,
    )
    d.line((24, 106, 1000, 106), fill=INK, width=3)
    d.line((24, 112, 1000, 112), fill=INK, width=1)

    # ---- Lead band ------------------------------------------------------
    card(d, (24, 120, 1000, 262))
    skyline(d, (36, 132, 330, 250))
    d.text((348, 128), "LEAD - RUSSIA-UKRAINE WAR", font=font(SANS_B, 20), fill=RED)
    d.text((820, 128), "AP / AL JAZEERA", font=font(SANS_B, 18), fill=MUTED)
    y = draw_wrapped(
        d, 348, 152,
        "Night strikes kill at least 4 across Ukraine and Russia",
        font(SERIF_B, 30), INK, 628, 2,
    )
    draw_wrapped(
        d, 348, y + 2,
        "Odesa: 1 dead. Zaporizhzhia: mother killed, boy rescued. "
        "Kharkiv: 9 wounded. Belgorod: 1 dead, 6 wounded.",
        font(SANS, 20), MUTED, 628, 2,
    )

    # ---- Three balanced columns ----------------------------------------
    col_y, col_h = 270, 514
    cols = [(24, 341), (353, 670), (682, 1000)]

    card(d, (cols[0][0], col_y, cols[0][1], col_y + col_h))
    y = section_head(d, 40, col_y + 10, "DIPLOMACY")
    y = story(d, 40, y, 285,
              "Zelenskyy: ceasefire",
              "Stop at current line; annexations not recognised.")
    y = story(d, 40, y, 285,
              "Netanyahu-Eisenkot",
              "Two-hour Sunday talks; unity government played down.")
    y = story(d, 40, y, 285,
              "Palestinian vote call",
              "Eight nations urge Q1 2027 elections.")
    y = section_head(d, 40, y + 2, "EUROPE VOTES", BLUE)
    y = story(d, 40, y, 285,
              "Spain votes",
              "Snap election: 350 deputies, 209 senators. No result yet.")
    y = story(d, 40, y, 285,
              "Swiss referendums",
              "Prelim: arms ~55% yes, fireworks ~58% yes, VAT no.")
    story(d, 40, y, 285,
          "Kolomiytsi claim",
          "Moscow claims village taken.")

    card(d, (cols[1][0], col_y, cols[1][1], col_y + col_h))
    y = section_head(d, 369, col_y + 10, "MIDDLE EAST", RED)
    y = story(d, 369, y, 285,
              "Gaza: 2 killed Sunday",
              "Jabaliya strikes early Sunday - Anadolu / WAFA.")
    y = story(d, 369, y, 285,
              "Hormuz tankers claim",
              "IRGC: two tankers hit mines, burned. AP: unverified.")
    y = story(d, 369, y, 285,
              "Ras Isa response",
              "Saudi coalition acts; Houthi missile to Riyadh intercepted.")
    y = story(d, 369, y, 285,
              "Pakistan sends troops",
              "Islamabad: deployment to Saudi under way Sunday.")
    y = section_head(d, 369, y + 2, "ASIA-PACIFIC", GOLD)
    y = story(d, 369, y, 285,
              "Manila accuses Beijing",
              "Illegal sea research alleged off Ilocos Norte.")
    story(d, 369, y, 285,
          "Seoul: summit unclear",
          "Lee Jae Myung: North-China summit hard to predict.")

    card(d, (cols[2][0], col_y, cols[2][1], col_y + col_h))
    y = section_head(d, 698, col_y + 10, "ASIA-PACIFIC", GOLD)
    y = story(d, 698, y, 286,
              "Luxon-Opportunity talks",
              "National 40, ACT 13, NZ First 12, Opportunity 7.")
    y = story(d, 698, y, 286,
              "Beijing warns Taiwan",
              "Sunday: reunification cannot be stopped.")
    y = story(d, 698, y, 286,
              "Duterte to testify",
              "VP Sara Duterte to testify Friday, lawyer says.")
    y = section_head(d, 698, y + 2, "AMERICAS & AFRICA", BLUE)
    y = story(d, 698, y, 286,
              "Macy's parade held",
              "100th Thanksgiving parade staged Sunday after delay.")
    y = story(d, 698, y, 286,
              "El Nino floods",
              "Peru, Ecuador rivers overflow; Ecuador toll 34+ since Aug.")
    story(d, 698, y, 286,
          "Nigeria halal push",
          "Signals major halal role, livestock ties with Turkiye.")

    # ---- Sport strip ----------------------------------------------------
    card(d, (24, 788, 1000, 932))
    y = section_head(d, 40, 798, "SPORT SUNDAY", RED)
    story(d, 40, y, 452,
          "MotoGP: Fernandez wins",
          "Marquez 2nd in final race; Acosta 3rd.")
    story(d, 532, y, 452,
          "Cricket: NZ lead by 243",
          "India 246; NZ 133/3, Ravindra 46*.")
    story(d, 40, y + 50, 452,
          "England win series 3-1",
          "Beat Australia by 7 runs; Marsh 119.")
    story(d, 532, y + 50, 452,
          "Everton 1-1 Liverpool",
          "Sunday Premier League draw.")

    # ---- Date-check strip ----------------------------------------------
    d.rounded_rectangle((24, 936, 1000, 1012), radius=10, fill=INK)
    d.text((40, 942), "DATE CHECK - HELD OUT, NOT SUNDAY NEWS:", font=font(SANS_B, 19), fill=(250, 214, 120))
    draw_wrapped(
        d, 40, 966,
        "Taiwan elections (Sat) - Kunar blast (Sat) - Black Friday sales - F1 qualifying - Dangote listing 1 Dec.",
        font(SANS, 19), (245, 242, 235), 944, 2,
    )

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
