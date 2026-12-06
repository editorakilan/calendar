import pathlib
import cv2
import numpy as np
from PIL import Image

BANNER_DIR = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\scratch\tamil-calendar-2027\Banner")
OUT_DIR = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\scratch\tamil-calendar-2027\assets\banner_framed")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Carefully tuned portrait-focused crops (left, top, right, bottom) -> zero phone UI, full faces & headroom
CROP_BOXES = {
    "Media (1).jpeg": (0.00, 0.16, 1.00, 0.92),  # Couple upper portrait (strips framed wall art)
    "Media (2).jpeg": (0.06, 0.088, 0.94, 0.49), # Upper portrait against tree (full head + zero screen bar)
    "Media (3).jpeg": (0.02, 0.18, 0.98, 0.96),  # Couple street portrait (centers both faces)
    "Media (4).jpeg": (0.02, 0.05, 0.98, 0.94),  # Man portrait (full head + chin + shirt)
    "Media (5).jpeg": (0.04, 0.04, 0.96, 0.76),  # Woman smiling upper portrait
    "Media (6).jpeg": (0.02, 0.12, 0.98, 0.94),  # Couple coastal fort portrait
    "Media (7).jpeg": (0.03, 0.16, 0.97, 0.84),  # Woman smiling heart gesture (strips phone UI)
}

TARGET_W, TARGET_H = 540, 460  # Balanced portrait-friendly frame for the compact 40%-smaller banner

def make_pencil_paper_grain(h, w):
    rng = np.random.default_rng(77)
    y, x = np.mgrid[0:h, 0:w]
    s1 = np.sin((x + y) * 0.75 + rng.normal(0, 0.28, (h, w))) * 0.5 + 0.5
    s2 = np.sin((x - 0.65 * y) * 1.05) * 0.5 + 0.5
    noise = rng.normal(0.0, 0.05, (h, w))
    grain = 0.94 + 0.06 * (0.6 * s1 + 0.4 * s2) + noise
    return np.clip(grain, 0.84, 1.05).astype(np.float32)

def color_pencil_with_banner_sync(bgr_img):
    h, w = bgr_img.shape[:2]

    # 1. Smooth skin & simplify noisy background while keeping facial details sharp
    smooth = cv2.bilateralFilter(bgr_img, d=9, sigmaColor=50, sigmaSpace=50)
    smooth = cv2.bilateralFilter(smooth, d=7, sigmaColor=35, sigmaSpace=35)

    # 2. Pencil shading & fine contour lines
    gray = cv2.cvtColor(smooth, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur_wide = cv2.GaussianBlur(inv, (29, 29), 0)
    blur_fine = cv2.GaussianBlur(inv, (9, 9), 0)

    dodge_wide = cv2.divide(gray, 255 - blur_wide + 1, scale=256.0)
    dodge_fine = cv2.divide(gray, 255 - blur_fine + 1, scale=256.0)

    g1 = cv2.GaussianBlur(gray, (3, 3), 0).astype(np.float32)
    g2 = cv2.GaussianBlur(gray, (9, 9), 0).astype(np.float32)
    edges = np.clip((g2 - g1) * 3.0, 0, 115)
    pencil_luma = np.clip(0.65 * dodge_wide + 0.35 * dodge_fine - edges * 0.5, 28, 255).astype(np.float32)

    grain = make_pencil_paper_grain(h, w)
    pencil_luma = np.clip(pencil_luma * grain, 22, 255) / 255.0

    # 3. Warm harmonized colored-pencil pigment (synced with warm champagne-ivory #FBF0D6 banner)
    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 0.72, 0, 195)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.07 + 16, 0, 255)
    soft_color = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0

    warm_wash = np.array([0.87, 0.94, 1.00], dtype=np.float32)  # warm ivory-gold tint
    soft_color = np.clip(soft_color * warm_wash, 0, 1)

    sepia_dark = np.array([0.11, 0.12, 0.25], dtype=np.float32)
    sketch_bgr = np.zeros_like(soft_color)
    for c in range(3):
        tone = soft_color[:, :, c] * (0.48 + 0.52 * pencil_luma)
        line_mix = np.clip((1.0 - pencil_luma) * 1.15, 0, 0.72)
        sketch_bgr[:, :, c] = tone * (1.0 - line_mix) + sepia_dark[c] * line_mix

    sketch_bgr = np.clip(np.power(sketch_bgr, 0.90), 0, 1)

    # 4. Soft artistic parchment vignette & gentle outer-edge blur/blend (zero damaged edges!)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.5) / (w * 0.5)
    ny = (yy - h * 0.48) / (h * 0.5)
    dist = np.sqrt((nx * 0.92) ** 2 + (ny * 0.94) ** 2)

    # Soft focus blur on outer periphery so subjects pop cleanly
    blurred = cv2.GaussianBlur((sketch_bgr * 255).astype(np.uint8), (17, 17), 0).astype(np.float32) / 255.0
    blur_mix = np.clip((dist - 0.76) / 0.45, 0.0, 0.65)[:, :, None]
    sketch_bgr = sketch_bgr * (1.0 - blur_mix) + blurred * blur_mix

    # Blend outer edges smoothly toward warm parchment cream (#FBF0D6 -> BGR: 214, 240, 251)
    parchment_bgr = np.array([214 / 255.0, 240 / 255.0, 251 / 255.0], dtype=np.float32)
    vig = np.clip((dist - 0.84) / 0.36, 0.0, 0.85)[:, :, None]
    sketch_bgr = sketch_bgr * (1.0 - vig) + parchment_bgr * vig

    return np.clip(sketch_bgr * 255.0, 0, 255).astype(np.uint8)

def fit_cover(im, tw, th):
    """Resize and crop cleanly to target (tw, th) preserving aspect ratio and headroom."""
    sw, sh = im.size
    scale = max(tw / sw, th / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    im_rs = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = max(0, (nw - tw) // 2)
    top = max(0, int((nh - th) * 0.04))  # preserve full head and hair at top
    return im_rs.crop((left, top, left + tw, top + th))

def main():
    files = sorted(BANNER_DIR.glob("Media (*).jpeg"))
    print("Processing intact framed sketches:", [f.name for f in files])
    for i, fpath in enumerate(files, start=1):
        im = Image.open(fpath).convert("RGB")
        w, h = im.size
        l, t, r, b = CROP_BOXES.get(fpath.name, (0, 0, 1, 1))
        im_crop = im.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        im_fit = fit_cover(im_crop, TARGET_W, TARGET_H)

        bgr = cv2.cvtColor(np.array(im_fit), cv2.COLOR_RGB2BGR)
        sketch_bgr = color_pencil_with_banner_sync(bgr)
        sketch_rgb = cv2.cvtColor(sketch_bgr, cv2.COLOR_BGR2RGB)

        out_path = OUT_DIR / f"banner_framed_{i}.png"
        Image.fromarray(sketch_rgb, "RGB").save(out_path, "PNG")
        print(f"Saved {out_path.name}: {(TARGET_W, TARGET_H)}")

if __name__ == "__main__":
    main()
