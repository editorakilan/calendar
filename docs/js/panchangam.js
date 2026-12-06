(function (global) {
  "use strict";

  const LAT = 13.0827, LON = 80.2707;
  const IST_MS = 5.5 * 3600 * 1000;
  const MEM_CACHE = {};

  const SAMVATSARA_60 = [
    ["பிரபவ", "Prabhava"], ["விபவ", "Vibhava"], ["சுக்ல", "Shukla"], ["பிரமோதூத", "Pramodoota"],
    ["பிரஜோத்பத்தி", "Prajothpatti"], ["ஆங்கீரச", "Angirasa"], ["ஸ்ரீமுக", "Srimukha"], ["பவ", "Bhava"],
    ["யுவ", "Yuva"], ["தாது", "Dhatu"], ["ஈஸ்வர", "Eswara"], ["வெகுதான்ய", "Bahudhanya"],
    ["பிரமாதி", "Pramathi"], ["விக்ரம", "Vikrama"], ["விஷு", "Vishu"], ["சித்திரபானு", "Chitrabhanu"],
    ["சுபானு", "Subhanu"], ["தாரண", "Tarana"], ["பார்த்திப", "Parthiba"], ["விய", "Vyaya"],
    ["சர்வஜித்", "Sarvajith"], ["சர்வதாரி", "Sarvadhari"], ["விரோதி", "Virodhi"], ["விக்ருதி", "Vikruthi"],
    ["கர", "Khara"], ["நந்தன", "Nandana"], ["விஜய", "Vijaya"], ["ஜய", "Jaya"],
    ["மன்மத", "Manmatha"], ["துர்முகி", "Durmukhi"], ["ஹேவிளம்பி", "Hevilambi"], ["விளம்பி", "Vilambi"],
    ["விகாரி", "Vikari"], ["சார்வரி", "Sharvari"], ["பிலவ", "Plava"], ["சுபகிருது", "Subhakruthi"],
    ["சோபகிருது", "Sobhakruthi"], ["குரோதி", "Krodhi"], ["விசுவாவசு", "Visvavasu"], ["பராபவ", "Parabhava"],
    ["பிலவங்க", "Plavanga"], ["கீலக", "Keelaka"], ["சௌமிய", "Saumya"], ["சாதாரண", "Sadharana"],
    ["விரோதிகிருது", "Virodhikruthi"], ["பரிதாபி", "Paridhavi"], ["பிரமாதீச", "Pramadeecha"], ["ஆனந்த", "Ananda"],
    ["ராக்ஷச", "Rakshasa"], ["நள", "Nala"], ["பிங்கள", "Pingala"], ["காளயுக்தி", "Kalayukthi"],
    ["சித்தார்த்தி", "Siddharthi"], ["ரௌத்திரி", "Raudri"], ["துன்மதி", "Durmathi"], ["துந்துபி", "Dundubhi"],
    ["ருத்ரோத்காரி", "Rudhirodgari"], ["ரக்தாக்ஷி", "Raktakshi"], ["குரோதன", "Krodhana"], ["அக்ஷய", "Akshaya"]
  ];

  const EN_MONTHS = ["", "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"];
  const TA_MONTHS = ["", "ஜனவரி", "பிப்ரவரி", "மார்ச்", "ஏப்ரல்", "மே", "ஜூன்", "ஜூலை", "ஆகஸ்ட்", "செப்டம்பர்", "அக்டோபர்", "நவம்பர்", "டிசம்பர்"];
  const NAKS_TA = [
    "", "அஸ்வினி", "பரணி", "கார்த்திகை", "ரோகிணி", "மிருகசீரிடம்", "திருவாதிரை",
    "புனர்பூசம்", "பூசம்", "ஆயில்யம்", "மகம்", "பூரம்", "உத்திரம்",
    "ஹஸ்தம்", "சித்திரை", "சுவாதி", "விசாகம்", "அனுஷம்", "கேட்டை",
    "மூலம்", "பூராடம்", "உத்திராடம்", "திருவோணம்", "அவிட்டம்", "சதயம்",
    "பூரட்டாதி", "உத்திரட்டாதி", "ரேவதி"
  ];
  const TITHIS_TA = [
    "", "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி",
    "சஷ்டி", "சப்தமி", "அஷ்டமி", "நவமி", "தசமி",
    "ஏகாதசி", "துவாதசி", "திரயோதசி", "சதுர்தசி", "பௌர்ணமி",
    "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி",
    "சஷ்டி", "சப்தமி", "அஷ்டமி", "நவமி", "தசமி",
    "ஏகாதசி", "துவாதசி", "திரயோதசி", "சதுர்தசி", "அமாவாசை"
  ];
  const RASIS_TA = [
    "", "மேஷம்", "ரிஷபம்", "மிதுனம்", "கடகம்", "சிம்மம்", "கன்னி",
    "துலாம்", "விருச்சிகம்", "தனுசு", "மகரம்", "கும்பம்", "மீனம்"
  ];

  const AMRITA_YOGAM = {
    0: new Set([12, 19, 21, 22, 26, 27]),
    1: new Set([4, 7, 15, 22]),
    2: new Set([5, 7, 9, 14, 18, 25]),
    3: new Set([1, 6, 8, 15, 17, 21]),
    4: new Set([2, 3, 7, 8, 11, 13, 20, 22]),
    5: new Set([1, 4, 5, 6, 8, 9, 12, 15, 17, 19, 21, 23, 27]),
    6: new Set([3, 9, 16, 24])
  };
  const MARANA_YOGAM = {
    0: new Set([3, 23]),
    1: new Set([1, 21]),
    2: new Set([4, 6, 16, 25]),
    3: new Set([13]),
    4: new Set([3, 6, 12, 17, 24]),
    5: new Set([4, 9, 10, 22]),
    6: new Set([9, 12, 14, 25])
  };

  const KARI_NAAL = {
    "சித்திரை": new Set([6, 15]), "வைகாசி": new Set([7, 16, 17]), "ஆனி": new Set([1, 6]),
    "ஆடி": new Set([2, 10, 20]), "ஆவணி": new Set([2, 9, 28]), "புரட்டாசி": new Set([16, 29]),
    "ஐப்பசி": new Set([6, 20]), "கார்த்திகை": new Set([1, 10, 17]), "மார்கழி": new Set([6, 9, 11]),
    "தை": new Set([1, 2, 3, 11, 17]), "மாசி": new Set([15, 16, 17]), "பங்குனி": new Set([6, 15, 19])
  };

  const VAASTU_NAAL = {
    "தை_12": "10:41 – 11:17 AM",
    "மாசி_22": "10:32 – 11:08 AM",
    "சித்திரை_10": "08:54 – 09:30 AM",
    "வைகாசி_21": "09:58 – 10:34 AM",
    "ஆடி_11": "07:44 – 08:20 AM",
    "ஆவணி_6": "07:23 – 07:59 AM",
    "ஐப்பசி_11": "07:44 – 08:20 AM",
    "கார்த்திகை_8": "11:29 AM – 12:05 PM"
  };

  const RUTHU_BY_MONTH = {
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
    12: "கூதிர் / முன்பனிப் பருவம் (தட்சிணாயணம்)"
  };

  const GOOD_MUH_NAKS = new Set([1, 4, 5, 7, 8, 12, 13, 14, 15, 17, 19, 21, 22, 23, 26, 27]);
  const GOOD_MUH_TITHIS_VALAR = new Set([2, 3, 5, 6, 7, 10, 11, 12, 13]);
  const GOOD_MUH_TITHIS_THEI = new Set([17, 18, 20, 21, 22, 25, 26, 27, 28]);
  const CHATURTHI_MUH_NAKS = new Set([4, 5, 8, 12, 13, 21, 22, 27]);

  function mod(a, b) {
    return ((a % b) + b) % b;
  }

  function lahiri(t) {
    const T = t.tt / 36525.0;
    return 23.85709233 + (5028.796195 * T + 1.1054348 * T * T) / 3600.0;
  }

  function getLocParams(loc) {
    const l = loc || {};
    return {
      name: (l.name || "சென்னை").trim() || "சென்னை",
      lat: Number.isFinite(Number(l.lat)) ? Number(l.lat) : 13.0827,
      lon: Number.isFinite(Number(l.lon)) ? Number(l.lon) : 80.2707,
      tzMin: Number.isFinite(Number(l.tz_offset_min)) ? Number(l.tz_offset_min) : 330
    };
  }

  function makeLocalTime(y, m, d, hr, mn, tzMs) {
    const utcMs = Date.UTC(y, m - 1, d, hr, mn, 0) - tzMs;
    return Astronomy.MakeTime(new Date(utcMs));
  }

  function toLocalParts(astroTime, tzMs) {
    const dt = new Date(astroTime.date.getTime() + tzMs);
    return {
      year: dt.getUTCFullYear(),
      month: dt.getUTCMonth() + 1,
      day: dt.getUTCDate(),
      hour: dt.getUTCHours(),
      minute: dt.getUTCMinutes()
    };
  }

  function fmtLocalTime(astroTime, tzMs) {
    const p = toLocalParts(astroTime, tzMs);
    const ap = p.hour >= 12 ? "PM" : "AM";
    let h12 = p.hour % 12;
    if (h12 === 0) h12 = 12;
    return `${h12}:${String(p.minute).padStart(2, "0")} ${ap}`;
  }

  function moonElongation(t) {
    return mod(Astronomy.EclipticGeoMoon(t).lon - Astronomy.SunPosition(t).elon, 360.0);
  }

  function planetSolarSep(body, t) {
    const s = Astronomy.SunPosition(t).elon;
    const p = Astronomy.Ecliptic(Astronomy.GeoVector(body, t, true)).elon;
    return Math.abs(mod(p - s + 180.0, 360.0) - 180.0);
  }

  function getSrSs(obs, y, m, d, tzMs) {
    const t0 = makeLocalTime(y, m, d, 0, 0, tzMs);
    const sr = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, 1, t0, 1.0);
    const ss = Astronomy.SearchRiseSet(Astronomy.Body.Sun, obs, -1, sr, 1.0);
    return [sr, ss];
  }

  function dayDiff(y1, m1, d1, y2, m2, d2) {
    const t1 = Date.UTC(y1, m1 - 1, d1);
    const t2 = Date.UTC(y2, m2 - 1, d2);
    return Math.round((t1 - t2) / 86400000);
  }

  function tamilTimePhrase(astroTime, refY, refM, refD, tzMs) {
    const p = toLocalParts(astroTime, tzMs);
    const diff = dayDiff(p.year, p.month, p.day, refY, refM, refD);
    let dayLbl;
    if (diff === -1) dayLbl = "நேற்று";
    else if (diff === 0) dayLbl = "இன்று";
    else if (diff === 1) dayLbl = "நாளை";
    else dayLbl = `${String(p.day).padStart(2, "0")}/${String(p.month).padStart(2, "0")}`;

    const hr = p.hour, mn = p.minute;
    let part, dispHr;
    if (hr < 6) { part = "அதிகாலை"; dispHr = hr === 0 ? 12 : hr; }
    else if (hr < 12) { part = "காலை"; dispHr = hr; }
    else if (hr < 16) { part = "பகல்"; dispHr = hr === 12 ? 12 : hr - 12; }
    else if (hr < 19) { part = "மாலை"; dispHr = hr - 12; }
    else { part = "இரவு"; dispHr = hr - 12; }
    return `${dayLbl} ${part} ${dispHr}.${String(mn).padStart(2, "0")}`;
  }

  function astroState(t) {
    const ay = lahiri(t);
    const s = mod(Astronomy.SunPosition(t).elon - ay, 360.0);
    const m = mod(Astronomy.EclipticGeoMoon(t).lon - ay, 360.0);
    const el = mod(m - s, 360.0);
    const tithi = Math.floor(el / 12.0) + 1;
    const nak = Math.floor(m / (360.0 / 27.0)) + 1;
    const rasi = Math.floor(m / 30.0) + 1;
    return [tithi, nak, rasi];
  }

  function tithiVal(t) {
    const ay = lahiri(t);
    const s = mod(Astronomy.SunPosition(t).elon - ay, 360.0);
    const m = mod(Astronomy.EclipticGeoMoon(t).lon - ay, 360.0);
    return mod(m - s, 360.0) / 12.0;
  }

  function sunNirayana(t) {
    return mod(Astronomy.SunPosition(t).elon - lahiri(t), 360.0);
  }

  function findCrossing(approxT, target, valFn, period) {
    const tStart = approxT.AddDays(-1.25);
    for (let h = 0; h < 62; h += 3) {
      const t1 = tStart.AddDays(h / 24.0);
      const t2 = tStart.AddDays((h + 3) / 24.0);
      const v1 = mod(valFn(t1) - target + period / 2.0, period) - period / 2.0;
      const v2 = mod(valFn(t2) - target + period / 2.0, period) - period / 2.0;
      if (v1 <= 0 && v2 >= 0 && (v2 - v1) < period / 2.0) {
        let lo = 0.0, hi = 3.0 / 24.0;
        for (let k = 0; k < 15; k++) {
          const mid = (lo + hi) / 2.0;
          const vm = mod(valFn(t1.AddDays(mid)) - target + period / 2.0, period) - period / 2.0;
          if (vm < 0) lo = mid; else hi = mid;
        }
        return t1.AddDays((lo + hi) / 2.0);
      }
    }
    return null;
  }

  function computeSankrantiDate(obs, approxY, approxM, approxD, targetDeg, tzMs) {
    const tBase = makeLocalTime(approxY, approxM, approxD, 0, 0, tzMs).AddDays(-5.0);
    for (let off = 0; off < 12; off++) {
      const t1 = tBase.AddDays(off);
      const t2 = tBase.AddDays(off + 1);
      const d1 = mod(sunNirayana(t1) - targetDeg + 180, 360) - 180;
      const d2 = mod(sunNirayana(t2) - targetDeg + 180, 360) - 180;
      if (d1 < 0 && d2 >= 0) {
        let lo = 0.0, hi = 1.0;
        for (let k = 0; k < 24; k++) {
          const mid = (lo + hi) / 2.0;
          const dm = mod(sunNirayana(t1.AddDays(mid)) - targetDeg + 180, 360) - 180;
          if (dm < 0) lo = mid; else hi = mid;
        }
        const ts = t1.AddDays((lo + hi) / 2.0);
        const p = toLocalParts(ts, tzMs);
        const [, ss] = getSrSs(obs, p.year, p.month, p.day, tzMs);
        if (ss && ts.date.getTime() <= ss.date.getTime()) {
          return new Date(Date.UTC(p.year, p.month - 1, p.day));
        }
        return new Date(Date.UTC(p.year, p.month - 1, p.day + 1));
      }
    }
    return new Date(Date.UTC(approxY, approxM - 1, approxD));
  }

  function computeEaster(year) {
    const a = year % 19;
    const b = Math.floor(year / 100);
    const c = year % 100;
    const d = Math.floor(b / 4);
    const e = b % 4;
    const f = Math.floor((b + 8) / 25);
    const g = Math.floor((b - f + 1) / 3);
    const h = (19 * a + b - d - g + 15) % 30;
    const i = Math.floor(c / 4);
    const k = c % 4;
    const l = (32 + 2 * e + 2 * i - h - k) % 7;
    const m = Math.floor((a + 11 * h + 22 * l) / 451);
    const month = Math.floor((h + l - 7 * m + 114) / 31);
    const day = ((h + l - 7 * m + 114) % 31) + 1;
    return new Date(Date.UTC(year, month - 1, day));
  }

  function utcYmd(dt) {
    return `${dt.getUTCFullYear()}-${String(dt.getUTCMonth() + 1).padStart(2, "0")}-${String(dt.getUTCDate()).padStart(2, "0")}`;
  }

  function computeYearPanchangam(year, loc) {
    year = Math.max(1900, Math.min(2100, parseInt(year, 10) || 2027));
    const lp = getLocParams(loc);
    const tzMs = lp.tzMin * 60 * 1000;
    const obs = new Astronomy.Observer(lp.lat, lp.lon, 0.0);
    const isDefaultChennai = Math.abs(lp.lat - 13.0827) < 0.05 && Math.abs(lp.lon - 80.2707) < 0.05 && lp.tzMin === 330;

    if (year === 2027 && global.PRELOADED_2027) {
      if (isDefaultChennai) return global.PRELOADED_2027;
      const locKey27 = `2027_${lp.lat.toFixed(2)}_${lp.lon.toFixed(2)}_${lp.tzMin}`;
      if (MEM_CACHE[locKey27]) return MEM_CACHE[locKey27];
      const cloned = JSON.parse(JSON.stringify(global.PRELOADED_2027));
      for (let mm = 1; mm <= 12; mm++) {
        const mObj = cloned[String(mm)];
        const recs = mObj.days;
        const sampleIdxs = [0, 14, recs.length - 1];
        const newSamples = [];
        for (const i of sampleIdxs) {
          const [sr, ss] = getSrSs(obs, 2027, mm, recs[i].day, tzMs);
          const srs = sr ? fmtLocalTime(sr, tzMs) : recs[i].sunrise;
          const sss = ss ? fmtLocalTime(ss, tzMs) : recs[i].sunset;
          newSamples.push(`${recs[i].day}: ${srs} / ${sss}`);
        }
        mObj.sun_samples = newSamples;
      }
      MEM_CACHE[locKey27] = cloned;
      return cloned;
    }

    const cacheKey = `${year}_${lp.lat.toFixed(2)}_${lp.lon.toFixed(2)}_${lp.tzMin}`;
    if (MEM_CACHE[cacheKey]) return MEM_CACHE[cacheKey];

    const lsKey = `akvp_panchangam_v4_${cacheKey}`;
    try {
      const cached = global.localStorage && global.localStorage.getItem(lsKey);
      if (cached) {
        const parsed = JSON.parse(cached);
        MEM_CACHE[cacheKey] = parsed;
        return parsed;
      }
    } catch (_) {}

    const approxMap = [
      [year - 1, 12, 15, 240, "மார்கழி", "Margazhi"],
      [year, 1, 14, 270, "தை", "Thai"],
      [year, 2, 13, 300, "மாசி", "Maasi"],
      [year, 3, 14, 330, "பங்குனி", "Panguni"],
      [year, 4, 14, 0, "சித்திரை", "Chithirai"],
      [year, 5, 15, 30, "வைகாசி", "Vaikasi"],
      [year, 6, 15, 60, "ஆனி", "Aani"],
      [year, 7, 16, 90, "ஆடி", "Aadi"],
      [year, 8, 17, 120, "ஆவணி", "Avani"],
      [year, 9, 17, 150, "புரட்டாசி", "Purattasi"],
      [year, 10, 17, 180, "ஐப்பசி", "Aippasi"],
      [year, 11, 16, 210, "கார்த்திகை", "Karthigai"],
      [year, 12, 16, 240, "மார்கழி", "Margazhi"]
    ];
    const tamilStarts = approxMap.map(([ay, am, ad, deg, nta, nen]) => [
      computeSankrantiDate(obs, ay, am, ad, deg, tzMs), nta, nen
    ]);

    function getTdate(utcDate) {
      const ms = utcDate.getTime();
      for (let i = tamilStarts.length - 1; i >= 0; i--) {
        const [sd, nta, nen] = tamilStarts[i];
        if (ms >= sd.getTime()) {
          return [nta, nen, Math.floor((ms - sd.getTime()) / 86400000) + 1];
        }
      }
      return ["மார்கழி", "Margazhi", 1];
    }

    const chithiraiStart = tamilStarts[4][0];
    const thaiStartMs = tamilStarts[1][0].getTime();
    const bhogiIso = utcYmd(new Date(thaiStartMs - 86400000));

    const prevSam = SAMVATSARA_60[mod(year - 1 - 1987, 60)];
    const currSam = SAMVATSARA_60[mod(year - 1987, 60)];

    const eclipsesByMonth = {};
    const tYrStart = Astronomy.MakeTime(new Date(Date.UTC(year, 0, 1, 0, 0, 0)));
    try {
      let se = Astronomy.SearchGlobalSolarEclipse(tYrStart);
      while (se && toLocalParts(se.peak, tzMs).year === year) {
        const p = toLocalParts(se.peak, tzMs);
        const kind = se.kind === "total" ? "முழு" : (se.kind === "annular" ? "கங்கண" : "பகுதி");
        (eclipsesByMonth[p.month] = eclipsesByMonth[p.month] || []).push(
          `${String(p.day).padStart(2, "0")} ${TA_MONTHS[p.month].slice(0, 3)}: ${kind} சூரிய கிரகணம் (${fmtLocalTime(se.peak, tzMs)})`
        );
        se = Astronomy.NextGlobalSolarEclipse(se.peak);
      }
    } catch (_) {}
    try {
      let le = Astronomy.SearchLunarEclipse(tYrStart);
      while (le && toLocalParts(le.peak, tzMs).year === year) {
        const p = toLocalParts(le.peak, tzMs);
        const kind = le.kind === "total" ? "முழு" : (le.kind === "partial" ? "பகுதி" : "மங்கல்");
        (eclipsesByMonth[p.month] = eclipsesByMonth[p.month] || []).push(
          `${String(p.day).padStart(2, "0")} ${TA_MONTHS[p.month].slice(0, 3)}: ${kind} சந்திர கிரகணம் (${fmtLocalTime(le.peak, tzMs)})`
        );
        le = Astronomy.NextLunarEclipse(le.peak);
      }
    } catch (_) {}

    const easterDt = computeEaster(year);
    const easterIso = utcYmd(easterDt);
    const goodFridayIso = utcYmd(new Date(easterDt.getTime() - 2 * 86400000));

    const rawDays = [];
    let cur = new Date(Date.UTC(year, 0, 1));
    const endMs = Date.UTC(year, 11, 31);
    while (cur.getTime() <= endMs) {
      const y = cur.getUTCFullYear(), m = cur.getUTCMonth() + 1, d = cur.getUTCDate();
      const iso = utcYmd(cur);
      const [srRaw, ssRaw] = getSrSs(obs, y, m, d, tzMs);
      const sr = srRaw || makeLocalTime(y, m, d, 6, 0, tzMs);
      const ss = ssRaw || makeLocalTime(y, m, d, 18, 0, tzMs);
      const [tSr, nSr, rSr] = astroState(sr);
      const [tSs, nSs] = astroState(ss);
      const elSs = moonElongation(ss);
      const tMorn = makeLocalTime(y, m, d, 9, 0, tzMs);
      const [tmM, nmM] = astroState(tMorn);
      const venusSep = planetSolarSep(Astronomy.Body.Venus, tMorn);
      const jupSep = planetSolarSep(Astronomy.Body.Jupiter, tMorn);
      const [tAft] = astroState(makeLocalTime(y, m, d, 13, 30, tzMs));
      const [tEve] = astroState(makeLocalTime(y, m, d, 20, 30, tzMs));
      const [tMid] = astroState(makeLocalTime(y, m, d, 23, 30, tzMs));

      const [tmTa, tmEn, td] = getTdate(cur);
      const sunWkday = cur.getUTCDay(); // 0=Sun..6=Sat
      let yTa = "சித்த", yCd = "S";
      if (AMRITA_YOGAM[sunWkday].has(nSr)) { yTa = "அமிர்த"; yCd = "A"; }
      else if (MARANA_YOGAM[sunWkday].has(nSr)) { yTa = "மரண"; yCd = "M"; }

      const tStart = findCrossing(sr, tSr - 1, tithiVal, 30.0);
      const tEnd = findCrossing(sr, tSr % 30, tithiVal, 30.0);
      let tithiSpan = "";
      if (tStart && tEnd) {
        tithiSpan = `${tamilTimePhrase(tStart, y, m, d, tzMs)} முதல்\n${tamilTimePhrase(tEnd, y, m, d, tzMs)} வரை`;
      }

      rawDays.push({
        y, m, d, curMs: cur.getTime(), iso, sunWkday,
        tmTa, tmEn, td, sr, ss,
        tSr, nSr, rSr, tSs, nSs, elSs, tmM, nmM, venusSep, jupSep, tAft, tEve, tMid, yTa, yCd, tithiSpan
      });
      cur = new Date(cur.getTime() + 86400000);
    }

    const amavasaiSet = new Set();
    const pournamiSet = new Set();
    const chandraSet = new Set();
    for (let idx = 0; idx < rawDays.length; idx++) {
      const x = rawDays[idx];
      const prevIso = utcYmd(new Date(x.curMs - 86400000));
      const nextIso = utcYmd(new Date(x.curMs + 86400000));
      if (x.tAft === 30 && !amavasaiSet.has(x.iso)) {
        if (!amavasaiSet.has(prevIso)) amavasaiSet.add(x.iso);
      } else if (x.tSr === 30 && !amavasaiSet.has(nextIso)) {
        if (!amavasaiSet.has(prevIso) && (idx + 1 >= rawDays.length || rawDays[idx + 1].tAft !== 30)) {
          amavasaiSet.add(x.iso);
        }
      }
      if (x.tSs === 15) {
        if (!pournamiSet.has(prevIso)) pournamiSet.add(x.iso);
      } else if (x.tSr === 15) {
        if (!pournamiSet.has(prevIso) && (idx + 1 >= rawDays.length || rawDays[idx + 1].tSs !== 15)) {
          pournamiSet.add(x.iso);
        }
      }
    }

    for (let idx = 0; idx < rawDays.length; idx++) {
      if (amavasaiSet.has(rawDays[idx].iso)) {
        for (const off of [1, 2]) {
          if (idx + off < rawDays.length) {
            const nx = rawDays[idx + off];
            if (nx.elSs >= 11.0 && (nx.tSs === 1 || nx.tSs === 2 || nx.tSs === 3)) {
              chandraSet.add(nx.iso);
              break;
            }
          }
        }
      }
    }

    const daysByMonth = {};
    for (let mm = 1; mm <= 12; mm++) daysByMonth[mm] = [];

    for (const x of rawDays) {
      const chandRasiIdx = mod(x.rSr - 8, 12) + 1;
      const virathams = [];
      if (amavasaiSet.has(x.iso)) virathams.push("அமாவாசை");
      if (pournamiSet.has(x.iso)) virathams.push("பௌர்ணமி");
      if (chandraSet.has(x.iso)) virathams.push("சந்திர தரிசனம்");
      if (x.tSr === 11 || x.tSr === 26) virathams.push("ஏகாதசி");
      if (x.tSs === 13 || x.tSs === 28) {
        if (x.sunWkday === 6) virathams.push("சனிப் பிரதோஷம்");
        else if (x.sunWkday === 1) virathams.push("சோமப் பிரதோஷம்");
        else virathams.push("பிரதோஷம்");
      }
      if (x.tEve === 19) virathams.push("ச.சதுர்த்தி");
      else if (x.tSr === 4) virathams.push("சதுர்த்தி");
      if (x.tSr === 6) virathams.push("சஷ்டி");
      if (x.nSr === 3) virathams.push("கார்த்திகை");
      if (x.tMid === 29) virathams.push(x.tmTa === "மாசி" ? "மகா சிவராத்திரி" : "சிவராத்திரி");

      const isKari = Boolean(KARI_NAAL[x.tmTa] && KARI_NAAL[x.tmTa].has(x.td));
      const vaastuTime = VAASTU_NAAL[`${x.tmTa}_${x.td}`] || "";
      let muhurtham = "";
      if (!["ஆடி", "புரட்டாசி", "மார்கழி"].includes(x.tmTa) && x.td !== 1 && !isKari) {
        if ([0, 1, 3, 4, 5].includes(x.sunWkday) && x.venusSep >= 8.0 && x.jupSep >= 10.5) {
          for (const [tiC, niC] of [[x.tSr, x.nSr], [x.tmM, x.nmM]]) {
            if (MARANA_YOGAM[x.sunWkday].has(niC) || !GOOD_MUH_NAKS.has(niC)) continue;
            if (GOOD_MUH_TITHIS_VALAR.has(tiC)) { muhurtham = "V"; break; }
            if (tiC === 4 && CHATURTHI_MUH_NAKS.has(niC) && (AMRITA_YOGAM[x.sunWkday].has(niC) || x.sunWkday === 4)) {
              muhurtham = "V";
              break;
            }
            if (GOOD_MUH_TITHIS_THEI.has(tiC)) { muhurtham = "T"; break; }
          }
        }
      }

      let hol = null, fest = null;
      if (x.m === 1 && x.d === 1) {
        hol = { ta: "ஆங்கிலப் புத்தாண்டு", en: "New Year's Day", is_public: true };
        fest = { ta: "ஆங்கிலப் புத்தாண்டு", en: "New Year" };
      } else if (x.m === 1 && x.d === 26 && year >= 1950) {
        hol = { ta: "குடியரசு தினம்", en: "Republic Day", is_public: true };
        fest = { ta: "குடியரசு தினம்", en: "Republic Day" };
      } else if (x.m === 5 && x.d === 1) {
        hol = { ta: "மே தினம்", en: "May Day", is_public: true };
        fest = { ta: "மே தினம்", en: "May Day" };
      } else if (x.m === 8 && x.d === 15 && year >= 1947) {
        hol = { ta: "சுதந்திர தினம்", en: "Independence Day", is_public: true };
        fest = { ta: "சுதந்திர தினம்", en: "Independence Day" };
      } else if (x.m === 10 && x.d === 2) {
        hol = { ta: "காந்தி ஜெயந்தி", en: "Gandhi Jayanthi", is_public: true };
        fest = { ta: "காந்தி ஜெயந்தி", en: "Gandhi Jayanthi" };
      } else if (x.m === 12 && x.d === 25) {
        hol = { ta: "கிறிஸ்துமஸ்", en: "Christmas", is_public: true };
        fest = { ta: "கிறிஸ்துமஸ்", en: "Christmas" };
      } else if (x.iso === goodFridayIso) {
        hol = { ta: "புனித வெள்ளி", en: "Good Friday", is_public: true };
        fest = { ta: "புனித வெள்ளி", en: "Good Friday" };
      } else if (x.iso === easterIso) {
        fest = { ta: "ஈஸ்டர்", en: "Easter" };
      }

      if (x.iso === bhogiIso) fest = { ta: "போகிப் பண்டிகை", en: "Bhogi Pandigai" };
      else if (x.tmTa === "தை" && x.td === 1) {
        hol = { ta: "தைப் பொங்கல்", en: "Thai Pongal", is_public: true };
        fest = { ta: "தைப் பொங்கல்", en: "Thai Pongal" };
      } else if (x.tmTa === "தை" && x.td === 2) {
        hol = { ta: "திருவள்ளுவர் தினம்", en: "Thiruvalluvar Day", is_public: true };
        fest = { ta: "மாட்டுப் பொங்கல் / திருவள்ளுவர் தினம்", en: "Mattu Pongal" };
      } else if (x.tmTa === "தை" && x.td === 3) {
        hol = { ta: "உழவர் திருநாள்", en: "Uzhavar Thirunal", is_public: true };
        fest = { ta: "காணும் பொங்கல் / உழவர் திருநாள்", en: "Kaanum Pongal" };
      } else if (x.tmTa === "தை" && pournamiSet.has(x.iso)) {
        hol = { ta: "தைப்பூசம்", en: "Thaipusam", is_public: true };
        fest = { ta: "தைப்பூசம்", en: "Thaipusam" };
      } else if (x.tmTa === "தை" && amavasaiSet.has(x.iso)) fest = { ta: "தை அமாவாசை", en: "Thai Amavasai" };
      else if (x.tmTa === "மாசி" && x.td === 1) fest = { ta: "மாசி பிறப்பு", en: "Maasi Pirappu" };
      else if (x.tmTa === "மாசி" && pournamiSet.has(x.iso)) fest = { ta: "மாசி மகம்", en: "Masi Magam" };
      else if (x.tmTa === "மாசி" && x.tMid === 29) fest = { ta: "மகா சிவராத்திரி", en: "Maha Shivaratri" };
      else if (x.tmTa === "பங்குனி" && x.td === 1) fest = { ta: "காரடையான் நோன்பு / பங்குனி பிறப்பு", en: "Karadaiyan Nombu" };
      else if (x.tmTa === "பங்குனி" && pournamiSet.has(x.iso)) fest = { ta: "பங்குனி உத்திரம்", en: "Panguni Uthiram" };
      else if (x.tmTa === "சித்திரை" && x.td === 1) {
        hol = { ta: `தமிழ்ப் புத்தாண்டு (${currSam[0]})`, en: "Tamil New Year", is_public: true };
        fest = { ta: `தமிழ்ப் புத்தாண்டு (${currSam[0]})`, en: "Tamil Puthandu" };
      } else if (x.tmTa === "சித்திரை" && x.tSr === 9) fest = { ta: "ஸ்ரீ ராம நவமி", en: "Sri Rama Navami" };
      else if (x.tmTa === "சித்திரை" && pournamiSet.has(x.iso)) fest = { ta: "சித்ரா பௌர்ணமி", en: "Chitra Pournami" };
      else if (x.tmTa === "சித்திரை" && x.tSr === 3) fest = { ta: "அட்சய திருதியை", en: "Akshaya Tritiya" };
      else if (x.tmTa === "வைகாசி" && pournamiSet.has(x.iso)) fest = { ta: "வைகாசி விசாகம்", en: "Vaikasi Visakam" };
      else if (x.tmTa === "ஆனி" && x.nSr === 12 && x.tSr <= 15) fest = { ta: "ஆனி திருமஞ்சனம்", en: "Aani Thirumanjanam" };
      else if (x.tmTa === "ஆடி" && x.td === 1) fest = { ta: "ஆடிப் பிறப்பு / தட்சிணாயணம்", en: "Aadi Pirappu" };
      else if (x.tmTa === "ஆடி" && x.td === 18) fest = { ta: "ஆடிப் பெருக்கு (18ம் பெருக்கு)", en: "Aadi Perukku" };
      else if (x.tmTa === "ஆடி" && x.nSr === 3) fest = { ta: "ஆடி கிருத்திகை", en: "Aadi Krithigai" };
      else if (x.tmTa === "ஆடி" && amavasaiSet.has(x.iso)) fest = { ta: "ஆடி அமாவாசை", en: "Aadi Amavasai" };
      else if (x.tmTa === "ஆடி" && x.nSr === 11 && x.tSr <= 15) fest = { ta: "ஆடிப் பூரம்", en: "Aadi Pooram" };
      else if (x.tmTa === "ஆவணி" && pournamiSet.has(x.iso)) fest = { ta: "ஆவணி அவிட்டம்", en: "Avani Avittam" };
      else if (x.tmTa === "ஆவணி" && x.tSr === 23) {
        hol = { ta: "கிருஷ்ண ஜெயந்தி", en: "Krishna Jayanthi", is_public: true };
        fest = { ta: "கிருஷ்ண ஜெயந்தி / கோகுலாஷ்டமி", en: "Krishna Jayanthi" };
      } else if (x.tmTa === "ஆவணி" && x.tSr === 4) {
        hol = { ta: "விநாயகர் சதுர்த்தி", en: "Vinayagar Chathurthi", is_public: true };
        fest = { ta: "விநாயகர் சதுர்த்தி", en: "Vinayagar Chathurthi" };
      } else if (x.tmTa === "புரட்டாசி" && amavasaiSet.has(x.iso)) fest = { ta: "மகாளய அமாவாசை", en: "Mahalaya Amavasai" };
      else if (x.tmTa === "புரட்டாசி" && x.sunWkday === 6 && !fest) {
        const satNum = Math.floor((x.td - 1) / 7) + 1;
        fest = { ta: `புரட்டாசி ${satNum}ம் சனி`, en: `Purattasi Sat ${satNum}` };
      } else if ((x.tmTa === "புரட்டாசி" || x.tmTa === "ஐப்பசி") && x.tSr === 9 && x.td >= 18) {
        hol = { ta: "ஆயுத பூஜை", en: "Ayudha Pooja", is_public: true };
        fest = { ta: "சரஸ்வதி / ஆயுத பூஜை", en: "Ayudha Pooja" };
      } else if ((x.tmTa === "புரட்டாசி" || x.tmTa === "ஐப்பசி") && x.tSr === 10 && (x.td >= 19 || x.tmTa === "ஐப்பசி")) {
        hol = { ta: "விஜயதசமி", en: "Vijayadasami", is_public: true };
        fest = { ta: "விஜயதசமி", en: "Vijayadasami" };
      } else if (x.tmTa === "ஐப்பசி" && x.tSr === 29) {
        hol = { ta: "தீபாவளி", en: "Deepavali", is_public: true };
        fest = { ta: "தீபாவளி", en: "Deepavali" };
      } else if (x.tmTa === "ஐப்பசி" && x.tSr === 6) fest = { ta: "சூரசம்ஹாரம் (கந்த சஷ்டி)", en: "Soorasamharam" };
      else if (x.tmTa === "கார்த்திகை" && (x.nSr === 3 || x.nSs === 3) && [13, 14, 15].includes(x.tSr)) fest = { ta: "திருக்கார்த்திகை தீபம்", en: "Karthigai Deepam" };
      else if (x.tmTa === "மார்கழி" && amavasaiSet.has(x.iso)) fest = { ta: "அனுமத் ஜெயந்தி / மார்கழி அமாவாசை", en: "Hanumath Jayanthi" };

      daysByMonth[x.m].push({
        date: x.iso,
        day: x.d,
        month: x.m,
        sun_wkday: x.sunWkday,
        tamil_month: x.tmTa,
        tamil_month_en: x.tmEn,
        tamil_day: x.td,
        sunrise: fmtLocalTime(x.sr, tzMs),
        sunset: fmtLocalTime(x.ss, tzMs),
        tithi_num: x.tSr,
        tithi_ta: TITHIS_TA[x.tSr],
        tithi_span: x.tithiSpan,
        paksham: x.tSr <= 15 ? "வ" : "தே",
        nak_num: x.nSr,
        nak_ta: NAKS_TA[x.nSr],
        yogam_ta: x.yTa,
        yogam_code: x.yCd,
        rasi_ta: RASIS_TA[x.rSr],
        chandrashtamam: RASIS_TA[chandRasiIdx],
        virathams,
        is_ashtami: x.tSr === 8 || x.tSr === 23,
        is_navami: x.tSr === 9 || x.tSr === 24,
        is_kari: isKari,
        vaastu_time: vaastuTime,
        muhurtham,
        holiday: hol,
        festival: fest
      });
    }

    const chithMonth = chithiraiStart.getUTCMonth() + 1;
    const chithDay = chithiraiStart.getUTCDate();
    const monthsMeta = {};
    for (let mm = 1; mm <= 12; mm++) {
      const recs = daysByMonth[mm];
      const firstR = recs[0], lastR = recs[recs.length - 1];
      const tmSpan = `${firstR.tamil_month} ${firstR.tamil_day} – ${lastR.tamil_month} ${lastR.tamil_day}`;
      const tmSpanEn = `${firstR.tamil_month_en} ${firstR.tamil_day} – ${lastR.tamil_month_en} ${lastR.tamil_day}`;
      let tyear;
      if (mm < chithMonth) tyear = `${prevSam[0]} வருடம் (${prevSam[1]})`;
      else if (mm === chithMonth) tyear = `${prevSam[0]} / ${currSam[0]} வருடம் (Apr ${String(chithDay).padStart(2, "0")} முதல்)`;
      else tyear = `${currSam[0]} வருடம் (${currSam[1]})`;

      const tvyear = mm === 1 ? `திருவள்ளுவர் ஆண்டு ${year + 30}–${year + 31}` : `திருவள்ளுவர் ஆண்டு ${year + 31}`;
      monthsMeta[String(mm)] = {
        year,
        month_num: mm,
        en_name: EN_MONTHS[mm],
        ta_name: TA_MONTHS[mm],
        tamil_span: tmSpan,
        tamil_span_en: tmSpanEn,
        tamil_year: tyear,
        thiruvalluvar_year: tvyear,
        ruthu: RUTHU_BY_MONTH[mm],
        sun_samples: [
          `1: ${recs[0].sunrise} / ${recs[0].sunset}`,
          `15: ${recs[14].sunrise} / ${recs[14].sunset}`,
          `${recs.length}: ${recs[recs.length - 1].sunrise} / ${recs[recs.length - 1].sunset}`
        ],
        eclipses: eclipsesByMonth[mm] || [],
        days: recs
      };
    }

    MEM_CACHE[cacheKey] = monthsMeta;
    try {
      if (global.localStorage) global.localStorage.setItem(lsKey, JSON.stringify(monthsMeta));
    } catch (_) {}
    return monthsMeta;
  }

  global.AKVP_Panchangam = { computeYearPanchangam };
})(typeof window !== "undefined" ? window : globalThis);
