import base64
import json
import pathlib
import html
from icons import (
    get_event_icon,
    get_cell_artwork,
    SVG_AMAVASAI, SVG_POURNAMI,
    SVG_VAASTU, SVG_GOPURAM, SVG_SUN, SVG_LAMP, SVG_ECLIPSE,
    SVG_KALASH, SVG_STAR, SVG_TRISHUL, SVG_NAMAM, SVG_GANESHA, SVG_VEL,
    SVG_PANDAL_VALAR, SVG_PANDAL_THEI
)

BASE_DIR = pathlib.Path(__file__).parent
DATA_PATH = BASE_DIR / "panchangam_2027.json"
HTML_PATH = BASE_DIR / "tamil_calendar_2027.html"
SKETCH_DIR = BASE_DIR / "assets" / "banner_framed"

# Branding config (logo can be added later via CALENDAR_LOGO_PATH)
CALENDAR_NAME_TA = "AKVP"
CALENDAR_NAME_EN = "தமிழ் மாத காலண்டர்  •  TAMIL MONTHLY WALL CALENDAR"
CALENDAR_LOGO_PATH = ""

def _load_sketches_map():
    out = {}
    for idx in range(1, 8):
        p = SKETCH_DIR / f"banner_framed_{idx}.png"
        if p.exists():
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            out[idx] = f"data:image/png;base64,{b64}"
    return out

BANNER_SKETCHES = _load_sketches_map()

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
    "தமிழ்ப் புத்தாண்டு (பிலவங்க)": "தமிழ்ப் புத்தாண்டு",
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

def fmt_day_list(recs, cond):
    items = [str(r["day"]) for r in recs if cond(r)]
    return ", ".join(items) if items else "இல்லை"

def render_brand_logo():
    if CALENDAR_LOGO_PATH and pathlib.Path(CALENDAR_LOGO_PATH).exists():
        p = pathlib.Path(CALENDAR_LOGO_PATH)
        ext = p.suffix.lower().lstrip(".") or "png"
        mime = "jpeg" if ext in ("jpg", "jpeg") else ("svg+xml" if ext == "svg" else "png")
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        return f'<img class="brand-logo" src="data:image/{mime};base64,{b64}" alt="Logo">'
    return SVG_GOPURAM(28)

def build_almanac_panel(m_data):
    recs = m_data["days"]

    hol_items = []
    for r in recs:
        if r["holiday"]:
            h = r["holiday"]
            tag = " (வங்கி)" if not h["is_public"] else ""
            ico = get_event_icon(h["ta"], 8)
            hol_items.append(
                f"<li class='sb-li'>{ico}<span><b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {html.escape(h['ta'])}{tag}</span></li>"
            )

    fest_items = []
    for r in recs:
        if r["festival"]:
            f = r["festival"]
            ico = get_event_icon(f["ta"], 8)
            fest_items.append(
                f"<li class='sb-li'>{ico}<span><b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {html.escape(f['ta'])}</span></li>"
            )

    vir_rows = [
        ("அமாவாசை", SVG_AMAVASAI(7), fmt_day_list(recs, lambda r: "அமாவாசை" in r["virathams"])),
        ("பௌர்ணமி", SVG_POURNAMI(7), fmt_day_list(recs, lambda r: "பௌர்ணமி" in r["virathams"])),
        ("ஏகாதசி", SVG_NAMAM(7), fmt_day_list(recs, lambda r: "ஏகாதசி" in r["virathams"])),
        ("பிரதோஷம்", SVG_TRISHUL(7), ", ".join(
            f"{r['day']}{'(சனி)' if 'சனிப்' in v else '(சோ)' if 'சோமப்' in v else ''}"
            for r in recs for v in r["virathams"] if "பிரதோஷம்" in v
        ) or "இல்லை"),
        ("ச.சதுர்த்தி", SVG_GANESHA(7), fmt_day_list(recs, lambda r: "ச.சதுர்த்தி" in r["virathams"])),
        ("சதுர்த்தி", SVG_GANESHA(7), fmt_day_list(recs, lambda r: "சதுர்த்தி" in r["virathams"])),
        ("சஷ்டி", SVG_VEL(7), fmt_day_list(recs, lambda r: "சஷ்டி" in r["virathams"])),
        ("கார்த்திகை", SVG_LAMP(7), fmt_day_list(recs, lambda r: "கார்த்திகை" in r["virathams"])),
        ("சிவராத்திரி", SVG_TRISHUL(7), fmt_day_list(recs, lambda r: any("சிவராத்திரி" in v for v in r["virathams"]))),
        ("அஷ்டமி", "", fmt_day_list(recs, lambda r: r["is_ashtami"])),
        ("நவமி", "", fmt_day_list(recs, lambda r: r["is_navami"])),
    ]

    val_muh = fmt_day_list(recs, lambda r: r["muhurtham"] == "V")
    thei_muh = fmt_day_list(recs, lambda r: r["muhurtham"] == "T")
    kari_list = fmt_day_list(recs, lambda r: r["is_kari"])
    vaastu_items = [
        f"<b>{r['day']:02d}</b> ({r['tamil_month']} {r['tamil_day']}): {r['vaastu_time']}"
        for r in recs if r["vaastu_time"]
    ]
    eclipses = m_data.get("eclipses", [])

    col1 = []
    col1.append('<div class="sb-card">')
    col1.append(f'<div class="sb-title hol-title">{SVG_STAR(8)}<span>அரசினர் விடுமுறை நாட்கள்</span></div>')
    if hol_items:
        col1.append('<ul class="sb-list">' + "".join(hol_items) + "</ul>")
    else:
        col1.append('<div class="sb-empty">இந்த மாதத்தில் அரசு விடுமுறை இல்லை</div>')
    col1.append("</div>")

    col1.append('<div class="sb-card">')
    col1.append(f'<div class="sb-title muh-title">{SVG_KALASH(8)}<span>சுபமுகூர்த்தம் • கரிநாள் • வாஸ்து</span></div>')
    col1.append('<table class="vir-table">')
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_PANDAL_VALAR(7)}<span>வளர்பிறை</span></span></td><td class='vv muh-v'>{val_muh}</td></tr>")
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_PANDAL_THEI(7)}<span>தேய்பிறை</span></span></td><td class='vv muh-t'>{thei_muh}</td></tr>")
    col1.append(f"<tr><td class='vk'><span class='vk-in'><span class='kari-chip'>கரி</span><span>கரிநாள்</span></span></td><td class='vv kari-v'>{kari_list}</td></tr>")
    v_str = "<br>".join(vaastu_items) if vaastu_items else "இல்லை"
    col1.append(f"<tr><td class='vk'><span class='vk-in'>{SVG_VAASTU(7)}<span>வாஸ்து நாள்</span></span></td><td class='vv vaastu-v'>{v_str}</td></tr>")
    col1.append("</table></div>")

    if eclipses:
        col1.append('<div class="sb-card">')
        col1.append(f'<div class="sb-title ecl-title">{SVG_ECLIPSE(8)}<span>கிரகண விபரம் (2027)</span></div>')
        col1.append('<ul class="sb-list">' + "".join(f"<li class='sb-li'>{SVG_ECLIPSE(7)}<span>{html.escape(e)}</span></li>" for e in eclipses) + "</ul>")
        col1.append("</div>")

    col2 = []
    col2.append('<div class="sb-card full-h">')
    col2.append(f'<div class="sb-title fest-title">{SVG_LAMP(8)}<span>பண்டிகைகள் &amp; சிறப்பு நாட்கள்</span></div>')
    if fest_items:
        col2.append('<ul class="sb-list">' + "".join(fest_items) + "</ul>")
    else:
        col2.append('<div class="sb-empty">சிறப்பு பண்டிகைகள் இல்லை</div>')
    col2.append("</div>")

    col3 = []
    col3.append('<div class="sb-card full-h">')
    col3.append(f'<div class="sb-title vir-title">{SVG_TRISHUL(8)}<span>முக்கிய விரத தினங்கள்</span></div>')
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

def render_cell(r):
    classes = ["day-cell"]
    if r["sun_wkday"] == 0:
        classes.append("is-sunday")
    if r["holiday"] and r["holiday"]["is_public"]:
        classes.append("is-holiday")
    elif r["holiday"] and not r["holiday"]["is_public"]:
        classes.append("is-bank-holiday")

    corner_icons = []
    if r["muhurtham"] == "V":
        corner_icons.append(f'<span title="வளர்பிறை சுபமுகூர்த்தம்">{SVG_PANDAL_VALAR(10)}</span>')
    elif r["muhurtham"] == "T":
        corner_icons.append(f'<span title="தேய்பிறை சுபமுகூர்த்தம்">{SVG_PANDAL_THEI(10)}</span>')
    if r["vaastu_time"]:
        corner_icons.append(f'<span title="வாஸ்து நாள்">{SVG_VAASTU(9)}</span>')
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

    vert_lbl = r["tithi_ta"]
    tithi_lines = r.get("tithi_span", "").split("\n")
    tithi_span_html = "<br>".join(html.escape(x) for x in tithi_lines if x)
    artwork_html = get_cell_artwork(r)

    y_cls = "y-a" if r["yogam_code"] == "A" else ("y-m" if r["yogam_code"] == "M" else "y-s")
    y_lbl = "அமி" if r["yogam_code"] == "A" else ("மர" if r["yogam_code"] == "M" else "சித்")
    pak_sym = "▲" if r["paksham"] == "வ" else "▼"
    pak_cls = "pak-v" if r["paksham"] == "வ" else "pak-t"

    if r["tamil_day"] == 1 or r["day"] == 1:
        tdate_html = f'<span class="tdate tdate-first">{r["tamil_month"]} {r["tamil_day"]}</span>'
    else:
        tdate_html = f'<span class="tdate">{r["tamil_day"]}</span>'

    moon_orb = ""
    if "அமாவாசை" in r["virathams"]:
        moon_orb = f'<span class="moon-orb">{SVG_AMAVASAI(7)}</span>'
    elif "பௌர்ணமி" in r["virathams"]:
        moon_orb = f'<span class="moon-orb">{SVG_POURNAMI(7)}</span>'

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
            </div>
            <div class="center-stage">
              <div class="art-box">{artwork_html}{moon_orb}</div>
              <div class="{date_cls}">{r['day']}</div>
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

def render_month_page(m_data):
    m_num = m_data["month_num"]
    sketch_idx = ((m_num - 1) % 7) + 1
    sketch_src = BANNER_SKETCHES.get(sketch_idx, "")

    recs = m_data["days"]
    first_wkday = recs[0]["sun_wkday"]
    total_slots = first_wkday + len(recs)
    num_cols = (total_slots + 6) // 7
    grid = [[None for _ in range(num_cols)] for _ in range(7)]
    for r in recs:
        idx = first_wkday + (r["day"] - 1)
        col = idx // 7
        row = idx % 7
        grid[row][col] = r

    grid_cls = "cal-table cols-6" if num_cols == 6 else "cal-table cols-5"

    rows_html = []
    for row_i in range(7):
        w_ta, w_en = WEEKDAYS[row_i]
        w_cls = "wk-cell wk-sun" if row_i == 0 else ("wk-cell wk-sat" if row_i == 6 else "wk-cell")
        tds = [f'<th class="{w_cls}"><div class="wk-en">{w_en}</div><div class="wk-ta">{w_ta}</div></th>']
        for col_i in range(num_cols):
            c = grid[row_i][col_i]
            if c is None:
                tds.append('<td class="day-cell empty-cell"></td>')
            else:
                tds.append(render_cell(c))
        rows_html.append("<tr>" + "".join(tds) + "</tr>")

    sun_str = " • ".join(m_data["sun_samples"])

    timing_cols = []
    for i, (wta, nalla, rahu, yama, kuli, soolam) in enumerate(WEEKDAY_TIMINGS):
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

    portrait_html = (
        f'<div class="hero-portrait-wrap"><img class="hero-portrait" src="{sketch_src}" alt="Portrait {sketch_idx}"></div>'
        if sketch_src else ""
    )

    return f"""
    <section class="month-page">
      <!-- COMPACT TOP BANNER (REDUCED ~40%): ONE FRAMED COLOR-PENCIL SKETCH + STYLISH AKVP -->
      <header class="wall-top-banner">
        <div class="banner-hero">
          <div class="hero-left">
            <div class="akvp-header-row">
              <div class="brand-logo-wrap">{render_brand_logo()}</div>
              <div class="akvp-ornament">
                <span class="orn-line"></span>
                <span class="akvp-title">{html.escape(CALENDAR_NAME_TA)}</span>
                <span class="orn-line"></span>
              </div>
              <div class="brand-year-badge">2027</div>
            </div>
            <div class="brand-en">{html.escape(CALENDAR_NAME_EN)}</div>
            <div class="hero-tamil-sub">
              {m_data['tamil_year']} &nbsp;•&nbsp; {m_data['thiruvalluvar_year']}
            </div>
          </div>

          <div class="hero-right">
            {portrait_html}
          </div>
        </div>

        <div class="month-meta-bar">
          <div class="mm-left">
            <span class="mm-en">{m_data['en_name']}</span>
            <span class="mm-dot">•</span>
            <span class="mm-ta">{m_data['ta_name']} 2027</span>
          </div>
          <div class="mm-center">
            <div class="mm-tspan">{m_data['tamil_span']} <span class="mm-tspan-en">({m_data['tamil_span_en']})</span></div>
            <div class="mm-ruthu">{m_data['ruthu']}</div>
          </div>
          <div class="mm-right">
            <div class="mm-sun-title">{SVG_SUN(8)}<span>சூரிய உதயம் / அஸ்தமனம் (சென்னை)</span></div>
            <div class="mm-sun-val">{sun_str}</div>
          </div>
        </div>
      </header>

      <!-- MAIN HORIZONTAL-WEEK CALENDAR GRID -->
      <div class="grid-section">
        <table class="{grid_cls}">
          <tbody>
            {''.join(rows_html)}
          </tbody>
        </table>
      </div>

      <!-- MONTHLY ALMANAC SUMMARY PANEL (3 COLUMNS) -->
      <section class="almanac-section">
        {build_almanac_panel(m_data)}
      </section>

      <!-- BOTTOM DAILY TIMINGS & LEGEND -->
      <footer class="bottom-strip">
        <div class="timings-row">
          {''.join(timing_cols)}
        </div>
        <div class="legend-bar">
          <span><b>குறியீடுகள்:</b></span>
          <span class="lg-item">{SVG_AMAVASAI(7)} அமாவாசை</span>
          <span class="lg-item">{SVG_POURNAMI(7)} பௌர்ணமி</span>
          <span class="lg-item">{SVG_PANDAL_VALAR(8)} வளர்பிறை முகூர்த்தம்</span>
          <span class="lg-item">{SVG_PANDAL_THEI(8)} தேய்பிறை முகூர்த்தம்</span>
          <span class="lg-item">{SVG_VAASTU(7)} வாஸ்து நாள்</span>
          <span class="lg-item"><span class="kari-chip">கரி</span> கரிநாள்</span>
          <span><b class="pak-v">▲</b> வளர்பிறை / <b class="pak-t">▼</b> தேய்பிறை</span>
          <span><b>அமி/சித்/மர:</b> அமிர்த/சித்த/மரண யோகம் (திருக்கணித பஞ்சாங்கம்)</span>
        </div>
      </footer>
    </section>
    """

CSS = """
@font-face {
  font-family: 'AKVPStylish';
  src: url('file:///C:/Windows/Fonts/CASTELAR.TTF') format('truetype');
  font-weight: normal;
  font-style: normal;
}
@page {
  size: 21.0cm 30.5cm;
  margin: 0.42cm 0.42cm;
}
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
body {
  font-family: 'Nirmala UI', 'Latha', 'Segoe UI', sans-serif;
  color: #1A1A1A;
  background: #FFFFFF;
}
.month-page {
  width: 20.14cm;
  height: 29.62cm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  page-break-after: always;
  break-after: page;
  overflow: hidden;
  border: 1.4pt solid #7C131D;
  border-radius: 3px;
  background: #FFFFFF;
}
.month-page:last-child {
  page-break-after: auto;
  break-after: auto;
}

/* COMPACT TOP BANNER (REDUCED ~40% HEIGHT) SYNCED WITH FRAMED COLOR PENCIL SKETCH */
.wall-top-banner {
  display: flex;
  flex-direction: column;
  background: radial-gradient(ellipse at 65% 45%, #FFFDF8 0%, #FBF0D6 58%, #EED5A3 100%);
  border-bottom: 1.6pt solid #C88A1E;
}
.banner-hero {
  height: 3.7cm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
  padding: 0.14cm 0.35cm 0.14cm 0.4cm;
  gap: 0.3cm;
}
.hero-left {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  z-index: 2;
}
.akvp-header-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.32cm;
  width: 100%;
}
.brand-logo-wrap {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #7C131D;
  border-radius: 4px;
  padding: 0.08cm 0.12cm;
  border: 1pt solid #D99B26;
  flex-shrink: 0;
}
.brand-logo {
  max-height: 0.75cm;
  max-width: 1.0cm;
  object-fit: contain;
}
.brand-year-badge {
  font-family: 'AKVPStylish', 'Georgia', serif;
  font-size: 14pt;
  font-weight: 900;
  color: #FEF3C7;
  background: linear-gradient(135deg, #6E0D17 0%, #9E1B24 100%);
  padding: 0.1cm 0.22cm;
  border-radius: 4px;
  border: 1pt solid #D99B26;
  line-height: 1;
  flex-shrink: 0;
}
.akvp-ornament {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.18cm;
}
.orn-line {
  width: 1.3cm;
  height: 1.2pt;
  background: linear-gradient(90deg, rgba(180,83,9,0) 0%, #B45309 50%, rgba(180,83,9,0) 100%);
}
.akvp-title {
  font-family: 'AKVPStylish', 'Castellar', 'Felix Titling', 'Georgia', serif;
  font-size: 31pt;
  font-weight: 900;
  letter-spacing: 4px;
  line-height: 1;
  background: linear-gradient(180deg, #5B0A12 0%, #9E1B24 55%, #B45309 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 1px 1px rgba(91, 10, 18, 0.22));
}
.brand-en {
  font-size: 7pt;
  font-weight: 800;
  letter-spacing: 1px;
  color: #6E0D17;
  margin-top: 0.08cm;
}
.hero-tamil-sub {
  font-size: 7pt;
  font-weight: 700;
  color: #78350F;
  margin-top: 0.12cm;
  background: rgba(255, 255, 255, 0.65);
  padding: 0.04cm 0.22cm;
  border-radius: 10px;
  border: 0.5pt solid rgba(180, 83, 9, 0.35);
}

.hero-right {
  width: 4.15cm;
  height: 3.38cm;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2;
  flex-shrink: 0;
}
.hero-portrait-wrap {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 0.05cm;
  background: linear-gradient(135deg, #D99B26 0%, #8B1A22 50%, #D99B26 100%);
  border-radius: 8px;
  box-shadow: 0 2px 6px rgba(91, 10, 18, 0.26);
}
.hero-portrait {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 6px;
  border: 1pt solid #FFFDF8;
  display: block;
}

/* MONTH META BAR */
.month-meta-bar {
  height: 0.92cm;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.05cm 0.28cm;
  background: linear-gradient(135deg, #6E0D17 0%, #9E1B24 65%, #7F141D 100%);
  color: #FFFFFF;
  border-top: 1.2pt solid #D99B26;
}
.mm-left {
  display: flex;
  align-items: baseline;
  gap: 0.12cm;
}
.mm-en {
  font-size: 13pt;
  font-weight: 900;
  letter-spacing: 0.7px;
  color: #FFFFFF;
}
.mm-dot { font-size: 11pt; color: #FDE68A; }
.mm-ta {
  font-size: 11.5pt;
  font-weight: 800;
  color: #FEF3C7;
}
.mm-center {
  text-align: center;
  line-height: 1.22;
}
.mm-tspan {
  font-size: 8.4pt;
  font-weight: 700;
  color: #FFFFFF;
}
.mm-tspan-en {
  font-size: 7pt;
  font-weight: 400;
  color: #FCE7F3;
}
.mm-ruthu {
  font-size: 6.7pt;
  color: #FDE68A;
}
.mm-right {
  text-align: right;
  background: rgba(0,0,0,0.22);
  padding: 0.05cm 0.14cm;
  border-radius: 3px;
  border: 0.5pt solid rgba(253,230,138,0.45);
}
.mm-sun-title {
  font-size: 5.8pt;
  font-weight: 700;
  color: #FDE68A;
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 0.06cm;
}
.mm-sun-val {
  font-size: 5.8pt;
  color: #FFFFFF;
  margin-top: 0.02cm;
}

/* MAIN CALENDAR GRID (~16.6cm height, 7 rows -> ~2.37cm per row) */
.grid-section {
  height: 16.6cm;
  padding: 0.1cm 0.14cm 0.08cm 0.14cm;
  overflow: hidden;
}
.cal-table {
  width: 100%;
  height: 100%;
  border-collapse: collapse;
  table-layout: fixed;
}
.cal-table tbody tr {
  height: 14.28%;
}
.wk-cell {
  width: 1.45cm;
  background: #FFF1F2;
  border: 0.8pt solid #D97706;
  text-align: center;
  vertical-align: middle;
  padding: 0.04cm;
}
.wk-sun { background: #991B1B; color: #FFFFFF; }
.wk-sun .wk-en, .wk-sun .wk-ta { color: #FFFFFF; }
.wk-sat { background: #EFF6FF; }
.wk-en {
  font-size: 9.5pt;
  font-weight: 900;
  color: #991B1B;
  letter-spacing: 0.3px;
  line-height: 1.05;
}
.wk-sat .wk-en { color: #1E3A8A; }
.wk-ta {
  font-size: 7pt;
  font-weight: 800;
  color: #B91C1C;
  margin-top: 0.03cm;
}
.wk-sat .wk-ta { color: #1E40AF; }

.day-cell {
  border: 0.75pt solid #D97706;
  vertical-align: top;
  padding: 0.04cm 0.06cm;
  background: #FFFFFF;
  overflow: hidden;
}
.empty-cell { background: #FFFDF7; }
.is-sunday { background: #FFF7F7; }
.is-holiday { background: #FEE2E2; }
.is-bank-holiday { background: #FEF9C3; }

.cell-inner {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
}
.cell-hdr {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.03cm;
  min-height: 0.25cm;
}
.tithi-time {
  font-size: 4.1pt;
  line-height: 1.08;
  color: #475569;
  font-weight: 600;
}
.cols-6 .tithi-time { font-size: 3.85pt; }
.corner-icons {
  display: flex;
  align-items: center;
  gap: 0.03cm;
  flex-shrink: 0;
}
.kari-chip {
  display: inline-block;
  background: #334155;
  color: #FFFFFF;
  font-size: 4.2pt;
  font-weight: 800;
  padding: 0.01cm 0.05cm;
  border-radius: 2px;
  line-height: 1.15;
}

.cell-mid-area {
  display: flex;
  align-items: stretch;
  flex: 1;
  min-height: 0;
  margin-top: 0.02cm;
}
.vert-tithi {
  writing-mode: vertical-rl;
  transform: rotate(180deg);
  font-size: 4.8pt;
  font-weight: 700;
  color: #0F766E;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding-left: 0.02cm;
  white-space: nowrap;
  flex-shrink: 0;
}
.vaastu-vert {
  writing-mode: vertical-rl;
  transform: rotate(180deg);
  font-size: 4.5pt;
  font-weight: 800;
  color: #6D28D9;
  line-height: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  white-space: nowrap;
  flex-shrink: 0;
}
.pak-v { color: #15803D; font-size: 4pt; }
.pak-t { color: #9333EA; font-size: 4pt; }

.cell-center {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
  padding: 0 0.04cm;
  position: relative;
}
.ev-top-wrap {
  min-height: 0.14cm;
}
.ev-head {
  font-size: 5.2pt;
  font-weight: 800;
  line-height: 1.08;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.cols-6 .ev-head { font-size: 4.7pt; }
.ev-fest { color: #991B1B; }
.ev-vir  { color: #0F766E; }
.ev-sub {
  font-size: 4.3pt;
  font-weight: 700;
  color: #B45309;
  line-height: 1.05;
}
.center-stage {
  flex: 1;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 0;
}
.art-box {
  position: absolute;
  left: 0.01cm;
  bottom: 0.02cm;
  display: flex;
  align-items: flex-end;
  gap: 0.02cm;
  max-width: 0.9cm;
  max-height: 1.05cm;
  z-index: 1;
}
.cols-6 .art-box {
  max-width: 0.72cm;
  max-height: 0.88cm;
}
.cell-art-img {
  max-height: 1.02cm;
  max-width: 0.86cm;
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
}
.cols-6 .cell-art-img {
  max-height: 0.86cm;
  max-width: 0.68cm;
}
.cell-art-svg {
  max-height: 0.84cm;
  max-width: 0.86cm;
  display: block;
}
.cols-6 .cell-art-svg {
  max-height: 0.72cm;
  max-width: 0.68cm;
}
.moon-orb {
  display: inline-flex;
  align-items: center;
}
.big-date {
  position: relative;
  z-index: 2;
  font-size: 25pt;
  font-weight: 900;
  line-height: 0.86;
  color: #1E1B6A;
  letter-spacing: -0.7px;
  text-align: center;
}
.cols-6 .big-date {
  font-size: 21pt;
  letter-spacing: -0.5px;
}
.big-date.is-red { color: #DC2626; }

.cell-ftr {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 0.02cm;
  border-top: 0.4pt dashed #E2E8F0;
  padding-top: 0.02cm;
}
.nak-line {
  font-size: 4.5pt;
  font-weight: 700;
  color: #334155;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.cols-6 .nak-line { font-size: 4.1pt; }
.yog {
  font-size: 4pt;
  font-weight: 800;
  padding: 0 0.03cm;
  border-radius: 1.5px;
}
.y-a { background: #DCFCE7; color: #166534; }
.y-s { background: #E0F2FE; color: #075985; }
.y-m { background: #FEE2E2; color: #991B1B; }

.tdate {
  font-size: 6.8pt;
  font-weight: 900;
  color: #0F172A;
  line-height: 1;
  flex-shrink: 0;
}
.tdate-first {
  background: #881337;
  color: #FFFFFF;
  font-size: 5pt;
  padding: 0.015cm 0.06cm;
  border-radius: 2px;
}

/* MONTHLY ALMANAC SUMMARY PANEL (3 COLUMNS) */
.almanac-section {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.14cm;
  padding: 0.04cm 0.14cm 0.08cm 0.14cm;
  overflow: hidden;
  min-height: 0;
}
.alm-col {
  display: flex;
  flex-direction: column;
  gap: 0.08cm;
  min-height: 0;
}
.ev-svg {
  display: inline-block;
  vertical-align: middle;
  flex-shrink: 0;
}
.sb-card {
  border: 0.7pt solid #CBD5E1;
  border-radius: 3px;
  background: #FFFFFF;
  overflow: hidden;
}
.sb-card.full-h {
  flex: 1;
  display: flex;
  flex-direction: column;
}
.sb-title {
  display: flex;
  align-items: center;
  gap: 0.08cm;
  font-size: 6.2pt;
  font-weight: 800;
  padding: 0.05cm 0.1cm;
  color: #FFFFFF;
}
.hol-title  { background: #991B1B; }
.fest-title { background: #B45309; }
.vir-title  { background: #1E3A8A; }
.muh-title  { background: #166534; }
.ecl-title  { background: #4C1D95; }

.sb-list {
  list-style: none;
  padding: 0.06cm 0.1cm;
  font-size: 5.75pt;
  line-height: 1.28;
}
.sb-li {
  display: flex;
  align-items: flex-start;
  gap: 0.07cm;
  padding: 0.025cm 0;
  border-bottom: 0.35pt dashed #E2E8F0;
}
.sb-li:last-child { border-bottom: none; }
.sb-li .ev-svg { margin-top: 0.02cm; }
.sb-empty {
  padding: 0.1cm 0.12cm;
  font-size: 5.75pt;
  color: #64748B;
  font-style: italic;
}

.vir-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 5.75pt;
}
.vir-table td {
  padding: 0.04cm 0.09cm;
  border-bottom: 0.35pt solid #E2E8F0;
  line-height: 1.24;
}
.vir-table tr:last-child td { border-bottom: none; }
.vk {
  width: 1.7cm;
  font-weight: 700;
  color: #1E293B;
  background: #F8FAFC;
  border-right: 0.5pt solid #E2E8F0;
}
.vk-in {
  display: inline-flex;
  align-items: center;
  gap: 0.05cm;
}
.vv { color: #0F172A; font-weight: 600; }
.muh-v { color: #166534; font-weight: 700; }
.muh-t { color: #B45309; font-weight: 700; }
.kari-v { color: #991B1B; }
.vaastu-v { color: #0369A1; font-weight: 700; }

/* BOTTOM STRIP */
.bottom-strip {
  border-top: 1.2pt solid #7C131D;
  background: #F8FAFC;
  padding: 0.08cm 0.14cm;
}
.timings-row {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 0.08cm;
}
.tcol {
  background: #FFFFFF;
  border: 0.5pt solid #CBD5E1;
  border-radius: 2.5px;
  padding: 0.04cm 0.07cm;
  font-size: 4.8pt;
  line-height: 1.18;
}
.tcol-sun {
  border-color: #FCA5A5;
  background: #FFF7F7;
}
.tc-day {
  font-weight: 800;
  font-size: 5.6pt;
  color: #1E293B;
  border-bottom: 0.45pt solid #E2E8F0;
  margin-bottom: 0.025cm;
  padding-bottom: 0.015cm;
}
.tcol-sun .tc-day { color: #991B1B; }
.tc-lbl { font-weight: 700; color: #475569; }
.tc-soo { color: #7C2D12; font-weight: 700; }
.legend-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  font-size: 5pt;
  color: #334155;
  margin-top: 0.06cm;
  padding-top: 0.045cm;
  border-top: 0.45pt dashed #CBD5E1;
}
.lg-item {
  display: inline-flex;
  align-items: center;
  gap: 0.05cm;
}
"""

def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    pages = [render_month_page(data[str(m)]) for m in range(1, 13)]
    full_html = f"""<!DOCTYPE html>
<html lang="ta">
<head>
<meta charset="utf-8">
<title>AKVP Tamil Monthly Calendar 2027 - 21x30.5cm Wall Calendar</title>
<style>
{CSS}
</style>
</head>
<body>
{''.join(pages)}
</body>
</html>
"""
    HTML_PATH.write_text(full_html, encoding="utf-8")
    print("Wrote", HTML_PATH)

if __name__ == "__main__":
    main()
