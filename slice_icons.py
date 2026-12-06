import pathlib
from collections import deque
from PIL import Image

SRC = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\brain\de29de86-2070-4acb-aca9-8b40b917fd77\tamil_icons_sheet_1796529473978.jpg")
OUT_DIR = pathlib.Path(r"C:\Users\akilan\.gemini\antigravity\scratch\tamil-calendar-2027\assets")
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAMES = [
    ["nandi", "shiva", "murugan"],
    ["ganesha", "perumal", "krishna"],
    ["lakshmi", "pongal", "lamp"],
]

def remove_outer_white(img, thresh=240):
    """Flood-fill from all 4 edges through near-white pixels so inner whites stay opaque."""
    rgba = img.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    visited = [[False] * w for _ in range(h)]
    q = deque()

    def is_bg(r, g, b):
        return r >= thresh and g >= thresh and b >= thresh

    for x in range(w):
        for y in (0, h - 1):
            r, g, b, _ = px[x, y]
            if is_bg(r, g, b):
                visited[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if not visited[y][x]:
                r, g, b, _ = px[x, y]
                if is_bg(r, g, b):
                    visited[y][x] = True
                    q.append((x, y))

    while q:
        cx, cy = q.popleft()
        px[cx, cy] = (255, 255, 255, 0)
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                r, g, b, _ = px[nx, ny]
                if is_bg(r, g, b):
                    visited[ny][nx] = True
                    q.append((nx, ny))

    # Soften 1px anti-aliased fringe
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            r, g, b, a = px[x, y]
            if a > 0 and r > 228 and g > 228 and b > 228:
                # If touching transparent pixel, fade alpha smoothly
                if any(px[nx, ny][3] == 0 for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                    lum = (r + g + b) / 3.0
                    new_a = max(0, min(255, int((255 - lum) * 6)))
                    px[x, y] = (r, g, b, new_a)

    bbox = rgba.getbbox()
    if bbox:
        rgba = rgba.crop(bbox)
    return rgba

def main():
    im = Image.open(SRC)
    w, h = im.size
    cw, ch = w // 3, h // 3
    for row in range(3):
        for col in range(3):
            x0 = col * cw
            y0 = row * ch
            x1 = (col + 1) * cw if col < 2 else w
            y1 = (row + 1) * ch if row < 2 else h
            cell = im.crop((x0, y0, x1, y1))
            clean = remove_outer_white(cell)
            out_p = OUT_DIR / f"{NAMES[row][col]}.png"
            clean.save(out_p, "PNG")
            print(f"Saved {out_p.name}: {clean.size}")

if __name__ == "__main__":
    main()
