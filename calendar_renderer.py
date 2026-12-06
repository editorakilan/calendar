import base64
import html
import pathlib
from icons import (
    get_event_icon,
    get_cell_artwork,
    get_cell_artworks,
    SVG_AMAVASAI, SVG_POURNAMI, SVG_CHANDRA_DARISANAM,
    SVG_VAASTU, SVG_GOPURAM, SVG_SUN, SVG_LAMP, SVG_ECLIPSE,
    SVG_KALASH, SVG_STAR, SVG_TRISHUL, SVG_NAMAM, SVG_GANESHA, SVG_VEL,
    SVG_PANDAL_VALAR, SVG_PANDAL_THEI,
    SVG_CAKE, SVG_RINGS, SVG_CONFETTI, get_memory_svg
)

BASE_DIR = pathlib.Path(__file__).parent

THEMES = {
    "maroon_gold": {
        "primary": "#7C131D",
        "primary_dark": "#5B0A12",
        "primary_mid": "#9E1B24",
        "accent": "#C88A1E",
        "accent_bright": "#D99B26",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FFFDF8 0%, #FBF0D6 58%, #EED5A3 100%)",
        "border": "#D97706",
    },
    "navy_gold": {
        "primary": "#1E3A8A",
        "primary_dark": "#0F172A",
        "primary_mid": "#1D4ED8",
        "accent": "#CA8A04",
        "accent_bright": "#EAB308",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #F8FAFC 0%, #E0E7FF 58%, #C7D2FE 100%)",
        "border": "#1E40AF",
    },
    "emerald_gold": {
        "primary": "#065F46",
        "primary_dark": "#022C22",
        "primary_mid": "#047857",
        "accent": "#D97706",
        "accent_bright": "#F59E0B",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #ECFDF5 0%, #D1FAE5 58%, #A7F3D0 100%)",
        "border": "#059669",
    },
    "plum_rosegold": {
        "primary": "#701A75",
        "primary_dark": "#4A044E",
        "primary_mid": "#A21CAF",
        "accent": "#BE185D",
        "accent_bright": "#F472B6",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FDF2F8 0%, #FCE7F3 58%, #FBCFE8 100%)",
        "border": "#BE185D",
    },
    "classic_crimson": {
        "primary": "#991B1B",
        "primary_dark": "#450A0A",
        "primary_mid": "#DC2626",
        "accent": "#B45309",
        "accent_bright": "#F59E0B",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FFFBEB 0%, #FEF3C7 58%, #FDE68A 100%)",
        "border": "#B45309",
    },
    "royal_saffron": {
        "primary": "#9A3412",
        "primary_dark": "#431407",
        "primary_mid": "#EA580C",
        "accent": "#D97706",
        "accent_bright": "#FBBF24",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FFF7ED 0%, #FFEDD5 58%, #FED7AA 100%)",
        "border": "#C2410C",
    },
    "peacock_teal": {
        "primary": "#0F766E",
        "primary_dark": "#042F2E",
        "primary_mid": "#0D9488",
        "accent": "#D97706",
        "accent_bright": "#F59E0B",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #F0FDFA 0%, #CCFBF1 58%, #99F6E4 100%)",
        "border": "#0F766E",
    },
    "indigo_silver": {
        "primary": "#312E81",
        "primary_dark": "#1E1B4B",
        "primary_mid": "#4338CA",
        "accent": "#64748B",
        "accent_bright": "#CBD5E1",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #EEF2FF 0%, #E0E7FF 58%, #C7D2FE 100%)",
        "border": "#3730A3",
    },
    "temple_bronze": {
        "primary": "#78350F",
        "primary_dark": "#451A03",
        "primary_mid": "#92400E",
        "accent": "#B45309",
        "accent_bright": "#F59E0B",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FFFBEB 0%, #FDE68A 58%, #FCD34D 100%)",
        "border": "#92400E",
    },
    "rose_copper": {
        "primary": "#9D174D",
        "primary_dark": "#500724",
        "primary_mid": "#BE185D",
        "accent": "#C2410C",
        "accent_bright": "#FB923C",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #FFF1F2 0%, #FFE4E6 58%, #FECDD3 100%)",
        "border": "#BE123C",
    },
    "slate_platinum": {
        "primary": "#1E293B",
        "primary_dark": "#0F172A",
        "primary_mid": "#334155",
        "accent": "#0284C7",
        "accent_bright": "#38BDF8",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #F8FAFC 0%, #F1F5F9 58%, #E2E8F0 100%)",
        "border": "#334155",
    },
    "forest_olive": {
        "primary": "#365314",
        "primary_dark": "#1A2E05",
        "primary_mid": "#4D7C0F",
        "accent": "#CA8A04",
        "accent_bright": "#FACC15",
        "banner_bg": "radial-gradient(ellipse at 65% 45%, #F7FEE7 0%, #ECFCCB 58%, #D9F99D 100%)",
        "border": "#3F6212",
    },
}

PAPER_SIZES = {
    "21x30.5cm":       ("21.0cm",  "30.5cm",  "0.40cm", "20.18cm", "29.66cm"),
    "mini_desktop_4x6":("10.2cm",  "15.2cm",  "0.25cm", "9.68cm",  "14.68cm"),
    "desktop_6x6":     ("15.2cm",  "15.2cm",  "0.30cm", "14.58cm", "14.58cm"),
    "desktop_6x8":     ("15.2cm",  "20.3cm",  "0.35cm", "14.48cm", "19.58cm"),
    "landscape_desk":  ("25.4cm",  "11.4cm",  "0.28cm", "24.82cm", "10.82cm"),
    "landscape_wall":  ("29.2cm",  "21.0cm",  "0.40cm", "28.38cm", "20.18cm"),
    "magnet_8x575":    ("20.3cm",  "14.6cm",  "0.30cm", "19.68cm", "13.98cm"),
    "poster_12x18in":  ("30.5cm",  "45.7cm",  "0.50cm", "29.48cm", "44.68cm"),
    "a4_portrait":     ("21.0cm",  "29.7cm",  "0.40cm", "20.18cm", "28.86cm"),
    "a4_landscape":    ("29.7cm",  "21.0cm",  "0.40cm", "28.88cm", "20.16cm"),
    "letter_portrait": ("21.59cm", "27.94cm", "0.40cm", "20.75cm", "27.10cm"),
    "legal_portrait":  ("21.59cm", "35.56cm", "0.40cm", "20.75cm", "34.72cm"),
    "a3_portrait":     ("29.7cm",  "42.0cm",  "0.50cm", "28.66cm", "40.96cm"),
    "poster_20x30in":  ("50.8cm",  "76.2cm",  "0.60cm", "49.50cm", "74.90cm"),
    "square_30cm":     ("30.0cm",  "30.0cm",  "0.45cm", "29.06cm", "29.06cm"),
}

_INDIC_FALLBACK = (
    "'Nirmala UI', 'Noto Sans Tamil', 'Noto Sans Devanagari', 'Noto Sans Telugu', "
    "'Noto Sans Kannada', 'Noto Sans Malayalam', 'Noto Sans Bengali', 'Noto Sans Gujarati', "
    "'Noto Sans Gurmukhi', 'Noto Sans Oriya', 'Mangal', 'Latha', 'Tunga', 'Segoe UI', system-ui, sans-serif"
)

FONT_CSS_MAP = {
    "Castellar": f"'AKVP_Castellar', 'Castellar', Georgia, {_INDIC_FALLBACK}",
    "Felix Titling": f"'AKVP_Felix', 'Felix Titling', Georgia, {_INDIC_FALLBACK}",
    "Copperplate": f"'AKVP_Copperplate', 'Copperplate Gothic Bold', Georgia, {_INDIC_FALLBACK}",
    "Garamond": f"'AKVP_Garamond', 'Garamond', Georgia, {_INDIC_FALLBACK}",
    "Georgia": f"Georgia, 'Times New Roman', {_INDIC_FALLBACK}",
    "Times New Roman": f"'Times New Roman', Georgia, {_INDIC_FALLBACK}",
    "Lucida Calligraphy": f"'AKVP_Callig', 'Lucida Calligraphy', cursive, {_INDIC_FALLBACK}",
    "Nirmala UI": f"'Nirmala UI', 'Latha', 'Mangal', 'Tunga', 'Noto Sans Tamil', {_INDIC_FALLBACK}",
    "Universal Global & Indian Sans": f"{_INDIC_FALLBACK}",
    "Universal Global & Indian Serif": (
        "'Nirmala UI', 'Noto Serif Tamil', 'Noto Serif Devanagari', 'Noto Serif Telugu', "
        "'Noto Serif Kannada', 'Noto Serif Malayalam', 'Noto Serif Bengali', 'Noto Serif Gujarati', "
        "'Latha', Georgia, 'Times New Roman', serif"
    ),
}

WEEKDAYS = [
    ("ஞாயிறு", "SUN"),
    ("திங்கள்", "MON"),
    ("செவ்வாய்", "TUE"),
    ("புதன்", "WED"),
    ("வியாழன்", "THU"),
    ("வெள்ளி", "FRI"),
    ("சனி", "SAT"),
]

WEEKDAY_TIMINGS = [
    ("ஞாயிறு", "7:45–8:45A • 3:15–4:15P", "4:30–6:00 PM", "12:00–1:30", "3:00–4:30", "மேற்கு • வெல்லம்"),
    ("திங்கள்", "6:15–7:15A • 4:45–5:45P", "7:30–9:00 AM", "10:30–12:00", "1:30–3:00", "கிழக்கு • தயிர்"),
    ("செவ்வாய்", "7:45–8:45A • 4:45–5:45P", "3:00–4:30 PM", "9:00–10:30", "12:00–1:30", "வடக்கு • பால்"),
    ("புதன்", "9:15–10:15A • 4:45–5:45P", "12:00–1:30 PM", "7:30–9:00", "10:30–12:00", "வடக்கு • பால்"),
    ("வியாழன்", "10:45–11:45A • 4:45–5:45P", "1:30–3:00 PM", "6:00–7:30", "9:00–10:30", "தெற்கு • தயிர்"),
    ("வெள்ளி", "9:15–10:15A • 4:45–5:45P", "10:30–12:00 PM", "3:00–4:30", "7:30–9:00", "மேற்கு • வெல்லம்"),
    ("சனி", "7:45–8:45A • 4:45–5:45P", "9:00–10:30 AM", "1:30–3:00", "6:00–7:30", "கிழக்கு • எள்"),
]

CELL_FEST_SHORT = {
    "ஆங்கிலப் புத்தாண்டு": "புத்தாண்டு",
    "மாட்டுப் பொங்கல் / திருவள்ளுவர் தினம்": "மாட்டுப் பொங்கல்",
    "காணும் பொங்கல் / உழவர் திருநாள்": "காணும் பொங்கல்",
    "ரத சப்தமி / மாசி பிறப்பு": "ரத சப்தமி",
    "காரடையான் நோன்பு / பங்குனி பிறப்பு": "காரடையான் நோன்பு",
    "யுகாதி (தெலுங்கு புத்தாண்டு)": "யுகாதி",
    "அக்னி நட்சத்திரம் ஆரம்பம்": "அக்னி ஆரம்பம்",
    "அக்னி நட்சத்திரம் முடிவு": "அக்னி முடிவு",
    "ஆடிப் பிறப்பு / தட்சிணாயணம்": "ஆடிப் பிறப்பு",
    "ஆடிப் பெருக்கு (18ம் பெருக்கு)": "ஆடிப் பெருக்கு",
    "சுதந்திர தினம் / மிலாது நபி": "சுதந்திர தினம்",
    "கிருஷ்ண ஜெயந்தி / கோகுலாஷ்டமி": "கிருஷ்ண ஜெயந்தி",
    "நவராத்திரி ஆரம்பம்": "நவராத்திரி",
    "காந்தி ஜெயந்தி / புரட்டாசி 3ம் சனி": "காந்தி ஜெயந்தி",
    "சரஸ்வதி / ஆயுத பூஜை": "ஆயுத பூஜை",
    "விஜயதசமி / புரட்டாசி 4ம் சனி": "விஜயதசமி",
    "கந்த சஷ்டி ஆரம்பம்": "கந்த சஷ்டி",
    "சூரசம்ஹாரம் (கந்த சஷ்டி)": "சூரசம்ஹாரம்",
    "திருக்கார்த்திகை தீபம்": "கார்த்திகை தீபம்",
    "அனுமத் ஜெயந்தி / மார்கழி அமாவாசை": "அனுமத் ஜெயந்தி",
    "வங்கி கணக்கு முடிவு": "வங்கி விடுமுறை",
}

def _resolve_memory_pic_src(photo_id, inline_b64=False, ver=0):
    if not photo_id:
        return ""
    p = BASE_DIR / "uploads" / "memories" / photo_id
    if not p.exists():
        return ""
    if inline_b64:
        return _img_to_data_uri(p)
    v_q = f"?v={ver}" if ver else ""
    return f"/uploads/memories/{photo_id}{v_q}"

def _memory_icon(mem, size=14, inline_b64=False):
    if isinstance(mem, str):
        return get_memory_svg("auto", mem, size)
    pic_src = _resolve_memory_pic_src(mem.get("photo_id"), inline_b64=inline_b64, ver=mem.get("photo_ver", 0))
    if pic_src:
        return f'<img class="mem-photo-ico" src="{pic_src}" alt="" style="width:{size}px;height:{size}px;">'
    return get_memory_svg(mem.get("icon_id"), mem.get("category", "birthday"), size)

def _fmt_day_list(recs, cond):
    items = [str(r["day"]) for r in recs if cond(r)]
    return ", ".join(items) if items else "இல்லை"

def _img_to_data_uri(path_obj):
    if not path_obj or not path_obj.exists():
        return ""
    ext = path_obj.suffix.lower().lstrip(".") or "png"
    mime = "jpeg" if ext in ("jpg", "jpeg") else ("svg+xml" if ext == "svg" else "png")
    return f"data:image/{mime};base64," + base64.b64encode(path_obj.read_bytes()).decode("ascii")

def resolve_banner_src(month_num, settings, inline_b64=False):
    mode = settings.get("banner_mode", "color_sketch")
    if mode == "none":
        return ""
    assignments = settings.get("banner_assignments", {})
    chosen = assignments.get(str(month_num)) or assignments.get("all")
    if not chosen:
        return ""

    up_dir = BASE_DIR / "uploads" / "banners" / chosen
    fname = "cropped_original.png" if mode == "original" else f"{mode}.png"
    p = up_dir / fname
    if not p.exists():
        p = up_dir / "color_sketch.png"

    if not p.exists():
        return ""
    if inline_b64:
        return _img_to_data_uri(p)
    ver = int(settings.get("crop_version", 0) or 0)
    vq = f"?v={ver}" if ver else ""
    return f"/uploads/banners/{chosen}/{p.name}{vq}"

def _single_logo_inner(logo_id, inline_b64=False):
    if not logo_id or logo_id == "none":
        return ""
    if logo_id == "gopuram":
        return SVG_GOPURAM(28)
    p = BASE_DIR / "uploads" / "logos" / logo_id
    if p.exists():
        src = _img_to_data_uri(p) if inline_b64 else f"/uploads/logos/{logo_id}"
        return f'<img class="placed-logo-img" src="{src}" alt="Logo" draggable="false">'
    return SVG_GOPURAM(28)

def resolve_placed_logos_html(settings, inline_b64=False):
    placed = settings.get("placed_logos")
    if placed is None:
        lid = settings.get("logo_id", "gopuram")
        if lid and lid != "none":
            placed = [{"id": "pl_1", "logo_id": lid, "size_cm": 0.90, "x": 6, "y": 50}]
        else:
            placed = []
    out = []
    for idx, item in enumerate(placed):
        lid = item.get("logo_id", "gopuram")
        inner = _single_logo_inner(lid, inline_b64=inline_b64)
        if not inner:
            continue
        sz = float(item.get("size_cm", 0.90))
        lx = float(item.get("x", 8))
        ly = float(item.get("y", 50))
        shp = item.get("shape") or ("badge" if lid == "gopuram" else "none")
        cls = f"banner-placed-logo hand-drag-logo logo-shape-{html.escape(shp)}"
        out.append(
            f'<div class="{cls}" data-logo-idx="{idx}" title="Drag to move logo" '
            f'style="left:{lx}%;top:{ly}%;width:{sz}cm;height:{sz}cm;">{inner}</div>'
        )
    return "".join(out)

def resolve_extra_texts_html(settings):
    extras = settings.get("custom_banner_texts") or []
    out = []
    for idx, t in enumerate(extras):
        txt = (t.get("text") or "").strip()
        if not txt:
            continue
        pt = float(t.get("font_pt", 10))
        col = t.get("color") or "#5B0A12"
        fw = "800" if t.get("bold", True) else "500"
        fs = "italic" if t.get("italic", False) else "normal"
        al = t.get("align") or "center"
        tx = float(t.get("x", 50))
        ty = float(t.get("y", 88))
        out.append(
            f'<div class="banner-extra-text hand-drag-extra" data-txt-idx="{idx}" title="Drag to move text" '
            f'style="left:{tx}%;top:{ty}%;font-size:{pt}pt;color:{html.escape(col)};font-weight:{fw};font-style:{fs};text-align:{html.escape(al)};">{html.escape(txt)}</div>'
        )
    return "".join(out)

def build_almanac_panel(m_data, month_memories, inline_b64=False):
    recs = m_data["days"]

    hol_items = []
    for r in recs:
        if r["holiday"]:
            h = r["holiday"]
            tag = " (வங்கி)" if not h["is_public"] else ""
            ico = get_event_icon(h["ta"], 9)
            hol_items.append(
                f"<li class='sb-li'>{ico}<span><b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {html.escape(h['ta'])}{tag}</span></li>"
            )

    fest_items = []
    for r in recs:
        if r["festival"]:
            f = r["festival"]
            ico = get_event_icon(f["ta"], 9)
            fest_items.append(
                f"<li class='sb-li'>{ico}<span><b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {html.escape(f['ta'])}</span></li>"
            )

    mem_items = []
    for mem in month_memories:
        ico = _memory_icon(mem, 11, inline_b64=inline_b64)
        mem_items.append(
            f"<li class='sb-li'>{ico}<span><b>{int(mem['day']):02d}</b>: {html.escape(mem['title'])}</span></li>"
        )

    vir_rows = [
        ("அமாவாசை", SVG_AMAVASAI(11), _fmt_day_list(recs, lambda r: "அமாவாசை" in r["virathams"])),
        ("பௌர்ணமி", SVG_POURNAMI(11), _fmt_day_list(recs, lambda r: "பௌர்ணமி" in r["virathams"])),
        ("சந்திர தரிசனம்", SVG_CHANDRA_DARISANAM(10), _fmt_day_list(recs, lambda r: "சந்திர தரிசனம்" in r["virathams"])),
        ("ஏகாதசி", SVG_NAMAM(8), _fmt_day_list(recs, lambda r: "ஏகாதசி" in r["virathams"])),
        ("பிரதோஷம்", SVG_TRISHUL(8), ", ".join(
            f"{r['day']}{'(சனி)' if 'சனிப்' in v else '(சோ)' if 'சோமப்' in v else ''}"
            for r in recs for v in r["virathams"] if "பிரதோஷம்" in v
        ) or "இல்லை"),
        ("ச.சதுர்த்தி", SVG_GANESHA(8), _fmt_day_list(recs, lambda r: "ச.சதுர்த்தி" in r["virathams"])),
        ("சதுர்த்தி", SVG_GANESHA(8), _fmt_day_list(recs, lambda r: "சதுர்த்தி" in r["virathams"])),
        ("சஷ்டி", SVG_VEL(8), _fmt_day_list(recs, lambda r: "சஷ்டி" in r["virathams"])),
        ("கார்த்திகை", SVG_LAMP(8), _fmt_day_list(recs, lambda r: "கார்த்திகை" in r["virathams"])),
        ("சிவராத்திரி", SVG_TRISHUL(8), _fmt_day_list(recs, lambda r: any("சிவராத்திரி" in v for v in r["virathams"]))),
        ("அஷ்டமி", "", _fmt_day_list(recs, lambda r: r["is_ashtami"])),
        ("நவமி", "", _fmt_day_list(recs, lambda r: r["is_navami"])),
    ]

    val_muh = _fmt_day_list(recs, lambda r: r["muhurtham"] == "V")
    thei_muh = _fmt_day_list(recs, lambda r: r["muhurtham"] == "T")
    kari_list = _fmt_day_list(recs, lambda r: r["is_kari"])
    vaastu_items = [
        f"<b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {r['vaastu_time']}"
        for r in recs if r["vaastu_time"]
    ]
    eclipses = m_data.get("eclipses", [])

    col1 = []
    col1.append('<div class="sb-card">')
    col1.append(f'<div class="sb-title hol-title">{SVG_STAR(9)}<span>அரசினர் விடுமுறை நாட்கள்</span></div>')
    if hol_items:
        col1.append('<ul class="sb-list">' + "".join(hol_items) + "</ul>")
    else:
        col1.append('<div class="sb-empty">இந்த மாதத்தில் அரசு விடுமுறை இல்லை</div>')
    col1.append("</div>")

    col1.append('<div class="sb-card">')
    col1.append(f'<div class="sb-title muh-title">{SVG_KALASH(9)}<span>சுபமுகூர்த்தம் • கரிநாள் • வாஸ்து</span></div>')
    col1.append('<table class="vir-table">')
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_PANDAL_VALAR(8)}<span>வளர்பிறை</span></span></td><td class='vv muh-v'>{val_muh}</td></tr>")
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_PANDAL_THEI(8)}<span>தேய்பிறை</span></span></td><td class='vv muh-t'>{thei_muh}</td></tr>")
    col1.append(f"<tr><td class='vk'><span class='vk-in'><span class='kari-chip'>கரி</span><span>கரிநாள்</span></span></td><td class='vv kari-v'>{kari_list}</td></tr>")
    v_str = "<br>".join(vaastu_items) if vaastu_items else "இல்லை"
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_VAASTU(8)}<span>வாஸ்து நாள்</span></span></td><td class='vv vaastu-v'>{v_str}</td></tr>")
    col1.append("</table></div>")

    if eclipses:
        col1.append('<div class="sb-card">')
        col1.append(f'<div class="sb-title ecl-title">{SVG_ECLIPSE(9)}<span>கிரகண விபரம்</span></div>')
        col1.append('<ul class="sb-list">' + "".join(f"<li class='sb-li'>{SVG_ECLIPSE(8)}<span>{html.escape(e)}</span></li>" for e in eclipses) + "</ul>")
        col1.append("</div>")

    col2 = []
    if mem_items:
        col2.append('<div class="sb-card">')
        col2.append(f'<div class="sb-title mem-title">{SVG_CAKE(9)}<span>நினைவுகள் • Family Memories</span></div>')
        col2.append('<ul class="sb-list">' + "".join(mem_items) + "</ul>")
        col2.append("</div>")

    col2.append('<div class="sb-card full-h">')
    col2.append(f'<div class="sb-title fest-title">{SVG_LAMP(9)}<span>பண்டிகைகள் &amp; சிறப்பு நாட்கள்</span></div>')
    if fest_items:
        col2.append('<ul class="sb-list">' + "".join(fest_items) + "</ul>")
    else:
        col2.append('<div class="sb-empty">சிறப்பு பண்டிகைகள் இல்லை</div>')
    col2.append("</div>")

    col3 = []
    col3.append('<div class="sb-card full-h">')
    col3.append(f'<div class="sb-title vir-title">{SVG_TRISHUL(9)}<span>முக்கிய விரத தினங்கள்</span></div>')
    col3.append('<table class="vir-table">')
    for k, k_ico, v in vir_rows:
        lbl_html = f'<span class="vk-in">{k_ico}<span>{k}</span></span>' if k_ico else k
        col3.append(f"<tr><td class='vk'>{lbl_html}</td><td class='vv'>{v}</td></tr>")
    col3.append("</table></div>")

    return f"""
    <div class="alm-col">{''.join(col1)}</div>
    <div class="alm-col">{''.join(col2)}</div>
    <div class="alm-col">{''.join(col3)}</div>
    """

def render_cell(r, day_memories, inline_b64=False):
    classes = ["day-cell"]
    if r["sun_wkday"] == 0:
        classes.append("is-sunday")
    if r["holiday"] and r["holiday"]["is_public"]:
        classes.append("is-holiday")
    elif r["holiday"] and not r["holiday"]["is_public"]:
        classes.append("is-bank-holiday")
    if day_memories:
        classes.append("has-memory")

    corner_icons = []
    if r["muhurtham"] == "V":
        corner_icons.append(f'<span class="c-ico" title="வளர்பிறை சுபமுகூர்த்தம்">{SVG_PANDAL_VALAR(11)}</span>')
    elif r["muhurtham"] == "T":
        corner_icons.append(f'<span class="c-ico" title="தேய்பிறை சுபமுகூர்த்தம்">{SVG_PANDAL_THEI(11)}</span>')
    if r["vaastu_time"]:
        corner_icons.append(f'<span class="c-ico" title="வாஸ்து நாள்">{SVG_VAASTU(10)}</span>')
    if r["is_kari"]:
        corner_icons.append('<span class="kari-chip">கரி</span>')

    headline = ""
    headline_cls = "ev-vir"
    if r["festival"]:
        headline = CELL_FEST_SHORT.get(r["festival"]["ta"], r["festival"]["ta"])
        headline_cls = "ev-fest"
    elif r["holiday"]:
        headline = CELL_FEST_SHORT.get(r["holiday"]["ta"], r["holiday"]["ta"])
        headline_cls = "ev-fest"
    elif r["virathams"]:
        headline = r["virathams"][0]
        headline_cls = "ev-vir"

    extra_vir = ""
    if (r["festival"] or r["holiday"]) and r["virathams"]:
        for v in r["virathams"]:
            if v not in headline:
                extra_vir = v
                break

    mem_html = ""
    if day_memories:
        pills = []
        for mem in day_memories[:2]:
            m_ico = _memory_icon(mem, 9, inline_b64=inline_b64)
            pills.append(f'<div class="mem-pill">{m_ico}<span>{html.escape(mem["title"])}</span></div>')
        mem_html = "".join(pills)

    vert_lbl = r["tithi_ta"]
    tithi_lines = r.get("tithi_span", "").split("\n")
    tithi_span_html = "<br>".join(html.escape(x) for x in tithi_lines if x)

    art_items = list(get_cell_artworks(r))
    if day_memories:
        mem_items = []
        seen_mem_pic = set()
        seen_mem_ico = set()
        for mem in day_memories:
            pid = mem.get("photo_id") or ""
            src = _resolve_memory_pic_src(pid, inline_b64=inline_b64, ver=mem.get("photo_ver", 0)) if pid else ""
            if src and pid not in seen_mem_pic:
                seen_mem_pic.add(pid)
                mem_items.append(f'<img class="cell-art-img cell-mem-portrait" src="{src}" alt="">')
            elif not src:
                ik = mem.get("icon_id") or mem.get("category") or "auto"
                if ik not in seen_mem_ico:
                    seen_mem_ico.add(ik)
                    mem_items.append(_memory_icon(mem, 20, inline_b64=inline_b64))
        art_items = mem_items + art_items

    if "அமாவாசை" in r["virathams"]:
        art_items.append(f'<span class="moon-orb">{SVG_AMAVASAI(22).replace("ev-svg", "cell-art-svg moon-orb-svg")}</span>')
    elif "பௌர்ணமி" in r["virathams"]:
        art_items.append(f'<span class="moon-orb">{SVG_POURNAMI(22).replace("ev-svg", "cell-art-svg moon-orb-svg")}</span>')

    art_count = len(art_items)
    art_cls = "art-box" + (" art-multi-2" if art_count == 2 else (" art-multi-3" if art_count == 3 else (" art-multi-4" if art_count >= 4 else "")))
    artwork_html = "".join(art_items)

    y_cls = "y-a" if r["yogam_code"] == "A" else ("y-m" if r["yogam_code"] == "M" else "y-s")
    y_lbl = "அமி" if r["yogam_code"] == "A" else ("மர" if r["yogam_code"] == "M" else "சித்")
    pak_sym = "▲" if r["paksham"] == "வ" else "▼"
    pak_cls = "pak-v" if r["paksham"] == "வ" else "pak-t"

    if r["tamil_day"] == 1 or r["day"] == 1:
        tdate_html = f'<span class="tdate tdate-first">{r["tamil_month"]} {r["tamil_day"]}</span>'
    else:
        tdate_html = f'<span class="tdate">{r["tamil_day"]}</span>'

    vaastu_vert = '<div class="vaastu-vert">வாஸ்து நாள்</div>' if r["vaastu_time"] else ""
    date_cls = "big-date is-red" if (r["sun_wkday"] == 0 or (r["holiday"] and r["holiday"]["is_public"])) else "big-date"

    return f"""
    <td class="{' '.join(classes)}">
      <div class="cell-inner">
        <div class="cell-hdr">
          <div class="tithi-time">{tithi_span_html}</div>
          <div class="corner-icons">{''.join(corner_icons)}</div>
        </div>
        <div class="cell-mid-area">
          <div class="vert-tithi"><span class="{pak_cls}">{pak_sym}</span> {vert_lbl}</div>
          <div class="cell-center">
            <div class="ev-top-wrap">
              {f'<div class="ev-head {headline_cls}">{html.escape(headline)}</div>' if headline else ''}
              {f'<div class="ev-sub">{html.escape(extra_vir)}</div>' if extra_vir else ''}
              {mem_html}
            </div>
            <div class="center-stage{' has-art' if artwork_html else ''}">
              <div class="{date_cls}">{r['day']}</div>
              {f'<div class="{art_cls}">{artwork_html}</div>' if artwork_html else ''}
            </div>
          </div>
          {vaastu_vert}
        </div>
        <div class="cell-ftr">
          <span class="nak-line">{r['nak_ta']} <span class="yog {y_cls}">{y_lbl}</span></span>
          {tdate_html}
        </div>
      </div>
    </td>
    """

def render_month_html(m_data, settings, memories, inline_b64=False):
    m_num = m_data["month_num"]
    year = int(m_data.get("year") or settings.get("year", 2027))
    recs = m_data["days"]
    first_wkday = recs[0]["sun_wkday"]
    total_slots = first_wkday + len(recs)
    num_cols = (total_slots + 6) // 7
    grid = [[None for _ in range(num_cols)] for _ in range(7)]
    for r in recs:
        idx = first_wkday + (r["day"] - 1)
        grid[idx % 7][idx // 7] = r

    # Filter memories applicable to this year + month
    month_memories = [
        mem for mem in memories
        if int(mem.get("month", 0)) == m_num and (not mem.get("year") or int(mem["year"]) == year)
    ]
    month_memories.sort(key=lambda x: int(x.get("day", 1)))
    mem_by_day = {}
    for mem in month_memories:
        mem_by_day.setdefault(int(mem["day"]), []).append(mem)

    orientation = settings.get("grid_orientation", "vertical")
    use_empty_timings = settings.get("empty_cell_timings", True)
    rows_html = []

    def _empty_timing_td(wk_idx):
        wta, nalla, rahu, yama, kuli, soolam = WEEKDAY_TIMINGS[wk_idx]
        w_en = WEEKDAYS[wk_idx][1]
        sun_cls = " empty-wk-sun" if wk_idx == 0 else (" empty-wk-sat" if wk_idx == 6 else "")
        return f"""
        <td class="day-cell empty-cell empty-wk-card{sun_cls}">
          <div class="ewk-box">
            <div class="ewk-hdr">{wta} <span class="ewk-sub">({w_en})</span></div>
            <div class="ewk-line"><b>ந.நே:</b> {nalla}</div>
            <div class="ewk-line"><b>ராகு:</b> {rahu}</div>
            <div class="ewk-line"><b>எம:</b> {yama} | <b>குளி:</b> {kuli}</div>
            <div class="ewk-line ewk-soo"><b>சூலம்:</b> {soolam}</div>
          </div>
        </td>"""

    placed_weekdays = [False] * 7
    if orientation == "horizontal":
        grid_cls = f"cal-table grid-horiz rows-{num_cols}"
        hdr_cells = []
        for row_i in range(7):
            w_ta, w_en = WEEKDAYS[row_i]
            h_cls = "wk-top-cell wk-top-sun" if row_i == 0 else ("wk-top-cell wk-top-sat" if row_i == 6 else "wk-top-cell")
            hdr_cells.append(f'<th class="{h_cls}"><span class="wk-top-en">{w_en}</span> <span class="wk-top-ta">{w_ta}</span></th>')
        rows_html.append(f'<tr class="wk-top-row">{"".join(hdr_cells)}</tr>')
        for col_i in range(num_cols):
            tds = []
            for row_i in range(7):
                c = grid[row_i][col_i]
                if c is None:
                    if use_empty_timings and not placed_weekdays[row_i]:
                        placed_weekdays[row_i] = True
                        tds.append(_empty_timing_td(row_i))
                    else:
                        tds.append('<td class="day-cell empty-cell"></td>')
                else:
                    tds.append(render_cell(c, mem_by_day.get(c["day"], []), inline_b64=inline_b64))
            rows_html.append(f'<tr class="week-row">{"".join(tds)}</tr>')
    else:
        grid_cls = "cal-table cols-6" if num_cols == 6 else "cal-table cols-5"
        for row_i in range(7):
            w_ta, w_en = WEEKDAYS[row_i]
            w_cls = "wk-cell wk-sun" if row_i == 0 else ("wk-cell wk-sat" if row_i == 6 else "wk-cell")
            tds = [f'<th class="{w_cls}"><div class="wk-en">{w_en}</div><div class="wk-ta">{w_ta}</div></th>']
            for col_i in range(num_cols):
                c = grid[row_i][col_i]
                if c is None:
                    if use_empty_timings and not placed_weekdays[row_i]:
                        placed_weekdays[row_i] = True
                        tds.append(_empty_timing_td(row_i))
                    else:
                        tds.append('<td class="day-cell empty-cell"></td>')
                else:
                    tds.append(render_cell(c, mem_by_day.get(c["day"], []), inline_b64=inline_b64))
            rows_html.append("<tr>" + "".join(tds) + "</tr>")

    bottom_wk_idxs = [i for i in range(7) if not placed_weekdays[i]] if use_empty_timings else list(range(7))
    sun_str = " • ".join(m_data["sun_samples"])
    timing_cols = []
    for i in bottom_wk_idxs:
        wta, nalla, rahu, yama, kuli, soolam = WEEKDAY_TIMINGS[i]
        cls = "tcol tcol-sun" if i == 0 else "tcol"
        timing_cols.append(f"""
        <div class="{cls}">
          <div class="tc-day">{wta}</div>
          <div class="tc-line"><span class="tc-lbl">ந.நே:</span> {nalla}</div>
          <div class="tc-line"><span class="tc-lbl">ராகு:</span> {rahu}</div>
          <div class="tc-line"><span class="tc-lbl">எம:</span> {yama} | <span class="tc-lbl">குளி:</span> {kuli}</div>
          <div class="tc-line tc-soo"><span class="tc-lbl">சூலம்:</span> {soolam}</div>
        </div>
        """)
    show_bottom_timings = bool(timing_cols)

    cal_name = settings.get("calendar_name", "AKVP").strip() or "AKVP"
    cal_sub = settings.get("calendar_subtitle", "தமிழ் மாத காலண்டர்  •  TAMIL MONTHLY WALL CALENDAR").strip()
    tamil_sub_custom = (settings.get("tamil_sub_custom") or "").strip()
    hero_sub_line = html.escape(tamil_sub_custom) if tamil_sub_custom else f"{m_data['tamil_year']} &nbsp;•&nbsp; {m_data['thiruvalluvar_year']}"
    loc_name = ((settings.get("location") or {}).get("name") or "சென்னை").strip() or "சென்னை"
    is_latin_title = cal_name.isascii()
    title_ls = "2.5px" if is_latin_title else "0px"
    banner_src = resolve_banner_src(m_num, settings, inline_b64=inline_b64)
    placed_logos_html = resolve_placed_logos_html(settings, inline_b64=inline_b64)
    extra_texts_html = resolve_extra_texts_html(settings)
    text_align = settings.get("banner_text_align", "center")
    t_off_x = float(settings.get("banner_text_x", 0))
    t_off_y = float(settings.get("banner_text_y", 0))
    t_color = (settings.get("title_color") or "").strip()
    sub_color = (settings.get("sub_color") or "").strip()
    title_col_style = f"color:{html.escape(t_color)};-webkit-text-fill-color:{html.escape(t_color)};background:none;" if t_color else ""
    sub_col_style = f"color:{html.escape(sub_color)};" if sub_color else ""
    title_fx = settings.get("title_style_fx", "gradient")
    title_cls = f"akvp-title title-fx-{html.escape(title_fx)}"

    pw, ph, pm, inner_w, inner_h = PAPER_SIZES.get(settings.get("paper_size", "21x30.5cm"), PAPER_SIZES["21x30.5cm"])
    iw_cm = float(inner_w.replace("cm", ""))
    ih_cm = float(inner_h.replace("cm", ""))
    is_landscape = iw_cm > ih_cm * 1.08
    page_cls = "month-page is-landscape" if is_landscape else "month-page"

    portrait_html = ""
    if banner_src:
        frame_cls = settings.get("banner_frame", "matted")
        adj_map = settings.get("banner_adjustments", {})
        adj = adj_map.get(str(m_num), {})
        pos_x = float(adj.get("pos_x", 50))
        pos_y = float(adj.get("pos_y", 30))
        zoom = float(adj.get("zoom", 1.0))
        img_style = f"object-position: {pos_x}% {pos_y}%; transform: scale({zoom}); transform-origin: {pos_x}% {pos_y}%;"
        hand_badge = "" if inline_b64 else '<div class="pic-hand-hint no-print">✥ Drag to move</div>'
        portrait_html = f"""
        <div class="hero-right">
          <div class="hero-portrait-wrap frame-{html.escape(frame_cls)} hand-draggable" data-month="{m_num}" title="Drag with Hand Tool to adjust picture position">
            <img class="hero-portrait" src="{banner_src}" alt="Banner {m_num}" style="{img_style}" draggable="false">
            {hand_badge}
          </div>
        </div>
        """

    return f"""
    <section class="{page_cls}" data-month="{m_num}">
      <div class="month-scaler">
        <header class="wall-top-banner">
          <div class="banner-hero">
            {placed_logos_html}
            <div class="hero-left hero-align-{html.escape(text_align)} hand-drag-block" style="transform:translate({t_off_x}%, {t_off_y}%);" title="Drag to move title block">
              <div class="akvp-header-row">
                <div class="akvp-ornament">
                  <span class="orn-line"></span>
                  <span class="{title_cls}" style="letter-spacing:{title_ls};{title_col_style}">{html.escape(cal_name)}</span>
                  <span class="orn-line"></span>
                </div>
                {f'<div class="brand-year-badge">{year}</div>' if settings.get("show_year_badge", True) else ''}
              </div>
              {f'<div class="brand-en" style="{sub_col_style}">{html.escape(cal_sub)}</div>' if cal_sub else ''}
              <div class="hero-tamil-sub" style="{sub_col_style}">
                {hero_sub_line}
              </div>
            </div>
            {extra_texts_html}
            {portrait_html}
          </div>

          <div class="month-meta-bar">
            <div class="mm-left">
              <span class="mm-en">{m_data['en_name']}</span>
              <span class="mm-dot">•</span>
              <span class="mm-ta">{m_data['ta_name']} {year}</span>
            </div>
            <div class="mm-center">
              <div class="mm-tspan">{m_data['tamil_span']} <span class="mm-tspan-en">({m_data['tamil_span_en']})</span></div>
              <div class="mm-ruthu">{m_data['ruthu']}</div>
            </div>
            <div class="mm-right">
              <div class="mm-sun-title">{SVG_SUN(9)}<span>சூரிய உதயம் / அஸ்தமனம் ({html.escape(loc_name)})</span></div>
              <div class="mm-sun-val">{sun_str}</div>
            </div>
          </div>
        </header>

        <div class="cal-main-body">
          <div class="grid-section">
            <table class="{grid_cls}">
              <tbody>
                {''.join(rows_html)}
              </tbody>
            </table>
          </div>

          <section class="almanac-section">
            {build_almanac_panel(m_data, month_memories, inline_b64=inline_b64)}
          </section>
        </div>

        <footer class="bottom-strip">
          {f'<div class="timings-row" style="grid-template-columns:repeat({len(timing_cols)},1fr);">{"".join(timing_cols)}</div>' if show_bottom_timings else ''}
          <div class="legend-bar{'' if show_bottom_timings else ' no-top-timings'}">
            <span><b>குறியீடுகள்:</b></span>
            <span class="lg-item">{SVG_AMAVASAI(11)} அமாவாசை</span>
            <span class="lg-item">{SVG_POURNAMI(11)} பௌர்ணமி</span>
            <span class="lg-item">{SVG_CHANDRA_DARISANAM(10)} சந்திர தரிசனம்</span>
            <span class="lg-item">{SVG_PANDAL_VALAR(10)} வளர்பிறை முகூர்த்தம்</span>
            <span class="lg-item">{SVG_PANDAL_THEI(10)} தேய்பிறை முகூர்த்தம்</span>
            <span class="lg-item">{SVG_VAASTU(8)} வாஸ்து நாள்</span>
            <span class="lg-item"><span class="kari-chip">கரி</span> கரிநாள்</span>
            <span class="lg-item">{SVG_CAKE(8)} பிறந்தநாள் / நினைவு</span>
            <span><b class="pak-v">▲</b> வளர்பிறை / <b class="pak-t">▼</b> தேய்பிறை</span>
            <span><b>அமி/சித்/மர:</b> அமிர்த/சித்த/மரண யோகம் (திருக்கணித பஞ்சாங்கம்)</span>
          </div>
        </footer>
      </div>
    </section>
    """

def build_calendar_css(settings, for_print=False):
    th = THEMES.get(settings.get("theme", "maroon_gold"), THEMES["maroon_gold"])
    pw, ph, pm, inner_w, inner_h = PAPER_SIZES.get(settings.get("paper_size", "21x30.5cm"), PAPER_SIZES["21x30.5cm"])
    tf_val = settings.get("title_font", "Castellar")
    custom_font_css = ""
    if isinstance(tf_val, str) and tf_val.startswith("custom:"):
        fid = tf_val[7:]
        fpath = BASE_DIR / "uploads" / "fonts" / fid
        if fpath.exists():
            if for_print:
                ext = fpath.suffix.lower().lstrip(".")
                fmt = "opentype" if ext == "otf" else ("woff2" if ext == "woff2" else ("woff" if ext == "woff" else "truetype"))
                b64 = base64.b64encode(fpath.read_bytes()).decode("ascii")
                furl = f"data:font/{ext};base64,{b64}"
            else:
                furl = f"/uploads/fonts/{fid}"
            custom_font_css = f"@font-face {{ font-family: 'AKVP_UserFont'; src: url('{furl}'); }}\n"
        title_font = f"'AKVP_UserFont', {_INDIC_FALLBACK}"
    else:
        title_font = FONT_CSS_MAP.get(tf_val, FONT_CSS_MAP["Castellar"])

    title_pt = float(settings.get("title_font_pt", 31))
    title_weight = "900" if settings.get("title_bold", True) else "500"
    title_style = "italic" if settings.get("title_italic", False) else "normal"
    title_decor = "underline" if settings.get("title_underline", False) else "none"
    banner_h = float(settings.get("banner_height_cm", 3.7))
    banner_pic_w = float(settings.get("banner_pic_width_cm", 4.15))
    banner_pic_h = float(settings.get("banner_pic_height_cm", max(1.5, banner_h - 0.28)))
    pic_frame_px = float(settings.get("pic_frame_px", 3))
    pic_radius_px = float(settings.get("pic_radius_px", 8))
    grid_h = float(settings.get("grid_height_cm", 16.6))
    date_pt = float(settings.get("date_font_pt", 47.5))
    date6_pt = round(date_pt * 0.84, 1)
    tdate_pt = float(settings.get("tamil_date_pt", 7.5))
    cell_text_pt = float(settings.get("cell_text_pt", 4.4))
    icon_cm = float(settings.get("icon_size_cm", 1.02))
    icon_x = float(settings.get("icon_pos_x", 0.0))
    icon_y = float(settings.get("icon_pos_y", 0.0))
    icon6_cm = round(icon_cm * 0.82, 2)
    almanac_pt = float(settings.get("almanac_font_pt", 5.75))

    page_rule = f"@page {{ size: {pw} {ph}; margin: {pm}; }}" if for_print else f"@page {{ size: {pw} {ph}; margin: {pm}; }}"
    font_base = "file:///C:/Windows/Fonts" if for_print else "/fonts"
    iw_cm = float(inner_w.replace("cm", ""))
    ih_cm = float(inner_h.replace("cm", ""))
    is_landscape = iw_cm > ih_cm * 1.08
    if is_landscape:
        scale = min(iw_cm / 32.0, ih_cm / 22.4)
    else:
        scale = min(iw_cm / 20.18, ih_cm / 29.66)
    design_w = iw_cm / scale
    design_h = ih_cm / scale

    bg_mode = settings.get("banner_bg_mode", "theme")
    c1 = settings.get("banner_color_1") or "#FFFDF8"
    c2 = settings.get("banner_color_2") or "#EED5A3"
    bg_img_id = (settings.get("banner_bg_image") or "").strip()
    if bg_mode == "image" and bg_img_id:
        bgp = BASE_DIR / "uploads" / "banner_bgs" / bg_img_id
        if bgp.exists():
            bg_src = _img_to_data_uri(bgp) if for_print else f"/uploads/banner_bgs/{bg_img_id}"
            op = max(0.0, min(0.85, 1.0 - float(settings.get("banner_bg_opacity", 0.9))))
            banner_bg_css = f"linear-gradient(rgba(255,255,255,{op:.2f}), rgba(255,255,255,{op:.2f})), url('{bg_src}') center/cover no-repeat"
        else:
            banner_bg_css = th["banner_bg"]
    elif bg_mode == "solid":
        banner_bg_css = c1
    elif bg_mode == "gradient":
        banner_bg_css = f"linear-gradient(135deg, {c1} 0%, {c2} 100%)"
    else:
        banner_bg_css = th["banner_bg"]

    return f"""
{custom_font_css}@font-face {{
  font-family: 'AKVP_Castellar';
  src: url('{font_base}/CASTELAR.TTF') format('truetype');
}}
@font-face {{
  font-family: 'AKVP_Felix';
  src: url('{font_base}/FELIXTI.TTF') format('truetype');
}}
@font-face {{
  font-family: 'AKVP_Copperplate';
  src: url('{font_base}/COPRGTB.TTF') format('truetype');
}}
@font-face {{
  font-family: 'AKVP_Garamond';
  src: url('{font_base}/GARABD.TTF') format('truetype');
}}
@font-face {{
  font-family: 'AKVP_Callig';
  src: url('{font_base}/LCALLIG.TTF') format('truetype');
}}
{page_rule}
.calendar-sheet-scope * {{
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}}
.month-page {{
  width: var(--cal-page-w, {inner_w});
  height: var(--cal-page-h, {inner_h});
  page-break-after: always;
  break-after: page;
  overflow: hidden;
  background: #FFFFFF;
  margin: 0 auto;
}}
.month-page:last-child {{
  page-break-after: auto;
  break-after: auto;
}}
.month-scaler {{
  width: {design_w:.3f}cm;
  height: {design_h:.3f}cm;
  transform: scale({scale:.4f});
  transform-origin: top left;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
  border: 1.4pt solid {th['primary']};
  border-radius: 3px;
  background: #FFFFFF;
  font-family: 'Nirmala UI', 'Latha', 'Noto Sans Tamil', 'Segoe UI', sans-serif;
  color: #1A1A1A;
}}
.cal-main-body {{
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
  overflow: hidden;
}}
.is-landscape .cal-main-body {{
  flex-direction: row;
  gap: 0.14cm;
  padding: 0.08cm 0.14cm 0.06cm 0.14cm;
}}
.is-landscape .grid-section {{
  flex: 1.72;
  height: 100% !important;
  min-height: 0 !important;
  padding: 0 !important;
}}
.is-landscape .big-date {{
  font-size: calc(var(--cal-date-pt, {date_pt}pt) * 0.82);
}}
.is-landscape .cols-6 .big-date {{
  font-size: calc(var(--cal-date6-pt, {date6_pt}pt) * 0.82);
}}
.is-landscape .tithi-time {{
  line-height: 1.02;
}}
.is-landscape .almanac-section {{
  flex: 1;
  grid-template-columns: 1fr 1fr;
  gap: 0.08cm;
  padding: 0 !important;
}}
.is-landscape .alm-col:last-child {{
  grid-column: span 2;
}}

.wall-top-banner {{
  display: flex;
  flex-direction: column;
  background: {banner_bg_css};
  border-bottom: 1.6pt solid {th['accent']};
}}
.banner-hero {{
  height: var(--cal-banner-h, {banner_h}cm);
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
  padding: 0.12cm 0.35cm 0.12cm 0.4cm;
  gap: 0.28cm;
}}
.hero-left {{
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  z-index: 2;
  min-width: 0;
  cursor: grab;
  user-select: none;
}}
.hero-left.hero-align-left {{
  align-items: flex-start;
  text-align: left;
}}
.hero-left.hero-align-left .akvp-header-row {{
  justify-content: flex-start;
}}
.hero-left.hero-align-right {{
  align-items: flex-end;
  text-align: right;
}}
.hero-left.hero-align-right .akvp-header-row {{
  justify-content: flex-end;
}}
.banner-placed-logo {{
  position: absolute;
  transform: translate(-50%, -50%);
  z-index: 4;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: grab;
  user-select: none;
  touch-action: none;
}}
.banner-placed-logo.logo-shape-badge {{
  background: {th['primary']};
  border-radius: 5px;
  padding: 0.07cm;
  border: 1pt solid {th['accent_bright']};
}}
.banner-placed-logo.logo-shape-circle {{
  background: {th['primary']};
  border-radius: 50%;
  padding: 0.08cm;
  border: 1pt solid {th['accent_bright']};
  overflow: hidden;
}}
.banner-placed-logo.logo-shape-circle .placed-logo-img {{
  border-radius: 50%;
  object-fit: cover;
}}
.banner-placed-logo.logo-shape-square {{
  background: rgba(255,255,255,0.85);
  border-radius: 4px;
  padding: 0.05cm;
  border: 1pt solid {th['primary']};
}}
.banner-placed-logo.logo-shape-none {{
  background: transparent;
  padding: 0;
  border: none;
}}
.placed-logo-img {{
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}}
.banner-extra-text {{
  position: absolute;
  transform: translate(-50%, -50%);
  z-index: 5;
  white-space: nowrap;
  cursor: grab;
  user-select: none;
  touch-action: none;
  line-height: 1.15;
}}
.akvp-header-row {{
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.28cm;
  width: 100%;
}}
.brand-logo-wrap {{
  display: flex;
  align-items: center;
  justify-content: center;
  background: {th['primary']};
  border-radius: 4px;
  padding: 0.08cm 0.12cm;
  border: 1pt solid {th['accent_bright']};
  flex-shrink: 0;
}}
.brand-logo {{
  max-height: 0.78cm;
  max-width: 1.05cm;
  object-fit: contain;
}}
.brand-year-badge {{
  font-family: var(--cal-title-font, {title_font});
  font-size: 14pt;
  font-weight: 900;
  color: #FEF3C7;
  background: linear-gradient(135deg, {th['primary_dark']} 0%, {th['primary_mid']} 100%);
  padding: 0.1cm 0.22cm;
  border-radius: 4px;
  border: 1pt solid {th['accent_bright']};
  line-height: 1;
  flex-shrink: 0;
}}
.akvp-ornament {{
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.16cm;
}}
.orn-line {{
  width: 1.15cm;
  height: 1.2pt;
  background: linear-gradient(90deg, rgba(180,83,9,0) 0%, {th['accent']} 50%, rgba(180,83,9,0) 100%);
}}
.akvp-title {{
  font-family: var(--cal-title-font, {title_font});
  font-size: var(--cal-title-pt, {title_pt}pt);
  font-weight: var(--cal-title-weight, {title_weight});
  font-style: var(--cal-title-style, {title_style});
  text-decoration: var(--cal-title-decor, {title_decor});
  line-height: 1.18;
  padding: 0.04em 0.12em;
  background: linear-gradient(180deg, {th['primary_dark']} 0%, {th['primary_mid']} 55%, {th['accent']} 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.22));
  white-space: nowrap;
}}
.akvp-title.title-fx-solid {{
  background: none;
  color: {th['primary']};
  -webkit-text-fill-color: {th['primary']};
  filter: none;
}}
.akvp-title.title-fx-emboss {{
  background: linear-gradient(180deg, #FEF08A 0%, {th['accent_bright']} 45%, {th['primary_dark']} 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(1px 2px 0px {th['primary_dark']});
}}
.akvp-title.title-fx-outline {{
  background: none;
  color: #FFFFFF;
  -webkit-text-fill-color: #FFFFFF;
  -webkit-text-stroke: 1.3px {th['primary_dark']};
  filter: drop-shadow(0 1px 2px rgba(0,0,0,0.3));
}}
.brand-en {{
  font-size: 7pt;
  font-weight: 800;
  letter-spacing: 1px;
  color: {th['primary_dark']};
  margin-top: 0.06cm;
}}
.hero-tamil-sub {{
  font-size: 6.9pt;
  font-weight: 700;
  color: {th['primary_dark']};
  margin-top: 0.1cm;
  background: rgba(255, 255, 255, 0.68);
  padding: 0.035cm 0.2cm;
  border-radius: 10px;
  border: 0.5pt solid rgba(180, 83, 9, 0.35);
}}

.hero-right {{
  width: var(--cal-pic-w, {banner_pic_w}cm);
  height: var(--cal-pic-h, {banner_pic_h}cm);
  max-height: calc(var(--cal-banner-h, {banner_h}cm) - 0.14cm);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2;
  flex-shrink: 0;
}}
.hero-portrait-wrap {{
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  position: relative;
}}
.hero-portrait-wrap.hand-draggable {{
  cursor: grab;
  user-select: none;
  touch-action: none;
}}
.hero-portrait-wrap.hand-draggable.is-dragging {{
  cursor: grabbing;
}}
.pic-hand-hint {{
  position: absolute;
  bottom: 3px;
  left: 50%;
  transform: translateX(-50%);
  background: rgba(15, 23, 42, 0.72);
  color: #fde68a;
  font-size: 8.5px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 999px;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.15s;
  white-space: nowrap;
}}
.hero-portrait-wrap.hand-draggable:hover .pic-hand-hint,
.hero-portrait-wrap.hand-draggable.is-dragging .pic-hand-hint {{
  opacity: 1;
}}
.hero-portrait-wrap.frame-matted {{
  padding: var(--cal-pic-pad, {pic_frame_px}px);
  background: linear-gradient(135deg, {th['accent_bright']} 0%, {th['primary']} 50%, {th['accent_bright']} 100%);
  border-radius: var(--cal-pic-rad, {pic_radius_px}px);
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.24);
}}
.hero-portrait-wrap.frame-matted .hero-portrait {{
  border-radius: max(0px, calc(var(--cal-pic-rad, {pic_radius_px}px) - 2px));
  border: 1pt solid #FFFDF8;
}}
.hero-portrait-wrap.frame-arch {{
  padding: var(--cal-pic-pad, {pic_frame_px}px);
  background: linear-gradient(135deg, {th['accent_bright']} 0%, {th['primary']} 100%);
  border-radius: 50% 50% var(--cal-pic-rad, {pic_radius_px}px) var(--cal-pic-rad, {pic_radius_px}px);
}}
.hero-portrait-wrap.frame-arch .hero-portrait {{
  border-radius: 48% 48% max(0px, calc(var(--cal-pic-rad, {pic_radius_px}px) - 2px)) max(0px, calc(var(--cal-pic-rad, {pic_radius_px}px) - 2px));
  border: 1pt solid #FFFDF8;
}}
.hero-portrait-wrap.frame-soft .hero-portrait {{
  border-radius: var(--cal-pic-rad, {pic_radius_px}px);
}}
.hero-portrait {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

.month-meta-bar {{
  min-height: 0.92cm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.16cm;
  padding: 0.055cm 0.22cm;
  background: linear-gradient(135deg, {th['primary_dark']} 0%, {th['primary_mid']} 65%, {th['primary']} 100%);
  color: #FFFFFF;
  border-top: 1.2pt solid {th['accent_bright']};
}}
.mm-left {{ display: flex; align-items: baseline; gap: 0.10cm; flex-shrink: 0; white-space: nowrap; }}
.mm-en {{ font-size: 11.6pt; font-weight: 900; letter-spacing: 0.5px; color: #FFFFFF; }}
.mm-dot {{ font-size: 10pt; color: #FDE68A; }}
.mm-ta {{ font-size: 10.4pt; font-weight: 800; color: #FEF3C7; white-space: nowrap; }}
.mm-center {{ flex: 1; min-width: 0; text-align: center; line-height: 1.24; }}
.mm-tspan {{ font-size: 7.3pt; font-weight: 700; color: #FFFFFF; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.mm-tspan-en {{ font-size: 6.4pt; font-weight: 400; color: #FCE7F3; }}
.mm-ruthu {{ font-size: 6.3pt; color: #FDE68A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.mm-right {{
  flex-shrink: 0;
  white-space: nowrap;
  text-align: right;
  background: rgba(0,0,0,0.22);
  padding: 0.04cm 0.12cm;
  border-radius: 3px;
  border: 0.5pt solid rgba(253,230,138,0.45);
}}
.mm-sun-title {{
  font-size: 5.5pt; font-weight: 700; color: #FDE68A;
  display: flex; align-items: center; justify-content: flex-end; gap: 0.05cm; white-space: nowrap;
}}
.mm-sun-val {{ font-size: 5.25pt; color: #FFFFFF; margin-top: 0.02cm; white-space: nowrap; }}

.grid-section {{
  height: var(--cal-grid-h, {grid_h}cm);
  flex: 0 0 auto;
  padding: 0.09cm 0.14cm 0.07cm 0.14cm;
  overflow: hidden;
}}
.cal-table {{ width: 100%; height: 100%; border-collapse: collapse; table-layout: fixed; }}
.cal-table tbody tr {{ height: 14.28%; }}
.cal-table.grid-horiz tr.wk-top-row {{ height: 0.56cm; }}
.cal-table.grid-horiz.rows-5 tr.week-row {{ height: calc((100% - 0.56cm) / 5); }}
.cal-table.grid-horiz.rows-6 tr.week-row {{ height: calc((100% - 0.56cm) / 6); }}
.wk-top-cell {{
  background: #FFF1F2; border: 0.8pt solid {th['border']}; text-align: center; vertical-align: middle; padding: 0.03cm;
  font-size: 8.2pt; font-weight: 900; color: {th['primary']}; line-height: 1;
}}
.wk-top-sun {{ background: {th['primary']}; color: #FFFFFF; }}
.wk-top-sat {{ background: #EFF6FF; color: #1E3A8A; }}
.wk-top-ta {{ font-size: 6.4pt; font-weight: 800; opacity: 0.92; }}
.grid-horiz .big-date {{ font-size: calc(var(--cal-date-pt, {date_pt}pt) * 0.84); }}
.grid-horiz.rows-6 .big-date {{ font-size: calc(var(--cal-date6-pt, {date6_pt}pt) * 0.82); }}
.grid-horiz .vert-tithi {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.96); }}
.grid-horiz .vaastu-vert {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.88); }}
.grid-horiz .ev-head {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.04); }}
.grid-horiz .tithi-time {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.85); }}
.grid-horiz .ewk-box {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.86); line-height: 1.1; }}
.grid-horiz .ewk-hdr {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.04); }}
.wk-cell {{
  width: 1.42cm;
  background: #FFF1F2;
  border: 0.8pt solid {th['border']};
  text-align: center;
  vertical-align: middle;
  padding: 0.04cm;
}}
.wk-sun {{ background: {th['primary']}; color: #FFFFFF; }}
.wk-sun .wk-en, .wk-sun .wk-ta {{ color: #FFFFFF; }}
.wk-sat {{ background: #EFF6FF; }}
.wk-en {{ font-size: 9.4pt; font-weight: 900; color: {th['primary']}; letter-spacing: 0.3px; line-height: 1.05; }}
.wk-sat .wk-en {{ color: #1E3A8A; }}
.wk-ta {{ font-size: 6.9pt; font-weight: 800; color: {th['primary_mid']}; margin-top: 0.02cm; }}
.wk-sat .wk-ta {{ color: #1E40AF; }}

.day-cell {{
  border: 0.75pt solid {th['border']};
  vertical-align: top;
  padding: 0.04cm 0.06cm;
  background: #FFFFFF;
  overflow: hidden;
}}
.empty-cell {{ background: #FFFDF7; vertical-align: middle; }}
.empty-wk-card {{ background: #F8FAFC; padding: 0.05cm 0.07cm; }}
.empty-wk-sun {{ background: #FFF7F7; }}
.empty-wk-sat {{ background: #F0F9FF; }}
.ewk-box {{
  display: flex; flex-direction: column; justify-content: center; gap: 0.025cm;
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.96); line-height: 1.3; color: #334155;
}}
.ewk-hdr {{
  font-weight: 900; font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.18);
  color: {th['primary']}; border-bottom: 0.5pt solid #CBD5E1; padding-bottom: 0.02cm; margin-bottom: 0.02cm;
}}
.empty-wk-sat .ewk-hdr {{ color: #1E3A8A; }}
.ewk-sub {{ font-size: 0.85em; font-weight: 700; color: #64748B; }}
.ewk-soo {{ color: #7C2D12; font-weight: 700; }}
.is-sunday {{ background: #FFF7F7; }}
.is-holiday {{ background: #FEE2E2; }}
.is-bank-holiday {{ background: #FEF9C3; }}
.has-memory {{ box-shadow: inset 0 0 0 1.2pt #DB2777; }}

.cell-inner {{ display: flex; flex-direction: column; justify-content: space-between; height: 100%; }}
.cell-hdr {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 0.03cm; min-height: 0.24cm; }}
.tithi-time {{
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.92);
  line-height: 1.32; color: #475569; font-weight: 600; margin-bottom: 0.025cm;
}}
.cols-6 .tithi-time {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.86); }}
.corner-icons {{ display: flex; align-items: center; gap: 0.03cm; flex-shrink: 0; }}
.kari-chip {{
  display: inline-block; background: #334155; color: #FFFFFF;
  font-size: 4.2pt; font-weight: 800; padding: 0.01cm 0.05cm; border-radius: 2px; line-height: 1.15;
}}

.cell-mid-area {{ display: flex; align-items: stretch; flex: 1; min-height: 0; margin-top: 0.02cm; }}
.vert-tithi {{
  writing-mode: vertical-rl; transform: rotate(180deg);
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.06);
  font-weight: 700; color: #0F766E; line-height: 1;
  display: flex; align-items: center; justify-content: center;
  padding-left: 0.02cm; white-space: nowrap; flex-shrink: 0;
}}
.vaastu-vert {{
  writing-mode: vertical-rl; transform: rotate(180deg);
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.98);
  font-weight: 800; color: #6D28D9; line-height: 1;
  display: flex; align-items: center; justify-content: center;
  white-space: nowrap; flex-shrink: 0;
}}
.pak-v {{ color: #15803D; font-size: 4pt; }}
.pak-t {{ color: #9333EA; font-size: 4pt; }}

.cell-center {{ flex: 1; display: flex; flex-direction: column; min-width: 0; padding: 0 0.04cm; position: relative; }}
.ev-top-wrap {{ position: relative; z-index: 3; min-height: 0.14cm; flex-shrink: 0; }}
.ev-head {{
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.16);
  font-weight: 800; line-height: 1.28; margin-top: 0.02cm;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.cols-6 .ev-head {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.05); }}
.ev-fest {{ color: #991B1B; }}
.ev-vir  {{ color: #0F766E; }}
.ev-sub {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.96); font-weight: 700; color: #B45309; line-height: 1.24; margin-top: 0.02cm; }}

.mem-pill {{
  display: inline-flex;
  align-items: center;
  gap: 0.04cm;
  background: #FCE7F3;
  color: #9D174D;
  border: 0.45pt solid #F472B6;
  border-radius: 2.5px;
  padding: 0.02cm 0.06cm;
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.02);
  font-weight: 800;
  line-height: 1.2;
  max-width: 100%;
  margin-top: 0.03cm;
}}
.mem-pill span {{
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}
.mem-photo-ico {{
  border-radius: 50%;
  object-fit: cover;
  border: 0.5pt solid #BE185D;
  flex-shrink: 0;
  display: inline-block;
  vertical-align: middle;
}}
.cell-mem-portrait {{
  border-radius: 4px;
  border: 0.9pt solid #DB2777;
  box-shadow: 0 1px 2px rgba(0,0,0,0.2);
  object-fit: cover;
}}

.center-stage {{
  position: absolute; inset: 0;
  display: flex; align-items: center; justify-content: center;
  min-height: 0; overflow: visible; pointer-events: none;
}}
.art-box {{
  position: absolute; left: 0.04cm; bottom: 0.03cm;
  display: flex; flex-wrap: nowrap; align-items: flex-end; justify-content: flex-start;
  gap: 0.04cm; max-width: none; flex-shrink: 0;
  z-index: 1; pointer-events: none;
  transform: translate(var(--cal-icon-x, {icon_x}cm), calc(-1 * var(--cal-icon-y, {icon_y}cm)));
}}
.cell-art-img, .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.72);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.72);
  max-height: none; max-width: none;
  object-fit: contain; display: block; flex-shrink: 0;
}}
.art-box.art-multi-2 .cell-art-img, .art-box.art-multi-2 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.58);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.58);
}}
.art-box.art-multi-3 .cell-art-img, .art-box.art-multi-3 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.46);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.46);
}}
.art-box.art-multi-4 .cell-art-img, .art-box.art-multi-4 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.36);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.36);
}}
.cols-6 .cell-art-img, .cols-6 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.62);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.62);
}}
.grid-horiz .cell-art-img, .grid-horiz .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.62);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.62);
}}
.grid-horiz .art-box.art-multi-2 .cell-art-img, .grid-horiz .art-box.art-multi-2 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.50);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.50);
}}
.grid-horiz .art-box.art-multi-3 .cell-art-img, .grid-horiz .art-box.art-multi-3 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.38);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.38);
}}
.grid-horiz .art-box.art-multi-4 .cell-art-img, .grid-horiz .art-box.art-multi-4 .cell-art-svg {{
  height: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.30);
  width: calc(var(--cal-icon-cm, {icon_cm}cm) * 0.30);
}}
.moon-orb {{ display: inline-flex; align-items: center; flex-shrink: 0; }}

.big-date {{
  position: relative; z-index: 2;
  font-size: var(--cal-date-pt, {date_pt}pt);
  font-weight: 900; line-height: 0.86; color: #1E1B6A;
  letter-spacing: -1px; text-align: center;
  text-shadow: 0 0 4px rgba(255,255,255,0.95), 0 0 2px #FFFFFF;
}}
.cols-6 .big-date {{ font-size: var(--cal-date6-pt, {date6_pt}pt); letter-spacing: -0.5px; }}
.big-date.is-red {{ color: #DC2626; }}

.cell-ftr {{
  display: flex; justify-content: space-between; align-items: center; gap: 0.06cm;
  margin-top: 0.02cm; border-top: 0.4pt dashed #E2E8F0; padding-top: 0.02cm;
  overflow: hidden; min-width: 0;
}}
.nak-line {{
  flex: 1; min-width: 0;
  font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 1.0);
  font-weight: 700; color: #334155;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}
.cols-6 .nak-line {{ font-size: calc(var(--cal-cell-pt, {cell_text_pt}pt) * 0.91); }}
.yog {{ font-size: 4pt; font-weight: 800; padding: 0 0.03cm; border-radius: 1.5px; }}
.y-a {{ background: #DCFCE7; color: #166534; }}
.y-s {{ background: #E0F2FE; color: #075985; }}
.y-m {{ background: #FEE2E2; color: #991B1B; }}

.tdate {{ font-size: var(--cal-tdate-pt, {tdate_pt}pt); font-weight: 900; color: #0F172A; line-height: 1; flex-shrink: 0; white-space: nowrap; }}
.tdate-first {{
  background: {th['primary']}; color: #FFFFFF; font-size: calc(var(--cal-tdate-pt, {tdate_pt}pt) * 0.62);
  padding: 0.015cm 0.05cm; border-radius: 2px; max-width: 62%; overflow: hidden; text-overflow: ellipsis;
}}

.almanac-section {{
  flex: 1; display: grid; grid-template-columns: repeat(3, 1fr);
  gap: 0.14cm; padding: 0.04cm 0.14cm 0.08cm 0.14cm;
  overflow: hidden; min-height: 0;
}}
.alm-col {{ display: flex; flex-direction: column; gap: 0.08cm; min-height: 0; }}
.ev-svg {{ display: inline-block; vertical-align: middle; flex-shrink: 0; }}
.sb-card {{ border: 0.7pt solid #CBD5E1; border-radius: 3px; background: #FFFFFF; overflow: hidden; }}
.sb-card.full-h {{ flex: 1; display: flex; flex-direction: column; }}
.sb-title {{
  display: flex; align-items: center; gap: 0.08cm;
  font-size: calc(var(--cal-alm-pt, {almanac_pt}pt) * 1.08);
  font-weight: 800; padding: 0.045cm 0.1cm; color: #FFFFFF;
}}
.hol-title  {{ background: #991B1B; }}
.fest-title {{ background: #B45309; }}
.vir-title  {{ background: #1E3A8A; }}
.muh-title  {{ background: #166534; }}
.ecl-title  {{ background: #4C1D95; }}
.mem-title  {{ background: #BE185D; }}

.sb-list {{
  list-style: none; padding: 0.05cm 0.1cm;
  font-size: var(--cal-alm-pt, {almanac_pt}pt); line-height: 1.34;
}}
.sb-li {{
  display: flex; align-items: flex-start; gap: 0.07cm;
  padding: 0.025cm 0; border-bottom: 0.35pt dashed #E2E8F0;
}}
.sb-li:last-child {{ border-bottom: none; }}
.sb-li .ev-svg {{ margin-top: 0.02cm; }}
.sb-empty {{ padding: 0.08cm 0.12cm; font-size: var(--cal-alm-pt, {almanac_pt}pt); color: #64748B; font-style: italic; }}

.vir-table {{ width: 100%; border-collapse: collapse; font-size: var(--cal-alm-pt, {almanac_pt}pt); }}
.vir-table td {{ padding: 0.036cm 0.08cm; border-bottom: 0.35pt solid #E2E8F0; line-height: 1.3; }}
.vir-table tr:last-child td {{ border-bottom: none; }}
.vk {{ width: 1.72cm; font-weight: 700; color: #1E293B; background: #F8FAFC; border-right: 0.5pt solid #E2E8F0; }}
.vk-in {{ display: inline-flex; align-items: center; gap: 0.05cm; }}
.vv {{ color: #0F172A; font-weight: 600; }}
.muh-v {{ color: #166534; font-weight: 700; }}
.muh-t {{ color: #B45309; font-weight: 700; }}
.kari-v {{ color: #991B1B; }}
.vaastu-v {{ color: #0369A1; font-weight: 700; }}

.bottom-strip {{ border-top: 1.2pt solid {th['primary']}; background: #F8FAFC; padding: 0.07cm 0.14cm; }}
.timings-row {{ display: grid; grid-template-columns: repeat(7, 1fr); gap: 0.08cm; }}
.tcol {{
  background: #FFFFFF; border: 0.5pt solid #CBD5E1; border-radius: 2.5px;
  padding: 0.035cm 0.065cm; font-size: 4.8pt; line-height: 1.18;
}}
.tcol-sun {{ border-color: #FCA5A5; background: #FFF7F7; }}
.tc-day {{ font-weight: 800; font-size: 5.6pt; color: #1E293B; border-bottom: 0.45pt solid #E2E8F0; margin-bottom: 0.02cm; padding-bottom: 0.01cm; }}
.tcol-sun .tc-day {{ color: {th['primary']}; }}
.tc-lbl {{ font-weight: 700; color: #475569; }}
.tc-soo {{ color: #7C2D12; font-weight: 700; }}
.legend-bar {{
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  font-size: 5pt; color: #334155; margin-top: 0.055cm; padding-top: 0.04cm; border-top: 0.45pt dashed #CBD5E1;
}}
.legend-bar.no-top-timings {{ margin-top: 0; padding-top: 0; border-top: none; }}
.lg-item {{ display: inline-flex; align-items: center; gap: 0.05cm; }}
"""

def render_full_document(year_data, settings, memories, months_filter=None, for_print=True):
    css = build_calendar_css(settings, for_print=for_print)
    m_nums = months_filter or list(range(1, 13))
    pages = [
        render_month_html(year_data[str(m)], settings, memories, inline_b64=for_print)
        for m in m_nums
    ]
    return f"""<!DOCTYPE html>
<html lang="ta">
<head>
<meta charset="utf-8">
<title>{html.escape(settings.get('calendar_name', 'AKVP'))} Tamil Calendar</title>
<style>
body {{ margin: 0; padding: 0; background: #FFFFFF; }}
{css}
</style>
</head>
<body class="calendar-sheet-scope">
{''.join(pages)}
</body>
</html>
"""
