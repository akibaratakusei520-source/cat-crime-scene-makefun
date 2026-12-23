"""Wordless cat crime scene: proud cat, overturned flowerpot, soil paw prints."""
import os
from PIL import Image, ImageDraw

W = 1024
img = Image.new("RGB", (W, W), (232, 243, 226))
d = ImageDraw.Draw(img, "RGBA")

# sunny wall, floorboards and a round rug
d.rectangle([0, 690, W, W], fill=(205, 160, 110))
for y in range(725, W, 70):
    d.line([0, y, W, y], fill=(180, 134, 86), width=5)
d.ellipse([70, 750, 960, 1015], fill=(250, 225, 190))
d.ellipse([135, 785, 895, 985], outline=(226, 176, 120), width=8)
d.ellipse([70, 70, 250, 250], fill=(255, 224, 120))
for x, y in ((760, 120), (860, 210), (700, 260)):
    d.ellipse([x, y, x + 150, y + 62], fill=(255, 255, 255))

# spilled soil and scattered leaves from the overturned pot
d.ellipse([520, 825, 965, 955], fill=(96, 64, 40))
d.ellipse([610, 800, 900, 910], fill=(120, 82, 50))
for cx, cy, ang in ((700, 860, 0), (800, 900, 30), (620, 915, -25), (890, 855, 45)):
    d.ellipse([cx, cy, cx + 78, cy + 34], fill=(74, 160, 82))
    d.line([cx + 6, cy + 17, cx + 72, cy + 17], fill=(46, 112, 58), width=5)

# tail held high and proud behind the cat
d.arc([80, 360, 430, 800], start=80, end=325, fill=(90, 90, 105), width=56)
d.ellipse([105, 380, 195, 475], fill=(240, 240, 245))

# body: grey cat sitting very upright, chest out
d.ellipse([200, 460, 585, 905], fill=(110, 112, 128))
d.ellipse([295, 580, 500, 885], fill=(238, 238, 242))
d.ellipse([295, 845, 405, 918], fill=(238, 238, 242))
d.ellipse([405, 845, 515, 918], fill=(238, 238, 242))
# one paw still dusted with soil, leaving prints toward the pot
d.ellipse([455, 860, 505, 905], fill=(96, 64, 40))
for cx, cy in ((545, 905), (612, 882), (672, 908)):
    d.ellipse([cx, cy, cx + 40, cy + 28], fill=(96, 64, 40))

# head: chin lifted, eyes half-lidded with total innocence
d.polygon([(240, 325), (282, 155), (390, 280)], fill=(110, 112, 128))
d.polygon([(478, 280), (586, 155), (628, 325)], fill=(110, 112, 128))
d.polygon([(275, 295), (300, 208), (356, 272)], fill=(248, 196, 196))
d.polygon([(512, 272), (568, 208), (593, 295)], fill=(248, 196, 196))
d.ellipse([210, 240, 660, 635], fill=(126, 128, 145))
d.ellipse([298, 465, 570, 622], fill=(240, 240, 244))
for cx in (350, 518):
    d.ellipse([cx - 50, 370, cx + 50, 472], fill=(255, 255, 255))
    d.ellipse([cx - 27, 388, cx + 27, 460], fill=(232, 164, 52))
    d.ellipse([cx - 11, 396, cx + 11, 454], fill=(25, 25, 25))
    d.ellipse([cx - 18, 392, cx - 2, 412], fill=(255, 255, 255))
    d.rectangle([cx - 54, 358, cx + 54, 398], fill=(126, 128, 145))
d.polygon([(416, 500), (452, 500), (434, 526)], fill=(232, 110, 125))
d.arc([378, 500, 434, 560], start=15, end=165, fill=(90, 80, 85), width=7)
d.arc([434, 500, 492, 560], start=15, end=165, fill=(90, 80, 85), width=7)
for y, dy in ((495, -16), (530, 0), (565, 16)):
    d.line([298, y, 150, y + dy], fill=(255, 255, 255), width=6)
    d.line([570, y, 718, y + dy], fill=(255, 255, 255), width=6)

# overturned terracotta flowerpot, plant sprawling out of it
d.polygon([(660, 705), (905, 760), (905, 880), (660, 845)], fill=(196, 102, 62))
d.rectangle([640, 690, 700, 865], fill=(172, 82, 48))
d.ellipse([640, 690, 705, 865], fill=(96, 64, 40))
for x, y in ((905, 790), (880, 730), (930, 850)):
    d.line([700, 775, x, y], fill=(58, 128, 70), width=12)
    d.ellipse([x - 42, y - 24, x + 42, y + 24], fill=(84, 176, 92))
d.line([700, 775, 790, 665], fill=(58, 128, 70), width=12)
d.ellipse([748, 620, 838, 682], fill=(84, 176, 92))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
