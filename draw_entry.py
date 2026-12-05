#!/usr/bin/env python3
"""Draw THE WORLD TODAY — Friday 5 December 2026 front page, 1024x1024.

Vintage broadsheet, six verified Dec 5 stories. Pure PIL vector/text drawing,
so every word is spelled exactly as written. Run: python3 draw_entry.py
Writes entry.png next to this script.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 239, 219)
INK = (25, 23, 19)
RED = (163, 22, 33)
GREY = (90, 84, 72)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    random.seed(51205)
    # faint paper speckle
    for _ in range(900):
        x = random.randint(0, W - 1)
        y = random.randint(0, H - 1)
        v = random.randint(-14, 6)
        d.point((x, y), fill=(PAPER[0] + v, PAPER[1] + v, PAPER[2] + v))
    # double outer frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

    # ---- masthead ----
    mast = font(SERIF_B, 92)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 30), title, font=mast, fill=INK)
    # dateline row
    dl = font(SERIF_B, 22)
    d.text((40, 138), "FRIDAY, 5 DECEMBER 2026", font=dl, fill=INK)
    right = "WORLD EDITION"
    d.text((W - 40 - d.textlength(right, font=dl), 138), right, font=dl, fill=INK)
    rule(d, 40, 172, W - 40, 5)
    rule(d, 40, 180, W - 40, 2)

    # ---- lead story: NVIDIA ----
    kick = font(SERIF_B, 20)
    d.text((40, 196), "MARKETS  •  LEAD STORY", font=kick, fill=RED)
    head = font(SERIF_B, 46)
    d.text((40, 222), "NVIDIA SINKS 8% AS", font=head, fill=INK)
    d.text((40, 274), "FILING DELAY SPOOKS AI", font=head, fill=INK)
    deck = font(SERIF, 21)
    lead_deck = ("Chip giant misses its SEC deadline amid a board probe "
                 "into its chief; Nasdaq drops 2.4% and $280bn of value "
                 "vanishes in a day.")
    y = 336
    for ln in wrap(d, lead_deck, deck, 600):
        d.text((40, y), ln, font=deck, fill=INK)
        y += 27

    # chart panel (right of lead)
    bx0, by0, bx1, by1 = 668, 196, 984, 392
    d.rectangle([bx0, by0, bx1, by1], outline=INK, width=2)
    d.text((bx0 + 14, by0 + 10), "NVDA  -7.8%", font=font(SERIF_B, 26), fill=RED)
    d.text((bx0 + 14, by0 + 44), "NASDAQ  -2.4%", font=font(SERIF_B, 22), fill=INK)
    # axes + falling line
    ox, oy = bx0 + 24, by1 - 34
    ex, ey = bx1 - 20, by0 + 84
    d.line([(ox, oy), (ex, oy)], fill=GREY, width=2)
    d.line([(ox, oy), (ox, ey)], fill=GREY, width=2)
    pts = [(ox + 6, ey + 8), (ox + 60, ey + 26), (ox + 105, ey + 22),
           (ox + 150, ey + 48), (ox + 195, ey + 44), (ox + 238, ey + 78),
           (ox + 272, ey + 96)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 12, pts[-1][1] - 2),
               (pts[-1][0] - 4, pts[-1][1] - 12)], fill=RED)
    d.text((bx0 + 14, by1 - 26), "One day: the AI rally stalls",
           font=font(SERIF_I, 17), fill=GREY)

    rule(d, 40, 412, W - 40, 2)

    # ---- two-column rows ----
    col_w = 452
    xs = [40, 532]

    def story(x, y, kicker, headline_lines, deck_text, head_size=30):
        d.text((x, y), kicker, font=font(SERIF_B, 19), fill=RED)
        hf = font(SERIF_B, head_size)
        yy = y + 26
        for ln in headline_lines:
            d.text((x, yy), ln, font=hf, fill=INK)
            yy += head_size + 6
        df = font(SERIF, 20)
        for ln in wrap(d, deck_text, df, col_w):
            d.text((x, yy), ln, font=df, fill=INK)
            yy += 26
        return yy

    story(xs[0], 428, "AMERICA  •  JOBS",
          ["US SHEDS 6,000 JOBS;", "JOBLESS RATE FALLS ANYWAY"],
          "November payrolls shrink against a 90,000 forecast — but "
          "unemployment eases to 4.0% as 178,000 quit looking.")
    story(xs[1], 428, "THE GULF",
          ["US F-16 DOWN IN THE GULF;", "PILOT RESCUED AT SEA"],
          "Jet crashes near the Strait of Hormuz; the pilot is pulled "
          "from the sea by a US drone boat. Cause unknown.")
    # vertical divider between columns
    d.line([(512, 428), (512, 596)], fill=GREY, width=1)
    rule(d, 40, 614, W - 40, 2)

    story(xs[0], 630, "OBITUARY",
          ["BUFFETT BURIED IN SMALL", "FAMILY SERVICE"],
          "The 96-year-old investor was laid to rest on 3 December, "
          "his son Howard tells AP, days after his death.")
    story(xs[1], 630, "DAVOS",
          ["LAGARDE TO LEAD WORLD", "ECONOMIC FORUM"],
          "Outgoing ECB president named as the Forum's new chief as "
          "her term in Frankfurt comes to an end.")
    d.line([(512, 630), (512, 798)], fill=GREY, width=1)
    rule(d, 40, 816, W - 40, 2)

    # ---- Sarov strip ----
    d.text((40, 832), "RUSSIA", font=font(SERIF_B, 19), fill=RED)
    d.text((40, 858), "BLAST AT NUCLEAR CENTRE KILLS FIVE",
           font=font(SERIF_B, 30), fill=INK)
    d.text((40, 898), "Munitions explosion at the Sarov research site; officials say no radiation risk.",
           font=font(SERIF, 20), fill=INK)
    rule(d, 40, 946, W - 40, 2)
    foot = font(SERIF_I, 18)
    ft = "THE WORLD TODAY — All the news of Friday 5 December 2026, on one page."
    d.text(((W - d.textlength(ft, font=foot)) / 2, 960), ft, font=foot, fill=GREY)

    img.save("entry.png", "PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
