"""Render output.txt as a video: the plot, seed axis, minimap, and password row."""

import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "motion.mp4")
FPS = 30

W, H = 1100, 740
SCALE = 2
HOLD_FRAMES = 28  # same count at 30 fps, so every pause lasts the same
MOVE_FRAMES = 32


def load_inputs():
    paths = []
    with open(os.path.join(HERE, "output.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                paths.append([int(part) for part in line.split(",")])
    seed = "grbnkwpq"
    with open(os.path.join(HERE, "data.txt"), encoding="utf-8") as f:
        for line in f:
            if line.lower().startswith("seed:"):
                seed = line.split(":", 1)[1].strip()
    return paths, seed


def hsl(h, s, l):
    h %= 360
    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    if h < 60:
        r, g, b = c, x, 0
    elif h < 120:
        r, g, b = x, c, 0
    elif h < 180:
        r, g, b = 0, c, x
    elif h < 240:
        r, g, b = 0, x, c
    elif h < 300:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x
    m = l - c / 2
    return tuple(int(round((v + m) * 255)) for v in (r, g, b))


def blend(bg, fg, a):
    return tuple(int(bg[i] * (1 - a) + fg[i] * a) for i in range(3))


def sample(path, step):
    last = len(path) - 1
    s = 0 if step < 0 else last if step > last else step
    i = int(s)
    if i >= last:
        return path[last]
    u = s - i
    return path[i] * (1 - u) + path[i + 1] * u


def reveal_of(path, step):
    last = len(path) - 1
    s = 0 if step < 0 else last if step > last else step
    i = int(s)
    if path[i] < len(SEED):
        return 1.0
    if i < last and path[i + 1] < len(SEED):
        return s - i
    return 0.0


def width_of(xs):
    return max(max(xs) - min(xs), 8) * 1.72


def camera(paths, step, max_step):
    xs = [sample(p, step) for p in paths]
    lo, hi = min(xs), max(xs)
    mid = (lo + hi) / 2
    i = max(0, min(max_step, int(step)))
    u = 0 if i >= max_step else step - i
    keys = [width_of([sample(p, k) for p in paths]) for k in (i, min(max_step, i + 1))]
    width = max(keys[0] * (1 - u) + keys[1] * u, width_of(xs))
    left = mid - width / 2
    right = mid + width / 2
    if lo >= 0 and left < -0.55:
        left = -0.55
        right = hi + max(1.15, (hi - lo) * 0.18)
        if right - left < 9:
            right = left + 9
    return xs, (left, right)


def format_pos(x):
    nearest = round(x)
    if abs(x - nearest) < 0.045:
        return str(nearest)
    return f"{x:.1f}"


def nice_step(span):
    raw = span / 7
    if raw <= 0 or not math.isfinite(raw):
        return 1
    pow10 = 10 ** math.floor(math.log10(raw))
    err = raw / pow10
    mult = 5 if err >= 5 else 2 if err >= 2 else 1
    return mult * pow10


def font_at(path, size):
    return ImageFont.truetype(path, size)


def render(paths, step, fonts, domain_max):
    n = len(paths)
    max_step = max(len(p) for p in paths) - 1
    sw, sh = W * SCALE, H * SCALE
    page = (16, 18, 24)
    card = (23, 27, 36)
    plot_bg = (14, 18, 24)
    im = Image.new("RGB", (sw, sh), page)
    draw = ImageDraw.Draw(im)
    s = SCALE

    gutter = 168 * s
    plot = (gutter, 36 * s, (W - 186) * s, 470 * s)
    axis_y = plot[1] + plot[3]
    mini = (plot[0], axis_y + 44 * s, plot[2], 26 * s)
    xs, cam = camera(paths, step, max_step)
    colors = [hsl(188 + (0 if n == 1 else i / (n - 1)) * 164, 0.74, 0.64) for i in range(n)]

    def xp(x):
        return plot[0] + (x - cam[0]) / (cam[1] - cam[0]) * plot[2]

    draw.rounded_rectangle([12 * s, 12 * s, sw - 12 * s, mini[1] + mini[3] + 14 * s], radius=14 * s, fill=card)
    draw.rectangle([plot[0], plot[1], plot[0] + plot[2], plot[1] + plot[3]], fill=plot_bg)

    span = cam[1] - cam[0]
    if span <= 80:
        k = int(cam[0] - 0.5) - 1
        guard = 0
        while k - 0.5 <= cam[1] and guard < 200:
            odd = (k % 2 + 2) % 2 == 1
            in_seed = 0 <= k < len(SEED)
            if in_seed:
                color = blend(plot_bg, (156, 214, 184), 0.42 if odd else 0.18)
            else:
                color = blend(plot_bg, (190, 204, 226), 0.20 if odd else 0.06)
            x0 = max(plot[0], min(plot[0] + plot[2], xp(k - 0.5)))
            x1 = max(plot[0], min(plot[0] + plot[2], xp(k + 0.5)))
            if x1 > x0:
                draw.rectangle([x0, plot[1], x1, plot[1] + plot[3]], fill=color)
            edge = xp(k - 0.5)
            if plot[0] <= edge <= plot[0] + plot[2]:
                draw.line([(edge, plot[1]), (edge, plot[1] + plot[3])], fill=blend(plot_bg, (232, 228, 218), 0.34), width=s)
            k += 1
            guard += 1

    ys = [plot[1] + (i + 0.5) * plot[3] / n for i in range(n)]
    pxs = [xp(x) for x in xs]
    if n > 1:
        draw.line(list(zip(pxs, ys)), fill=blend(plot_bg, (255, 255, 255), 0.16), width=6 * s, joint="curve")
    for i in range(n - 1):
        draw.line([(pxs[i], ys[i]), (pxs[i + 1], ys[i + 1])], fill=colors[i], width=3 * s, joint="curve")

    r = 11 * s
    for i in range(n):
        draw.ellipse([pxs[i] - r, ys[i] - r, pxs[i] + r, ys[i] + r], fill=colors[i], outline=(12, 14, 18), width=2 * s)
        draw.text((pxs[i], ys[i]), str(i), font=fonts["dot"], fill=(16, 18, 24), anchor="mm")

    draw.text((16 * s, 18 * s), "№", font=fonts["small"], fill=(150, 156, 166))
    draw.text((plot[0] - 12 * s, 18 * s), "позиция", font=fonts["small"], fill=(150, 156, 166), anchor="ra")
    for i in range(n):
        draw.text((18 * s, ys[i]), f"{i:02d}", font=fonts["index"], fill=(170, 176, 186), anchor="lm")
        draw.text((plot[0] - 12 * s, ys[i]), format_pos(xs[i]), font=fonts["pos"], fill=colors[i], anchor="rm")

    px_per = plot[2] / span
    step_tick = nice_step(span)
    draw.line([(plot[0], axis_y + s), (plot[0] + plot[2], axis_y + s)], fill=(90, 96, 108), width=s)
    k = math.ceil(cam[0] / step_tick) * step_tick
    last_right = -1e18
    while k <= cam[1] + 1e-6:
        x = xp(k)
        shown = 0 if abs(k) < 1e-6 else k
        as_int = abs(shown - round(shown)) < 1e-6
        iv = int(round(shown))
        in_seed = as_int and 0 <= iv < len(SEED) and px_per > 22 * s
        label = f"{iv} {SEED[iv]}" if in_seed else str(iv if as_int else int(round(shown)))
        tw = fonts["axis"].getlength(label)
        if plot[0] + 4 * s <= x - tw / 2 and x + tw / 2 <= plot[0] + plot[2] - 4 * s and x - tw / 2 > last_right + 8 * s:
            last_right = x + tw / 2
            fill = (176, 214, 190) if in_seed else (210, 214, 220)
            draw.text((x, axis_y + 8 * s), label, font=fonts["axis"], fill=fill, anchor="mt")
        k += step_tick

    log_max = math.log10(domain_max + 1)

    def log_px(value):
        return mini[0] + math.log10(max(0, value) + 1) / log_max * mini[2]

    bar_top = mini[1]
    bar_h = 18 * s
    draw.rounded_rectangle(
        [mini[0], bar_top, mini[0] + mini[2], bar_top + bar_h],
        radius=6 * s,
        fill=(18, 23, 34),
    )
    seed_r = log_px(len(SEED) - 0.5)
    draw.rectangle(
        [mini[0], bar_top, max(mini[0] + 2 * s, seed_r), bar_top + bar_h],
        fill=blend((18, 23, 34), (140, 196, 168), 0.55),
    )
    for i, x in enumerate(xs):
        mx = log_px(x)
        draw.rectangle([mx - s, bar_top + 4 * s, mx + 2 * s, bar_top + bar_h - 4 * s], fill=colors[i])
    c0 = log_px(max(0, cam[0]))
    c1 = log_px(max(0, cam[1]))
    if c1 - c0 < 5 * s:
        mid = (c0 + c1) / 2
        c0, c1 = mid - 2.5 * s, mid + 2.5 * s
    draw.rectangle([c0, bar_top + s, c1, bar_top + bar_h - s], outline=(232, 228, 218), width=max(1, s))

    def decade_label(value, exp):
        if value == 0:
            return "0"
        if exp < 3:
            return str(value)
        sup = "⁰¹²³⁴⁵⁶⁷⁸⁹"
        return "10" + "".join(sup[int(d)] for d in str(exp))

    ticks = [0]
    exp = 1
    while 10 ** exp <= domain_max:
        ticks.append(10 ** exp)
        exp += 1
    last_right = -1e18
    right_edge = mini[0] + mini[2]
    for value in ticks:
        mx = min(log_px(value), right_edge)
        label = decade_label(value, int(round(math.log10(value))) if value else 0)
        tw = fonts["small"].getlength(label)
        anchor = "mt"
        tx = mx
        if tx + tw / 2 > right_edge:
            anchor = "rt"
            tx = right_edge
        left_edge = tx - (tw if anchor == "rt" else tw / 2)
        if left_edge < last_right + 6 * s:
            continue
        last_right = tx + (0 if anchor == "rt" else tw / 2)
        draw.line([(mx, bar_top + bar_h), (mx, bar_top + bar_h + 4 * s)], fill=(140, 146, 156), width=s)
        draw.text((tx, bar_top + bar_h + 6 * s), label, font=fonts["small"], fill=(186, 192, 202), anchor=anchor)

    reveals = [reveal_of(p, step) for p in paths]
    letters = [SEED[p[-1]] for p in paths]
    arrived = sum(v >= 1 for v in reveals)
    word = "".join(letters[i] if reveals[i] > 0.72 else "·" for i in range(n))
    label = f"Пароль собрался: {word}" if arrived == n else f"Пароль по мере прихода в зерно · на месте {arrived} из {n}"
    draw.text((28 * s, mini[1] + mini[3] + 36 * s), label, font=fonts["label"], fill=(186, 192, 202), anchor="lt")

    cell_w, cell_h, gap = 42 * s, 48 * s, 6 * s
    row_w = n * cell_w + (n - 1) * gap
    x0 = (sw - row_w) / 2
    y0 = mini[1] + mini[3] + 58 * s
    for i in range(n):
        x = x0 + i * (cell_w + gap)
        on = reveals[i] > 0.72
        box = [x, y0, x + cell_w, y0 + cell_h]
        if on:
            draw.rounded_rectangle(box, radius=8 * s, fill=colors[i])
            draw.text((x + cell_w / 2, y0 + cell_h / 2), letters[i], font=fonts["cell"], fill=(16, 18, 24), anchor="mm")
        else:
            draw.rounded_rectangle(box, radius=8 * s, outline=colors[i], width=2 * s)
            draw.text((x + cell_w / 2, y0 + cell_h / 2), "·", font=fonts["cell"], fill=(120, 126, 136), anchor="mm")

    return im.resize((W, H), Image.Resampling.LANCZOS)


def main():
    global SEED
    paths, SEED = load_inputs()
    max_step = max(len(p) for p in paths) - 1
    domain_max = max(max(p) for p in paths)
    fonts = {
        "dot": font_at(r"C:\Windows\Fonts\segoeuib.ttf", 11 * SCALE),
        "small": font_at(r"C:\Windows\Fonts\segoeui.ttf", 11 * SCALE),
        "index": font_at(r"C:\Windows\Fonts\consola.ttf", 13 * SCALE),
        "pos": font_at(r"C:\Windows\Fonts\consolab.ttf", 13 * SCALE),
        "axis": font_at(r"C:\Windows\Fonts\consola.ttf", 12 * SCALE),
        "label": font_at(r"C:\Windows\Fonts\segoeui.ttf", 15 * SCALE),
        "cell": font_at(r"C:\Windows\Fonts\segoeuib.ttf", 20 * SCALE),
    }

    clips = []
    for s in range(max_step):
        clips.append((render(paths, s, fonts, domain_max), HOLD_FRAMES))
        for k in range(1, MOVE_FRAMES):
            clips.append((render(paths, s + k / MOVE_FRAMES, fonts, domain_max), 1))
    clips.append((render(paths, max_step, fonts, domain_max), HOLD_FRAMES))
    write_mp4(clips)


def write_mp4(clips):
    import imageio_ffmpeg

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg, "-y",
        "-f", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-an",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "18",
        "-movflags", "+faststart",
        OUT,
    ]
    log_path = OUT + ".ffmpeg.log"
    with open(log_path, "w", encoding="utf-8") as log:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log)
        total = 0
        for im, repeat in clips:
            data = im.convert("RGB").tobytes()
            for _ in range(repeat):
                proc.stdin.write(data)
                total += 1
        proc.stdin.close()
        code = proc.wait()
    if code != 0:
        with open(log_path, encoding="utf-8") as log:
            raise RuntimeError(log.read()[-2000:])
    os.remove(log_path)
    print(f"wrote {OUT} frames={total} fps={FPS} seconds={total / FPS:.1f}")


if __name__ == "__main__":
    main()
