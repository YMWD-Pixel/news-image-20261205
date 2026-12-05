#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Uses Pillow locally to render entry.png. The submitted main.py only
copies that finished image, so grading needs no third-party packages.
All stories were checked against the sources named on the page on
5 December 2026.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 242, 231)
INK = (22, 20, 18)
GREY = (92, 86, 76)
RED = (176, 42, 32)
NAVY = (27, 58, 92)
TEAL = (18, 105, 102)
GOLD = (176, 124, 24)
RULE = (60, 55, 48)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-{}.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-{}.ttf"
DISPLAY = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-{}.ttf"


def font(path, style, size):
    return ImageFont.truetype(path.format(style), size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, width, kicker, colour, headline, body, source,
          head_size=25, body_size=15.5):
    """One newspaper story block; returns the y just below it."""
    kf = font(SANS, "Bold", 13)
    draw.rectangle([x, y, x + 26, y + 4], fill=colour)
    draw.text((x + 34, y - 5), kicker, font=kf, fill=colour)
    y += 18
    hf = font(SERIF, "Bold", head_size)
    for line in wrap(draw, headline, hf, width):
        draw.text((x, y), line, font=hf, fill=INK)
        y += head_size + 4
    y += 3
    bf = font(SERIF, "Regular", int(body_size))
    for line in wrap(draw, body, bf, width):
        draw.text((x, y), line, font=bf, fill=(45, 42, 38))
        y += body_size + 4.5
    y += 4
    sf = font(SANS, "SemiBold", 11.5)
    draw.text((x, y), source.upper(), font=sf, fill=GREY)
    return y + 16


def centred(draw, cx, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def chart(draw, x, y, w, h):
    """Bitcoin price sketch: Oct 2025 high to 4 Dec 2026."""
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1,
                   fill=(252, 249, 242))
    draw.text((x + 12, y + 8), "BITCOIN, US$", font=font(SANS, "Bold", 12),
              fill=GREY)
    draw.text((x + 12, y + 24), "$49,581", font=font(SANS, "Black", 34),
              fill=RED)
    draw.text((x + 152, y + 38), "-7.6%", font=font(SANS, "Bold", 17),
              fill=RED)
    pts = [(0.04, 0.08), (0.22, 0.22), (0.38, 0.30), (0.52, 0.46),
           (0.66, 0.55), (0.78, 0.62), (0.88, 0.78), (0.97, 0.92)]
    px = [(x + 14 + fx * (w - 28), y + 66 + fy * (h - 96)) for fx, fy in pts]
    draw.line(px, fill=RED, width=3, joint="curve")
    for cx, cy in (px[0], px[-1]):
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    draw.text((x + 12, y + h - 24), "$126k  Oct 2025 high",
              font=font(SANS, "SemiBold", 11.5), fill=GREY)
    label = "4 Dec"
    draw.text((x + w - 12 - draw.textlength(label, font=font(SANS, "Bold", 11.5)),
               y + h - 24), label, font=font(SANS, "Bold", 11.5), fill=RED)


def chessboard(draw, x, y, cell=13):
    for r in range(8):
        for c in range(8):
            fill = (240, 234, 220) if (r + c) % 2 == 0 else (70, 62, 52)
            draw.rectangle([x + c * cell, y + r * cell,
                            x + (c + 1) * cell - 1, y + (r + 1) * cell - 1],
                           fill=fill)
    draw.rectangle([x, y, x + 8 * cell - 1, y + 8 * cell - 1],
                   outline=RULE, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36
    right = W - m

    # ---- Masthead -------------------------------------------------
    d.rectangle([m, 24, right, 27], fill=INK)
    d.text((m, 36), "EST. FOR ONE DAY ONLY", font=font(SANS, "Bold", 11),
           fill=GREY)
    tag = "ALL THE WORLD, ONE PAGE"
    d.text((right - d.textlength(tag, font=font(SANS, "Bold", 11)), 36),
           tag, font=font(SANS, "Bold", 11), fill=GREY)
    centred(d, W / 2, 28, "The World Today", font(DISPLAY, "Black", 62))
    d.rectangle([m, 102, right, 104], fill=INK)
    centred(d, W / 2, 110,
            "Saturday, 5 December 2026  ·  The day's world news in one image",
            font(SANS, "SemiBold", 16), fill=(45, 42, 38))
    d.rectangle([m, 136, right, 137], fill=RULE)

    # ---- Lead story ----------------------------------------------
    lx, lw = m, 612
    d.rectangle([lx, 150, lx + 26, 154], fill=RED)
    d.text((lx + 34, 145), "MARKETS · TECHNOLOGY",
           font=font(SANS, "Bold", 13), fill=RED)
    hf = font(SERIF, "Black", 43)
    y = 168
    for line in ("Bitcoin breaks $50,000", "as AI encryption fears bite"):
        d.text((lx, y), line, font=hf, fill=INK)
        y += 50
    body = ("Bitcoin plunged below $50,000 on Friday for the first time "
            "since August 2024, near $49,581, down 7.6%. Fears that AI "
            "advances could crack crypto encryption followed a US "
            "agencies' warning to adopt quantum-resistant cryptography. "
            "The coin sits about 60% below its October 2025 high.")
    bf = font(SERIF, "Regular", 16.5)
    for line in wrap(d, body, bf, lw):
        d.text((lx, y + 4), line, font=bf, fill=(45, 42, 38))
        y += 22
    d.text((lx, y + 8), "WALL STREET JOURNAL · AFP — 4–5 DEC",
           font=font(SANS, "SemiBold", 11.5), fill=GREY)
    chart(d, 676, 148, 312, 196)

    d.rectangle([m, 396, right, 398], fill=INK)

    # ---- Row of three --------------------------------------------
    col_w = 304
    xs = [m, m + col_w + 20, m + 2 * (col_w + 20)]
    for x in xs[1:]:
        d.line([x - 10, 410, x - 10, 652], fill=(190, 182, 166), width=1)
    block(d, xs[0], 410, col_w, "INDONESIA", RED,
          "Riots in Papua kill at least 62",
          "Police said 62 died, 69 were injured and more than 11,000 "
          "evacuated after unrest since Tuesday. Violence followed an "
          "attack on a dormitory for Papuan students in Kendari and "
          "false reports that 18 students had died; one died. Wamena "
          "alone recorded 39 deaths.",
          "Reuters · Al Jazeera — 4 Dec")
    block(d, xs[1], 410, col_w, "RUSSIA", NAVY,
          "Blast at nuclear centre kills five",
          "A powder charge self-detonated on Thursday evening at a "
          "conventional-munitions shop of the nuclear-weapons research "
          "centre in Sarov, the closed city east of Moscow. Five staff "
          "died. Officials said no nuclear material was involved and "
          "radiation stayed normal.",
          "AP · Reuters — 4 Dec")
    block(d, xs[2], 410, col_w, "STRAIT OF HORMUZ", TEAL,
          "US destroys second Iranian sea drone",
          "US Central Command said an American aircraft destroyed an "
          "Iranian Revolutionary Guard sea drone suspected of laying "
          "mines on Thursday — the second strike in a week. Over 4,000 "
          "commercial vessels have transited under US protection, "
          "carrying 2 billion-plus barrels of Gulf crude.",
          "Xinhua · CENTCOM — 5 Dec")

    d.rectangle([m, 670, right, 672], fill=INK)

    # ---- Row of four ---------------------------------------------
    col4 = 224
    xs4 = [m + i * (col4 + 19) for i in range(4)]
    for x in xs4[1:]:
        d.line([x - 9, 684, x - 9, 952], fill=(190, 182, 166), width=1)
    block(d, xs4[0], 684, col4, "CHINA · NORTH KOREA", NAVY,
          "Kim returns home after historic state visit",
          "Kim Jong Un returned by armoured train early Friday from "
          "his first state visit to China (1–3 Dec). Xi Jinping pledged "
          "stronger trade; analysts say Kim seeks economic support "
          "under heavy sanctions.",
          "CNA · AP — 4 Dec", head_size=21, body_size=14.5)
    block(d, xs4[1], 684, col4, "AFRICA · HEALTH", RED,
          "Ebola cases top 12,500; 6,166 dead",
          "Africa CDC put confirmed Bundibugyo cases at 12,515, with "
          "49.3% fatality and 3,501 recoveries past day 200. Nigeria "
          "and Kenya have contained it; DR Congo alone still has "
          "active transmission.",
          "Xinhua · Africa CDC — 5 Dec", head_size=21, body_size=14.5)
    block(d, xs4[2], 684, col4, "INDIA · ECONOMY", GOLD,
          "India raises rates to 6% as inflation breaches cap",
          "The Reserve Bank raised its repo rate 50 basis points to 6% "
          "on Friday, a second straight hike, after October inflation "
          "hit 6.09%. It lifted FY27 growth forecast to 7.5%.",
          "The Hindu · Moneycontrol — 4 Dec", head_size=21, body_size=14.5)
    end_y = block(d, xs4[3], 684, col4, "SPORT · CHESS", TEAL,
                  "Sindarov leads 5.5–3.5; Gukesh escapes",
                  "Game 9 in Geneva ended in a 41-move draw Friday after "
                  "challenger Javokhir Sindarov missed a win in time "
                  "trouble. Champion Gukesh trails with five games left; "
                  "first to 7.5 wins.",
                  "Chess.com · Sportstar — 4 Dec", head_size=21,
                  body_size=14.5)
    chessboard(d, xs4[3] + 88, end_y + 2, cell=6)

    # ---- Footer ---------------------------------------------------
    d.rectangle([m, 966, right, 968], fill=INK)
    centred(d, W / 2, 976,
            "Saturday 5 December 2026 — Bitcoin · Papua · Sarov · Hormuz · "
            "Kim in China · Ebola · India rates · Chess",
            font(SANS, "SemiBold", 13.5), fill=(45, 42, 38))

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
