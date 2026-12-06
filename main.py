#!/usr/bin/env python3
"""news-image-20261205: one image summing up Saturday 5 December 2026.

Pure Python 3 standard library. Draws a 683x1024 infographic PNG with
six verified news stories from 5 December 2026, using a hand-built 5x7
bitmap font and a hand-rolled PNG encoder. No network, no packages.

Writes to $MAKEFUN_OUTPUT_DIR/entry.png when set, else output/entry.png.
Deterministic: same bytes on every run.
"""

import os
import struct
import zlib

W, H = 683, 1024

# ---------------------------------------------------------------- font
# 5x7 bitmap glyphs, authored for this entry. '#' = ink, '.' = empty.
FONT = {
    'A': (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'B': ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    'C': (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    'D': ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    'E': ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    'F': ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    'G': (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    'H': ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    'I': (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    'J': ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    'K': ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    'L': ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    'M': ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    'N': ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    'O': (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'P': ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    'Q': (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    'R': ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    'S': (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    'T': ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    'U': ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    'V': ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    'W': ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    'X': ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    'Y': ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    'Z': ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    '0': (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    '1': ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    '2': (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    '3': ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    '4': ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    '5': ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    '6': (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    '7': ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    '8': (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    '9': (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ' ': (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    '.': (".....", ".....", ".....", ".....", ".....", ".....", ".##.."),
    ',': (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ':': (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ';': (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    '!': ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    '?': (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    '-': (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    '(': ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ')': (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    '/': ("....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."),
    '&': (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
    '%': ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    '+': (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    '=': (".....", ".....", ".###.", ".....", ".###.", ".....", "....."),
}


def text_width(text, scale):
    """Pixel width of text at the given scale (5px glyph + 1px gap)."""
    return len(text) * 6 * scale - scale


def draw_text(px, x, y, text, color, scale):
    """Draw upper-case text; unknown chars render as space."""
    cx = x
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == '#':
                    for dy in range(scale):
                        for dx in range(scale):
                            px.set(cx + col * scale + dx, y + row * scale + dy, color)
        cx += 6 * scale


def wrap_text(text, scale, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    words = text.split(' ')
    lines, cur = [], ''
    for word in words:
        trial = word if not cur else cur + ' ' + word
        if text_width(trial, scale) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i:i + 3] = color

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def line(self, x0, y0, x1, y1, color, thick=1):
        """Bresenham line with square thickness."""
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            for ty in range(thick):
                for tx in range(thick):
                    self.set(x0 + tx, y0 + ty, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def ring(self, cx, cy, r, color, thick=2):
        for yy in range(cy - r - thick, cy + r + thick + 1):
            for xx in range(cx - r - thick, cx + r + thick + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - thick <= d <= r:
                    self.set(xx, yy, color)

    def polygon(self, points, color):
        """Scanline fill of a simple polygon."""
        if len(points) < 3:
            return
        ys = [p[1] for p in points]
        for y in range(min(ys), max(ys) + 1):
            xs = []
            n = len(points)
            for i in range(n):
                x0, y0 = points[i]
                x1, y1 = points[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                for x in range(int(xs[i]), int(xs[i + 1]) + 1):
                    self.set(x, y, color)


def png_bytes(canvas):
    """Encode the canvas as a deterministic PNG (RGB, no ancillary chunks)."""
    raw = bytearray()
    stride = canvas.w * 3
    for y in range(canvas.h):
        raw.append(0)  # filter: none
        raw += canvas.buf[y * stride:(y + 1) * stride]

    def chunk(ctype, data):
        out = struct.pack('>I', len(data)) + ctype + data
        out += struct.pack('>I', zlib.crc32(ctype + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack('>IIBBBBB', canvas.w, canvas.h, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
            + chunk(b'IEND', b''))

# ---------------------------------------------------------------- palette
NAVY = bytes((16, 39, 63))
GOLD = bytes((242, 183, 5))
WHITE = bytes((255, 255, 255))
INK = bytes((26, 26, 26))
BODY = bytes((51, 51, 51))
LIGHT = bytes((242, 245, 247))
FOOT = bytes((13, 32, 52))

# ---------------------------------------------------------------- icons
# Each icon is drawn inside a 56x56 box at (x, y) in its accent colour.


def icon_burst(px, x, y, c):
    cx, cy = x + 28, y + 28
    for k in range(8):
        import math
        a = k * math.pi / 4
        px.line(cx, cy, int(cx + 24 * math.cos(a)), int(cy + 24 * math.sin(a)), c, 3)
    px.circle(cx, cy, 8, c)


def icon_mine(px, x, y, c):
    px.polygon([(x + 4, y + 52), (x + 28, y + 8), (x + 52, y + 52)], c)
    px.polygon([(x + 20, y + 52), (x + 28, y + 30), (x + 36, y + 52)], NAVY)
    px.circle(x + 14, y + 20, 3, GOLD)
    px.circle(x + 42, y + 16, 3, GOLD)


def icon_flame(px, x, y, c):
    px.polygon([(x + 28, y + 4), (x + 40, y + 24), (x + 46, y + 36),
                (x + 40, y + 50), (x + 16, y + 50), (x + 10, y + 36),
                (x + 16, y + 24)], c)
    px.polygon([(x + 28, y + 24), (x + 35, y + 34), (x + 32, y + 46),
                (x + 24, y + 46), (x + 21, y + 34)], GOLD)


def icon_star(px, x, y, c):
    import math
    cx, cy = x + 28, y + 28
    pts = []
    for k in range(10):
        r = 25 if k % 2 == 0 else 10
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((int(cx + r * math.cos(a)), int(cy + r * math.sin(a))))
    px.polygon(pts, c)
    px.circle(cx, cy, 5, GOLD)


def icon_ballot(px, x, y, c):
    px.rect(x + 10, y + 24, 36, 26, c)
    px.rect(x + 16, y + 30, 24, 4, WHITE)
    px.circle(x + 28, y + 12, 7, GOLD)
    px.line(x + 24, y + 6, x + 28, y + 10, GOLD, 2)
    px.line(x + 28, y + 10, x + 34, y + 2, GOLD, 2)


def icon_tanker(px, x, y, c):
    px.polygon([(x + 4, y + 36), (x + 52, y + 36), (x + 46, y + 50),
                (x + 10, y + 50)], c)
    px.rect(x + 12, y + 22, 10, 12, c)
    px.rect(x + 24, y + 22, 10, 12, c)
    px.rect(x + 36, y + 22, 10, 12, c)
    px.circle(x + 16, y + 12, 4, BODY)
    px.circle(x + 28, y + 8, 5, BODY)
    px.circle(x + 40, y + 12, 4, BODY)
    px.line(x + 2, y + 54, x + 54, y + 54, BODY, 2)


ICONS = [icon_burst, icon_mine, icon_flame, icon_star, icon_ballot, icon_tanker]

# ---------------------------------------------------------------- stories
# Six stories from Saturday 5 December 2026, each verified against at
# least two independent outlets (see README.md for the sources).
STORIES = [
    {
        "num": "1", "color": bytes((192, 57, 43)),
        "headline": "RUSSIAN STRIKES KILL 12",
        "body": ("Ballistic missiles hit Kyiv and the Kaniv dam on the "
                 "Dnipro. Russia fired 123 drones and 25 cruise missiles; "
                 "at least 12 were killed."),
    },
    {
        "num": "2", "color": bytes((183, 121, 31)),
        "headline": "SIEGE ENDS AT REKO DIQ MINE",
        "body": ("Gunmen stormed the copper-gold mine in Balochistan. "
                 "Eight hostages died, all seven gunmen were killed, and "
                 "1,000 workers were rescued."),
    },
    {
        "num": "3", "color": bytes((230, 126, 34)),
        "headline": "TUNNEL FIRE KILLS 26",
        "body": ("A truck caught fire in the Jikeng tunnel in Fujian, "
                 "trapping a bus behind it. All 26 killed were passengers "
                 "on the bus."),
    },
    {
        "num": "4", "color": bytes((46, 90, 136)),
        "headline": "FORT HOOD SHOOTER EXECUTED",
        "body": ("The first U.S. military execution in 65 years: Nidal "
                 "Hasan, who killed 13 at Fort Hood in 2009, was shot "
                 "by a firing squad in Texas."),
    },
    {
        "num": "5", "color": bytes((30, 132, 73)),
        "headline": "GAMBIA VOTES FOR PRESIDENT",
        "body": ("Voters cast marbles into drums to pick a president. "
                 "Adama Barrow seeks a third term against six rivals; "
                 "results are due on Sunday."),
    },
    {
        "num": "6", "color": bytes((17, 122, 101)),
        "headline": "THREE TANKERS HIT OFF UAE",
        "body": ("Unknown projectiles hit three tankers near Fujairah in "
                 "two days. Three crew were hurt; all 33 aboard Desh "
                 "Viraat are safe."),
    },
]

HEADER_H = 108
BLOCK_H = 148
FOOTER_H = 28

# ---------------------------------------------------------------- render

def render():
    px = Canvas(W, H, WHITE)

    # Header: navy band, globe, title, date.
    px.rect(0, 0, W, HEADER_H, NAVY)
    px.ring(44, 54, 30, WHITE, 3)
    px.line(44, 24, 44, 84, WHITE, 2)
    px.line(14, 54, 74, 54, WHITE, 2)
    px.circle(44, 54, 4, GOLD)
    draw_text(px, 92, 16, "WORLD NEWS", WHITE, 4)
    draw_text(px, 92, 60, "SATURDAY 5 DECEMBER 2026", GOLD, 2)
    px.rect(92, 94, 300, 3, GOLD)

    # Story blocks.
    for i, story in enumerate(STORIES):
        y0 = HEADER_H + i * BLOCK_H
        color = story["color"]
        if i % 2 == 1:
            px.rect(0, y0, W, BLOCK_H, LIGHT)
        px.rect(0, y0, 10, BLOCK_H, color)
        # Number badge.
        px.circle(34, y0 + 30, 15, color)
        num = story["num"]
        draw_text(px, 34 - text_width(num, 2) // 2, y0 + 23, num, WHITE, 2)
        # Pictogram.
        ICONS[i](px, 56, y0 + 46, color)
        # Headline.
        draw_text(px, 126, y0 + 20, story["headline"], INK, 3)
        # Body, wrapped to the text column.
        lines = wrap_text(story["body"], 2, 541)
        print("story %s: %d body lines" % (story["num"], len(lines)))
        for j, line in enumerate(lines[:4]):
            draw_text(px, 126, y0 + 58 + j * 17, line, BODY, 2)
        # Thin divider under the block.
        px.rect(10, y0 + BLOCK_H - 1, W - 10, 1, bytes((220, 226, 230)))

    # Footer: sources strip.
    fy = HEADER_H + 6 * BLOCK_H
    px.rect(0, fy, W, FOOTER_H, FOOT)
    foot = "SOURCES: REUTERS - AP - AFP - AL JAZEERA - DAWN"
    draw_text(px, (W - text_width(foot, 1)) // 2, fy + 10, foot, WHITE, 1)

    return png_bytes(px)


def main():
    import hashlib
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    data = render()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, sha256 %s)"
          % (path, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
