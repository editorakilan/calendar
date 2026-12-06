import json
import datetime
import pathlib
import astronomy

LAT, LON = 13.0827, 80.2707
OBS = astronomy.Observer(LAT, LON, 0.0)
IST = datetime.timedelta(hours=5, minutes=30)

def lahiri(t):
    T = t.tt / 36525.0
    return 23.85709233 + (5028.796195 * T + 1.1054348 * T * T) / 3600.0

def astro_state(t):
    ay = lahiri(t)
    s = (astronomy.SunPosition(t).elon - ay) % 360.0
    m = (astronomy.EclipticGeoMoon(t).lon - ay) % 360.0
    el = (m - s) % 360.0
    tithi = int(el // 12.0) + 1          # 1..30
    nak = int(m // (360.0 / 27.0)) + 1   # 1..27
    rasi = int(m // 30.0) + 1            # 1..12
    return tithi, nak, rasi, el

def tithi_val(t):
    ay = lahiri(t)
    s = (astronomy.SunPosition(t).elon - ay) % 360.0
    m = (astronomy.EclipticGeoMoon(t).lon - ay) % 360.0
    return ((m - s) % 360.0) / 12.0

def nak_val(t):
    ay = lahiri(t)
    m = (astronomy.EclipticGeoMoon(t).lon - ay) % 360.0
    return m / (360.0 / 27.0)

def find_crossing(approx_t, target, val_fn, period):
    """Find exact crossing time of val_fn(t) == target within +/- 2 days of approx_t."""
    t_start = approx_t.AddDays(-1.8)
    best = None
    step_hrs = 1.0
    for h in range(88):
        t1 = t_start.AddDays(h * step_hrs / 24.0)
        t2 = t_start.AddDays((h + 1) * step_hrs / 24.0)
        v1 = (val_fn(t1) - target + period / 2.0) % period - period / 2.0
        v2 = (val_fn(t2) - target + period / 2.0) % period - period / 2.0
        if v1 <= 0 and v2 >= 0 and (v2 - v1) < period / 2.0:
            lo, hi = 0.0, step_hrs / 24.0
            for _ in range(24):
                mid = (lo + hi) / 2.0
                vm = (val_fn(t1.AddDays(mid)) - target + period / 2.0) % period - period / 2.0
                if vm < 0:
                    lo = mid
                else:
                    hi = mid
            best = t1.AddDays((lo + hi) / 2.0)
            break
    return best

def tamil_time_phrase(dt_ist, ref_date):
    """Format an IST datetime relative to ref_date in natural Tamil calendar style."""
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

    hr = dt_ist.hour
    mn = dt_ist.minute
    if 0 <= hr < 4:
        part = "அதிகாலை"
        disp_hr = 12 if hr == 0 else hr
    elif 4 <= hr < 6:
        part = "அதிகாலை"
        disp_hr = hr
    elif 6 <= hr < 12:
        part = "காலை"
        disp_hr = hr
    elif 12 <= hr < 16:
        part = "பகல்"
        disp_hr = 12 if hr == 12 else hr - 12
    elif 16 <= hr < 19:
        part = "மாலை"
        disp_hr = hr - 12
    else:
        part = "இரவு"
        disp_hr = hr - 12

    return f"{day_lbl} {part} {disp_hr}.{mn:02d}"

def get_sr_ss(d):
    u0 = datetime.datetime(d.year, d.month, d.day, 0, 0) - IST
    t0 = astronomy.Time.Make(u0.year, u0.month, u0.day, u0.hour, u0.minute, 0)
    sr = astronomy.SearchRiseSet(astronomy.Body.Sun, OBS, astronomy.Direction.Rise, t0, 1.0)
    ss = astronomy.SearchRiseSet(astronomy.Body.Sun, OBS, astronomy.Direction.Set, sr, 1.0)
    return sr, ss

def fmt_ist(t):
    dt = t.Utc() + IST
    return dt.strftime("%I:%M %p").lstrip("0")

TAMIL_MONTHS_EN = {
    "மார்கழி": "Margazhi", "தை": "Thai", "மாசி": "Maasi", "பங்குனி": "Panguni",
    "சித்திரை": "Chithirai", "வைகாசி": "Vaikasi", "ஆனி": "Aani", "ஆடி": "Aadi",
    "ஆவணி": "Avani", "புரட்டாசி": "Purattasi", "ஐப்பசி": "Aippasi", "கார்த்திகை": "Karthigai"
}

TAMIL_STARTS = [
    (datetime.date(2026, 12, 16), "மார்கழி"),
    (datetime.date(2027, 1, 15),  "தை"),
    (datetime.date(2027, 2, 13),  "மாசி"),
    (datetime.date(2027, 3, 15),  "பங்குனி"),
    (datetime.date(2027, 4, 14),  "சித்திரை"),
    (datetime.date(2027, 5, 15),  "வைகாசி"),
    (datetime.date(2027, 6, 16),  "ஆனி"),
    (datetime.date(2027, 7, 17),  "ஆடி"),
    (datetime.date(2027, 8, 17),  "ஆவணி"),
    (datetime.date(2027, 9, 17),  "புரட்டாசி"),
    (datetime.date(2027, 10, 18), "ஐப்பசி"),
    (datetime.date(2027, 11, 17), "கார்த்திகை"),
    (datetime.date(2027, 12, 16), "மார்கழி"),
]

def get_tamil_date(d):
    for i in range(len(TAMIL_STARTS) - 1, -1, -1):
        sd, nm = TAMIL_STARTS[i]
        if d >= sd:
            return nm, (d - sd).days + 1
    return "மார்கழி", 1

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

def get_yogam(sun_wkday, nak_idx):
    if nak_idx in AMRITA_YOGAM[sun_wkday]:
        return "அமிர்த", "A"
    if nak_idx in MARANA_YOGAM[sun_wkday]:
        return "மரண", "M"
    return "சித்த", "S"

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

HOLIDAYS = {
    "2027-01-01": ("ஆங்கிலப் புத்தாண்டு", "New Year's Day", True),
    "2027-01-15": ("தைப் பொங்கல்", "Thai Pongal", True),
    "2027-01-16": ("திருவள்ளுவர் தினம்", "Thiruvalluvar Day", True),
    "2027-01-17": ("உழவர் திருநாள்", "Uzhavar Thirunal", True),
    "2027-01-22": ("தைப்பூசம்", "Thaipusam", True),
    "2027-01-26": ("குடியரசு தினம்", "Republic Day", True),
    "2027-03-10": ("ரம்ஜான்", "Ramzan (Id-ul-Fitr)", True),
    "2027-03-26": ("புனித வெள்ளி", "Good Friday", True),
    "2027-04-01": ("வங்கி கணக்கு முடிவு", "Bank Holiday", False),
    "2027-04-07": ("யுகாதி (தெலுங்கு புத்தாண்டு)", "Telugu New Year", True),
    "2027-04-14": ("தமிழ்ப் புத்தாண்டு / அம்பேத்கர் பிறந்தநாள்", "Tamil New Year", True),
    "2027-04-19": ("மகாவீர் ஜெயந்தி", "Mahavir Jayanti", True),
    "2027-05-01": ("மே தினம்", "May Day", True),
    "2027-05-17": ("பக்ரீத்", "Bakrid (Id-ul-Zuha)", True),
    "2027-06-15": ("மொஹரம்", "Muharram", True),
    "2027-08-15": ("சுதந்திர தினம் / மிலாது நபி", "Independence Day / Milad-un-Nabi", True),
    "2027-08-25": ("கிருஷ்ண ஜெயந்தி", "Krishna Jayanthi", True),
    "2027-09-04": ("விநாயகர் சதுர்த்தி", "Vinayagar Chathurthi", True),
    "2027-10-02": ("காந்தி ஜெயந்தி", "Gandhi Jayanthi", True),
    "2027-10-08": ("ஆயுத பூஜை", "Ayudha Pooja", True),
    "2027-10-09": ("விஜயதசமி", "Vijayadasami", True),
    "2027-10-28": ("தீபாவளி", "Deepavali", True),
    "2027-12-25": ("கிறிஸ்துமஸ்", "Christmas", True),
}

FESTIVALS = {
    "2027-01-01": ("ஆங்கிலப் புத்தாண்டு", "New Year"),
    "2027-01-14": ("போகிப் பண்டிகை", "Bhogi Pandigai"),
    "2027-01-15": ("தைப் பொங்கல்", "Thai Pongal"),
    "2027-01-16": ("மாட்டுப் பொங்கல் / திருவள்ளுவர் தினம்", "Mattu Pongal"),
    "2027-01-17": ("காணும் பொங்கல் / உழவர் திருநாள்", "Kaanum Pongal"),
    "2027-01-22": ("தைப்பூசம்", "Thaipusam"),
    "2027-01-26": ("குடியரசு தினம்", "Republic Day"),
    "2027-02-06": ("தை அமாவாசை", "Thai Amavasai"),
    "2027-02-13": ("ரத சப்தமி / மாசி பிறப்பு", "Ratha Saptami"),
    "2027-02-20": ("மாசி மகம்", "Masi Magam"),
    "2027-03-06": ("மகா சிவராத்திரி", "Maha Shivaratri"),
    "2027-03-10": ("ரம்ஜான்", "Ramzan"),
    "2027-03-15": ("காரடையான் நோன்பு / பங்குனி பிறப்பு", "Karadaiyan Nombu"),
    "2027-03-22": ("பங்குனி உத்திரம்", "Panguni Uthiram"),
    "2027-03-26": ("புனித வெள்ளி", "Good Friday"),
    "2027-03-28": ("ஈஸ்டர்", "Easter"),
    "2027-04-07": ("யுகாதி (தெலுங்கு புத்தாண்டு)", "Ugadi"),
    "2027-04-14": ("தமிழ்ப் புத்தாண்டு (பிலவங்க)", "Tamil Puthandu"),
    "2027-04-15": ("ஸ்ரீ ராம நவமி", "Sri Rama Navami"),
    "2027-04-19": ("மகாவீர் ஜெயந்தி", "Mahavir Jayanti"),
    "2027-04-20": ("சித்ரா பௌர்ணமி", "Chitra Pournami"),
    "2027-05-01": ("மே தினம்", "May Day"),
    "2027-05-04": ("அக்னி நட்சத்திரம் ஆரம்பம்", "Agni Nakshatram Begins"),
    "2027-05-09": ("அட்சய திருதியை", "Akshaya Tritiya"),
    "2027-05-17": ("பக்ரீத்", "Bakrid"),
    "2027-05-20": ("வைகாசி விசாகம்", "Vaikasi Visakam"),
    "2027-05-28": ("அக்னி நட்சத்திரம் முடிவு", "Agni Nakshatram Ends"),
    "2027-06-15": ("மொஹரம்", "Muharram"),
    "2027-07-09": ("ஆனி திருமஞ்சனம்", "Aani Thirumanjanam"),
    "2027-07-17": ("ஆடிப் பிறப்பு / தட்சிணாயணம்", "Aadi Pirappu"),
    "2027-07-28": ("ஆடி கிருத்திகை", "Aadi Krithigai"),
    "2027-08-02": ("ஆடி அமாவாசை", "Aadi Amavasai"),
    "2027-08-03": ("ஆடிப் பெருக்கு (18ம் பெருக்கு)", "Aadi Perukku"),
    "2027-08-05": ("ஆடிப் பூரம்", "Aadi Pooram"),
    "2027-08-13": ("வரலட்சுமி விரதம்", "Varalakshmi Vratham"),
    "2027-08-15": ("சுதந்திர தினம் / மிலாது நபி", "Independence Day"),
    "2027-08-17": ("ஆவணி அவிட்டம்", "Avani Avittam"),
    "2027-08-18": ("காயத்ரி ஜபம்", "Gayatri Japam"),
    "2027-08-25": ("கிருஷ்ண ஜெயந்தி / கோகுலாஷ்டமி", "Krishna Jayanthi"),
    "2027-09-04": ("விநாயகர் சதுர்த்தி", "Vinayagar Chathurthi"),
    "2027-09-18": ("புரட்டாசி 1ம் சனி", "Purattasi 1st Sat"),
    "2027-09-25": ("புரட்டாசி 2ம் சனி", "Purattasi 2nd Sat"),
    "2027-09-29": ("மகாளய அமாவாசை", "Mahalaya Amavasai"),
    "2027-09-30": ("நவராத்திரி ஆரம்பம்", "Navaratri Begins"),
    "2027-10-02": ("காந்தி ஜெயந்தி / புரட்டாசி 3ம் சனி", "Gandhi Jayanthi"),
    "2027-10-08": ("சரஸ்வதி / ஆயுத பூஜை", "Ayudha Pooja"),
    "2027-10-09": ("விஜயதசமி / புரட்டாசி 4ம் சனி", "Vijayadasami"),
    "2027-10-16": ("புரட்டாசி 5ம் சனி", "Purattasi 5th Sat"),
    "2027-10-28": ("தீபாவளி", "Deepavali"),
    "2027-10-30": ("கந்த சஷ்டி ஆரம்பம்", "Kanda Sashti Begins"),
    "2027-11-04": ("சூரசம்ஹாரம் (கந்த சஷ்டி)", "Soorasamharam"),
    "2027-11-05": ("திருக்கல்யாணம்", "Thirukalyanam"),
    "2027-12-12": ("திருக்கார்த்திகை தீபம்", "Karthigai Deepam"),
    "2027-12-25": ("கிறிஸ்துமஸ்", "Christmas"),
    "2027-12-27": ("அனுமத் ஜெயந்தி / மார்கழி அமாவாசை", "Hanumath Jayanthi"),
}

MUHURTHAM_VALARPIRAI = {
    "2027-01-20",
    "2027-02-08", "2027-02-11", "2027-02-12", "2027-02-18",
    "2027-03-10", "2027-03-11", "2027-03-17", "2027-03-18",
    "2027-04-08", "2027-04-11", "2027-04-12", "2027-04-18",
    "2027-05-09", "2027-05-12", "2027-05-16", "2027-05-17",
    "2027-06-07", "2027-06-10", "2027-06-13", "2027-06-14",
    "2027-07-05", "2027-07-09", "2027-07-14",
    "2027-09-03", "2027-09-05", "2027-09-12",
    "2027-11-01", "2027-11-03", "2027-11-05", "2027-11-10", "2027-11-11", "2027-11-12",
    "2027-12-02", "2027-12-05", "2027-12-08", "2027-12-09", "2027-12-10",
}
MUHURTHAM_THEIPIRAI = {
    "2027-01-28",
    "2027-02-01", "2027-02-03", "2027-02-25", "2027-02-26",
    "2027-03-04", "2027-03-24", "2027-03-25",
    "2027-04-01", "2027-04-04", "2027-04-23", "2027-04-26",
    "2027-05-03", "2027-05-23", "2027-05-26", "2027-05-27",
    "2027-06-02", "2027-06-24", "2027-06-25",
    "2027-10-20", "2027-10-22", "2027-10-27",
    "2027-11-18", "2027-11-19", "2027-11-25",
}

AMAVASAI_DATES = {
    "2027-01-07", "2027-02-06", "2027-03-08", "2027-04-06",
    "2027-05-06", "2027-06-04", "2027-07-04", "2027-08-02",
    "2027-08-31", "2027-09-29", "2027-10-29", "2027-11-27", "2027-12-27"
}
POURNAMI_DATES = {
    "2027-01-22", "2027-02-20", "2027-03-22", "2027-04-20",
    "2027-05-20", "2027-06-18", "2027-07-18", "2027-08-17",
    "2027-09-15", "2027-10-15", "2027-11-13", "2027-12-13"
}
EKADASHI_DATES = {
    "2027-01-03", "2027-01-19", "2027-02-02", "2027-02-17",
    "2027-03-04", "2027-03-18", "2027-04-02", "2027-04-17",
    "2027-05-02", "2027-05-16", "2027-06-01", "2027-06-14",
    "2027-06-30", "2027-07-14", "2027-07-29", "2027-08-12",
    "2027-08-28", "2027-09-11", "2027-09-26", "2027-10-11",
    "2027-10-25", "2027-11-10", "2027-11-24", "2027-12-09", "2027-12-23"
}
PRADOSHAM_DATES = {
    "2027-01-05", "2027-01-20", "2027-02-03", "2027-02-18",
    "2027-03-05", "2027-03-20", "2027-04-04", "2027-04-18",
    "2027-05-04", "2027-05-17", "2027-06-02", "2027-06-16",
    "2027-07-01", "2027-07-15", "2027-07-31", "2027-08-14",
    "2027-08-29", "2027-09-13", "2027-09-27", "2027-10-12",
    "2027-10-27", "2027-11-11", "2027-11-25", "2027-12-11", "2027-12-25"
}
SANKATAHARA_DATES = {
    "2027-01-25", "2027-02-24", "2027-03-25", "2027-04-24",
    "2027-05-24", "2027-06-22", "2027-07-22", "2027-08-20",
    "2027-09-19", "2027-10-18", "2027-11-17", "2027-12-16"
}
KARTHIGAI_DATES = {
    "2027-01-18", "2027-02-14", "2027-03-13", "2027-04-09",
    "2027-05-07", "2027-06-03", "2027-07-01", "2027-07-28",
    "2027-08-24", "2027-09-21", "2027-10-18", "2027-11-14", "2027-12-12"
}
SHIVARATRI_DATES = {
    "2027-01-05", "2027-02-04", "2027-03-06", "2027-04-05",
    "2027-05-04", "2027-06-03", "2027-07-02", "2027-07-31",
    "2027-08-30", "2027-09-28", "2027-10-27", "2027-11-26", "2027-12-26"
}
SASHTI_DATES = {
    "2027-01-13", "2027-02-12", "2027-03-14", "2027-04-12",
    "2027-05-11", "2027-06-10", "2027-07-09", "2027-08-07",
    "2027-09-06", "2027-10-05", "2027-11-04", "2027-12-04"
}
CHANDRA_DARISANAM_DATES = {
    "2027-01-09", "2027-02-08", "2027-03-09", "2027-04-08",
    "2027-05-07", "2027-06-06", "2027-07-05", "2027-08-03",
    "2027-09-02", "2027-10-01", "2027-10-30", "2027-11-29", "2027-12-29"
}

ECLIPSES_BY_MONTH = {
    2: [
        "06 பிப்: கங்கண சூரிய கிரகணம் (இந்தியாவில் தெரியாது)",
        "21 பிப்: மங்கல் சந்திர கிரகணம் (அதிகாலை 02:42 – 06:43)"
    ],
    7: [
        "18 ஜூலை: மங்கல் சந்திர கிரகணம் (இரவு 09:30 மணி அளவில்)"
    ],
    8: [
        "02 ஆக: பகுதி சூரிய கிரகணம் (மாலை ~03:55 – 05:43)",
        "17 ஆக: மங்கல் சந்திர கிரகணம் (இந்தியாவில் தெரியாது)"
    ]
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

def main():
    days_by_month = {m: [] for m in range(1, 13)}
    d = datetime.date(2027, 1, 1)
    while d <= datetime.date(2027, 12, 31):
        iso = d.isoformat()
        sr, ss = get_sr_ss(d)
        tithi, nak, rasi, _ = astro_state(sr)
        sun_wkday = (d.weekday() + 1) % 7
        yogam_ta, yogam_code = get_yogam(sun_wkday, nak)
        tm_ta, td = get_tamil_date(d)
        tm_en = TAMIL_MONTHS_EN[tm_ta]
        paksham = "வ" if tithi <= 15 else "தே"
        chand_rasi_idx = ((rasi - 8) % 12) + 1

        # Exact Tithi start & end phrase
        t_start = find_crossing(sr, tithi - 1, tithi_val, 30.0)
        t_end = find_crossing(sr, tithi % 30, tithi_val, 30.0)
        if t_start and t_end:
            s_str = tamil_time_phrase(t_start.Utc() + IST, d)
            e_str = tamil_time_phrase(t_end.Utc() + IST, d)
            tithi_span = f"{s_str} முதல்\n{e_str} வரை"
        else:
            tithi_span = ""

        virathams = []
        if iso in AMAVASAI_DATES: virathams.append("அமாவாசை")
        if iso in POURNAMI_DATES: virathams.append("பௌர்ணமி")
        if iso in CHANDRA_DARISANAM_DATES: virathams.append("சந்திர தரிசனம்")
        if iso in EKADASHI_DATES: virathams.append("ஏகாதசி")
        if iso in PRADOSHAM_DATES:
            if sun_wkday == 6:
                virathams.append("சனிப் பிரதோஷம்")
            elif sun_wkday == 1:
                virathams.append("சோமப் பிரதோஷம்")
            else:
                virathams.append("பிரதோஷம்")
        if iso in SANKATAHARA_DATES: virathams.append("ச.சதுர்த்தி")
        elif tithi == 4: virathams.append("சதுர்த்தி")
        if iso in SASHTI_DATES: virathams.append("சஷ்டி")
        if iso in KARTHIGAI_DATES: virathams.append("கார்த்திகை")
        if iso in SHIVARATRI_DATES:
            if iso == "2027-03-06":
                virathams.append("மகா சிவராத்திரி")
            else:
                virathams.append("சிவராத்திரி")

        is_kari = td in KARI_NAAL.get(tm_ta, set())
        vaastu_time = VAASTU_NAAL.get((tm_ta, td), "")
        muhurtham = "V" if iso in MUHURTHAM_VALARPIRAI else ("T" if iso in MUHURTHAM_THEIPIRAI else "")
        hol = HOLIDAYS.get(iso)
        fest = FESTIVALS.get(iso)

        rec = {
            "date": iso,
            "day": d.day,
            "month": d.month,
            "sun_wkday": sun_wkday,
            "tamil_month": tm_ta,
            "tamil_month_en": tm_en,
            "tamil_day": td,
            "sunrise": fmt_ist(sr),
            "sunset": fmt_ist(ss),
            "tithi_num": tithi,
            "tithi_ta": TITHIS_TA[tithi],
            "tithi_span": tithi_span,
            "paksham": paksham,
            "nak_num": nak,
            "nak_ta": NAKS_TA[nak],
            "yogam_ta": yogam_ta,
            "yogam_code": yogam_code,
            "rasi_ta": RASIS_TA[rasi],
            "chandrashtamam": RASIS_TA[chand_rasi_idx],
            "virathams": virathams,
            "is_ashtami": tithi in (8, 23),
            "is_navami": tithi in (9, 24),
            "is_kari": is_kari,
            "vaastu_time": vaastu_time,
            "muhurtham": muhurtham,
            "holiday": {"ta": hol[0], "en": hol[1], "is_public": hol[2]} if hol else None,
            "festival": {"ta": fest[0], "en": fest[1]} if fest else None,
        }
        days_by_month[d.month].append(rec)
        d += datetime.timedelta(days=1)

    months_meta = {}
    for m in range(1, 13):
        recs = days_by_month[m]
        first_r, last_r = recs[0], recs[-1]
        tm_span = f"{first_r['tamil_month']} {first_r['tamil_day']} – {last_r['tamil_month']} {last_r['tamil_day']}"
        tm_span_en = f"{first_r['tamil_month_en']} {first_r['tamil_day']} – {last_r['tamil_month_en']} {last_r['tamil_day']}"
        if m < 4:
            tyear = "பராபவ வருடம் (Parabhava)"
        elif m == 4:
            tyear = "பராபவ / பிலவங்க வருடம் (Apr 14 முதல்)"
        else:
            tyear = "பிலவங்க வருடம் (Plavanga)"
        tvyear = "திருவள்ளுவர் ஆண்டு 2057–2058" if m == 1 else "திருவள்ளுவர் ஆண்டு 2058"
        sun_samples = [
            f"1: {recs[0]['sunrise']} / {recs[0]['sunset']}",
            f"15: {recs[14]['sunrise']} / {recs[14]['sunset']}",
            f"{len(recs)}: {recs[-1]['sunrise']} / {recs[-1]['sunset']}",
        ]
        months_meta[m] = {
            "month_num": m,
            "en_name": EN_MONTHS[m],
            "ta_name": TA_MONTHS[m],
            "tamil_span": tm_span,
            "tamil_span_en": tm_span_en,
            "tamil_year": tyear,
            "thiruvalluvar_year": tvyear,
            "ruthu": RUTHU_BY_MONTH[m],
            "sun_samples": sun_samples,
            "eclipses": ECLIPSES_BY_MONTH.get(m, []),
            "days": recs,
        }

    out_path = pathlib.Path(__file__).parent / "panchangam_2027.json"
    out_path.write_text(json.dumps(months_meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved", out_path, "with exact Tithi start/end spans.")

if __name__ == "__main__":
    main()
