"""Generate original (copyright-free) animated GIFs and MP3 sounds for both clients."""
import math, random, struct, sys
from PIL import Image, ImageDraw
import lameenc

base = sys.argv[1]
W, H, FRAMES = 320, 240, 16
random.seed(7)


def steam(d, x, t, phase, colour):
    pts = []
    for i in range(30):
        y = 95 - i * 2.6 - (t * 3 % 20)
        pts.append((x + 7 * math.sin(i / 4 + phase + t / 2.5), y))
    d.line(pts, fill=colour, width=4, joint="curve")


def bread_gif(path):
    frames = []
    for t in range(FRAMES):
        im = Image.new("RGB", (W, H), (251, 246, 238))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 180, W, H], fill=(217, 185, 140))              # wooden board
        bob = 2 * math.sin(t / FRAMES * 2 * math.pi)                  # gentle "rise"
        d.ellipse([60, 105 - bob, 260, 195], fill=(139, 90, 43))       # loaf crust
        d.ellipse([72, 112 - bob, 248, 180], fill=(176, 118, 60))      # crust highlight
        for k in range(4):                                             # score marks
            x = 105 + k * 35
            d.arc([x - 18, 120 - bob, x + 18, 165 - bob], 200, 320, fill=(240, 214, 170), width=5)
        for i, x in enumerate((120, 160, 200)):                        # steam
            shade = 215 + int(20 * math.sin(t / 3 + i))
            steam(d, x, t, i * 2, (shade, shade, shade))
        frames.append(im)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=90, loop=0)


def food_gif(path):
    leaves = [(random.uniform(0, 2 * math.pi), random.uniform(10, 55), random.choice(
        [(76, 140, 60), (110, 170, 80), (150, 30, 60), (230, 230, 210), (60, 110, 45)])) for _ in range(40)]
    frames = []
    for t in range(FRAMES):
        im = Image.new("RGB", (W, H), (244, 248, 241))
        d = ImageDraw.Draw(im)
        d.ellipse([70, 40, 250, 220], fill=(255, 255, 255), outline=(156, 197, 143), width=6)  # plate
        d.ellipse([95, 65, 225, 195], fill=(245, 245, 240))
        spin = t / FRAMES * 2 * math.pi
        for ang, r, col in leaves:                                     # rotating salad
            a = ang + spin
            cx, cy = 160 + r * math.cos(a), 130 + r * math.sin(a)
            d.ellipse([cx - 9, cy - 6, cx + 9, cy + 6], fill=col)
        for i, x in enumerate((130, 190)):                             # steam
            shade = 200 + int(25 * math.sin(t / 3 + i))
            steam(d, x, t, i * 3, (shade, shade, shade))
        frames.append(im)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=90, loop=0)


RATE = 44100


def write_mp3(path, samples):
    pcm = b"".join(struct.pack("<h", max(-32767, min(32767, int(s * 32767)))) for s in samples)
    enc = lameenc.Encoder()
    enc.set_bit_rate(128); enc.set_in_sample_rate(RATE); enc.set_channels(1); enc.set_quality(2)
    open(path, "wb").write(enc.encode(pcm) + enc.flush())


def bread_sound(path):
    """Knife sawing through a crusty loaf: rhythmic filtered-noise strokes with crackles."""
    out, prev = [], 0.0
    for n in range(int(RATE * 4)):
        t = n / RATE
        stroke = max(0.0, math.sin(t * 2 * math.pi * 1.6)) ** 2          # back-and-forth strokes
        prev = 0.7 * prev + 0.3 * random.uniform(-1, 1)                   # low-pass noise
        crackle = random.uniform(-1, 1) if random.random() < 0.002 else 0.0
        out.append(0.45 * stroke * prev + 0.6 * crackle)
    write_mp3(path, out)


def food_sound(path):
    """Cafe kitchen: frying sizzle plus cutlery/plate clinks."""
    clinks = [0.4, 1.3, 1.9, 2.8, 3.4]
    out, prev = [], 0.0
    for n in range(int(RATE * 4)):
        t = n / RATE
        prev = 0.2 * prev + 0.8 * random.uniform(-1, 1)                   # bright sizzle
        s = 0.12 * prev * (0.7 + 0.3 * math.sin(t * 7))
        for c in clinks:
            if t >= c:
                dt = t - c
                s += 0.35 * math.exp(-dt * 18) * (math.sin(2 * math.pi * 2600 * dt) + 0.5 * math.sin(2 * math.pi * 4100 * dt))
        out.append(s)
    write_mp3(path, out)


bread_gif(f"{base}/lucas-loaves/media/bread.gif")
bread_sound(f"{base}/lucas-loaves/media/bread.mp3")
food_gif(f"{base}/bryans-cafe/media/food.gif")
food_sound(f"{base}/bryans-cafe/media/food.mp3")
print("media created")
