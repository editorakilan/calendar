import pathlib
import cv2
import numpy as np
from PIL import Image, ImageOps

BASE_DIR = pathlib.Path(__file__).parent
TARGET_W, TARGET_H = 540, 460

def _pencil_grain(h, w):
    rng = np.random.default_rng(77)
    y, x = np.mgrid[0:h, 0:w]
    s1 = np.sin((x + y) * 0.75 + rng.normal(0, 0.28, (h, w))) * 0.5 + 0.5
    s2 = np.sin((x - 0.65 * y) * 1.05) * 0.5 + 0.5
    noise = rng.normal(0.0, 0.05, (h, w))
    grain = 0.94 + 0.06 * (0.6 * s1 + 0.4 * s2) + noise
    return np.clip(grain, 0.84, 1.05).astype(np.float32)

def _fit_cover(im, tw=TARGET_W, th=TARGET_H, crop_dict=None):
    im = ImageOps.exif_transpose(im).convert("RGB")
    sw, sh = im.size
    if crop_dict:
        x = max(0.0, min(0.95, float(crop_dict.get("x", 0.0))))
        y = max(0.0, min(0.95, float(crop_dict.get("y", 0.0))))
        cw = max(0.05, min(1.0 - x, float(crop_dict.get("w", 1.0))))
        ch = max(0.05, min(1.0 - y, float(crop_dict.get("h", 1.0))))
        box = (int(round(sw * x)), int(round(sh * y)), int(round(sw * (x + cw))), int(round(sh * (y + ch))))
        cropped = im.crop(box)
        return cropped.resize((tw, th), Image.Resampling.LANCZOS)
    scale = max(tw / sw, th / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    rs = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = max(0, (nw - tw) // 2)
    top = max(0, int((nh - th) * 0.15))
    return rs.crop((left, top, left + tw, top + th))

def _apply_parchment_vignette(bgr_float):
    h, w = bgr_float.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.5) / (w * 0.5)
    ny = (yy - h * 0.48) / (h * 0.5)
    dist = np.sqrt((nx * 0.92) ** 2 + (ny * 0.94) ** 2)

    blurred = cv2.GaussianBlur((bgr_float * 255).astype(np.uint8), (17, 17), 0).astype(np.float32) / 255.0
    blur_mix = np.clip((dist - 0.76) / 0.45, 0.0, 0.65)[:, :, None]
    out = bgr_float * (1.0 - blur_mix) + blurred * blur_mix

    parchment_bgr = np.array([214 / 255.0, 240 / 255.0, 251 / 255.0], dtype=np.float32)
    vig = np.clip((dist - 0.84) / 0.36, 0.0, 0.85)[:, :, None]
    out = out * (1.0 - vig) + parchment_bgr * vig
    return np.clip(out * 255.0, 0, 255).astype(np.uint8)

def render_variants(img_pil, out_dir: pathlib.Path, crop_dict=None):
    """Generate cropped_original.png, color_sketch.png, graphite_sketch.png, and soft_photo.png inside out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fitted = _fit_cover(img_pil, crop_dict=crop_dict)
    fitted.save(out_dir / "cropped_original.png", "PNG")
    bgr = cv2.cvtColor(np.array(fitted), cv2.COLOR_RGB2BGR)
    h, w = bgr.shape[:2]

    # 1. Soft photo vignette
    soft_f = bgr.astype(np.float32) / 255.0
    soft_out = _apply_parchment_vignette(soft_f)
    Image.fromarray(cv2.cvtColor(soft_out, cv2.COLOR_BGR2RGB)).save(out_dir / "soft_photo.png", "PNG")

    # 2. Pencil luma
    smooth = cv2.bilateralFilter(bgr, d=9, sigmaColor=50, sigmaSpace=50)
    smooth = cv2.bilateralFilter(smooth, d=7, sigmaColor=35, sigmaSpace=35)
    gray = cv2.cvtColor(smooth, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    dodge_w = cv2.divide(gray, 255 - cv2.GaussianBlur(inv, (29, 29), 0) + 1, scale=256.0)
    dodge_f = cv2.divide(gray, 255 - cv2.GaussianBlur(inv, (9, 9), 0) + 1, scale=256.0)
    g1 = cv2.GaussianBlur(gray, (3, 3), 0).astype(np.float32)
    g2 = cv2.GaussianBlur(gray, (9, 9), 0).astype(np.float32)
    edges = np.clip((g2 - g1) * 3.0, 0, 115)
    pencil_luma = np.clip(0.65 * dodge_w + 0.35 * dodge_f - edges * 0.5, 28, 255).astype(np.float32)
    pencil_luma = np.clip(pencil_luma * _pencil_grain(h, w), 22, 255) / 255.0

    # Graphite sketch (warm sepia-charcoal tint on cream paper)
    graph_bgr = np.zeros((h, w, 3), dtype=np.float32)
    cream = np.array([218 / 255.0, 240 / 255.0, 250 / 255.0], dtype=np.float32)
    dark = np.array([0.12, 0.13, 0.22], dtype=np.float32)
    for c in range(3):
        graph_bgr[:, :, c] = cream[c] * pencil_luma + dark[c] * (1.0 - pencil_luma)
    graph_out = _apply_parchment_vignette(np.clip(graph_bgr, 0, 1))
    Image.fromarray(cv2.cvtColor(graph_out, cv2.COLOR_BGR2RGB)).save(out_dir / "graphite_sketch.png", "PNG")

    # 3. Color pencil sketch synced to banner
    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 0.72, 0, 195)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.07 + 16, 0, 255)
    soft_color = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0
    soft_color = np.clip(soft_color * np.array([0.87, 0.94, 1.00], dtype=np.float32), 0, 1)
    sepia_dark = np.array([0.11, 0.12, 0.25], dtype=np.float32)
    sketch_bgr = np.zeros_like(soft_color)
    for c in range(3):
        tone = soft_color[:, :, c] * (0.48 + 0.52 * pencil_luma)
        line_mix = np.clip((1.0 - pencil_luma) * 1.15, 0, 0.72)
        sketch_bgr[:, :, c] = tone * (1.0 - line_mix) + sepia_dark[c] * line_mix
    sketch_bgr = np.clip(np.power(sketch_bgr, 0.90), 0, 1)
    color_out = _apply_parchment_vignette(sketch_bgr)
    Image.fromarray(cv2.cvtColor(color_out, cv2.COLOR_BGR2RGB)).save(out_dir / "color_sketch.png", "PNG")

def ensure_default_variants():
    """Ensure graphite_sketch and soft_photo variants exist for the 7 default Banner photos too."""
    banner_dir = BASE_DIR / "Banner"
    g_dir = BASE_DIR / "assets" / "banner_graphite"
    s_dir = BASE_DIR / "assets" / "banner_soft"
    g_dir.mkdir(parents=True, exist_ok=True)
    s_dir.mkdir(parents=True, exist_ok=True)

    from process_banner_framed import CROP_BOXES
    for i in range(1, 8):
        gp = g_dir / f"banner_graphite_{i}.png"
        sp = s_dir / f"banner_soft_{i}.png"
        if gp.exists() and sp.exists():
            continue
        src = banner_dir / f"Media ({i}).jpeg"
        if not src.exists():
            continue
        im = Image.open(src).convert("RGB")
        w, h = im.size
        l, t, r, b = CROP_BOXES.get(src.name, (0, 0, 1, 1))
        im_crop = im.crop((int(w * l), int(h * t), int(w * r), int(h * b)))
        tmp = BASE_DIR / "assets" / "_tmp_var"
        render_variants(im_crop, tmp)
        (tmp / "graphite_sketch.png").replace(gp)
        (tmp / "soft_photo.png").replace(sp)

def render_memory_portrait(img_pil, out_path: pathlib.Path, crop_dict=None, effect="photo", size=240):
    """Render a crisp 1:1 cropped memory portrait (Father/Mother/Wife/Family) with photo or sketch effect."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im = ImageOps.exif_transpose(img_pil).convert("RGB")
    sw, sh = im.size
    if crop_dict:
        x = max(0.0, min(0.95, float(crop_dict.get("x", 0.0))))
        y = max(0.0, min(0.95, float(crop_dict.get("y", 0.0))))
        cw = max(0.05, min(1.0 - x, float(crop_dict.get("w", 1.0))))
        ch = max(0.05, min(1.0 - y, float(crop_dict.get("h", 1.0))))
        box = (int(round(sw * x)), int(round(sh * y)), int(round(sw * (x + cw))), int(round(sh * (y + ch))))
        sq = im.crop(box).resize((size, size), Image.Resampling.LANCZOS)
    else:
        side = min(sw, sh)
        left = (sw - side) // 2
        top = int((sh - side) * 0.2)
        sq = im.crop((left, top, left + side, top + side)).resize((size, size), Image.Resampling.LANCZOS)

    if effect == "color_sketch":
        tmp_dir = out_path.parent / "_tmp_mem"
        bgr = cv2.cvtColor(np.array(sq), cv2.COLOR_RGB2BGR)
        smooth = cv2.bilateralFilter(bgr, d=7, sigmaColor=40, sigmaSpace=40)
        gray = cv2.cvtColor(smooth, cv2.COLOR_BGR2GRAY)
        inv = 255 - gray
        dodge = cv2.divide(gray, 255 - cv2.GaussianBlur(inv, (21, 21), 0) + 1, scale=256.0)
        luma = np.clip(dodge * _pencil_grain(size, size), 24, 255).astype(np.float32) / 255.0
        hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 0.85, 0, 210)
        hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.06 + 12, 0, 255)
        sc = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32) / 255.0
        sepia = np.array([0.12, 0.13, 0.25], dtype=np.float32)
        out = np.zeros_like(sc)
        for c in range(3):
            tone = sc[:, :, c] * (0.52 + 0.48 * luma)
            lm = np.clip((1.0 - luma) * 1.1, 0, 0.65)
            out[:, :, c] = tone * (1.0 - lm) + sepia[c] * lm
        rgb = cv2.cvtColor(np.clip(out * 255.0, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)
        Image.fromarray(rgb).save(out_path, "PNG")
        return out_path

    sq.save(out_path, "PNG")
    return out_path
