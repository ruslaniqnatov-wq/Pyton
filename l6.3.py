import math
import os
import random
import subprocess
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    print("Ошибка: не установлен Pillow. Установите его командой: pip install pillow")
    sys.exit(1)

W, H = 1600, 960
OUT_PATH = os.path.abspath("subaru_wrx_sti_turtle_py.png")

try:
    BICUBIC_RESAMPLE = Image.Resampling.BICUBIC
except AttributeError:
    BICUBIC_RESAMPLE = Image.BICUBIC


def load_font(size, bold=True):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/impact.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                pass
    return ImageFont.load_default()


def vertical_gradient(size, top_rgb, bot_rgb):
    w, h = size
    img = Image.new("RGBA", (w, h))
    px = img.load()
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(top_rgb[0] + (bot_rgb[0] - top_rgb[0]) * t)
        g = int(top_rgb[1] + (bot_rgb[1] - top_rgb[1]) * t)
        b = int(top_rgb[2] + (bot_rgb[2] - top_rgb[2]) * t)
        for x in range(w):
            px[x, y] = (r, g, b, 255)
    return img


def draw_forest_backdrop(canvas, rng):
    sky = vertical_gradient((W, int(H * 0.72)), (36, 46, 38), (58, 70, 58))
    canvas.alpha_composite(sky, (0, 0))

    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    md.rectangle([0, 180, W, 620], fill=(145, 162, 148, 32))
    mist = mist.filter(ImageFilter.GaussianBlur(45))
    canvas.alpha_composite(mist)

    for layer_idx, (y_base_min, y_base_max, h_min, h_max, step, shade) in enumerate([
        (460, 560, 260, 440, 22, (20, 28, 22, 255)),
        (510, 610, 200, 350, 30, (28, 38, 30, 255)),
    ]):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for x in range(-40, W + 40, step):
            tx = x + rng.randint(-8, 8)
            by = rng.randint(y_base_min, y_base_max)
            th = rng.randint(h_min, h_max)
            tw = rng.randint(18, 32)
            ld.rectangle([tx - 3, by - th * 0.45, tx + 3, by + 20], fill=(24, 20, 17, 255))
            for tier in range(4):
                t_top = by - th * (0.98 - tier * 0.18)
                t_bot = by - th * (0.25 - tier * 0.14)
                w_tier = tw * (0.45 + tier * 0.24)
                c_var = rng.randint(-5, 6)
                col = (
                    max(0, shade[0] + c_var),
                    max(0, shade[1] + c_var),
                    max(0, shade[2] + c_var),
                    255,
                )
                ld.polygon([(tx, t_top), (tx - w_tier, t_bot), (tx + w_tier, t_bot)], fill=col)
        if layer_idx == 0:
            layer = layer.filter(ImageFilter.GaussianBlur(1.5))
        canvas.alpha_composite(layer)


def draw_crowd_and_flags(canvas, rng):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    flags = [
        (165, 360, (215, 38, 38), (29, 78, 216), (248, 250, 252)),
        (255, 345, (30, 58, 138), (250, 204, 21), (30, 58, 138)),
        (345, 365, (215, 38, 38), (248, 250, 252), (29, 78, 216)),
        (1360, 355, (30, 58, 138), (248, 250, 252), (215, 38, 38)),
    ]
    for fx, fy, c1, c2, c3 in flags:
        d.line([(fx, fy), (fx, fy + 150)], fill=(210, 218, 226, 255), width=3)
        wave = math.sin(fx * 0.05) * 5
        d.polygon([(fx, fy + 4), (fx + 62, fy + 12 + wave), (fx + 62, fy + 24 + wave), (fx, fy + 16)], fill=c1 + (255,))
        d.polygon([(fx, fy + 16), (fx + 62, fy + 24 + wave), (fx + 62, fy + 36 + wave), (fx, fy + 28)], fill=c2 + (255,))
        d.polygon([(fx, fy + 28), (fx + 62, fy + 36 + wave), (fx + 62, fy + 48 + wave), (fx, fy + 40)], fill=c3 + (255,))

    jackets = [
        (35, 42, 54), (60, 72, 90), (130, 35, 42), (32, 66, 130),
        (155, 45, 45), (28, 110, 102), (80, 85, 95),
    ]
    for i in range(75):
        sx = 15 + i * 11.5 + rng.randint(-3, 3)
        sy = rng.randint(520, 585)
        jc = rng.choice(jackets) + (255,)
        d.rounded_rectangle([sx - 5, sy, sx + 5, sy + 24], radius=3, fill=jc, outline=(10, 14, 20, 255))
        d.ellipse([sx - 4, sy - 9, sx + 4, sy - 1], fill=(228, 198, 174, 255), outline=(10, 14, 20, 255))

    canvas.alpha_composite(layer)


def draw_gravel_track(canvas, rng):
    road = vertical_gradient((W, H - 590), (86, 80, 72), (46, 42, 37))
    canvas.alpha_composite(road, (0, 590))

    d = ImageDraw.Draw(canvas)
    d.polygon([(0, 590), (W, 565), (W, 595), (0, 622)], fill=(104, 97, 87, 255))
    d.line([(0, 675), (W, 645)], fill=(58, 53, 47, 255), width=6)
    d.line([(0, 780), (W, 745)], fill=(48, 44, 39, 255), width=7)

    for _ in range(1400):
        gx = rng.randint(0, W)
        gy = rng.randint(580, H)
        scale = 0.6 + 1.2 * ((gy - 580) / max(1, H - 580))
        rw = rng.randint(3, 14) * scale
        rh = rng.randint(2, 7) * scale
        tone = rng.randint(-28, 34)
        base = 105 if (gx + gy) % 3 else 72
        col = (
            max(18, min(195, base + tone)),
            max(16, min(188, base - 4 + tone)),
            max(14, min(180, base - 10 + tone)),
            255,
        )
        d.ellipse([gx - rw, gy - rh, gx + rw, gy + rh], fill=col)


def draw_dust_layer(canvas, rng, front=False):
    dust = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dust)

    if not front:
        for _ in range(130):
            px = rng.randint(150, 920)
            py = rng.randint(340, 760)
            r = rng.randint(24, 82)
            v = rng.randint(96, 148)
            a = rng.randint(45, 115)
            dd.ellipse([px - r, py - int(r * 0.75), px + r, py + int(r * 0.75)], fill=(v, v - 7, v - 16, a))
        dust = dust.filter(ImageFilter.GaussianBlur(10))
        canvas.alpha_composite(dust)
        dust = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dd = ImageDraw.Draw(dust)

    count = 140 if not front else 110
    for _ in range(count):
        if not front:
            dx = rng.randint(220, 1260)
            dy = rng.randint(300, 740)
        else:
            dx = rng.randint(360, 1340)
            dy = rng.randint(280, 720)
        sz = rng.randint(3, 11) if front else rng.randint(2, 8)
        verts = rng.randint(4, 6)
        pts = []
        for k in range(verts):
            ang = 2 * math.pi * k / verts + rng.uniform(-0.3, 0.3)
            rad = sz * rng.uniform(0.5, 1.2)
            pts.append((dx + math.cos(ang) * rad, dy + math.sin(ang) * rad * 0.8))
        tone = rng.randint(22, 118)
        dd.polygon(pts, fill=(tone + 12, tone + 4, max(10, tone - 6), 245), outline=(12, 10, 8, 255))

    canvas.alpha_composite(dust)


def xform_factory(cx, cy, pitch_deg):
    rad = math.radians(pitch_deg)
    ca, sa = math.cos(rad), math.sin(rad)

    def xf(lx, ly):
        return (cx + lx * ca - ly * sa, cy + lx * sa + ly * ca)

    return xf


def draw_wheel(canvas, xf, lx, ly, rx, ry, spoke_deg=18.0, scale=1.0, dimmed=False):
    w_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(w_layer)
    cx, cy = xf(lx, ly)
    rad = math.radians(7.5)
    ca, sa = math.cos(rad), math.sin(rad)

    def rot(x, y):
        x *= scale
        y *= scale
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)

    tire_pts = [rot(math.cos(2 * math.pi * i / 48) * rx, math.sin(2 * math.pi * i / 48) * ry) for i in range(48)]
    wd.polygon(tire_pts, fill=(20, 23, 28, 255), outline=(6, 8, 11, 255))

    for i in range(24):
        a = 2 * math.pi * i / 24 + math.radians(spoke_deg * 0.35)
        p1 = rot(math.cos(a) * rx * 0.89, math.sin(a) * ry * 0.89)
        p2 = rot(math.cos(a) * rx * 1.03, math.sin(a) * ry * 1.03)
        wd.line([p1, p2], fill=(46, 52, 64, 255), width=max(2, int(4 * scale)))

    side_pts = [
        rot(math.cos(2 * math.pi * i / 48) * rx * 0.85, math.sin(2 * math.pi * i / 48) * ry * 0.85)
        for i in range(48)
    ]
    wd.polygon(side_pts, fill=(31, 35, 43, 255), outline=(12, 14, 18, 255))

    drx, dry = rx * 0.56, ry * 0.56
    disc_pts = [rot(math.cos(2 * math.pi * i / 40) * drx, math.sin(2 * math.pi * i / 40) * dry) for i in range(40)]
    wd.polygon(disc_pts, fill=(104, 112, 126, 255), outline=(42, 46, 54, 255))

    cal_pts = [
        rot(drx * 0.12, -dry * 0.65),
        rot(drx * 0.82, -dry * 0.42),
        rot(drx * 0.75, dry * 0.35),
        rot(drx * 0.08, dry * 0.22),
    ]
    wd.polygon(cal_pts, fill=(220, 38, 38, 255), outline=(92, 10, 10, 255))

    rrx, rry = rx * 0.65, ry * 0.65
    rim_col = (126, 135, 148, 255) if dimmed else (188, 196, 208, 255)
    spoke_col = (154, 163, 178, 255) if dimmed else (230, 236, 244, 255)
    rim_pts = [rot(math.cos(2 * math.pi * i / 40) * rrx, math.sin(2 * math.pi * i / 40) * rry) for i in range(40)]
    wd.polygon(rim_pts, fill=rim_col, outline=(40, 46, 56, 255))

    base_a = math.radians(spoke_deg)
    for s in range(7):
        a = base_a + 2 * math.pi * s / 7
        perp = a + math.pi / 2
        hw = 4.2 * scale
        p1 = rot(math.cos(a) * rrx * 0.22 + math.cos(perp) * hw, math.sin(a) * rry * 0.22 + math.sin(perp) * hw)
        p2 = rot(math.cos(a) * rrx * 0.94 + math.cos(perp) * hw, math.sin(a) * rry * 0.94 + math.sin(perp) * hw)
        p3 = rot(math.cos(a) * rrx * 0.94 - math.cos(perp) * hw, math.sin(a) * rry * 0.94 - math.sin(perp) * hw)
        p4 = rot(math.cos(a) * rrx * 0.22 - math.cos(perp) * hw, math.sin(a) * rry * 0.22 - math.sin(perp) * hw)
        wd.polygon([p1, p2, p3, p4], fill=spoke_col, outline=(72, 80, 94, 255))

    hub_pts = [
        rot(math.cos(2 * math.pi * i / 24) * rrx * 0.24, math.sin(2 * math.pi * i / 24) * rry * 0.24)
        for i in range(24)
    ]
    wd.polygon(hub_pts, fill=(36, 41, 50, 255), outline=(10, 12, 16, 255))

    canvas.alpha_composite(w_layer)


def draw_subaru_wrx_sti(canvas):
    car_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(car_layer)
    xf = xform_factory(790, 445, -7.5)

    def wpts(local_list):
        return [xf(x, y) for x, y in local_list]

    d.polygon(wpts([(-335, 35), (-318, -72), (-296, -70), (-312, 38)]), fill=(13, 41, 94, 255), outline=(5, 17, 38, 255))
    d.polygon(wpts([(-265, 40), (-252, -65), (-232, -63), (-245, 42)]), fill=(13, 41, 94, 255), outline=(5, 17, 38, 255))
    d.polygon(
        wpts([(-412, -82), (-305, -80), (-205, -70), (-208, -52), (-308, -62), (-415, -64)]),
        fill=(32, 92, 205, 255),
        outline=(5, 17, 38, 255),
    )
    d.polygon(wpts([(-416, -64), (-404, -104), (-388, -102), (-398, -63)]), fill=(13, 41, 94, 255), outline=(5, 17, 38, 255))

    body_pts = wpts([
        (-342, 72),
        (-348, 22),
        (-325, -24),
        (-282, -74),
        (-185, -118),
        (-65, -126),
        (42, -114),
        (125, -68),
        (255, -52),
        (375, -34),
        (402, 16),
        (388, 86),
        (295, 90),
        (215, 82),
        (-195, 76),
    ])
    d.polygon(body_pts, fill=(21, 67, 153, 255), outline=(5, 17, 38, 255))

    hl_pts = wpts([
        (-182, -108),
        (-65, -116),
        (38, -104),
        (122, -62),
        (368, -28),
        (358, -14),
        (118, -48),
        (32, -88),
        (-68, -98),
        (-184, -90),
    ])
    d.polygon(hl_pts, fill=(42, 108, 226, 255))

    skirt_pts = wpts([
        (-342, 72),
        (-195, 76),
        (215, 82),
        (295, 90),
        (388, 86),
        (384, 62),
        (212, 58),
        (-192, 52),
        (-345, 48),
    ])
    d.polygon(skirt_pts, fill=(26, 31, 39, 255), outline=(8, 10, 14, 255))

    d.polygon(wpts([(-272, -66), (-192, -100), (-190, -54), (-276, -48)]), fill=(24, 33, 46, 255), outline=(8, 12, 18, 255))
    d.polygon(wpts([(-176, -102), (-30, -96), (22, -52), (-174, -54)]), fill=(32, 45, 62, 255), outline=(8, 12, 18, 255))
    d.polygon(wpts([(36, -98), (118, -62), (162, -64), (78, -102)]), fill=(48, 68, 94, 255), outline=(8, 12, 18, 255))
    d.line(wpts([(52, -92), (104, -68)]), fill=(138, 176, 224, 255), width=3)

    d.line(wpts([(-142, -56), (-106, -98)]), fill=(208, 218, 230, 255), width=4)
    d.line(wpts([(-62, -55), (-34, -96)]), fill=(208, 218, 230, 255), width=4)
    hx, hy = xf(44, -76)
    d.ellipse([hx - 15, hy - 15, hx + 15, hy + 15], fill=(248, 250, 252, 255), outline=(15, 23, 42, 255), width=2)
    d.polygon(wpts([(36, -78), (56, -76), (55, -69), (36, -71)]), fill=(30, 41, 59, 255))

    d.polygon(wpts([(-92, -120), (-26, -118), (-22, -133), (-88, -135)]), fill=(11, 15, 22, 255), outline=(5, 7, 10, 255))
    d.polygon(wpts([(158, -58), (246, -48), (254, -66), (166, -76)]), fill=(15, 45, 102, 255), outline=(5, 17, 38, 255))
    d.polygon(wpts([(168, -60), (240, -52), (245, -62), (173, -70)]), fill=(8, 11, 15, 255))

    grille_pts = wpts([(266, -18), (368, -8), (362, 28), (260, 18)])
    d.polygon(grille_pts, fill=(10, 14, 20, 255), outline=(148, 163, 184, 255), width=2)
    for i in range(1, 9):
        t = i / 9.0
        xt = 266 + t * (368 - 266)
        yt = -18 + t * (-8 - (-18))
        xb = 260 + t * (362 - 260)
        yb = 18 + t * (28 - 18)
        d.line([xf(xt, yt), xf(xb, yb)], fill=(38, 48, 62, 255), width=1)
    d.line(wpts([(272, -12), (358, 22)]), fill=(226, 232, 240, 255), width=4)

    d.polygon(wpts([(256, -34), (338, -24), (334, 8), (252, -2)]), fill=(219, 234, 254, 255), outline=(15, 23, 42, 255), width=2)
    d.polygon(wpts([(264, -26), (330, -18), (328, -4), (262, -12)]), fill=(248, 250, 252, 255))
    d.line(wpts([(270, -16), (322, -10)]), fill=(96, 165, 250, 255), width=3)

    d.polygon(wpts([(242, 26), (286, 31), (283, 52), (239, 47)]), fill=(226, 232, 240, 255), outline=(15, 23, 42, 255), width=2)
    d.polygon(wpts([(338, 36), (378, 41), (375, 62), (335, 57)]), fill=(226, 232, 240, 255), outline=(15, 23, 42, 255), width=2)
    d.polygon(wpts([(290, 34), (332, 39), (328, 68), (286, 63)]), fill=(10, 13, 18, 255), outline=(51, 65, 85, 255), width=2)
    d.polygon(wpts([(270, 52), (284, 54), (282, 68), (268, 66)]), fill=(220, 38, 38, 255), outline=(127, 29, 29, 255))

    for wx, wy, rx, ry in [(-190, 74, 76, 74), (215, 80, 74, 72)]:
        arch = []
        for i in range(25):
            a = math.pi + math.pi * i / 24
            arch.append(xf(wx + math.cos(a) * (rx + 12), wy + math.sin(a) * (ry + 12)))
        d.polygon(arch, fill=(11, 14, 19, 255), outline=(4, 6, 8, 255))

    canvas.alpha_composite(car_layer)

    draw_wheel(canvas, xf, -190, 74, 70, 68, spoke_deg=22.0, scale=1.0, dimmed=False)
    draw_wheel(canvas, xf, 215, 80, 68, 66, spoke_deg=54.0, scale=1.0, dimmed=False)
    draw_wheel(canvas, xf, 275, 58, 56, 54, spoke_deg=14.0, scale=0.78, dimmed=True)

    t_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(t_layer)

    plate = wpts([(-64, -8), (-20, -6), (-22, 48), (-66, 46)])
    td.polygon(plate, fill=(250, 204, 21, 255), outline=(15, 23, 42, 255), width=2)

    f_big = load_font(34, bold=True)
    f_med = load_font(20, bold=True)
    f_sm = load_font(14, bold=True)

    def centered_text(lx, ly, txt, font, fill):
        x, y = xf(lx, ly)
        bbox = td.textbbox((0, 0), txt, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        td.text((x - tw / 2, y - th / 2), txt, font=font, fill=fill)

    centered_text(-43, 20, "55", f_big, (15, 23, 42, 255))
    centered_text(-152, 24, "TURTLE PY", f_big, (255, 255, 255, 255))
    centered_text(196, -34, "TURTLE PY", f_med, (248, 250, 252, 255))
    centered_text(198, -14, "WRX STI", f_sm, (251, 113, 133, 255))
    centered_text(-242, -12, "CUSCO", f_sm, (56, 189, 248, 255))
    centered_text(-108, -4, "ADVAN", f_sm, (248, 113, 113, 255))
    centered_text(-130, 62, "SUBARU", f_sm, (203, 213, 225, 255))
    centered_text(196, 22, "PIAA", f_sm, (255, 255, 255, 255))
    centered_text(354, 28, "PIAA", f_sm, (255, 255, 255, 255))
    centered_text(196, 46, "PIRELLI", f_sm, (250, 204, 21, 255))
    centered_text(22, -108, "SUBARU", f_sm, (255, 255, 255, 255))

    t_rot = t_layer.rotate(7.5, resample=BICUBIC_RESAMPLE, center=(790, 445))
    canvas.alpha_composite(t_rot)


def main():
    rng = random.Random(20261202)
    canvas = Image.new("RGBA", (W, H), (21, 28, 23, 255))

    draw_forest_backdrop(canvas, rng)
    draw_crowd_and_flags(canvas, rng)
    draw_gravel_track(canvas, rng)
    draw_dust_layer(canvas, rng, front=False)
    draw_subaru_wrx_sti(canvas)
    draw_dust_layer(canvas, rng, front=True)

    canvas.convert("RGB").save(OUT_PATH, quality=95)
    print(f"Сохранено: {OUT_PATH}")

    try:
        import pygame

        pygame.init()
        scr = pygame.display.set_mode((1280, 768))
        pygame.display.set_caption("Subaru WRX STI — TURTLE PY")
        img = pygame.image.load(OUT_PATH)
        scaled = pygame.transform.smoothscale(img, (1280, 768))
        running = True
        clock = pygame.time.Clock()
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                    event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ):
                    running = False
            scr.blit(scaled, (0, 0))
            pygame.display.flip()
            clock.tick(30)
        pygame.quit()
    except ImportError:
        if sys.platform.startswith("win"):
            os.startfile(OUT_PATH)
        elif sys.platform == "darwin":
            subprocess.run(["open", OUT_PATH], check=False)
        else:
            subprocess.run(["xdg-open", OUT_PATH], check=False)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Ошибка при выполнении: {type(exc).__name__}: {exc}")
        sys.exit(1)