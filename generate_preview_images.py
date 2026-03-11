"""Generate preview/demo images for README and extension store."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), "images")

FONT_PATHS = [
    "/Users/eggfly/Library/Fonts/UbuntuMono-B.ttf",
    "/System/Library/Fonts/Menlo.ttc",
]

def load_font(size):
    for fp in FONT_PATHS:
        try:
            return ImageFont.truetype(fp, size)
        except Exception:
            continue
    return ImageFont.load_default()

def rounded_rect(draw, box, radius, **kwargs):
    draw.rounded_rectangle(box, radius=radius, **kwargs)

def draw_capsule_badge(draw, x, y, text, font, inverse=True,
                       bg=(60, 60, 60), fg=(255, 255, 255),
                       pad_h=24, pad_v=12, radius=None):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    w = tw + pad_h * 2
    h = th + pad_v * 2
    if radius is None:
        radius = h // 2

    bx0, by0 = x - w // 2, y - h // 2
    bx1, by1 = bx0 + w, by0 + h

    if inverse:
        rounded_rect(draw, [bx0, by0, bx1, by1], radius, fill=bg)
        draw.text((x, y), text, fill=fg, font=font, anchor="mm")
    else:
        rounded_rect(draw, [bx0, by0, bx1, by1], radius, fill=fg, outline=bg, width=2)
        draw.text((x, y), text, fill=bg, font=font, anchor="mm")

    return w, h


def gen_preview():
    """Main preview image showing the plugin UI concept."""
    W, H = 800, 500
    img = Image.new('RGB', (W, H), (30, 30, 30))
    draw = ImageDraw.Draw(img)

    # PCB green background area
    draw.rounded_rectangle([30, 30, W-30, H-30], radius=12, fill=(0, 80, 40))

    # grid dots (PCB feel)
    for gx in range(50, W-30, 20):
        for gy in range(50, H-30, 20):
            draw.point((gx, gy), fill=(0, 100, 50))

    font_lg = load_font(42)
    font_md = load_font(30)
    font_sm = load_font(22)

    silk = (220, 220, 220)
    pcb = (0, 80, 40)

    # Row 1: inverse badges (filled bg, hollow text)
    label_font = load_font(16)
    draw.text((120, 62), "-- Inverse --", fill=(180, 220, 180), font=label_font, anchor="mm")
    draw_capsule_badge(draw, 200, 110, " 3V3 ", font_lg, inverse=True, bg=silk, fg=pcb)
    draw_capsule_badge(draw, 450, 110, " GND ", font_lg, inverse=True, bg=silk, fg=pcb)
    draw_capsule_badge(draw, 650, 110, " 5V ", font_lg, inverse=True, bg=silk, fg=pcb)

    # Row 2: normal badges (outline, text on PCB)
    draw.text((120, 172), "-- Normal --", fill=(180, 220, 180), font=label_font, anchor="mm")
    draw_capsule_badge(draw, 200, 220, " USB-C ", font_md, inverse=False, bg=silk, fg=pcb)
    draw_capsule_badge(draw, 450, 220, " HDMI ", font_md, inverse=False, bg=silk, fg=pcb)
    draw_capsule_badge(draw, 650, 220, " SPI ", font_md, inverse=False, bg=silk, fg=pcb)

    # Row 3: mix of both styles
    draw_capsule_badge(draw, 180, 330, " Rev 1.0 ", font_sm, inverse=False, bg=silk, fg=pcb)
    draw_capsule_badge(draw, 480, 330, " CyberFold ", font_md, inverse=True, bg=silk, fg=pcb)

    draw_capsule_badge(draw, 350, 430, " 14500 Li-Battery ", font_sm, inverse=True,
                       bg=silk, fg=pcb, pad_h=20, pad_v=10)

    img.save(os.path.join(OUT_DIR, "preview.png"), "PNG")
    print("preview.png saved")


def gen_example_3v3():
    W, H = 300, 120
    img = Image.new('RGB', (W, H), (0, 80, 40))
    draw = ImageDraw.Draw(img)
    font = load_font(48)
    draw_capsule_badge(draw, W//2, H//2, " 3V3 ", font, inverse=True,
                       bg=(220, 220, 220), fg=(0, 80, 40))
    img.save(os.path.join(OUT_DIR, "example_3v3.png"), "PNG")
    print("example_3v3.png saved")


def gen_example_gnd():
    W, H = 300, 120
    img = Image.new('RGB', (W, H), (0, 80, 40))
    draw = ImageDraw.Draw(img)
    font = load_font(48)
    draw_capsule_badge(draw, W//2, H//2, " GND ", font, inverse=True,
                       bg=(220, 220, 220), fg=(0, 80, 40))
    img.save(os.path.join(OUT_DIR, "example_gnd.png"), "PNG")
    print("example_gnd.png saved")


def gen_example_multi():
    W, H = 400, 180
    img = Image.new('RGB', (W, H), (0, 80, 40))
    draw = ImageDraw.Draw(img)
    font_lg = load_font(36)
    font_sm = load_font(22)
    draw_capsule_badge(draw, W//2, 55, " USB-C x1, A x2 ", font_lg, inverse=True,
                       bg=(220, 220, 220), fg=(0, 80, 40))
    draw_capsule_badge(draw, W//2, 130, " CyberFold Rev 1.0 ", font_sm, inverse=True,
                       bg=(220, 220, 220), fg=(0, 80, 40))
    img.save(os.path.join(OUT_DIR, "example_multi.png"), "PNG")
    print("example_multi.png saved")


if __name__ == "__main__":
    gen_preview()
    gen_example_3v3()
    gen_example_gnd()
    gen_example_multi()
    print("All preview images generated!")
