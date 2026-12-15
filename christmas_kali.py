from PIL import Image, ImageDraw
import random
import math
W, H = 500, 500
N = 60
frames = []
random.seed(42)
snow = [
    (random.randrange(W), random.randrange(H),
     random.randint(1, 3), random.randint(1, 3))
    for _ in range(150)
]
lights = [
    (250 + random.randint(-int((y-70)*0.39),
                          int((y-70)*0.39)), y)
    for y in range(110, 400, 6)
]
colors = [
    "#ff3333", "#ffdd00", "#00ddff",
    "#ff66ff", "#ffffff", "#39ff14"
]
for f in range(N):
    img = Image.new("RGB", (W, H), "#020907")
    d = ImageDraw.Draw(img)
    # Matrix background
    for x in range(0, W, 20):
        for j in range(18):
            y = (j * 28 + f * 5 + x * 3) % H
            d.text((x, y), str((x+j+f//5) % 2),
                   fill=(0, 35+j*5, 20))
    # Tree trunk
    d.rectangle((230, 385, 270, 440),
                fill="#79502b")
    # Christmas tree
    for y, width in [(230, 100),
                     (310, 145),
                     (400, 185)][::-1]:
        d.polygon(
            [(250, y-170),
             (250-width, y),
             (250+width, y)],
            fill="#075c32",
            outline="#20a85a",
            width=2
        )
    # Animated lights
    for i, (x, y) in enumerate(lights):
        c = colors[(i + f//5) % len(colors)]
        r = 4 + int(2 * math.sin(f/3 + i))
        d.ellipse((x-r, y-r, x+r, y+r), fill=c)
    # Golden star
    points = []
    for i in range(10):
        a = i * math.pi / 5 - math.pi / 2
        r = 25 if i % 2 == 0 else 11
        points.append(
            (250+r*math.cos(a), 50+r*math.sin(a))
        )
    d.polygon(points, fill="#ffdd44")
    # Falling snow
    for x, y, r, speed in snow:
        yy = (y + f * speed * H / N) % H
        d.ellipse((x-r, yy-r, x+r, yy+r),
                  fill="#e6f5ff")
    frames.append(img)
from PIL import ImageFont
font = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15
)
for i, frame in enumerate(frames):
    canvas = Image.new("RGB", (W, H + 90), "#030b07")
    canvas.paste(frame, (0, 0))
    pen = ImageDraw.Draw(canvas)
    pen.text((100, H + 12), "ercan@kali:~", font=font, fill="#39ff70")
    pen.text((100, H + 34), "$ python3 christmas.py", font=font, fill="#39ff70")
    pen.text((100, H + 56), "Christmas GIF created!", font=font, fill="#39ff70")
    frames[i] = canvas
frames[0].save(
    "christmas_kali.gif",
    save_all=True,
    append_images=frames[1:],
    duration=80,
    loop=0)
print("Christmas GIF created!")
