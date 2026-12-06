import json
import os
import pathlib
import shutil
import subprocess
import uuid
from flask import Flask, jsonify, render_template, request, send_file, send_from_directory
from PIL import Image, ImageOps

from panchangam_engine import compute_year_panchangam
from calendar_renderer import (
    render_month_html, build_calendar_css, render_full_document,
    THEMES, PAPER_SIZES, FONT_CSS_MAP
)
from banner_effects import render_variants, ensure_default_variants, render_memory_portrait

BASE_DIR = pathlib.Path(__file__).parent
MEMORIES_FILE = BASE_DIR / "memories.json"
SETTINGS_FILE = BASE_DIR / "studio_settings.json"
UPLOADS_DIR = BASE_DIR / "uploads"
BANNERS_UP_DIR = UPLOADS_DIR / "banners"
LOGOS_UP_DIR = UPLOADS_DIR / "logos"
MEM_PICS_UP_DIR = UPLOADS_DIR / "memories"
FONTS_UP_DIR = UPLOADS_DIR / "fonts"
BANNER_BG_UP_DIR = UPLOADS_DIR / "banner_bgs"
EXPORTS_DIR = BASE_DIR / "exports"

for d in (UPLOADS_DIR, BANNERS_UP_DIR, LOGOS_UP_DIR, MEM_PICS_UP_DIR, FONTS_UP_DIR, BANNER_BG_UP_DIR, EXPORTS_DIR):
    d.mkdir(parents=True, exist_ok=True)

DEFAULT_SETTINGS = {
    "year": 2027,
    "calendar_name": "AKVP",
    "calendar_subtitle": "தமிழ் மாத காலண்டர்  •  TAMIL MONTHLY WALL CALENDAR",
    "tamil_sub_custom": "",
    "title_font": "Castellar",
    "title_font_pt": 31,
    "title_bold": True,
    "title_italic": False,
    "title_underline": False,
    "title_style_fx": "gradient",
    "location": {"name": "சென்னை", "lat": 13.0827, "lon": 80.2707, "tz_offset_min": 330},
    "banner_text_align": "center",
    "banner_text_x": 0,
    "banner_text_y": 0,
    "banner_bg_mode": "theme",
    "banner_color_1": "#FFFDF8",
    "banner_color_2": "#EED5A3",
    "banner_bg_image": "",
    "banner_bg_opacity": 0.9,
    "title_color": "",
    "sub_color": "",
    "placed_logos": [{"id": "pl_1", "logo_id": "gopuram", "size_cm": 0.90, "shape": "badge", "x": 6, "y": 50}],
    "custom_banner_texts": [],
    "theme": "maroon_gold",
    "paper_size": "21x30.5cm",
    "banner_mode": "color_sketch",
    "banner_frame": "matted",
    "banner_height_cm": 3.7,
    "banner_pic_width_cm": 4.15,
    "banner_pic_height_cm": 3.42,
    "pic_frame_px": 3,
    "pic_radius_px": 8,
    "empty_cell_timings": True,
    "show_year_badge": True,
    "grid_orientation": "vertical",
    "banner_assignments": {},
    "banner_adjustments": {},
    "crop_version": 0,
    "logo_id": "gopuram",
    "grid_height_cm": 16.6,
    "date_font_pt": 47.5,
    "tamil_date_pt": 7.5,
    "cell_text_pt": 4.4,
    "icon_size_cm": 1.02,
    "icon_pos_x": 0.0,
    "icon_pos_y": 0.0,
    "almanac_font_pt": 5.75,
}

DEFAULT_MEMORIES = [
    {"id": "sample_1", "month": 1, "day": 15, "year": None, "title": "Happy Birthday Priya", "category": "birthday"},
    {"id": "sample_2", "month": 5, "day": 12, "year": None, "title": "Happy Anniversary Appa", "category": "anniversary"},
]

app = Flask(__name__, template_folder="templates", static_folder="static")

def load_settings():
    if SETTINGS_FILE.exists():
        try:
            saved = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
            merged = dict(DEFAULT_SETTINGS)
            merged.update(saved)
            return merged
        except Exception:
            pass
    return dict(DEFAULT_SETTINGS)

def save_settings(s):
    SETTINGS_FILE.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")

def load_memories():
    if MEMORIES_FILE.exists():
        try:
            return json.loads(MEMORIES_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    MEMORIES_FILE.write_text(json.dumps(DEFAULT_MEMORIES, ensure_ascii=False, indent=2), encoding="utf-8")
    return list(DEFAULT_MEMORIES)

def save_memories(mems):
    MEMORIES_FILE.write_text(json.dumps(mems, ensure_ascii=False, indent=2), encoding="utf-8")

def list_banners():
    items = []
    for folder in sorted(BANNERS_UP_DIR.iterdir()):
        if folder.is_dir() and (folder / "color_sketch.png").exists():
            meta_p = folder / "meta.json"
            lbl = folder.name
            if meta_p.exists():
                lbl = json.loads(meta_p.read_text(encoding="utf-8")).get("name", folder.name)
            items.append({
                "id": folder.name,
                "label": lbl,
                "thumb": f"/uploads/banners/{folder.name}/color_sketch.png",
            })
    return items

def list_logos():
    items = [
        {"id": "gopuram", "label": "Temple Gopuram (Default)", "thumb": ""},
        {"id": "none", "label": "No Logo", "thumb": ""},
    ]
    for f in sorted(LOGOS_UP_DIR.iterdir()):
        if f.is_file():
            items.append({"id": f.name, "label": f.name, "thumb": f"/uploads/logos/{f.name}"})
    return items

ALLOWED_FONTS = {
    "CASTELAR.TTF": pathlib.Path(r"C:\Windows\Fonts\CASTELAR.TTF"),
    "FELIXTI.TTF": pathlib.Path(r"C:\Windows\Fonts\FELIXTI.TTF"),
    "COPRGTB.TTF": pathlib.Path(r"C:\Windows\Fonts\COPRGTB.TTF"),
    "GARABD.TTF": pathlib.Path(r"C:\Windows\Fonts\GARABD.TTF"),
    "LCALLIG.TTF": pathlib.Path(r"C:\Windows\Fonts\LCALLIG.TTF"),
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/fonts/<font_name>")
def serve_fonts(font_name):
    fpath = ALLOWED_FONTS.get(font_name)
    if not fpath or not fpath.exists():
        return ("Font not found", 404)
    return send_file(fpath, mimetype="font/ttf")

@app.route("/assets/<path:filename>")
def serve_assets(filename):
    return send_from_directory(BASE_DIR / "assets", filename)

@app.route("/uploads/<path:filename>")
def serve_uploads(filename):
    return send_from_directory(UPLOADS_DIR, filename)

def list_memory_pics():
    items = []
    for f in sorted(MEM_PICS_UP_DIR.iterdir()):
        if f.is_file() and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp") and not f.stem.endswith("_orig"):
            meta_p = MEM_PICS_UP_DIR / f"{f.stem}_meta.json"
            lbl = f.name
            if meta_p.exists():
                try:
                    lbl = json.loads(meta_p.read_text(encoding="utf-8")).get("name", f.name)
                except Exception:
                    pass
            items.append({
                "id": f.name,
                "label": lbl,
                "thumb": f"/uploads/memories/{f.name}",
            })
    return items

def list_custom_fonts():
    items = []
    for f in sorted(FONTS_UP_DIR.iterdir()):
        if f.is_file() and f.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2"):
            items.append({"id": f.name, "label": f.stem})
    return items

def list_banner_bgs():
    items = []
    for f in sorted(BANNER_BG_UP_DIR.iterdir()):
        if f.is_file() and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            items.append({"id": f.name, "label": f.name, "thumb": f"/uploads/banner_bgs/{f.name}"})
    return items

@app.route("/api/state", methods=["GET"])
def api_state():
    return jsonify({
        "settings": load_settings(),
        "memories": load_memories(),
        "banners": list_banners(),
        "logos": list_logos(),
        "memory_pics": list_memory_pics(),
        "custom_fonts": list_custom_fonts(),
        "banner_bgs": list_banner_bgs(),
        "themes": list(THEMES.keys()),
        "fonts": list(FONT_CSS_MAP.keys()),
        "paper_sizes": list(PAPER_SIZES.keys()),
    })

@app.route("/api/upload-font", methods=["POST"])
def api_upload_font():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No font file"}), 400
    ext = pathlib.Path(f.filename).suffix.lower()
    if ext not in (".ttf", ".otf", ".woff", ".woff2"):
        return jsonify({"error": "Unsupported font extension"}), 400
    safe_stem = "".join(c for c in pathlib.Path(f.filename).stem if c.isalnum() or c in "_- ")[:24].strip() or "CustomFont"
    fid = f"{safe_stem}_{uuid.uuid4().hex[:6]}{ext}"
    f.save(FONTS_UP_DIR / fid)
    return jsonify({"ok": True, "font_id": fid, "label": safe_stem, "custom_fonts": list_custom_fonts()})

@app.route("/api/upload-banner-bg", methods=["POST"])
def api_upload_banner_bg():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No image"}), 400
    ext = pathlib.Path(f.filename).suffix.lower()
    if ext not in (".png", ".jpg", ".jpeg", ".webp"):
        ext = ".png"
    bid = f"bg_{uuid.uuid4().hex[:8]}{ext}"
    f.save(BANNER_BG_UP_DIR / bid)
    return jsonify({"ok": True, "bg_id": bid, "banner_bgs": list_banner_bgs()})

@app.route("/api/settings", methods=["POST"])
def api_save_settings():
    data = request.get_json(force=True)
    s = load_settings()
    s.update(data)
    save_settings(s)
    return jsonify({"ok": True, "settings": s})

@app.route("/api/memories", methods=["POST"])
def api_save_memories():
    data = request.get_json(force=True)
    mems = data.get("memories", [])
    save_memories(mems)
    return jsonify({"ok": True, "memories": mems})

@app.route("/api/render", methods=["POST"])
def api_render():
    payload = request.get_json(force=True)
    settings = payload.get("settings") or load_settings()
    memories = payload.get("memories")
    if memories is None:
        memories = load_memories()

    year = max(1900, min(2100, int(settings.get("year", 2027))))
    settings["year"] = year
    month_param = payload.get("month", 1)  # 1..12 or "all"

    year_data = compute_year_panchangam(year, loc=settings.get("location"))
    if month_param == "all":
        m_list = list(range(1, 13))
    else:
        m_list = [max(1, min(12, int(month_param)))]

    html_pages = "".join(
        render_month_html(year_data[str(m)], settings, memories, inline_b64=False)
        for m in m_list
    )
    css = build_calendar_css(settings, for_print=False)
    return jsonify({"html": html_pages, "css": css, "year": year})

@app.route("/api/upload-banner", methods=["POST"])
def api_upload_banner():
    files = request.files.getlist("files")
    if not files:
        return jsonify({"error": "No files uploaded"}), 400
    created = []
    for f in files:
        if not f.filename:
            continue
        bid = f"up_{uuid.uuid4().hex[:8]}"
        out_dir = BANNERS_UP_DIR / bid
        out_dir.mkdir(parents=True, exist_ok=True)
        im = ImageOps.exif_transpose(Image.open(f.stream)).convert("RGB")
        im.save(out_dir / "original.png", "PNG")
        render_variants(im, out_dir)
        (out_dir / "meta.json").write_text(json.dumps({"name": f.filename[:28]}), encoding="utf-8")
        created.append({
            "id": bid,
            "label": f.filename[:28],
            "thumb": f"/uploads/banners/{bid}/color_sketch.png",
        })
    return jsonify({"ok": True, "created": created, "banners": list_banners()})

def _resolve_banner_source_path(banner_id: str):
    if not banner_id:
        return None
    up_dir = BANNERS_UP_DIR / banner_id
    for cand in ("original.png", "soft_photo.png", "color_sketch.png"):
        p = up_dir / cand
        if p.exists():
            return p
    return None

@app.route("/api/banner-source/<banner_id>", methods=["GET"])
def api_banner_source(banner_id):
    p = _resolve_banner_source_path(banner_id)
    if not p:
        return ("Source image not found", 404)
    return send_file(p)

@app.route("/api/crop-banner", methods=["POST"])
def api_crop_banner():
    payload = request.get_json(force=True)
    banner_id = payload.get("banner_id", "")
    crop = payload.get("crop")
    src = _resolve_banner_source_path(banner_id)
    if not src or not crop:
        return jsonify({"error": "Invalid banner or crop"}), 400
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    render_variants(im, BANNERS_UP_DIR / banner_id, crop_dict=crop)

    s = load_settings()
    s["crop_version"] = int(s.get("crop_version", 0) or 0) + 1
    save_settings(s)
    return jsonify({"ok": True, "crop_version": s["crop_version"], "banners": list_banners()})

@app.route("/api/delete-banner", methods=["POST"])
def api_delete_banner():
    import shutil
    payload = request.get_json(force=True)
    banner_id = str(payload.get("banner_id", "")).strip()
    if not banner_id or not banner_id.startswith("up_") or "/" in banner_id or "\\" in banner_id:
        return jsonify({"error": "Invalid banner id"}), 400
    target_dir = (BANNERS_UP_DIR / banner_id).resolve()
    if target_dir.parent != BANNERS_UP_DIR.resolve() or not target_dir.exists():
        return jsonify({"error": "Banner not found"}), 404
    shutil.rmtree(target_dir, ignore_errors=True)
    s = load_settings()
    assign = s.get("banner_assignments") or {}
    for k, v in list(assign.items()):
        if v == banner_id:
            assign[k] = ""
    s["banner_assignments"] = assign
    save_settings(s)
    return jsonify({"ok": True, "banners": list_banners(), "settings": s})

@app.route("/api/upload-memory-pic", methods=["POST"])
def api_upload_memory_pic():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No picture uploaded"}), 400
    pid = f"mem_{uuid.uuid4().hex[:8]}.png"
    stem = pid.rsplit(".", 1)[0]
    effect = request.form.get("effect", "photo")
    crop_raw = request.form.get("crop", "")
    crop = json.loads(crop_raw) if crop_raw else None

    im = ImageOps.exif_transpose(Image.open(f.stream)).convert("RGB")
    im.save(MEM_PICS_UP_DIR / f"{stem}_orig.png", "PNG")
    out_p = MEM_PICS_UP_DIR / pid
    render_memory_portrait(im, out_p, crop_dict=crop, effect=effect)
    (MEM_PICS_UP_DIR / f"{stem}_meta.json").write_text(
        json.dumps({"name": f.filename[:28], "effect": effect}), encoding="utf-8"
    )
    return jsonify({
        "ok": True,
        "photo_id": pid,
        "thumb": f"/uploads/memories/{pid}",
        "memory_pics": list_memory_pics(),
    })

@app.route("/api/crop-memory-pic", methods=["POST"])
def api_crop_memory_pic():
    payload = request.get_json(force=True)
    photo_id = payload.get("photo_id", "")
    crop = payload.get("crop")
    effect = payload.get("effect", "photo")
    stem = photo_id.rsplit(".", 1)[0]
    orig_p = MEM_PICS_UP_DIR / f"{stem}_orig.png"
    target_p = MEM_PICS_UP_DIR / photo_id
    src = orig_p if orig_p.exists() else target_p
    if not src.exists():
        return jsonify({"error": "Memory image not found"}), 404
    im = Image.open(src).convert("RGB")
    render_memory_portrait(im, target_p, crop_dict=crop, effect=effect)
    return jsonify({"ok": True, "photo_id": photo_id, "memory_pics": list_memory_pics()})

@app.route("/api/memory-pic-source/<photo_id>", methods=["GET"])
def api_memory_pic_source(photo_id):
    stem = photo_id.rsplit(".", 1)[0]
    orig_p = MEM_PICS_UP_DIR / f"{stem}_orig.png"
    p = orig_p if orig_p.exists() else (MEM_PICS_UP_DIR / photo_id)
    if not p.exists():
        return ("Not found", 404)
    return send_file(p)

@app.route("/api/upload-logo", methods=["POST"])
def api_upload_logo():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No logo uploaded"}), 400
    ext = pathlib.Path(f.filename).suffix.lower()
    if ext not in (".png", ".jpg", ".jpeg", ".svg", ".webp"):
        ext = ".png"
    lid = f"logo_{uuid.uuid4().hex[:8]}{ext}"
    f.save(LOGOS_UP_DIR / lid)
    return jsonify({"ok": True, "logo_id": lid, "logos": list_logos()})

def _find_chrome_bin():
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and pathlib.Path(env_bin).exists():
        return env_bin
    for cand in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("chrome"),
    ):
        if cand and pathlib.Path(cand).exists():
            return str(cand)
    return None

def _build_pdf_for_months(settings, memories, months_filter=None):
    year = max(1900, min(2100, int(settings.get("year", 2027))))
    settings["year"] = year
    year_data = compute_year_panchangam(year, loc=settings.get("location"))
    full_html = render_full_document(year_data, settings, memories, months_filter=months_filter, for_print=True)
    job_id = uuid.uuid4().hex[:8]
    html_p = EXPORTS_DIR / f"cal_{year}_{job_id}.html"
    pdf_p = EXPORTS_DIR / f"AKVP_Tamil_Calendar_{year}_{job_id}.pdf"
    html_p.write_text(full_html, encoding="utf-8")

    chrome_exe = _find_chrome_bin()
    if not chrome_exe:
        return None, None, year
    prof_dir = BASE_DIR / "cache" / "chrome_pdf_prof"
    prof_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        chrome_exe,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--user-data-dir={prof_dir}",
        f"--print-to-pdf={pdf_p}",
        html_p.as_uri(),
    ]
    subprocess.run(cmd, check=True, timeout=60)
    return pdf_p, html_p, year

@app.route("/api/export-pdf", methods=["POST"])
def api_export_pdf():
    payload = request.get_json(force=True)
    settings = payload.get("settings") or load_settings()
    memories = payload.get("memories")
    if memories is None:
        memories = load_memories()
    save_settings(settings)
    save_memories(memories)

    pdf_p, html_p, year = _build_pdf_for_months(settings, memories, months_filter=None)
    if not pdf_p:
        return jsonify({"error": "Headless Chrome/Chromium binary not found on server; please use Print Preview -> Save as PDF in your browser."}), 501
    cal_name = (settings.get("calendar_name") or "AKVP").replace(" ", "_")
    dl_name = f"{cal_name}_Tamil_Calendar_{year}.pdf"
    return send_file(pdf_p, as_attachment=True, download_name=dl_name, mimetype="application/pdf")

@app.route("/api/export-jpeg", methods=["POST"])
def api_export_jpeg():
    import zipfile
    import pypdfium2
    payload = request.get_json(force=True)
    settings = payload.get("settings") or load_settings()
    memories = payload.get("memories")
    if memories is None:
        memories = load_memories()
    save_settings(settings)
    save_memories(memories)

    month_param = payload.get("month")
    m_filter = [int(month_param)] if (month_param and month_param != "all") else None
    pdf_p, html_p, year = _build_pdf_for_months(settings, memories, months_filter=m_filter)
    if not pdf_p:
        return jsonify({"error": "Chrome binary not found for high-res JPEG render"}), 501

    month_names = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    cal_name = (settings.get("calendar_name") or "AKVP").replace(" ", "_")
    doc = pypdfium2.PdfDocument(str(pdf_p))
    try:
        if m_filter and len(doc) == 1:
            m_idx = m_filter[0]
            jpg_p = EXPORTS_DIR / f"{cal_name}_{year}_{m_idx:02d}_{month_names[m_idx-1]}.jpg"
            doc[0].render(scale=3.5).to_pil().convert("RGB").save(jpg_p, "JPEG", quality=96, subsampling=0)
            return send_file(jpg_p, as_attachment=True, download_name=jpg_p.name, mimetype="image/jpeg")

        zip_p = EXPORTS_DIR / f"{cal_name}_Tamil_Calendar_{year}_JPEGs.zip"
        with zipfile.ZipFile(zip_p, "w", compression=zipfile.ZIP_STORED) as zf:
            for idx in range(len(doc)):
                jpg_bytes_path = EXPORTS_DIR / f"_tmp_{year}_{idx+1:02d}.jpg"
                doc[idx].render(scale=3.5).to_pil().convert("RGB").save(jpg_bytes_path, "JPEG", quality=96, subsampling=0)
                zf.write(jpg_bytes_path, arcname=f"{idx+1:02d}_{month_names[idx]}_{year}.jpg")
                jpg_bytes_path.unlink(missing_ok=True)
        return send_file(zip_p, as_attachment=True, download_name=zip_p.name, mimetype="application/zip")
    finally:
        doc.close()

if __name__ == "__main__":
    # Pre-warm 2027 cache
    compute_year_panchangam(2027)
    port = int(os.environ.get("PORT", 5050))
    host = os.environ.get("HOST", "0.0.0.0" if os.environ.get("PORT") else "127.0.0.1")
    app.run(host=host, port=port, debug=False, threaded=True)
