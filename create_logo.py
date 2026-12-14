import cv2
import numpy as np
from PIL import Image, ImageDraw

def draw_fingerprint_shield_logo():
    # Create 512x512 canvas with dark navy background
    w, h = 512, 512
    img = Image.new('RGBA', (w, h), (10, 15, 30, 255))
    draw = ImageDraw.Draw(img)

    # 1. Circuit Board Lines in Background (Cyan)
    cyan_dim = (0, 180, 220, 120)
    for y in range(80, 440, 40):
        draw.line([(30, y), (120, y)], fill=cyan_dim, width=3)
        draw.ellipse([(20, y-5), (30, y+5)], outline=cyan_dim, width=2)
        draw.line([(390, y), (480, y)], fill=cyan_dim, width=3)
        draw.ellipse([(480, y-5), (490, y+5)], outline=cyan_dim, width=2)

    # 2. Draw Shield Outline (Cyan & Electric Blue Glow)
    shield_pts = [
        (256, 60),    # Top Center
        (420, 100),   # Top Right
        (400, 320),   # Mid Right
        (256, 450),   # Bottom Point
        (112, 320),   # Mid Left
        (92, 100)     # Top Left
    ]

    # Outer Glow Shield
    draw.polygon(shield_pts, outline=(0, 229, 255, 255), width=8)

    # Inner Shield Fill
    draw.polygon(shield_pts, fill=(15, 28, 55, 220), outline=(0, 180, 255, 200), width=4)

    # 3. Draw Fingerprint Loops inside Shield
    cx, cy = 256, 240
    cyan_bright = (0, 240, 255, 255)

    for r in range(20, 110, 15):
        # Arched fingerprint ridges
        bbox = [cx - r, cy - r*1.3, cx + r, cy + r*1.1]
        draw.arc(bbox, start=140, end=40, fill=cyan_bright, width=5)

    img.save("static/logo.png")
    print("[✔] Created static/logo.png successfully!")

if __name__ == "__main__":
    draw_fingerprint_shield_logo()
