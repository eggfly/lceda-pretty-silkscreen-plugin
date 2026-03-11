"""Generate plugin logo: capsule badge with subtle PCB grid decorations."""
from PIL import Image, ImageDraw, ImageFont
import os, math

SIZE = 512
CX, CY = SIZE // 2, SIZE // 2
BG_COLOR = (74, 144, 217)
BADGE_COLOR = (255, 255, 255)
TEXT_COLOR = (74, 144, 217)

img = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# --- Background: soft rounded square ---
draw.rounded_rectangle([16, 16, SIZE-16, SIZE-16], radius=80, fill=(240, 247, 255))

# --- Subtle PCB grid dots ---
grid_color = (200, 220, 240, 90)
grid_step = 28
for gx in range(grid_step, SIZE, grid_step):
    for gy in range(grid_step, SIZE, grid_step):
        dx = abs(gx - CX)
        dy = abs(gy - CY)
        if dy < 100 and dx < 200:
            continue
        draw.ellipse([gx-1, gy-1, gx+1, gy+1], fill=grid_color)

# --- Corner fiducial marks (PCB alignment markers) ---
fid_color = (180, 210, 240)
fid_r = 8
fid_ring = 14
fid_margin = 52
corners = [
    (fid_margin, fid_margin),
    (SIZE - fid_margin, fid_margin),
    (fid_margin, SIZE - fid_margin),
    (SIZE - fid_margin, SIZE - fid_margin),
]
for fx, fy in corners:
    draw.ellipse([fx-fid_ring, fy-fid_ring, fx+fid_ring, fy+fid_ring],
                 outline=fid_color, width=2)
    draw.ellipse([fx-fid_r//2, fy-fid_r//2, fx+fid_r//2, fy+fid_r//2],
                 fill=fid_color)

# --- Thin border line (PCB board edge) ---
draw.rounded_rectangle([32, 32, SIZE-32, SIZE-32], radius=68,
                        outline=(195, 218, 240), width=1)

# --- Font ---
font_paths = [
    "/Users/eggfly/Library/Fonts/UbuntuMono-B.ttf",
    "/System/Library/Fonts/Menlo.ttc",
]
font = None
for fp in font_paths:
    try:
        font = ImageFont.truetype(fp, 58)
        break
    except Exception:
        continue
if font is None:
    font = ImageFont.load_default()

# --- Two capsule badges ---
PADDING_X = 82
BADGE_H = 120
GAP = 24
total_h = BADGE_H * 2 + GAP
top_y = CY - total_h // 2

# Badge 1 (top): normal — white fill, colored text (hollow style)
b1_x0, b1_y0 = PADDING_X, top_y
b1_x1, b1_y1 = SIZE - PADDING_X, top_y + BADGE_H
b1_r = BADGE_H // 2

draw.rounded_rectangle([b1_x0+3, b1_y0+3, b1_x1+3, b1_y1+3],
                        radius=b1_r, fill=(30, 70, 130, 40))
draw.rounded_rectangle([b1_x0, b1_y0, b1_x1, b1_y1],
                        radius=b1_r, fill=BG_COLOR)
inner_pad = 10
draw.rounded_rectangle([b1_x0+inner_pad, b1_y0+inner_pad,
                         b1_x1-inner_pad, b1_y1-inner_pad],
                        radius=max((BADGE_H - inner_pad*2)//2, 8),
                        fill=BADGE_COLOR)
draw.text((CX, b1_y0 + BADGE_H//2), "MyText", fill=TEXT_COLOR, font=font, anchor="mm")

# Badge 2 (bottom): inverse — colored fill, white text
b2_x0, b2_y0 = PADDING_X, top_y + BADGE_H + GAP
b2_x1, b2_y1 = SIZE - PADDING_X, b2_y0 + BADGE_H
b2_r = BADGE_H // 2

draw.rounded_rectangle([b2_x0+3, b2_y0+3, b2_x1+3, b2_y1+3],
                        radius=b2_r, fill=(30, 70, 130, 40))
draw.rounded_rectangle([b2_x0, b2_y0, b2_x1, b2_y1],
                        radius=b2_r, fill=BG_COLOR)
draw.text((CX, b2_y0 + BADGE_H//2), "MyText", fill=(255, 255, 255), font=font, anchor="mm")

# --- Subtitle ---
try:
    small_font = ImageFont.truetype(font_paths[0], 32)
except Exception:
    small_font = ImageFont.load_default()
draw.text((CX, b2_y1 + 32), "Pretty Silkscreen", fill=(120, 165, 210), font=small_font, anchor="mm")

out_path = os.path.join(os.path.dirname(__file__), "images", "logo.png")
img.save(out_path, "PNG")
print(f"Logo saved: {out_path} ({SIZE}x{SIZE})")
