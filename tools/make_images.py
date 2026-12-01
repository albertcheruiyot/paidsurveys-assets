"""Generates branded 1024x512 notification images (style A). Usage: python make_images.py <font_dir> <out_dir>"""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_DIR, OUT = sys.argv[1], sys.argv[2]
W, H = 1024, 512
GREEN_900 = (11, 81, 50); GREEN_800 = (11, 122, 67); GREEN_600 = (15, 157, 88)
MINT = (205, 239, 217); MINT_100 = (227, 246, 234); GOLD = (255, 209, 92); GOLD_TEXT = (92, 61, 0); WHITE = (255, 255, 255)
ON_DARK = (189, 232, 206)

def font(weight, size):
    return ImageFont.truetype(f"{FONT_DIR}/jakarta_{weight}.ttf", size)

def base():
    img = Image.new("RGB", (W, H), GREEN_900)
    d = ImageDraw.Draw(img)
    # soft decorative circles
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse((640, -180, 1240, 420), fill=(15, 157, 88, 90))
    g.ellipse((-200, 300, 260, 760), fill=(15, 157, 88, 60))
    glow = glow.filter(ImageFilter.GaussianBlur(30))
    img.paste(glow, (0, 0), glow)
    return img, ImageDraw.Draw(img)

def coin(d, cx, cy, r, label="$", size=None):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOLD)
    d.ellipse((cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), outline=(240, 180, 40), width=6)
    f = font("extrabold", size or int(r * 1.05))
    d.text((cx, cy + 4), label, font=f, fill=GOLD_TEXT, anchor="mm")

def pill(d, x, y, text, bg, fg, size=34, pad=22):
    f = font("bold", size)
    w = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + w + pad * 2, y + size + pad * 1.2), radius=40, fill=bg)
    d.text((x + pad, y + pad * 0.6 + size / 2), text, font=f, fill=fg, anchor="lm")
    return x + w + pad * 2

def card(d, x, y, w, h, amount, sub):
    d.rounded_rectangle((x, y, x + w, y + h), radius=28, fill=WHITE)
    d.rounded_rectangle((x + 22, y + 22, x + 132, y + h - 22), radius=20, fill=MINT_100)
    d.text((x + 77, y + h / 2), amount, font=font("extrabold", 34), fill=GREEN_900, anchor="mm")
    d.text((x + 156, y + h / 2 - 16), "Quick survey", font=font("bold", 30), fill=(16, 36, 26), anchor="lm")
    d.text((x + 156, y + h / 2 + 22), sub, font=font("medium", 24), fill=(83, 103, 92), anchor="lm")

def headline(d, lines, x=72, y=150, size=64, color=WHITE):
    for i, t in enumerate(lines):
        d.text((x, y + i * (size + 10)), t, font=font("extrabold", size), fill=color)

def save(img, name):
    img.save(f"{OUT}/{name}.png", optimize=True)

# 1. Welcome bonus (pre-registration + welcome reminders)
img, d = base()
pill(d, 72, 86, "WELCOME BONUS", GOLD, GOLD_TEXT, size=28)
headline(d, ["Claim your", "$5 bonus"], y=170, size=76)
d.text((72, 370), "Sign up · 5 quick questions", font=font("semibold", 32), fill=ON_DARK)
coin(d, 800, 260, 150, "$5", size=120)
save(img, "welcome_bonus")

# 2. Earning opportunity
img, d = base()
headline(d, ["Get paid for", "your opinions"], y=110, size=70)
d.text((72, 290), "Short surveys · PayPal or bank", font=font("semibold", 32), fill=ON_DARK)
card(d, 560, 90, 400, 120, "$1.20", "8 min · ★ 4.6")
card(d, 600, 230, 380, 120, "$0.65", "4 min · ★ 4.8")
coin(d, 560, 400, 70)
save(img, "earn_surveys")

# 3. High-paying survey
img, d = base()
pill(d, 72, 86, "HIGH-PAYING", GOLD, GOLD_TEXT, size=28)
headline(d, ["A great survey", "is waiting"], y=170, size=70)
card(d, 600, 190, 380, 130, "$$$", "Open before it fills")
save(img, "high_paying")

# 4. Streak
img, d = base()
headline(d, ["Keep your", "streak going"], y=150, size=74)
d.text((72, 340), "One survey today", font=font("semibold", 34), fill=ON_DARK)
for i in range(7):
    cx = 600 + i * 56
    d.ellipse((cx - 20, 236, cx + 20, 276), fill=GOLD if i < 5 else (28, 107, 69))
# flame
fx, fy = 790, 150
d.polygon([(fx, fy - 70), (fx + 50, fy + 10), (fx + 30, fy + 60), (fx - 30, fy + 60), (fx - 50, fy + 10)], fill=GOLD)
d.ellipse((fx - 50, fy - 10, fx + 50, fy + 70), fill=GOLD)
d.ellipse((fx - 24, fy + 18, fx + 24, fy + 66), fill=(255, 150, 40))
save(img, "streak")

# 5. Win-back
img, d = base()
headline(d, ["New surveys", "are waiting"], y=150, size=74)
d.text((72, 340), "Your balance is safe", font=font("semibold", 34), fill=ON_DARK)
card(d, 580, 120, 400, 120, "$0.90", "6 min · New")
card(d, 620, 262, 360, 120, "$1.10", "9 min · New")
save(img, "winback")

# 6. Referral
img, d = base()
pill(d, 72, 86, "REFER & EARN", GOLD, GOLD_TEXT, size=28)
headline(d, ["$2 for every", "friend"], y=170, size=72)
d.text((72, 360), "When they finish 5 surveys", font=font("semibold", 32), fill=ON_DARK)
for i, (cx, cy) in enumerate([(700, 220), (860, 220), (780, 330)]):
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=MINT if i < 2 else GOLD)
    d.text((cx, cy + 4), "+$2" if i == 2 else "•", font=font("extrabold", 44 if i == 2 else 60), fill=GREEN_900 if i < 2 else GOLD_TEXT, anchor="mm")
save(img, "referral")

# 7. Credited
img, d = base()
headline(d, ["Money added", "to your balance"], y=150, size=66)
d.text((72, 330), "Keep the good answers coming", font=font("semibold", 32), fill=ON_DARK)
coin(d, 820, 256, 140, "+$", size=96)
save(img, "credited")
print("ok")
