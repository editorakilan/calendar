import pathlib
import cv2
import numpy as np
from PIL import Image
from rembg import remove, new_session

BANNER_DIR = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\scratch\tamil-calendar-2027\Banner")
OUT_DIR = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\scratch\tamil-calendar-2027\assets\banner_sketches")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Pre-crop fractional boxes (left, top, right, bottom) to strip phone UI bars / frame edges cleanly
PRE_CROPS = {
    "Media (1).jpeg": (0.00, 0.14, 1.00, 1.00),  # trim framed photo at top wall slightly
    "Media (2).jpeg": (0.04, 0.10, 0.96, 0.87),  # strip phone gallery header & footer UI
    "Media (3).jpeg": (0.02, 0.04, 0.98, 0.98),
    "Media (4).jpeg": (0.02, 0.04, 0.98, 0.98),
    "Media (5).jpeg": (0.04, 0.04, 0.96, 0.98),
    "Media (6).jpeg": (0.02, 0.04, 0.98, 0.98),
    "Media (7).jpeg": (0.03, 0.13, 0.97, 0.86),  # strip screenshot timestamp & bottom nav bar
}

def make_pencil_paper_grain(h, w):
    """Create subtle diagonal colored-pencil hatching & tooth texture."""
    rng = np.random.default_rng(42)
    y, x = np.mgrid[0:h, 0:w]
    # Diagonal fine pencil strokes (45 deg & -35 deg)
    s1 = np.sin((x + y) * 0.85 + rng.normal(0, 0.3, (h, w))) * 0.5 + 0.5
    s2 = np.sin((x - 0.7 * y) * 1.15) * 0.5 + 0.5
    noise = rng.normal(0.0, 0.06, (h, w))
    grain = 0.94 + 0.06 * (0.6 * s1 + 0.4 * s2) + noise
    return np.clip(grain, 0.82, 1.05).astype(np.float32)

def color_pencil_sketch(bgr_img):
    """
    Convert a portrait BGR image into a refined colored-pencil sketch
    harmonized to warm parchment / temple-maroon-gold tones while preserving facial identity.
    """
    h, w = bgr_img.shape[:2]

    # 1. Edge-preserving smooth to simplify messy photo noise while keeping eyes/glasses/hair crisp
    smooth = cv2.bilateralFilter(bgr_img, d=9, sigmaColor=55, sigmaSpace=55)
    smooth = cv2.bilateralFilter(smooth, d=7, sigmaColor=40, sigmaSpace=40)

    # 2. Classic pencil sketch luminance (dodge blend + fine multi-scale contour lines)
    gray = cv2.cvtColor(smooth, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur_wide = cv2.GaussianBlur(inv, (31, 31), 0)
    blur_fine = cv2.GaussianBlur(inv, (9, 9), 0)

    dodge_wide = cv2.divide(gray, 255 - blur_wide + 1, scale=256.0)
    dodge_fine = cv2.divide(gray, 255 - blur_fine + 1, scale=256.0)

    # Fine charcoal/graphite pencil linework from DoG
    g1 = cv2.GaussianBlur(gray, (3, 3), 0).astype(np.float32)
    g2 = cv2.GaussianBlur(gray, (9, 9), 0).astype(np.float32)
    edges = np.clip((g2 - g1) * 3.2, 0, 120)
    pencil_luma = np.clip(0.65 * dodge_wide + 0.35 * dodge_fine - edges * 0.55, 25, 255).astype(np.float32)

    # Apply directional paper tooth grain
    grain = make_pencil_paper_grain(h, w)
    pencil_luma = np.clip(pencil_luma * grain, 20, 255) / 255.0

    # 3. Harmonized warm colored-pencil pigment layer (HSV + warm parchment tint)
    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 0.78, 0, 210)  # tasteful colored-pencil saturation
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.06 + 18, 0, 255)
    soft_color = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0

    # Slight warm amber/cream harmony wash so all 7 photos share one cohesive palette
    warm_wash = np.array([0.88, 0.94, 1.00], dtype=np.float32)  # BGR -> warm golden-ivory bias
    soft_color = np.clip(soft_color * warm_wash, 0, 1)

    # Blend colored pencil wash with pencil line/shading luminance
    # Deep lines pick up warm dark sepia-charcoal (#3A1A16 -> BGR 0.09, 0.10, 0.23)
    sepia_dark = np.array([0.11, 0.12, 0.24], dtype=np.float32)
    sketch_bgr = np.zeros_like(soft_color)
    for c in range(3):
        # Where pencil_luma is dark (lines/hair/shadows), lean toward warm charcoal-sepia;
        # where bright, show bright pastel colored-pencil pigment
        tone = soft_color[:, :, c] * (0.48 + 0.52 * pencil_luma)
        line_mix = np.clip((1.0 - pencil_luma) * 1.2, 0, 0.75)
        sketch_bgr[:, :, c] = tone * (1.0 - line_mix) + sepia_dark[c] * line_mix

    # Lift midtones slightly for crisp print clarity on warm cream-gold banner
    sketch_bgr = np.clip(np.power(sketch_bgr, 0.90) * 255.0, 0, 255).astype(np.uint8)
    return sketch_bgr

def feather_and_fade_bottom(rgba, fade_frac=0.14):
    """Erode 1px outer fringe, drop stray small islands, smooth alpha, and fade bottom."""
    arr = np.array(rgba).astype(np.float32)
    alpha = arr[:, :, 3]
    mask = (alpha > 145).astype(np.uint8) * 255
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    mask = cv2.erode(mask, kernel, iterations=1)
    num_lbl, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    if num_lbl > 1:
        areas = stats[1:, cv2.CC_STAT_AREA]
        max_area = areas.max()
        keep = np.zeros_like(mask)
        for lbl_idx in range(1, num_lbl):
            if stats[lbl_idx, cv2.CC_STAT_AREA] >= max_area * 0.15:
                keep[labels == lbl_idx] = 255
        mask = keep
    alpha = cv2.GaussianBlur(mask.astype(np.float32), (5, 5), 1.0)
    h = arr.shape[0]
    fade_rows = max(1, int(h * fade_frac))
    ramp = np.linspace(1.0, 0.0, fade_rows, dtype=np.float32)[:, None]
    alpha[h - fade_rows:, :] *= ramp
    arr[:, :, 3] = np.clip(alpha, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")

def main():
    sess_human = new_session("u2net_human_seg")
    sess_isnet = new_session("isnet-general-use")
    files = sorted(BANNER_DIR.glob("Media (*).jpeg"))
    print("Found banner images:", [f.name for f in files])

    for i, fpath in enumerate(files, start=1):
        im = Image.open(fpath).convert("RGB")
        w, h = im.size
        l, t, r, b = PRE_CROPS.get(fpath.name, (0, 0, 1, 1))
        im_crop = im.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        im_crop.thumbnail((900, 900), Image.Resampling.LANCZOS)

        sess = sess_isnet if i in (3, 7) else sess_human
        cutout = remove(im_crop, session=sess, post_process_mask=True)

        # 2. Apply color pencil sketch to RGB channels while preserving cutout alpha
        rgba_np = np.array(cutout)
        rgb_np = rgba_np[:, :, :3]
        bgr_np = cv2.cvtColor(rgb_np, cv2.COLOR_RGB2BGR)
        sketch_bgr = color_pencil_sketch(bgr_np)
        sketch_rgb = cv2.cvtColor(sketch_bgr, cv2.COLOR_BGR2RGB)

        out_rgba = np.dstack([sketch_rgb, rgba_np[:, :, 3]])
        out_im = Image.fromarray(out_rgba, "RGBA")

        # Crop tightly to subject bounding box first, then fade bottom smoothly
        bbox = out_im.getbbox()
        if bbox:
            out_im = out_im.crop(bbox)
        out_im = feather_and_fade_bottom(out_im, fade_frac=0.12)

        out_path = OUT_DIR / f"banner_sketch_{i}.png"
        out_im.save(out_path, "PNG")
        print(f"Saved {out_path.name}: {out_im.size}")

if __name__ == "__main__":
    main()
