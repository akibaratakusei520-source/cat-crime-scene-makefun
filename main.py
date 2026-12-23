"""Wordless cat crime scene: proud cat, overturned flowerpot; pure-stdlib PNG."""
import os, struct, zlib

W = 1024  # square entry image
px = bytearray(W * W * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            setp(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry):
        for x in range(cx - rx, cx + rx):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                setp(x, y, c)

def tri(p1, p2, p3, c):
    xs = [p[0] for p in (p1, p2, p3)]; ys = [p[1] for p in (p1, p2, p3)]
    def sign(a, b, q):
        return (q[0] - b[0]) * (a[1] - b[1]) - (a[0] - b[0]) * (q[1] - b[1])
    for y in range(min(ys), max(ys)):
        for x in range(min(xs), max(xs)):
            d1, d2, d3 = sign(p1, p2, (x, y)), sign(p2, p3, (x, y)), sign(p3, p1, (x, y))
            if not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0)):
                setp(x, y, c)

rect(0, 0, W, W, (232, 243, 226))
rect(0, 690, W, W, (205, 160, 110))
ellipse(515, 882, 445, 132, (250, 225, 190))
ellipse(160, 160, 90, 90, (255, 224, 120))
ellipse(742, 890, 222, 65, (96, 64, 40))          # spilled soil
for cx, cy in ((739, 877), (839, 917), (659, 932), (929, 872)):
    ellipse(cx, cy, 39, 17, (74, 160, 82))        # leaves
ellipse(392, 682, 192, 222, (110, 112, 128))      # body
ellipse(397, 732, 102, 152, (238, 238, 242))
ellipse(350, 881, 55, 36, (238, 238, 242))
ellipse(460, 881, 55, 36, (238, 238, 242))
ellipse(480, 882, 25, 22, (96, 64, 40))           # soil paw
for cx, cy in ((565, 919), (632, 896), (692, 922)):
    ellipse(cx, cy, 20, 14, (96, 64, 40))
tri((240, 325), (282, 155), (390, 280), (110, 112, 128))
tri((478, 280), (586, 155), (628, 325), (110, 112, 128))
ellipse(435, 437, 225, 197, (126, 128, 145))      # head
ellipse(434, 543, 136, 78, (240, 240, 244))
for cx in (350, 518):
    ellipse(cx, 421, 50, 51, (255, 255, 255))
    ellipse(cx, 424, 27, 36, (232, 164, 52))
    ellipse(cx, 425, 11, 29, (25, 25, 25))
    rect(cx - 54, 358, cx + 54, 398, (126, 128, 145))  # half-lidded
tri((416, 500), (452, 500), (434, 526), (232, 110, 125))
rect(660, 705, 905, 880, (196, 102, 62))          # overturned pot
rect(640, 690, 700, 865, (172, 82, 48))
ellipse(672, 777, 32, 87, (96, 64, 40))
for cx, cy in ((905, 790), (880, 730), (930, 850), (793, 651)):
    ellipse(cx, cy, 42, 24, (84, 176, 92))

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(W))
def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, W, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
os.chmod("/output/entry.png", 0o644)
