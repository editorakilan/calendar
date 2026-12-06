import datetime
import json
import math
import pathlib
import astronomy

LAT, LON = 13.0827, 80.2707
OBS = astronomy.Observer(LAT, LON, 0.0)
IST = datetime.timedelta(hours=5, minutes=30)
CACHE_DIR = pathlib.Path(__file__).parent / "cache"
CACHE_DIR.mkdir(exist_ok=True)
_MEM_CACHE = {}

SAMVATSARA_60 = [
    ("பிரபவ", "Prabhava"), ("விபவ", "Vibhava"), ("சுக்ல", "Shukla"), ("பிரமோதூத", "Pramodoota"),
    ("பிரஜோத்பத்தி", "Prajothpatti"), ("ஆங்கீரச", "Angirasa"), ("ஸ்ரீமுக", "Srimukha"), ("பவ", "Bhava"),
    ("யுவ", "Yuva"), ("தாது", "Dhatu"), ("ஈஸ்வர", "Eswara"), ("வெகுதான்ய", "Bahudhanya"),
    ("பிரமாதி", "Pramathi"), ("விக்ரம", "Vikrama"), ("விஷு", "Vishu"), ("சித்திரபானு", "Chitrabhanu"),
    ("சுபானு", "Subhanu"), ("தாரண", "Tarana"), ("பார்த்திப", "Parthiba"), ("விய", "Vyaya"),
    ("சர்வஜித்", "Sarvajith"), ("சர்வதாரி", "Sarvadhari"), ("விரோதி", "Virodhi"), ("விக்ருதி", "Vikruthi"),
    ("கர", "Khara"), ("நந்தன", "Nandana"), ("விஜய", "Vijaya"), ("ஜய", "Jaya"),
    ("மன்மத", "Manmatha"), ("துர்முகி", "Durmukhi"), ("ஹேவிளம்பி", "Hevilambi"), ("விளம்பி", "Vilambi"),
    ("விகாரி", "Vikari"), ("சார்வரி", "Sharvari"), ("பிலவ", "Plava"), ("சுபகிருது", "Subhakruthi"),
    ("சோபகிருது", "Sobhakruthi"), ("குரோதி", "Krodhi"), ("விசுவாவசு", "Visvavasu"), ("பராபவ", "Parabhava"),
    ("பிலவங்க", "Plavanga"), ("கீலக", "Keelaka"), ("சௌமிய", "Saumya"), ("சாதாரண", "Sadharana"),
    ("விரோதிகிருது", "Virodhikruthi"), ("பரிதாபி", "Paridhavi"), ("பிரமாதீச", "Pramadeecha"), ("ஆனந்த", "Ananda"),
    ("ராக்ஷச", "Rakshasa"), ("நள", "Nala"), ("பிங்கள", "Pingala"), ("காளயுக்தி", "Kalayukthi"),
    ("சித்தார்த்தி", "Siddharthi"), ("ரௌத்திரி", "Raudri"), ("துன்மதி", "Durmathi"), ("துந்துபி", "Dundubhi"),
    ("ருத்ரோத்காரி", "Rudhirodgari"), ("ரக்தாக்ஷி", "Raktakshi"), ("குரோதன", "Krodhana"), ("அக்ஷய", "Akshaya"),
]

TAMIL_MONTH_TARGETS = [
    (270, "தை", "Thai"),
    (300, "மாசி", "Maasi"),
    (330, "பங்குனி", "Panguni"),
    (0,   "சித்திரை", "Chithirai"),
    (30,  "வைகாசி", "Vaikasi"),
    (60,  "ஆனி", "Aani"),
    (90,  "ஆடி", "Aadi"),
    (120, "ஆவணி", "Avani"),
    (150, "புரட்டாசி", "Purattasi"),
    (180, "ஐப்பசி", "Aippasi"),
    (210, "கார்த்திகை", "Karthigai"),
    (240, "மார்கழி", "Margazhi"),
]

EN_MONTHS = [
    "", "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE",
    "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"
]
TA_MONTHS = [
    "", "ஜனவரி", "பிப்ரவரி", "மார்ச்", "ஏப்ரல்", "மே", "ஜூன்",
    "ஜூலை", "ஆகஸ்ட்", "செப்டம்பர்", "அக்டோபர்", "நவம்பர்", "டிசம்பர்"
]

NAKS_TA = [
    "", "அஸ்வினி", "பரணி", "கார்த்திகை", "ரோகிணி", "மிருகசீரிடம்", "திருவாதிரை",
    "புனர்பூசம்", "பூசம்", "ஆயில்யம்", "மகம்", "பூரம்", "உத்திரம்",
    "ஹஸ்தம்", "சித்திரை", "சுவாதி", "விசாகம்", "அனுஷம்", "கேட்டை",
    "மூலம்", "பூராடம்", "உத்திராடம்", "திருவோணம்", "அவிட்டம்", "சதயம்",
    "பூரட்டாதி", "உத்திரட்டாதி", "ரேவதி"
]

TITHIS_TA = [
    "", "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி",
    "சஷ்டி", "சப்தமி", "அஷ்டமி", "நவமி", "தசமி",
    "ஏகாதசி", "துவாதசி", "திரயோதசி", "சதுர்தசி", "பௌர்ணமி",
    "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி",
    "சஷ்டி", "சப்தமி", "அஷ்டமி", "நவமி", "தசமி",
    "ஏகாதசி", "துவாதசி", "திரயோதசி", "சதுர்தசி", "அமாவாசை"
]

RASIS_TA = [
    "", "மேஷம்", "ரிஷபம்", "மிதுனம்", "கடகம்", "சிம்மம்", "கன்னி",
    "துலாம்", "விருச்சிகம்", "தனுசு", "மகரம்", "கும்பம்", "மீனம்"
]

AMRITA_YOGAM = {
    0: {12, 19, 21, 22, 26, 27},
    1: {4, 7, 15, 22},
    2: {5, 7, 9, 14, 18, 25},
    3: {1, 6, 8, 15, 17, 21},
    4: {2, 3, 7, 8, 11, 13, 20, 22},
    5: {1, 4, 5, 6, 8, 9, 12, 15, 17, 19, 21, 23, 27},
    6: {3, 9, 16, 24},
}
MARANA_YOGAM = {
    0: {3, 23},
    1: {1, 21},
    2: {4, 6, 16, 25},
    3: {13},
    4: {3, 6, 12, 17, 24},
    5: {4, 9, 10, 22},
    6: {9, 12, 14, 25},
}

KARI_NAAL = {
    "சித்திரை": {6, 15}, "வைகாசி": {7, 16, 17}, "ஆனி": {1, 6},
    "ஆடி": {2, 10, 20}, "ஆவணி": {2, 9, 28}, "புரட்டாசி": {16, 29},
    "ஐப்பசி": {6, 20}, "கார்த்திகை": {1, 10, 17}, "மார்கழி": {6, 9, 11},
    "தை": {1, 2, 3, 11, 17}, "மாசி": {15, 16, 17}, "பங்குனி": {6, 15, 19},
}

VAASTU_NAAL = {
    ("தை", 12): "10:41 – 11:17 AM",
    ("மாசி", 22): "10:32 – 11:08 AM",
    ("சித்திரை", 10): "08:54 – 09:30 AM",
    ("வைகாசி", 21): "09:58 – 10:34 AM",
    ("ஆடி", 11): "07:44 – 08:20 AM",
    ("ஆவணி", 6): "07:23 – 07:59 AM",
    ("ஐப்பசி", 11): "07:44 – 08:20 AM",
    ("கார்த்திகை", 8): "11:29 AM – 12:05 PM",
}

RUTHU_BY_MONTH = {
    1: "முன்பனிப் பருவம் (உத்தராயணம்: தை 1 முதல்)",
    2: "முன்பனி / பின்பனிப் பருவம் (உத்தராயணம்)",
    3: "பின்பனிப் பருவம் (உத்தராயணம்)",
    4: "பின்பனி / இளவேனில் பருவம் (உத்தராயணம்)",
    5: "இளவேனில் பருவம் (உத்தராயணம்)",
    6: "இளவேனில் / முதுவேனில் பருவம் (உத்தராயணம்)",
    7: "முதுவேனில் பருவம் (தட்சிணாயணம்: ஆடி 1 முதல்)",
    8: "முதுவேனில் / கார் பருவம் (தட்சிணாயணம்)",
    9: "கார் பருவம் (தட்சிணாயணம்)",
    10: "கார் / கூதிர் பருவம் (தட்சிணாயணம்)",
    11: "கூதிர் பருவம் (தட்சிணாயணம்)",
    12: "கூதிர் / முன்பனிப் பருவம் (தட்சிணாயணம்)",
}

GOOD_MUH_NAKS = {1, 4, 5, 7, 8, 12, 13, 14, 15, 17, 19, 21, 22, 23, 26, 27}
GOOD_MUH_TITHIS_VALAR = {2, 3, 5, 6, 7, 10, 11, 12, 13}
GOOD_MUH_TITHIS_THEI = {17, 18, 20, 21, 22, 25, 26, 27, 28}
CHATURTHI_MUH_NAKS = {4, 5, 8, 12, 13, 21, 22, 27}

def lahiri(t):
    T = t.tt / 36525.0
    return 23.85709233 + (5028.796195 * T + 1.1054348 * T * T) / 3600.0

def astro_state(t):
    ay = lahiri(t)
    s = (astronomy.SunPosition(t).elon - ay) % 360.0
    m = (astronomy.EclipticGeoMoon(t).lon - ay) % 360.0
    el = (m - s) % 360.0
    tithi = int(el // 12.0) + 1
    nak = int(m // (360.0 / 27.0)) + 1
    rasi = int(m // 30.0) + 1
    return tithi, nak, rasi

def planet_solar_sep(body, t):
    s = astronomy.SunPosition(t).elon
    p = astronomy.Ecliptic(astronomy.GeoVector(body, t, True)).elon
    return abs(((p - s + 180.0) % 360.0) - 180.0)

def moon_elongation(t):
    return (astronomy.EclipticGeoMoon(t).lon - astronomy.SunPosition(t).elon) % 360.0

def tithi_val(t):
    ay = lahiri(t)
    s = (astronomy.SunPosition(t).elon - ay) % 360.0
    m = (astronomy.EclipticGeoMoon(t).lon - ay) % 360.0
    return ((m - s) % 360.0) / 12.0

def sun_nirayana(t):
    return (astronomy.SunPosition(t).elon - lahiri(t)) % 360.0

def find_crossing(approx_t, target, val_fn, period):
    t_start = approx_t.AddDays(-1.25)
    for h in range(0, 62, 3):
        t1 = t_start.AddDays(h / 24.0)
        t2 = t_start.AddDays((h + 3) / 24.0)
        v1 = (val_fn(t1) - target + period / 2.0) % period - period / 2.0
        v2 = (val_fn(t2) - target + period / 2.0) % period - period / 2.0
        if v1 <= 0 and v2 >= 0 and (v2 - v1) < period / 2.0:
            lo, hi = 0.0, 3.0 / 24.0
            for _ in range(15):
                mid = (lo + hi) / 2.0
                vm = (val_fn(t1.AddDays(mid)) - target + period / 2.0) % period - period / 2.0
                if vm < 0:
                    lo = mid
                else:
                    hi = mid
            return t1.AddDays((lo + hi) / 2.0)
    return None

def get_sr_ss(d):
    u0 = datetime.datetime(d.year, d.month, d.day, 0, 0) - IST
    t0 = astronomy.Time.Make(u0.year, u0.month, u0.day, u0.hour, u0.minute, 0)
    sr = astronomy.SearchRiseSet(astronomy.Body.Sun, OBS, astronomy.Direction.Rise, t0, 1.0)
    ss = astronomy.SearchRiseSet(astronomy.Body.Sun, OBS, astronomy.Direction.Set, sr, 1.0)
    return sr, ss

def fmt_ist(t):
    dt = t.Utc() + IST
    return dt.strftime("%I:%M %p").lstrip("0")

def tamil_time_phrase(dt_ist, ref_date):
    d = dt_ist.date()
    diff = (d - ref_date).days
    if diff == -1:
        day_lbl = "நேற்று"
    elif diff == 0:
        day_lbl = "இன்று"
    elif diff == 1:
        day_lbl = "நாளை"
    else:
        day_lbl = d.strftime("%d/%m")
    hr, mn = dt_ist.hour, dt_ist.minute
    if 0 <= hr < 6:
        part, disp_hr = "அதிகாலை", (12 if hr == 0 else hr)
    elif 6 <= hr < 12:
        part, disp_hr = "காலை", hr
    elif 12 <= hr < 16:
        part, disp_hr = "பகல்", (12 if hr == 12 else hr - 12)
    elif 16 <= hr < 19:
        part, disp_hr = "மாலை", hr - 12
    else:
        part, disp_hr = "இரவு", hr - 12
    return f"{day_lbl} {part} {disp_hr}.{mn:02d}"

def compute_sankranti_date(approx_date, target_deg):
    u0 = datetime.datetime(approx_date.year, approx_date.month, approx_date.day, 0, 0) - IST
    t_base = astronomy.Time.Make(u0.year, u0.month, u0.day, 0, 0, 0).AddDays(-5.0)
    for day_off in range(12):
        t1 = t_base.AddDays(day_off)
        t2 = t_base.AddDays(day_off + 1)
        d1 = (sun_nirayana(t1) - target_deg + 180) % 360 - 180
        d2 = (sun_nirayana(t2) - target_deg + 180) % 360 - 180
        if d1 < 0 and d2 >= 0:
            lo, hi = 0.0, 1.0
            for _ in range(24):
                mid = (lo + hi) / 2.0
                dm = (sun_nirayana(t1.AddDays(mid)) - target_deg + 180) % 360 - 180
                if dm < 0:
                    lo = mid
                else:
                    hi = mid
            ts = t1.AddDays((lo + hi) / 2.0)
            ist_dt = ts.Utc() + IST
            _, ss = get_sr_ss(ist_dt.date())
            ss_ist = ss.Utc() + IST
            return ist_dt.date() if ist_dt <= ss_ist else (ist_dt.date() + datetime.timedelta(days=1))
    return approx_date

def compute_easter(year):
    """Anonymous Gregorian Easter algorithm (valid 1583..4099)."""
    a = year % 19
    b = year // 100
    c = year % 100
    d = b // 4
    e = b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i = c // 4
    k = c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return datetime.date(year, month, day)

def _apply_location_to_year_data(data, year: int, loc: dict):
    if not loc:
        return data
    lat = float(loc.get("lat", LAT))
    lon = float(loc.get("lon", LON))
    tz_min = int(loc.get("tz_offset_min", 330))
    if abs(lat - LAT) < 0.05 and abs(lon - LON) < 0.05 and tz_min == 330:
        return data
    import copy
    out = copy.deepcopy(data)
    obs = astronomy.Observer(lat, lon, 0.0)
    tz_delta = datetime.timedelta(minutes=tz_min)
    for m_num in range(1, 13):
        m_obj = out.get(str(m_num))
        if not m_obj:
            continue
        recs = m_obj["days"]
        new_samples = []
        for idx in (0, 14, len(recs) - 1):
            d_num = recs[idx]["day"]
            u0 = datetime.datetime(year, m_num, d_num, 0, 0) - tz_delta
            t0 = astronomy.Time.Make(u0.year, u0.month, u0.day, u0.hour, u0.minute, 0)
            sr = astronomy.SearchRiseSet(astronomy.Body.Sun, obs, astronomy.Direction.Rise, t0, 1.0)
            ss = astronomy.SearchRiseSet(astronomy.Body.Sun, obs, astronomy.Direction.Set, sr or t0, 1.0)
            sr_s = (sr.Utc() + tz_delta).strftime("%I:%M %p").lstrip("0") if sr else recs[idx]["sunrise"]
            ss_s = (ss.Utc() + tz_delta).strftime("%I:%M %p").lstrip("0") if ss else recs[idx]["sunset"]
            new_samples.append(f"{d_num}: {sr_s} / {ss_s}")
        m_obj["sun_samples"] = new_samples
    return out

def compute_year_panchangam(year: int, loc=None):
    if year in _MEM_CACHE:
        return _apply_location_to_year_data(_MEM_CACHE[year], year, loc)

    # For 2027, use our pre-verified panchangam_2027.json if present (has curated Govt holidays)
    if year == 2027:
        p2027 = pathlib.Path(__file__).parent / "panchangam_2027.json"
        if p2027.exists():
            data = json.loads(p2027.read_text(encoding="utf-8"))
            for m_obj in data.values():
                if isinstance(m_obj, dict):
                    m_obj.setdefault("year", 2027)
            _MEM_CACHE[2027] = data
            return _apply_location_to_year_data(data, year, loc)

    cache_file = CACHE_DIR / f"panchangam_v3_{year}.json"
    if cache_file.exists():
        data = json.loads(cache_file.read_text(encoding="utf-8"))
        _MEM_CACHE[year] = data
        return _apply_location_to_year_data(data, year, loc)

    # Compute Tamil month start dates from Dec (year-1) through Dec (year)
    approx_map = [
        (datetime.date(year - 1, 12, 15), 240, "மார்கழி", "Margazhi"),
        (datetime.date(year, 1, 14),      270, "தை", "Thai"),
        (datetime.date(year, 2, 13),      300, "மாசி", "Maasi"),
        (datetime.date(year, 3, 14),      330, "பங்குனி", "Panguni"),
        (datetime.date(year, 4, 14),      0,   "சித்திரை", "Chithirai"),
        (datetime.date(year, 5, 15),      30,  "வைகாசி", "Vaikasi"),
        (datetime.date(year, 6, 15),      60,  "ஆனி", "Aani"),
        (datetime.date(year, 7, 16),      90,  "ஆடி", "Aadi"),
        (datetime.date(year, 8, 17),      120, "ஆவணி", "Avani"),
        (datetime.date(year, 9, 17),      150, "புரட்டாசி", "Purattasi"),
        (datetime.date(year, 10, 17),     180, "ஐப்பசி", "Aippasi"),
        (datetime.date(year, 11, 16),     210, "கார்த்திகை", "Karthigai"),
        (datetime.date(year, 12, 16),     240, "மார்கழி", "Margazhi"),
    ]
    tamil_starts = []
    for ad, deg, nm_ta, nm_en in approx_map:
        sd = compute_sankranti_date(ad, deg)
        tamil_starts.append((sd, nm_ta, nm_en))

    def get_tdate(d):
        for i in range(len(tamil_starts) - 1, -1, -1):
            sd, nta, nen = tamil_starts[i]
            if d >= sd:
                return nta, nen, (d - sd).days + 1
        return "மார்கழி", "Margazhi", 1

    chithirai_start = tamil_starts[4][0]
    thai_start = tamil_starts[1][0]

    # Samvatsara names
    prev_sam_ta, prev_sam_en = SAMVATSARA_60[(year - 1 - 1987) % 60]
    curr_sam_ta, curr_sam_en = SAMVATSARA_60[(year - 1987) % 60]

    # Eclipses for the year
    eclipses_by_month = {}
    t_yr_start = astronomy.Time.Make(year, 1, 1, 0, 0, 0)
    try:
        se = astronomy.SearchGlobalSolarEclipse(t_yr_start)
        while se and (se.peak.Utc() + IST).year == year:
            dt = se.peak.Utc() + IST
            kind = "முழு" if se.kind == astronomy.EclipseKind.Total else ("கங்கண" if se.kind == astronomy.EclipseKind.Annular else "பகுதி")
            eclipses_by_month.setdefault(dt.month, []).append(
                f"{dt.day:02d} {TA_MONTHS[dt.month][:3]}: {kind} சூரிய கிரகணம் ({dt.strftime('%I:%M %p').lstrip('0')} IST)"
            )
            se = astronomy.NextGlobalSolarEclipse(se.peak)
    except Exception:
        pass
    try:
        le = astronomy.SearchLunarEclipse(t_yr_start)
        while le and (le.peak.Utc() + IST).year == year:
            dt = le.peak.Utc() + IST
            kind = "முழு" if le.kind == astronomy.EclipseKind.Total else ("பகுதி" if le.kind == astronomy.EclipseKind.Partial else "மங்கல்")
            eclipses_by_month.setdefault(dt.month, []).append(
                f"{dt.day:02d} {TA_MONTHS[dt.month][:3]}: {kind} சந்திர கிரகணம் ({dt.strftime('%I:%M %p').lstrip('0')} IST)"
            )
            le = astronomy.NextLunarEclipse(le.peak)
    except Exception:
        pass

    easter = compute_easter(year)
    good_friday = easter - datetime.timedelta(days=2)

    # Pass 1: daily astronomical state
    raw_days = []
    d = datetime.date(year, 1, 1)
    end_d = datetime.date(year, 12, 31)
    while d <= end_d:
        sr, ss = get_sr_ss(d)
        t_sr, n_sr, r_sr = astro_state(sr)
        t_ss, n_ss, _ = astro_state(ss)
        el_ss = moon_elongation(ss)

        # Morning (~9:00 AM) for daytime Subha Muhurtham window check
        u_morn = datetime.datetime(d.year, d.month, d.day, 9, 0) - IST
        t_morn = astronomy.Time.Make(u_morn.year, u_morn.month, u_morn.day, u_morn.hour, u_morn.minute, 0)
        tm_m, nm_m, _ = astro_state(t_morn)
        venus_sep = planet_solar_sep(astronomy.Body.Venus, t_morn)
        jup_sep = planet_solar_sep(astronomy.Body.Jupiter, t_morn)

        # Afternoon (~1:30 PM) for Amavasai Tarpanam / Aparahna
        u_aft = datetime.datetime(d.year, d.month, d.day, 13, 30) - IST
        t_aft, _, _ = astro_state(astronomy.Time.Make(u_aft.year, u_aft.month, u_aft.day, u_aft.hour, u_aft.minute, 0))
        # Evening (~8:30 PM) for Sankatahara Chaturthi
        u_eve = datetime.datetime(d.year, d.month, d.day, 20, 30) - IST
        t_eve, _, _ = astro_state(astronomy.Time.Make(u_eve.year, u_eve.month, u_eve.day, u_eve.hour, u_eve.minute, 0))
        # Midnight (~11:30 PM) for Shivaratri
        u_mid = datetime.datetime(d.year, d.month, d.day, 23, 30) - IST
        t_mid, _, _ = astro_state(astronomy.Time.Make(u_mid.year, u_mid.month, u_mid.day, u_mid.hour, u_mid.minute, 0))

        tm_ta, tm_en, td = get_tdate(d)
        sun_wkday = (d.weekday() + 1) % 7
        if n_sr in AMRITA_YOGAM[sun_wkday]:
            y_ta, y_cd = "அமிர்த", "A"
        elif n_sr in MARANA_YOGAM[sun_wkday]:
            y_ta, y_cd = "மரண", "M"
        else:
            y_ta, y_cd = "சித்த", "S"

        # Tithi span
        t_start = find_crossing(sr, t_sr - 1, tithi_val, 30.0)
        t_end = find_crossing(sr, t_sr % 30, tithi_val, 30.0)
        if t_start and t_end:
            tithi_span = f"{tamil_time_phrase(t_start.Utc() + IST, d)} முதல்\n{tamil_time_phrase(t_end.Utc() + IST, d)} வரை"
        else:
            tithi_span = ""

        raw_days.append({
            "d": d, "iso": d.isoformat(), "sun_wkday": sun_wkday,
            "tm_ta": tm_ta, "tm_en": tm_en, "td": td,
            "sr": sr, "ss": ss, "t_sr": t_sr, "n_sr": n_sr, "r_sr": r_sr,
            "t_ss": t_ss, "n_ss": n_ss, "el_ss": el_ss,
            "tm_m": tm_m, "nm_m": nm_m, "venus_sep": venus_sep, "jup_sep": jup_sep,
            "t_aft": t_aft, "t_eve": t_eve, "t_mid": t_mid,
            "y_ta": y_ta, "y_cd": y_cd, "tithi_span": tithi_span,
        })
        d += datetime.timedelta(days=1)

    # Pass 2: assign virathams, festivals, holidays, muhurthams cleanly without duplicates
    # Track monthly Pour/Ama so we pick exact 1 day per lunar event
    amavasai_set = set()
    pournami_set = set()
    chandra_set = set()
    for idx, x in enumerate(raw_days):
        if x["t_aft"] == 30 and x["iso"] not in amavasai_set:
            # Ensure we don't mark two consecutive days
            prev_iso = (x["d"] - datetime.timedelta(days=1)).isoformat()
            if prev_iso not in amavasai_set:
                amavasai_set.add(x["iso"])
        elif x["t_sr"] == 30 and (x["d"] + datetime.timedelta(days=1)).isoformat() not in amavasai_set:
            prev_iso = (x["d"] - datetime.timedelta(days=1)).isoformat()
            if prev_iso not in amavasai_set and (idx + 1 >= len(raw_days) or raw_days[idx + 1]["t_aft"] != 30):
                amavasai_set.add(x["iso"])

        if x["t_ss"] == 15:
            prev_iso = (x["d"] - datetime.timedelta(days=1)).isoformat()
            if prev_iso not in pournami_set:
                pournami_set.add(x["iso"])
        elif x["t_sr"] == 15:
            prev_iso = (x["d"] - datetime.timedelta(days=1)).isoformat()
            if prev_iso not in pournami_set and (idx + 1 >= len(raw_days) or raw_days[idx + 1]["t_ss"] != 15):
                pournami_set.add(x["iso"])

    for idx, x in enumerate(raw_days):
        if x["iso"] in amavasai_set:
            cand = None
            for off in (1, 2):
                if idx + off < len(raw_days):
                    nx = raw_days[idx + off]
                    if nx["el_ss"] >= 11.0 and nx["t_ss"] in (1, 2, 3):
                        cand = nx["iso"]
                        break
            if cand:
                chandra_set.add(cand)

    days_by_month = {m: [] for m in range(1, 13)}
    for x in raw_days:
        d = x["d"]
        iso = x["iso"]
        tm_ta, td = x["tm_ta"], x["td"]
        t_sr, n_sr, sun_wkday = x["t_sr"], x["n_sr"], x["sun_wkday"]
        chand_rasi_idx = ((x["r_sr"] - 8) % 12) + 1

        virathams = []
        if iso in amavasai_set:
            virathams.append("அமாவாசை")
        if iso in pournami_set:
            virathams.append("பௌர்ணமி")
        if iso in chandra_set:
            virathams.append("சந்திர தரிசனம்")
        if t_sr in (11, 26):
            virathams.append("ஏகாதசி")
        if x["t_ss"] in (13, 28):
            if sun_wkday == 6:
                virathams.append("சனிப் பிரதோஷம்")
            elif sun_wkday == 1:
                virathams.append("சோமப் பிரதோஷம்")
            else:
                virathams.append("பிரதோஷம்")
        if x["t_eve"] == 19:
            virathams.append("ச.சதுர்த்தி")
        elif t_sr == 4:
            virathams.append("சதுர்த்தி")
        if t_sr == 6:
            virathams.append("சஷ்டி")
        if n_sr == 3:
            virathams.append("கார்த்திகை")
        if x["t_mid"] == 29:
            if tm_ta == "மாசி":
                virathams.append("மகா சிவராத்திரி")
            else:
                virathams.append("சிவராத்திரி")

        is_kari = td in KARI_NAAL.get(tm_ta, set())
        vaastu_time = VAASTU_NAAL.get((tm_ta, td), "")

        # Dynamic Subha Muhurtham (Tamil Sunya months + Moudhyami + Yogam + Morning Lagna check)
        muhurtham = ""
        if tm_ta not in ("ஆடி", "புரட்டாசி", "மார்கழி") and td != 1 and not is_kari:
            if sun_wkday in (0, 1, 3, 4, 5) and x["venus_sep"] >= 8.0 and x["jup_sep"] >= 10.5:
                for ti_c, ni_c in ((t_sr, n_sr), (x["tm_m"], x["nm_m"])):
                    if ni_c in MARANA_YOGAM[sun_wkday] or ni_c not in GOOD_MUH_NAKS:
                        continue
                    if ti_c in GOOD_MUH_TITHIS_VALAR:
                        muhurtham = "V"
                        break
                    if ti_c == 4 and ni_c in CHATURTHI_MUH_NAKS and (ni_c in AMRITA_YOGAM[sun_wkday] or sun_wkday == 4):
                        muhurtham = "V"
                        break
                    if ti_c in GOOD_MUH_TITHIS_THEI:
                        muhurtham = "T"
                        break

        # Fixed + Dynamic Holidays & Festivals
        hol = None
        fest = None
        if d.month == 1 and d.day == 1:
            hol = ("ஆங்கிலப் புத்தாண்டு", "New Year's Day", True)
            fest = ("ஆங்கிலப் புத்தாண்டு", "New Year")
        elif d.month == 1 and d.day == 26 and year >= 1950:
            hol = ("குடியரசு தினம்", "Republic Day", True)
            fest = ("குடியரசு தினம்", "Republic Day")
        elif d.month == 5 and d.day == 1:
            hol = ("மே தினம்", "May Day", True)
            fest = ("மே தினம்", "May Day")
        elif d.month == 8 and d.day == 15 and year >= 1947:
            hol = ("சுதந்திர தினம்", "Independence Day", True)
            fest = ("சுதந்திர தினம்", "Independence Day")
        elif d.month == 10 and d.day == 2:
            hol = ("காந்தி ஜெயந்தி", "Gandhi Jayanthi", True)
            fest = ("காந்தி ஜெயந்தி", "Gandhi Jayanthi")
        elif d.month == 12 and d.day == 25:
            hol = ("கிறிஸ்துமஸ்", "Christmas", True)
            fest = ("கிறிஸ்துமஸ்", "Christmas")
        elif d == good_friday:
            hol = ("புனித வெள்ளி", "Good Friday", True)
            fest = ("புனித வெள்ளி", "Good Friday")
        elif d == easter:
            fest = ("ஈஸ்டர்", "Easter")

        # Tamil Solar & Lunar Festivals
        if d == thai_start - datetime.timedelta(days=1):
            fest = ("போகிப் பண்டிகை", "Bhogi Pandigai")
        elif tm_ta == "தை" and td == 1:
            hol = ("தைப் பொங்கல்", "Thai Pongal", True)
            fest = ("தைப் பொங்கல்", "Thai Pongal")
        elif tm_ta == "தை" and td == 2:
            hol = ("திருவள்ளுவர் தினம்", "Thiruvalluvar Day", True)
            fest = ("மாட்டுப் பொங்கல் / திருவள்ளுவர் தினம்", "Mattu Pongal")
        elif tm_ta == "தை" and td == 3:
            hol = ("உழவர் திருநாள்", "Uzhavar Thirunal", True)
            fest = ("காணும் பொங்கல் / உழவர் திருநாள்", "Kaanum Pongal")
        elif tm_ta == "தை" and iso in pournami_set:
            hol = ("தைப்பூசம்", "Thaipusam", True)
            fest = ("தைப்பூசம்", "Thaipusam")
        elif tm_ta == "தை" and iso in amavasai_set:
            fest = ("தை அமாவாசை", "Thai Amavasai")
        elif tm_ta == "மாசி" and td == 1:
            fest = ("மாசி பிறப்பு", "Maasi Pirappu")
        elif tm_ta == "மாசி" and iso in pournami_set:
            fest = ("மாசி மகம்", "Masi Magam")
        elif tm_ta == "மாசி" and x["t_mid"] == 29:
            fest = ("மகா சிவராத்திரி", "Maha Shivaratri")
        elif tm_ta == "பங்குனி" and td == 1:
            fest = ("காரடையான் நோன்பு / பங்குனி பிறப்பு", "Karadaiyan Nombu")
        elif tm_ta == "பங்குனி" and iso in pournami_set:
            fest = ("பங்குனி உத்திரம்", "Panguni Uthiram")
        elif tm_ta == "சித்திரை" and td == 1:
            hol = (f"தமிழ்ப் புத்தாண்டு ({curr_sam_ta})", "Tamil New Year", True)
            fest = (f"தமிழ்ப் புத்தாண்டு ({curr_sam_ta})", "Tamil Puthandu")
        elif tm_ta == "சித்திரை" and t_sr == 9:
            fest = ("ஸ்ரீ ராம நவமி", "Sri Rama Navami")
        elif tm_ta == "சித்திரை" and iso in pournami_set:
            fest = ("சித்ரா பௌர்ணமி", "Chitra Pournami")
        elif tm_ta == "சித்திரை" and t_sr == 3:
            fest = ("அட்சய திருதியை", "Akshaya Tritiya")
        elif tm_ta == "வைகாசி" and iso in pournami_set:
            fest = ("வைகாசி விசாகம்", "Vaikasi Visakam")
        elif tm_ta == "ஆனி" and n_sr == 12 and t_sr <= 15:
            fest = ("ஆனி திருமஞ்சனம்", "Aani Thirumanjanam")
        elif tm_ta == "ஆடி" and td == 1:
            fest = ("ஆடிப் பிறப்பு / தட்சிணாயணம்", "Aadi Pirappu")
        elif tm_ta == "ஆடி" and td == 18:
            fest = ("ஆடிப் பெருக்கு (18ம் பெருக்கு)", "Aadi Perukku")
        elif tm_ta == "ஆடி" and n_sr == 3:
            fest = ("ஆடி கிருத்திகை", "Aadi Krithigai")
        elif tm_ta == "ஆடி" and iso in amavasai_set:
            fest = ("ஆடி அமாவாசை", "Aadi Amavasai")
        elif tm_ta == "ஆடி" and n_sr == 11 and t_sr <= 15:
            fest = ("ஆடிப் பூரம்", "Aadi Pooram")
        elif tm_ta == "ஆவணி" and iso in pournami_set:
            fest = ("ஆவணி அவிட்டம்", "Avani Avittam")
        elif tm_ta == "ஆவணி" and t_sr == 23:
            hol = ("கிருஷ்ண ஜெயந்தி", "Krishna Jayanthi", True)
            fest = ("கிருஷ்ண ஜெயந்தி / கோகுலாஷ்டமி", "Krishna Jayanthi")
        elif tm_ta == "ஆவணி" and t_sr == 4:
            hol = ("விநாயகர் சதுர்த்தி", "Vinayagar Chathurthi", True)
            fest = ("விநாயகர் சதுர்த்தி", "Vinayagar Chathurthi")
        elif tm_ta == "புரட்டாசி" and iso in amavasai_set:
            fest = ("மகாளய அமாவாசை", "Mahalaya Amavasai")
        elif tm_ta == "புரட்டாசி" and sun_wkday == 6 and not fest:
            sat_num = ((td - 1) // 7) + 1
            fest = (f"புரட்டாசி {sat_num}ம் சனி", f"Purattasi Sat {sat_num}")
        elif tm_ta in ("புரட்டாசி", "ஐப்பசி") and t_sr == 9 and td >= 18:
            hol = ("ஆயுத பூஜை", "Ayudha Pooja", True)
            fest = ("சரஸ்வதி / ஆயுத பூஜை", "Ayudha Pooja")
        elif tm_ta in ("புரட்டாசி", "ஐப்பசி") and t_sr == 10 and (td >= 19 or tm_ta == "ஐப்பசி"):
            hol = ("விஜயதசமி", "Vijayadasami", True)
            fest = ("விஜயதசமி", "Vijayadasami")
        elif tm_ta == "ஐப்பசி" and x["t_sr"] == 29:
            hol = ("தீபாவளி", "Deepavali", True)
            fest = ("தீபாவளி", "Deepavali")
        elif tm_ta == "ஐப்பசி" and t_sr == 6:
            fest = ("சூரசம்ஹாரம் (கந்த சஷ்டி)", "Soorasamharam")
        elif tm_ta == "கார்த்திகை" and (n_sr == 3 or x["n_ss"] == 3) and t_sr in (13, 14, 15):
            fest = ("திருக்கார்த்திகை தீபம்", "Karthigai Deepam")
        elif tm_ta == "மார்கழி" and iso in amavasai_set:
            fest = ("அனுமத் ஜெயந்தி / மார்கழி அமாவாசை", "Hanumath Jayanthi")

        rec = {
            "date": iso,
            "day": d.day,
            "month": d.month,
            "sun_wkday": sun_wkday,
            "tamil_month": tm_ta,
            "tamil_month_en": tm_en,
            "tamil_day": td,
            "sunrise": fmt_ist(x["sr"]),
            "sunset": fmt_ist(x["ss"]),
            "tithi_num": t_sr,
            "tithi_ta": TITHIS_TA[t_sr],
            "tithi_span": x["tithi_span"],
            "paksham": "வ" if t_sr <= 15 else "தே",
            "nak_num": n_sr,
            "nak_ta": NAKS_TA[n_sr],
            "yogam_ta": x["y_ta"],
            "yogam_code": x["y_cd"],
            "rasi_ta": RASIS_TA[x["r_sr"]],
            "chandrashtamam": RASIS_TA[chand_rasi_idx],
            "virathams": virathams,
            "is_ashtami": t_sr in (8, 23),
            "is_navami": t_sr in (9, 24),
            "is_kari": is_kari,
            "vaastu_time": vaastu_time,
            "muhurtham": muhurtham,
            "holiday": {"ta": hol[0], "en": hol[1], "is_public": hol[2]} if hol else None,
            "festival": {"ta": fest[0], "en": fest[1]} if fest else None,
        }
        days_by_month[d.month].append(rec)

    months_meta = {}
    for m in range(1, 13):
        recs = days_by_month[m]
        first_r, last_r = recs[0], recs[-1]
        tm_span = f"{first_r['tamil_month']} {first_r['tamil_day']} – {last_r['tamil_month']} {last_r['tamil_day']}"
        tm_span_en = f"{first_r['tamil_month_en']} {first_r['tamil_day']} – {last_r['tamil_month_en']} {last_r['tamil_day']}"
        if m < chithirai_start.month:
            tyear = f"{prev_sam_ta} வருடம் ({prev_sam_en})"
        elif m == chithirai_start.month:
            tyear = f"{prev_sam_ta} / {curr_sam_ta} வருடம் ({chithirai_start.strftime('%b %d')} முதல்)"
        else:
            tyear = f"{curr_sam_ta} வருடம் ({curr_sam_en})"

        tv_prev = year + 30
        tv_curr = year + 31
        tvyear = f"திருவள்ளுவர் ஆண்டு {tv_prev}–{tv_curr}" if m == 1 else f"திருவள்ளுவர் ஆண்டு {tv_curr}"
        sun_samples = [
            f"1: {recs[0]['sunrise']} / {recs[0]['sunset']}",
            f"15: {recs[14]['sunrise']} / {recs[14]['sunset']}",
            f"{len(recs)}: {recs[-1]['sunrise']} / {recs[-1]['sunset']}",
        ]
        months_meta[str(m)] = {
            "year": year,
            "month_num": m,
            "en_name": EN_MONTHS[m],
            "ta_name": TA_MONTHS[m],
            "tamil_span": tm_span,
            "tamil_span_en": tm_span_en,
            "tamil_year": tyear,
            "thiruvalluvar_year": tvyear,
            "ruthu": RUTHU_BY_MONTH[m],
            "sun_samples": sun_samples,
            "eclipses": eclipses_by_month.get(m, []),
            "days": recs,
        }

    cache_file.write_text(json.dumps(months_meta, ensure_ascii=False), encoding="utf-8")
    _MEM_CACHE[year] = months_meta
    return _apply_location_to_year_data(months_meta, year, loc)

if __name__ == "__main__":
    import time
    for y in (1900, 1947, 2000, 2027, 2100):
        t0 = time.time()
        res = compute_year_panchangam(y)
        dt = time.time() - t0
        print(f"Year {y}: {res['4']['tamil_year']} | Jan={len(res['1']['days'])}d | {dt:.2f}s")
