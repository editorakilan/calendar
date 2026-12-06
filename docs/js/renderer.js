(function (global) {
  "use strict";

  const THEMES = {
    maroon_gold: {
      primary: "#7C131D", primary_dark: "#5B0A12", primary_mid: "#9E1B24",
      accent: "#C88A1E", accent_bright: "#D99B26",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FFFDF8 0%, #FBF0D6 58%, #EED5A3 100%)",
      border: "#D97706"
    },
    navy_gold: {
      primary: "#1E3A8A", primary_dark: "#0F172A", primary_mid: "#1D4ED8",
      accent: "#CA8A04", accent_bright: "#EAB308",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #F8FAFC 0%, #E0E7FF 58%, #C7D2FE 100%)",
      border: "#1E40AF"
    },
    emerald_gold: {
      primary: "#065F46", primary_dark: "#022C22", primary_mid: "#047857",
      accent: "#D97706", accent_bright: "#F59E0B",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #ECFDF5 0%, #D1FAE5 58%, #A7F3D0 100%)",
      border: "#059669"
    },
    plum_rosegold: {
      primary: "#701A75", primary_dark: "#4A044E", primary_mid: "#A21CAF",
      accent: "#BE185D", accent_bright: "#F472B6",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FDF2F8 0%, #FCE7F3 58%, #FBCFE8 100%)",
      border: "#BE185D"
    },
    classic_crimson: {
      primary: "#991B1B", primary_dark: "#450A0A", primary_mid: "#DC2626",
      accent: "#B45309", accent_bright: "#F59E0B",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FFFBEB 0%, #FEF3C7 58%, #FDE68A 100%)",
      border: "#B45309"
    },
    royal_saffron: {
      primary: "#9A3412", primary_dark: "#431407", primary_mid: "#EA580C",
      accent: "#D97706", accent_bright: "#FBBF24",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FFF7ED 0%, #FFEDD5 58%, #FED7AA 100%)",
      border: "#C2410C"
    },
    peacock_teal: {
      primary: "#0F766E", primary_dark: "#042F2E", primary_mid: "#0D9488",
      accent: "#D97706", accent_bright: "#F59E0B",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #F0FDFA 0%, #CCFBF1 58%, #99F6E4 100%)",
      border: "#0F766E"
    },
    indigo_silver: {
      primary: "#312E81", primary_dark: "#1E1B4B", primary_mid: "#4338CA",
      accent: "#64748B", accent_bright: "#CBD5E1",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #EEF2FF 0%, #E0E7FF 58%, #C7D2FE 100%)",
      border: "#3730A3"
    },
    temple_bronze: {
      primary: "#78350F", primary_dark: "#451A03", primary_mid: "#92400E",
      accent: "#B45309", accent_bright: "#F59E0B",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FFFBEB 0%, #FDE68A 58%, #FCD34D 100%)",
      border: "#92400E"
    },
    rose_copper: {
      primary: "#9D174D", primary_dark: "#500724", primary_mid: "#BE185D",
      accent: "#C2410C", accent_bright: "#FB923C",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #FFF1F2 0%, #FFE4E6 58%, #FECDD3 100%)",
      border: "#BE123C"
    },
    slate_platinum: {
      primary: "#1E293B", primary_dark: "#0F172A", primary_mid: "#334155",
      accent: "#0284C7", accent_bright: "#38BDF8",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #F8FAFC 0%, #F1F5F9 58%, #E2E8F0 100%)",
      border: "#334155"
    },
    forest_olive: {
      primary: "#365314", primary_dark: "#1A2E05", primary_mid: "#4D7C0F",
      accent: "#CA8A04", accent_bright: "#FACC15",
      banner_bg: "radial-gradient(ellipse at 65% 45%, #F7FEE7 0%, #ECFCCB 58%, #D9F99D 100%)",
      border: "#3F6212"
    }
  };

  const PAPER_SIZES = {
    "21x30.5cm":       ["21.0cm",  "30.5cm",  "0.40cm", "20.18cm", "29.66cm"],
    mini_desktop_4x6:  ["10.2cm",  "15.2cm",  "0.25cm", "9.68cm",  "14.68cm"],
    desktop_6x6:       ["15.2cm",  "15.2cm",  "0.30cm", "14.58cm", "14.58cm"],
    desktop_6x8:       ["15.2cm",  "20.3cm",  "0.35cm", "14.48cm", "19.58cm"],
    landscape_desk:    ["25.4cm",  "11.4cm",  "0.28cm", "24.82cm", "10.82cm"],
    landscape_wall:    ["29.2cm",  "21.0cm",  "0.40cm", "28.38cm", "20.18cm"],
    magnet_8x575:      ["20.3cm",  "14.6cm",  "0.30cm", "19.68cm", "13.98cm"],
    poster_12x18in:    ["30.5cm",  "45.7cm",  "0.50cm", "29.48cm", "44.68cm"],
    a4_portrait:       ["21.0cm",  "29.7cm",  "0.40cm", "20.18cm", "28.86cm"],
    a4_landscape:      ["29.7cm",  "21.0cm",  "0.40cm", "28.88cm", "20.16cm"],
    letter_portrait:   ["21.59cm", "27.94cm", "0.40cm", "20.75cm", "27.10cm"],
    legal_portrait:    ["21.59cm", "35.56cm", "0.40cm", "20.75cm", "34.72cm"],
    a3_portrait:       ["29.7cm",  "42.0cm",  "0.50cm", "28.66cm", "40.96cm"],
    poster_20x30in:    ["50.8cm",  "76.2cm",  "0.60cm", "49.50cm", "74.90cm"],
    square_30cm:       ["30.0cm",  "30.0cm",  "0.45cm", "29.06cm", "29.06cm"]
  };

  const INDIC_FALLBACK = "'Nirmala UI', 'Noto Sans Tamil', 'Noto Sans Devanagari', 'Noto Sans Telugu', 'Noto Sans Kannada', 'Noto Sans Malayalam', 'Noto Sans Bengali', 'Noto Sans Gujarati', 'Noto Sans Gurmukhi', 'Noto Sans Oriya', 'Mangal', 'Latha', 'Tunga', 'Segoe UI', system-ui, sans-serif";

  const FONT_CSS_MAP = {
    Castellar: `'Castellar', Georgia, 'Times New Roman', ${INDIC_FALLBACK}`,
    "Felix Titling": `'Felix Titling', Georgia, 'Times New Roman', ${INDIC_FALLBACK}`,
    Copperplate: `'Copperplate Gothic Bold', 'Copperplate', Georgia, ${INDIC_FALLBACK}`,
    Garamond: `'Garamond', Georgia, ${INDIC_FALLBACK}`,
    Georgia: `Georgia, 'Times New Roman', ${INDIC_FALLBACK}`,
    "Times New Roman": `'Times New Roman', Georgia, ${INDIC_FALLBACK}`,
    "Lucida Calligraphy": `'Lucida Calligraphy', cursive, Georgia, ${INDIC_FALLBACK}`,
    "Nirmala UI": `'Nirmala UI', 'Latha', 'Mangal', 'Tunga', ${INDIC_FALLBACK}`,
    "Universal Global & Indian Sans": INDIC_FALLBACK,
    "Universal Global & Indian Serif": `'Nirmala UI', 'Noto Serif Tamil', 'Noto Serif Devanagari', 'Noto Serif Telugu', 'Noto Serif Kannada', 'Noto Serif Malayalam', 'Noto Serif Bengali', 'Noto Serif Gujarati', 'Latha', Georgia, 'Times New Roman', serif`
  };

  const WEEKDAYS = [
    ["ஞாயிறு", "SUN"], ["திங்கள்", "MON"], ["செவ்வாய்", "TUE"],
    ["புதன்", "WED"], ["வியாழன்", "THU"], ["வெள்ளி", "FRI"], ["சனி", "SAT"]
  ];

  const WEEKDAY_TIMINGS = [
    ["ஞாயிறு", "7:45–8:45A • 3:15–4:15P", "4:30–6:00 PM", "12:00–1:30", "3:00–4:30", "மேற்கு • வெல்லம்"],
    ["திங்கள்", "6:15–7:15A • 4:45–5:45P", "7:30–9:00 AM", "10:30–12:00", "1:30–3:00", "கிழக்கு • தயிர்"],
    ["செவ்வாய்", "7:45–8:45A • 4:45–5:45P", "3:00–4:30 PM", "9:00–10:30", "12:00–1:30", "வடக்கு • பால்"],
    ["புதன்", "9:15–10:15A • 4:45–5:45P", "12:00–1:30 PM", "7:30–9:00", "10:30–12:00", "வடக்கு • பால்"],
    ["வியாழன்", "10:45–11:45A • 4:45–5:45P", "1:30–3:00 PM", "6:00–7:30", "9:00–10:30", "தெற்கு • தயிர்"],
    ["வெள்ளி", "9:15–10:15A • 4:45–5:45P", "10:30–12:00 PM", "3:00–4:30", "7:30–9:00", "மேற்கு • வெல்லம்"],
    ["சனி", "7:45–8:45A • 4:45–5:45P", "9:00–10:30 AM", "1:30–3:00", "6:00–7:30", "கிழக்கு • எள்"]
  ];

  const CELL_FEST_SHORT = {
    "ஆங்கிலப் புத்தாண்டு": "ஆங்கிலப் புத்தாண்டு",
    "ஸ்ரீஹனுமன் ஜெயந்தி": "ஸ்ரீஹனுமன் ஜெயந்தி",
    "போகிப் பண்டிகை": "போகிப் பண்டிகை",
    "தைப் பொங்கல்": "தைப் பொங்கல்",
    "மாட்டுப் பொங்கல் / திருவள்ளுவர் தினம்": "மாட்டுப் பொங்கல்",
    "காணும் பொங்கல் / உழவர் திருநாள்": "காணும் பொங்கல்",
    "ரத சப்தமி": "ரத சப்தமி",
    "மாசி பிறப்பு": "மாசி பிறப்பு",
    "மாசி மகம்": "மாசி மகம்",
    "காரடையான் நோன்பு / பங்குனி பிறப்பு": "காரடையான் நோன்பு",
    "தெலுங்கு வருடப்பிறப்பு (யுகாதி)": "யுகாதி",
    "சித்திரை கனி / மகாவீர் ஜெயந்தி": "மகாவீர் ஜெயந்தி",
    "சரஸ்வதி / ஆயுத பூஜை": "ஆயுத பூஜை",
    "கிருஷ்ண ஜெயந்தி / கோகுலாஷ்டமி": "கிருஷ்ண ஜெயந்தி",
    "ஆடிப் பெருக்கு (18ம் பெருக்கு)": "ஆடிப் பெருக்கு",
    "ஆடிப் பிறப்பு / தட்சிணாயணம்": "ஆடிப் பிறப்பு",
    "அனுமத் ஜெயந்தி / மார்கழி அமாவாசை": "அனுமத் ஜெயந்தி",
    "வங்கி கணக்கு முடிவு": "வங்கி விடுமுறை"
  };

  function esc(str) {
    return String(str == null ? "" : str).replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"
    }[c]));
  }

  function resolveMemPicSrc(photoId, assetsStore) {
    if (!photoId) return "";
    const list = (assetsStore && assetsStore.memoryPics) || [];
    const found = list.find((p) => p.id === photoId);
    return found ? found.dataUrl : "";
  }

  function memoryIcon(mem, size, assetsStore) {
    const I = global.AKVP_Icons;
    const src = resolveMemPicSrc(mem.photo_id, assetsStore);
    if (src) {
      return `<img class="mem-photo-ico" src="${src}" alt="" style="width:${size}px;height:${size}px;">`;
    }
    return I.getMemorySvg(mem.icon_id, mem.category || "birthday", size);
  }

  function fmtDayList(recs, pred) {
    const items = recs.filter(pred).map((r) => String(r.day));
    return items.length ? items.join(", ") : "இல்லை";
  }

  function resolveBannerSrc(monthNum, settings, assetsStore) {
    const mode = settings.banner_mode || "color_sketch";
    if (mode === "none") return "";
    const assign = settings.banner_assignments || {};
    const chosen = assign[String(monthNum)] || assign.all;
    if (!chosen) return "";

    const customOverrides = (assetsStore && assetsStore.bannerOverrides) || {};
    if (customOverrides[chosen] && (customOverrides[chosen][mode] || customOverrides[chosen].original)) {
      return customOverrides[chosen][mode] || customOverrides[chosen].original;
    }

    const customBanners = (assetsStore && assetsStore.customBanners) || [];
    const found = customBanners.find((b) => b.id === chosen);
    if (found && found.variants) {
      if (mode === "original") {
        return found.variants.original || found.originalDataUrl || found.variants.color_sketch || "";
      }
      return found.variants[mode] || found.variants.original || found.variants.color_sketch || "";
    }
    return "";
  }

  function singleLogoInner(logoId, assetsStore) {
    const I = global.AKVP_Icons;
    if (!logoId || logoId === "none") return "";
    if (logoId === "gopuram") return I.SVG_GOPURAM(28);
    const logos = (assetsStore && assetsStore.customLogos) || [];
    const found = logos.find((l) => l.id === logoId);
    if (found) return `<img class="placed-logo-img" src="${found.dataUrl}" alt="Logo" draggable="false">`;
    return I.SVG_GOPURAM(28);
  }

  function resolvePlacedLogosHtml(settings, assetsStore) {
    let placed = settings.placed_logos;
    if (!Array.isArray(placed)) {
      const lid = settings.logo_id || "gopuram";
      placed = (lid && lid !== "none") ? [{ id: "pl_1", logo_id: lid, size_cm: 0.90, x: 6, y: 50 }] : [];
    }
    return placed.map((item, idx) => {
      const inner = singleLogoInner(item.logo_id, assetsStore);
      if (!inner) return "";
      const sz = parseFloat(item.size_cm != null ? item.size_cm : 0.90);
      const lx = parseFloat(item.x != null ? item.x : 8);
      const ly = parseFloat(item.y != null ? item.y : 50);
      const shp = item.shape || (item.logo_id === "gopuram" ? "badge" : "none");
      const cls = `banner-placed-logo logo-shape-${esc(shp)} hand-drag-logo`;
      return `<div class="${cls}" data-logo-idx="${idx}" title="Drag to move logo" style="left:${lx}%;top:${ly}%;width:${sz}cm;height:${sz}cm;">${inner}</div>`;
    }).join("");
  }

  function resolveExtraTextsHtml(settings) {
    const extras = settings.custom_banner_texts || [];
    return extras.map((t, idx) => {
      const txt = (t.text || "").trim();
      if (!txt) return "";
      const pt = parseFloat(t.font_pt || 10);
      const col = t.color || "#5B0A12";
      const fw = t.bold !== false ? "800" : "500";
      const fs = t.italic ? "italic" : "normal";
      const al = t.align || "center";
      const tx = parseFloat(t.x != null ? t.x : 50);
      const ty = parseFloat(t.y != null ? t.y : 88);
      return `<div class="banner-extra-text hand-drag-extra" data-txt-idx="${idx}" title="Drag to move text" style="left:${tx}%;top:${ty}%;font-size:${pt}pt;color:${esc(col)};font-weight:${fw};font-style:${fs};text-align:${esc(al)};">${esc(txt)}</div>`;
    }).join("");
  }

  function buildAlmanacPanel(mData, monthMemories, assetsStore) {
    const I = global.AKVP_Icons;
    const recs = mData.days;

    const holItems = [];
    for (const r of recs) {
      if (r.holiday) {
        const h = r.holiday;
        const tag = !h.is_public ? " (வங்கி)" : "";
        holItems.push(`<li class='sb-li'>${I.getEventIcon(h.ta, 9)}<span><b>${String(r.day).padStart(2, "0")}</b> (${r.tamil_month} ${r.tamil_day}): ${esc(h.ta)}${tag}</span></li>`);
      }
    }

    const festItems = [];
    for (const r of recs) {
      if (r.festival) {
        const f = r.festival;
        festItems.push(`<li class='sb-li'>${I.getEventIcon(f.ta, 9)}<span><b>${String(r.day).padStart(2, "0")}</b> (${r.tamil_month} ${r.tamil_day}): ${esc(f.ta)}</span></li>`);
      }
    }

    const memItems = monthMemories.map((mem) => {
      const ico = memoryIcon(mem, 11, assetsStore);
      return `<li class='sb-li'>${ico}<span><b>${String(parseInt(mem.day, 10)).padStart(2, "0")}</b>: ${esc(mem.title)}</span></li>`;
    });

    const virRows = [
      ["அமாவாசை", I.SVG_AMAVASAI(11), fmtDayList(recs, (r) => r.virathams.includes("அமாவாசை"))],
      ["பௌர்ணமி", I.SVG_POURNAMI(11), fmtDayList(recs, (r) => r.virathams.includes("பௌர்ணமி"))],
      ["சந்திர தரிசனம்", I.SVG_CHANDRA_DARISANAM(10), fmtDayList(recs, (r) => r.virathams.includes("சந்திர தரிசனம்"))],
      ["ஏகாதசி", I.SVG_NAMAM(8), fmtDayList(recs, (r) => r.virathams.includes("ஏகாதசி"))],
      ["பிரதோஷம்", I.SVG_TRISHUL(8), recs.flatMap((r) => r.virathams.filter((v) => v.includes("பிரதோஷம்")).map((v) =>
        `${r.day}${v.includes("சனிப்") ? "(சனி)" : (v.includes("சோமப்") ? "(சோ)" : "")}`
      )).join(", ") || "இல்லை"],
      ["ச.சதுர்த்தி", I.SVG_GANESHA(8), fmtDayList(recs, (r) => r.virathams.includes("ச.சதுர்த்தி"))],
      ["சதுர்த்தி", I.SVG_GANESHA(8), fmtDayList(recs, (r) => r.virathams.includes("சதுர்த்தி"))],
      ["சஷ்டி", I.SVG_VEL(8), fmtDayList(recs, (r) => r.virathams.includes("சஷ்டி"))],
      ["கார்த்திகை", I.SVG_LAMP(8), fmtDayList(recs, (r) => r.virathams.includes("கார்த்திகை"))],
      ["சிவராத்திரி", I.SVG_TRISHUL(8), fmtDayList(recs, (r) => r.virathams.some((v) => v.includes("சிவராத்திரி")))],
      ["அஷ்டமி", "", fmtDayList(recs, (r) => r.is_ashtami)],
      ["நவமி", "", fmtDayList(recs, (r) => r.is_navami)]
    ];

    const valMuh = fmtDayList(recs, (r) => r.muhurtham === "V");
    const theiMuh = fmtDayList(recs, (r) => r.muhurtham === "T");
    const kariList = fmtDayList(recs, (r) => r.is_kari);
    const vaastuItems = recs.filter((r) => r.vaastu_time).map((r) => `<b>${String(r.day).padStart(2, "0")}</b> (${r.tamil_month} ${r.tamil_day}): ${r.vaastu_time}`);
    const eclipses = mData.eclipses || [];

    const col1 = [];
    col1.push('<div class="sb-card">');
    col1.push(`<div class="sb-title hol-title">${I.SVG_STAR(9)}<span>அரசினர் விடுமுறை நாட்கள்</span></div>`);
    col1.push(holItems.length ? `<ul class="sb-list">${holItems.join("")}</ul>` : '<div class="sb-empty">இந்த மாதத்தில் அரசு விடுமுறை இல்லை</div>');
    col1.push('</div>');

    col1.push('<div class="sb-card">');
    col1.push(`<div class="sb-title muh-title">${I.SVG_KALASH(9)}<span>சுபமுகூர்த்தம் • கரிநாள் • வாஸ்து</span></div>`);
    col1.push('<table class="vir-table">');
    col1.push(`<tr><td class='vk'><span class='vk-in'>${I.SVG_PANDAL_VALAR(8)}<span>வளர்பிறை</span></span></td><td class='vv muh-v'>${valMuh}</td></tr>`);
    col1.push(`<tr><td class='vk'><span class='vk-in'>${I.SVG_PANDAL_THEI(8)}<span>தேய்பிறை</span></span></td><td class='vv muh-t'>${theiMuh}</td></tr>`);
    col1.push(`<tr><td class='vk'><span class='vk-in'><span class='kari-chip'>கரி</span><span>கரிநாள்</span></span></td><td class='vv kari-v'>${kariList}</td></tr>`);
    const vStr = vaastuItems.length ? vaastuItems.join("<br>") : "இல்லை";
    col1.push(`<tr><td class='vk'><span class='vk-in'>${I.SVG_VAASTU(8)}<span>வாஸ்து நாள்</span></span></td><td class='vv vaastu-v'>${vStr}</td></tr>`);
    col1.push('</table></div>');

    if (eclipses.length) {
      col1.push('<div class="sb-card">');
      col1.push(`<div class="sb-title ecl-title">${I.SVG_ECLIPSE(9)}<span>கிரகண விபரம்</span></div>`);
      col1.push(`<ul class="sb-list">${eclipses.map((e) => `<li class='sb-li'>${I.SVG_ECLIPSE(8)}<span>${esc(e)}</span></li>`).join("")}</ul>`);
      col1.push('</div>');
    }

    const col2 = [];
    if (memItems.length) {
      col2.push('<div class="sb-card">');
      col2.push(`<div class="sb-title mem-title">${I.SVG_CAKE(9)}<span>நினைவுகள் • Family Memories</span></div>`);
      col2.push(`<ul class="sb-list">${memItems.join("")}</ul>`);
      col2.push('</div>');
    }
    col2.push('<div class="sb-card full-h">');
    col2.push(`<div class="sb-title fest-title">${I.SVG_LAMP(9)}<span>பண்டிகைகள் &amp; சிறப்பு நாட்கள்</span></div>`);
    col2.push(festItems.length ? `<ul class="sb-list">${festItems.join("")}</ul>` : '<div class="sb-empty">சிறப்பு பண்டிகைகள் இல்லை</div>');
    col2.push('</div>');

    const col3 = [];
    col3.push('<div class="sb-card full-h">');
    col3.push(`<div class="sb-title vir-title">${I.SVG_TRISHUL(9)}<span>முக்கிய விரத தினங்கள்</span></div>`);
    col3.push('<table class="vir-table">');
    for (const [k, kIco, v] of virRows) {
      const lbl = kIco ? `<span class="vk-in">${kIco}<span>${k}</span></span>` : k;
      col3.push(`<tr><td class='vk'>${lbl}</td><td class='vv'>${v}</td></tr>`);
    }
    col3.push('</table></div>');

    return `<div class="alm-col">${col1.join("")}</div><div class="alm-col">${col2.join("")}</div><div class="alm-col">${col3.join("")}</div>`;
  }

  function renderCell(r, dayMemories, assetsStore) {
    const I = global.AKVP_Icons;
    const classes = ["day-cell"];
    if (r.sun_wkday === 0) classes.push("is-sunday");
    if (r.holiday && r.holiday.is_public) classes.push("is-holiday");
    else if (r.holiday && !r.holiday.is_public) classes.push("is-bank-holiday");
    if (dayMemories.length) classes.push("has-memory");

    const cornerIcons = [];
    if (r.muhurtham === "V") cornerIcons.push(`<span class="c-ico" title="வளர்பிறை சுபமுகூர்த்தம்">${I.SVG_PANDAL_VALAR(11)}</span>`);
    else if (r.muhurtham === "T") cornerIcons.push(`<span class="c-ico" title="தேய்பிறை சுபமுகூர்த்தம்">${I.SVG_PANDAL_THEI(11)}</span>`);
    if (r.vaastu_time) cornerIcons.push(`<span class="c-ico" title="வாஸ்து நாள்">${I.SVG_VAASTU(10)}</span>`);
    if (r.is_kari) cornerIcons.push('<span class="kari-chip">கரி</span>');

    let headline = "", headlineCls = "ev-vir";
    if (r.festival) {
      headline = CELL_FEST_SHORT[r.festival.ta] || r.festival.ta;
      headlineCls = "ev-fest";
    } else if (r.holiday) {
      headline = CELL_FEST_SHORT[r.holiday.ta] || r.holiday.ta;
      headlineCls = "ev-fest";
    } else if (r.virathams.length) {
      headline = r.virathams[0];
    }

    let extraVir = "";
    if ((r.festival || r.holiday) && r.virathams.length) {
      for (const v of r.virathams) {
        if (!headline.includes(v)) { extraVir = v; break; }
      }
    }

    let memHtml = "";
    if (dayMemories.length) {
      memHtml = dayMemories.slice(0, 2).map((mem) =>
        `<div class="mem-pill">${memoryIcon(mem, 9, assetsStore)}<span>${esc(mem.title)}</span></div>`
      ).join("");
    }

    const tithiLines = (r.tithi_span || "").split("\n").filter(Boolean);
    const tithiSpanHtml = tithiLines.map(esc).join("<br>");

    let artItems = I.getCellArtworks(r).slice();
    if (dayMemories.length) {
      const memItems = [];
      const seenPic = new Set();
      const seenIco = new Set();
      for (const mem of dayMemories) {
        const pid = mem.photo_id || "";
        const src = pid ? resolveMemPicSrc(pid, assetsStore) : "";
        if (src && !seenPic.has(pid)) {
          seenPic.add(pid);
          memItems.push(`<img class="cell-art-img cell-mem-portrait" src="${src}" alt="">`);
        } else if (!src) {
          const ik = mem.icon_id || mem.category || "auto";
          if (!seenIco.has(ik)) {
            seenIco.add(ik);
            memItems.push(memoryIcon(mem, 20, assetsStore));
          }
        }
      }
      artItems = memItems.concat(artItems);
    }

    if (r.virathams.includes("அமாவாசை")) artItems.push(`<span class="moon-orb">${I.SVG_AMAVASAI(22).replace('ev-svg', 'cell-art-svg moon-orb-svg')}</span>`);
    else if (r.virathams.includes("பௌர்ணமி")) artItems.push(`<span class="moon-orb">${I.SVG_POURNAMI(22).replace('ev-svg', 'cell-art-svg moon-orb-svg')}</span>`);

    const artCls = "art-box" + (artItems.length === 2 ? " art-multi-2" : (artItems.length === 3 ? " art-multi-3" : (artItems.length >= 4 ? " art-multi-4" : "")));
    const artworkHtml = artItems.join("");

    const yCls = r.yogam_code === "A" ? "y-a" : (r.yogam_code === "M" ? "y-m" : "y-s");
    const yLbl = r.yogam_code === "A" ? "அமி" : (r.yogam_code === "M" ? "மர" : "சித்");
    const pakSym = r.paksham === "வ" ? "▲" : "▼";
    const pakCls = r.paksham === "வ" ? "pak-v" : "pak-t";

    const tdateHtml = (r.tamil_day === 1 || r.day === 1)
      ? `<span class="tdate tdate-first">${r.tamil_month} ${r.tamil_day}</span>`
      : `<span class="tdate">${r.tamil_day}</span>`;

    const vaastuVert = r.vaastu_time ? '<div class="vaastu-vert">வாஸ்து நாள்</div>' : "";
    const dateCls = (r.sun_wkday === 0 || (r.holiday && r.holiday.is_public)) ? "big-date is-red" : "big-date";

    return `
      <td class="${classes.join(" ")}">
        <div class="cell-inner">
          <div class="cell-hdr">
            <div class="tithi-time">${tithiSpanHtml}</div>
            <div class="corner-icons">${cornerIcons.join("")}</div>
          </div>
          <div class="cell-mid-area">
            <div class="vert-tithi"><span class="${pakCls}">${pakSym}</span> ${r.tithi_ta}</div>
            <div class="cell-center">
              <div class="ev-top-wrap">
                ${headline ? `<div class="ev-head ${headlineCls}">${esc(headline)}</div>` : ""}
                ${extraVir ? `<div class="ev-sub">${esc(extraVir)}</div>` : ""}
                ${memHtml}
              </div>
              <div class="center-stage${artworkHtml ? " has-art" : ""}">
                <div class="${dateCls}">${r.day}</div>
                ${artworkHtml ? `<div class="${artCls}">${artworkHtml}</div>` : ""}
              </div>
            </div>
            ${vaastuVert}
          </div>
          <div class="cell-ftr">
            <span class="nak-line">${r.nak_ta} <span class="yog ${yCls}">${yLbl}</span></span>
            ${tdateHtml}
          </div>
        </div>
      </td>`;
  }

  function renderMonthHtml(mData, settings, memories, assetsStore) {
    const I = global.AKVP_Icons;
    const mNum = mData.month_num;
    const year = parseInt(mData.year || settings.year || 2027, 10);
    const recs = mData.days;
    const firstWkday = recs[0].sun_wkday;
    const totalSlots = firstWkday + recs.length;
    const numCols = Math.floor((totalSlots + 6) / 7);
    const grid = Array.from({ length: 7 }, () => Array(numCols).fill(null));
    for (const r of recs) {
      const idx = firstWkday + (r.day - 1);
      grid[idx % 7][Math.floor(idx / 7)] = r;
    }

    const monthMemories = (memories || [])
      .filter((mem) => parseInt(mem.month, 10) === mNum && (!mem.year || parseInt(mem.year, 10) === year))
      .sort((a, b) => parseInt(a.day, 10) - parseInt(b.day, 10));
    const memByDay = {};
    for (const mem of monthMemories) {
      const d = parseInt(mem.day, 10);
      (memByDay[d] = memByDay[d] || []).push(mem);
    }

    const orientation = settings.grid_orientation || "vertical";
    const useEmptyTimings = settings.empty_cell_timings !== false;
    const rowsHtml = [];
    const emptyTimingTd = (wkIdx) => {
      const [wta, nalla, rahu, yama, kuli, soolam] = WEEKDAY_TIMINGS[wkIdx];
      const wEn = WEEKDAYS[wkIdx][1];
      const sunCls = wkIdx === 0 ? " empty-wk-sun" : (wkIdx === 6 ? " empty-wk-sat" : "");
      return `
        <td class="day-cell empty-cell empty-wk-card${sunCls}">
          <div class="ewk-box">
            <div class="ewk-hdr">${wta} <span class="ewk-sub">(${wEn})</span></div>
            <div class="ewk-line"><b>ந.நே:</b> ${nalla}</div>
            <div class="ewk-line"><b>ராகு:</b> ${rahu}</div>
            <div class="ewk-line"><b>எம:</b> ${yama} | <b>குளி:</b> ${kuli}</div>
            <div class="ewk-line ewk-soo"><b>சூலம்:</b> ${soolam}</div>
          </div>
        </td>`;
    };

    let gridCls = numCols === 6 ? "cal-table cols-6" : "cal-table cols-5";
    const placedWeekdays = Array(7).fill(false);
    if (orientation === "horizontal") {
      gridCls = `cal-table grid-horiz rows-${numCols}`;
      const hdrCells = [];
      for (let rowI = 0; rowI < 7; rowI++) {
        const [wTa, wEn] = WEEKDAYS[rowI];
        const hCls = rowI === 0 ? "wk-top-cell wk-top-sun" : (rowI === 6 ? "wk-top-cell wk-top-sat" : "wk-top-cell");
        hdrCells.push(`<th class="${hCls}"><span class="wk-top-en">${wEn}</span> <span class="wk-top-ta">${wTa}</span></th>`);
      }
      rowsHtml.push(`<tr class="wk-top-row">${hdrCells.join("")}</tr>`);
      for (let colI = 0; colI < numCols; colI++) {
        const tds = [];
        for (let rowI = 0; rowI < 7; rowI++) {
          const c = grid[rowI][colI];
          if (!c) {
            if (useEmptyTimings && !placedWeekdays[rowI]) {
              placedWeekdays[rowI] = true;
              tds.push(emptyTimingTd(rowI));
            } else {
              tds.push('<td class="day-cell empty-cell"></td>');
            }
          } else {
            tds.push(renderCell(c, memByDay[c.day] || [], assetsStore));
          }
        }
        rowsHtml.push(`<tr class="week-row">${tds.join("")}</tr>`);
      }
    } else {
      for (let rowI = 0; rowI < 7; rowI++) {
        const [wTa, wEn] = WEEKDAYS[rowI];
        const wCls = rowI === 0 ? "wk-cell wk-sun" : (rowI === 6 ? "wk-cell wk-sat" : "wk-cell");
        const tds = [`<th class="${wCls}"><div class="wk-en">${wEn}</div><div class="wk-ta">${wTa}</div></th>`];
        for (let colI = 0; colI < numCols; colI++) {
          const c = grid[rowI][colI];
          if (!c) {
            if (useEmptyTimings && !placedWeekdays[rowI]) {
              placedWeekdays[rowI] = true;
              tds.push(emptyTimingTd(rowI));
            } else {
              tds.push('<td class="day-cell empty-cell"></td>');
            }
          } else {
            tds.push(renderCell(c, memByDay[c.day] || [], assetsStore));
          }
        }
        rowsHtml.push(`<tr>${tds.join("")}</tr>`);
      }
    }

    const bottomWkIdxs = useEmptyTimings
      ? WEEKDAY_TIMINGS.map((_, idx) => idx).filter((idx) => !placedWeekdays[idx])
      : WEEKDAY_TIMINGS.map((_, idx) => idx);
    const sunStr = mData.sun_samples.join(" • ");
    const timingColsArr = bottomWkIdxs.map((i) => {
      const [wta, nalla, rahu, yama, kuli, soolam] = WEEKDAY_TIMINGS[i];
      const cls = i === 0 ? "tcol tcol-sun" : "tcol";
      return `<div class="${cls}">
        <div class="tc-day">${wta}</div>
        <div class="tc-line"><span class="tc-lbl">ந.நே:</span> ${nalla}</div>
        <div class="tc-line"><span class="tc-lbl">ராகு:</span> ${rahu}</div>
        <div class="tc-line"><span class="tc-lbl">எம:</span> ${yama} | <span class="tc-lbl">குளி:</span> ${kuli}</div>
        <div class="tc-line tc-soo"><span class="tc-lbl">சூலம்:</span> ${soolam}</div>
      </div>`;
    });
    const showBottomTimings = timingColsArr.length > 0;
    const timingCols = timingColsArr.join("");

    const calName = (settings.calendar_name || "AKVP").trim() || "AKVP";
    const calSub = (settings.calendar_subtitle || "தமிழ் மாத காலண்டர்  •  TAMIL MONTHLY WALL CALENDAR").trim();
    const tamilSubCustom = (settings.tamil_sub_custom || "").trim();
    const heroSubLine = tamilSubCustom ? esc(tamilSubCustom) : `${mData.tamil_year} &nbsp;•&nbsp; ${mData.thiruvalluvar_year}`;
    const locName = ((settings.location && settings.location.name) || "சென்னை").trim() || "சென்னை";
    const isLatinTitle = /^[\x00-\x7F]+$/.test(calName);
    const titleLs = isLatinTitle ? "2.5px" : "0px";
    const bannerSrc = resolveBannerSrc(mNum, settings, assetsStore);
    const placedLogosHtml = resolvePlacedLogosHtml(settings, assetsStore);
    const extraTextsHtml = resolveExtraTextsHtml(settings);
    const textAlign = settings.banner_text_align || "center";
    const tOffX = parseFloat(settings.banner_text_x != null ? settings.banner_text_x : 0);
    const tOffY = parseFloat(settings.banner_text_y != null ? settings.banner_text_y : 0);
    const tColor = (settings.title_color || "").trim();
    const subColor = (settings.sub_color || "").trim();
    const titleColStyle = tColor ? `color:${esc(tColor)};-webkit-text-fill-color:${esc(tColor)};background:none;` : "";
    const subColStyle = subColor ? `color:${esc(subColor)};` : "";
    const titleFx = settings.title_style_fx || "gradient";
    const titleCls = `akvp-title title-fx-${esc(titleFx)}`;

    const ps = PAPER_SIZES[settings.paper_size] || PAPER_SIZES["21x30.5cm"];
    const iwCm = parseFloat(ps[3]), ihCm = parseFloat(ps[4]);
    const pageCls = iwCm > ihCm * 1.08 ? "month-page is-landscape" : "month-page";

    let portraitHtml = "";
    if (bannerSrc) {
      const frameCls = settings.banner_frame || "matted";
      const adj = (settings.banner_adjustments || {})[String(mNum)] || {};
      const posX = parseFloat(adj.pos_x != null ? adj.pos_x : 50);
      const posY = parseFloat(adj.pos_y != null ? adj.pos_y : 30);
      const zoom = parseFloat(adj.zoom != null ? adj.zoom : 1.0);
      const imgStyle = `object-position: ${posX}% ${posY}%; transform: scale(${zoom}); transform-origin: ${posX}% ${posY}%;`;
      portraitHtml = `
        <div class="hero-right">
          <div class="hero-portrait-wrap frame-${esc(frameCls)} hand-draggable" data-month="${mNum}" title="Drag with Hand Tool to adjust picture position">
            <img class="hero-portrait" src="${bannerSrc}" alt="Banner ${mNum}" style="${imgStyle}" draggable="false">
            <div class="pic-hand-hint no-print">✥ Drag to move</div>
          </div>
        </div>`;
    }

    return `
    <section class="${pageCls}" data-month="${mNum}">
      <div class="month-scaler">
        <header class="wall-top-banner">
          <div class="banner-hero">
            ${placedLogosHtml}
            <div class="hero-left hero-align-${esc(textAlign)} hand-drag-block" style="transform:translate(${tOffX}%, ${tOffY}%);" title="Drag to move title block">
              <div class="akvp-header-row">
                <div class="akvp-ornament">
                  <span class="orn-line"></span>
                  <span class="${titleCls}" style="letter-spacing:${titleLs};${titleColStyle}">${esc(calName)}</span>
                  <span class="orn-line"></span>
                </div>
                ${settings.show_year_badge !== false ? `<div class="brand-year-badge">${year}</div>` : ""}
              </div>
              ${calSub ? `<div class="brand-en" style="${subColStyle}">${esc(calSub)}</div>` : ""}
              <div class="hero-tamil-sub" style="${subColStyle}">
                ${heroSubLine}
              </div>
            </div>
            ${extraTextsHtml}
            ${portraitHtml}
          </div>
          <div class="month-meta-bar">
            <div class="mm-left">
              <span class="mm-en">${mData.en_name}</span>
              <span class="mm-dot">•</span>
              <span class="mm-ta">${mData.ta_name} ${year}</span>
            </div>
            <div class="mm-center">
              <div class="mm-tspan">${mData.tamil_span} <span class="mm-tspan-en">(${mData.tamil_span_en})</span></div>
              <div class="mm-ruthu">${mData.ruthu}</div>
            </div>
            <div class="mm-right">
              <div class="mm-sun-title">${I.SVG_SUN(9)}<span>சூரிய உதயம் / அஸ்தமனம் (${esc(locName)})</span></div>
              <div class="mm-sun-val">${sunStr}</div>
            </div>
          </div>
        </header>
        <div class="cal-main-body">
          <div class="grid-section">
            <table class="${gridCls}">
              <tbody>${rowsHtml.join("")}</tbody>
            </table>
          </div>
          <section class="almanac-section">
            ${buildAlmanacPanel(mData, monthMemories, assetsStore)}
          </section>
        </div>
        <footer class="bottom-strip">
          ${showBottomTimings ? `<div class="timings-row" style="grid-template-columns:repeat(${timingColsArr.length},1fr);">${timingCols}</div>` : ""}
          <div class="legend-bar${showBottomTimings ? "" : " no-top-timings"}">
            <span><b>குறியீடுகள்:</b></span>
            <span class="lg-item">${I.SVG_AMAVASAI(11)} அமாவாசை</span>
            <span class="lg-item">${I.SVG_POURNAMI(11)} பௌர்ணமி</span>
            <span class="lg-item">${I.SVG_CHANDRA_DARISANAM(10)} சந்திர தரிசனம்</span>
            <span class="lg-item">${I.SVG_PANDAL_VALAR(10)} வளர்பிறை முகூர்த்தம்</span>
            <span class="lg-item">${I.SVG_PANDAL_THEI(10)} தேய்பிறை முகூர்த்தம்</span>
            <span class="lg-item">${I.SVG_VAASTU(8)} வாஸ்து நாள்</span>
            <span class="lg-item"><span class="kari-chip">கரி</span> கரிநாள்</span>
            <span class="lg-item">${I.SVG_CAKE(8)} பிறந்தநாள் / நினைவு</span>
            <span><b class="pak-v">▲</b> வளர்பிறை / <b class="pak-t">▼</b> தேய்பிறை</span>
            <span><b>அமி/சித்/மர:</b> அமிர்த/சித்த/மரண யோகம் (திருக்கணித பஞ்சாங்கம்)</span>
          </div>
        </footer>
      </div>
    </section>`;
  }

  function buildCalendarCss(settings, assetsStore) {
    const th = THEMES[settings.theme] || THEMES.maroon_gold;
    const [pw, ph, pm, innerW, innerH] = PAPER_SIZES[settings.paper_size] || PAPER_SIZES["21x30.5cm"];
    const tfVal = settings.title_font || "Castellar";
    let titleFont = FONT_CSS_MAP[tfVal] || FONT_CSS_MAP.Castellar;
    let customFontCss = "";
    if (tfVal.startsWith("custom:")) {
      const fid = tfVal.slice(7);
      const cf = ((assetsStore && assetsStore.customFonts) || []).find((f) => f.id === fid);
      if (cf && cf.dataUrl) {
        customFontCss = `@font-face { font-family: 'AKVP_UserFont'; src: url('${cf.dataUrl}'); }\n`;
        titleFont = "'AKVP_UserFont', 'Nirmala UI', 'Latha', 'Noto Sans Tamil', serif";
      }
    }
    const titlePt = parseFloat(settings.title_font_pt || 31);
    const titleWeight = settings.title_bold !== false ? "900" : "500";
    const titleStyle = settings.title_italic ? "italic" : "normal";
    const titleDecor = settings.title_underline ? "underline" : "none";
    const bannerH = parseFloat(settings.banner_height_cm || 3.7);
    const bannerPicW = parseFloat(settings.banner_pic_width_cm || 4.15);
    const bannerPicH = parseFloat(settings.banner_pic_height_cm || Math.max(1.2, bannerH - 0.28).toFixed(2));
    const picFramePx = parseInt(settings.pic_frame_px != null ? settings.pic_frame_px : 2, 10);
    const picRadiusPx = parseInt(settings.pic_radius_px != null ? settings.pic_radius_px : 8, 10);
    const gridH = parseFloat(settings.grid_height_cm || 16.6);
    const datePt = parseFloat(settings.date_font_pt || 47.5);
    const date6Pt = (datePt * 0.84).toFixed(1);
    const tdatePt = parseFloat(settings.tamil_date_pt || 7.5);
    const cellTextPt = parseFloat(settings.cell_text_pt || 4.4);
    const iconCm = parseFloat(settings.icon_size_cm || 1.02);
    const iconX = parseFloat(settings.icon_pos_x != null ? settings.icon_pos_x : 0);
    const iconY = parseFloat(settings.icon_pos_y != null ? settings.icon_pos_y : 0);
    const almPt = parseFloat(settings.almanac_font_pt || 5.75);
    const iwCm = parseFloat(innerW), ihCm = parseFloat(innerH);
    const isLandscape = iwCm > ihCm * 1.08;
    const scale = isLandscape ? Math.min(iwCm / 32.0, ihCm / 22.4) : Math.min(iwCm / 20.18, ihCm / 29.66);
    const designW = (iwCm / scale).toFixed(3);
    const designH = (ihCm / scale).toFixed(3);

    const bgMode = settings.banner_bg_mode || "theme";
    const c1 = settings.banner_color_1 || "#FFFDF8";
    const c2 = settings.banner_color_2 || "#EED5A3";
    let bannerBgCss = th.banner_bg;
    if (bgMode === "image") {
      const bgImgId = settings.banner_bg_image || "";
      const bgItem = ((assetsStore && assetsStore.bannerBgs) || []).find((b) => b.id === bgImgId);
      if (bgItem && bgItem.dataUrl) {
        const op = Math.max(0, Math.min(0.85, 1.0 - parseFloat(settings.banner_bg_opacity != null ? settings.banner_bg_opacity : 0.9)));
        bannerBgCss = `linear-gradient(rgba(255,255,255,${op.toFixed(2)}), rgba(255,255,255,${op.toFixed(2)})), url('${bgItem.dataUrl}') center/cover no-repeat`;
      }
    } else if (bgMode === "solid") {
      bannerBgCss = c1;
    } else if (bgMode === "gradient") {
      bannerBgCss = `linear-gradient(135deg, ${c1} 0%, ${c2} 100%)`;
    }

    return `
${customFontCss}@page { size: ${pw} ${ph}; margin: ${pm}; }
.calendar-sheet-scope * { box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
.month-page {
  width: var(--cal-page-w, ${innerW});
  height: var(--cal-page-h, ${innerH});
  page-break-after: always; break-after: page; overflow: hidden;
  background: #FFFFFF; margin: 0 auto;
}
.month-page:last-child { page-break-after: auto; break-after: auto; }
.month-scaler {
  width: ${designW}cm; height: ${designH}cm;
  transform: scale(${scale.toFixed(4)}); transform-origin: top left;
  display: flex; flex-direction: column; justify-content: space-between; overflow: hidden;
  border: 1.4pt solid ${th.primary}; border-radius: 3px; background: #FFFFFF;
  font-family: 'Nirmala UI', 'Latha', 'Noto Sans Tamil', 'Segoe UI', sans-serif; color: #1A1A1A;
}
.cal-main-body { flex: 1; display: flex; flex-direction: column; min-height: 0; overflow: hidden; }
.is-landscape .cal-main-body { flex-direction: row; gap: 0.14cm; padding: 0.08cm 0.14cm 0.06cm 0.14cm; }
.is-landscape .grid-section { flex: 1.72; height: 100% !important; min-height: 0 !important; padding: 0 !important; }
.is-landscape .big-date { font-size: calc(var(--cal-date-pt, ${datePt}pt) * 0.82); }
.is-landscape .cols-6 .big-date { font-size: calc(var(--cal-date6-pt, ${date6Pt}pt) * 0.82); }
.is-landscape .tithi-time { line-height: 1.02; }
.is-landscape .almanac-section { flex: 1; grid-template-columns: 1fr 1fr; gap: 0.08cm; padding: 0 !important; }
.is-landscape .alm-col:last-child { grid-column: span 2; }
.wall-top-banner { display: flex; flex-direction: column; background: ${bannerBgCss}; border-bottom: 1.6pt solid ${th.accent}; }
.banner-hero {
  height: var(--cal-banner-h, ${bannerH}cm);
  display: flex; align-items: center; justify-content: space-between;
  position: relative; overflow: hidden; padding: 0.12cm 0.35cm 0.12cm 0.4cm; gap: 0.28cm;
}
.hero-left { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; z-index: 2; min-width: 0; cursor: grab; user-select: none; }
.hero-left.hero-align-left { align-items: flex-start; text-align: left; }
.hero-left.hero-align-left .akvp-header-row { justify-content: flex-start; }
.hero-left.hero-align-right { align-items: flex-end; text-align: right; }
.hero-left.hero-align-right .akvp-header-row { justify-content: flex-end; }
.banner-placed-logo { position: absolute; transform: translate(-50%, -50%); z-index: 4; display: flex; align-items: center; justify-content: center; cursor: grab; user-select: none; touch-action: none; }
.banner-placed-logo.logo-shape-badge { background: ${th.primary}; border-radius: 5px; padding: 0.07cm; border: 1pt solid ${th.accent_bright}; }
.banner-placed-logo.logo-shape-circle { background: ${th.primary}; border-radius: 50%; padding: 0.08cm; border: 1pt solid ${th.accent_bright}; overflow: hidden; }
.banner-placed-logo.logo-shape-circle .placed-logo-img { border-radius: 50%; object-fit: cover; }
.banner-placed-logo.logo-shape-square { background: rgba(255,255,255,0.85); border-radius: 4px; padding: 0.05cm; border: 1pt solid ${th.primary}; }
.banner-placed-logo.logo-shape-none { background: transparent; padding: 0; border: none; }
.placed-logo-img { width: 100%; height: 100%; object-fit: contain; display: block; }
.banner-extra-text { position: absolute; transform: translate(-50%, -50%); z-index: 5; white-space: nowrap; cursor: grab; user-select: none; touch-action: none; line-height: 1.15; }
.akvp-header-row { display: flex; align-items: center; justify-content: center; gap: 0.28cm; width: 100%; }
.brand-logo-wrap { display: flex; align-items: center; justify-content: center; background: ${th.primary}; border-radius: 4px; padding: 0.08cm 0.12cm; border: 1pt solid ${th.accent_bright}; flex-shrink: 0; }
.brand-logo { max-height: 0.78cm; max-width: 1.05cm; object-fit: contain; }
.brand-year-badge { font-family: var(--cal-title-font, ${titleFont}); font-size: 14pt; font-weight: 900; color: #FEF3C7; background: linear-gradient(135deg, ${th.primary_dark} 0%, ${th.primary_mid} 100%); padding: 0.1cm 0.22cm; border-radius: 4px; border: 1pt solid ${th.accent_bright}; line-height: 1; flex-shrink: 0; }
.akvp-ornament { display: flex; align-items: center; justify-content: center; gap: 0.16cm; }
.orn-line { width: 1.15cm; height: 1.2pt; background: linear-gradient(90deg, rgba(180,83,9,0) 0%, ${th.accent} 50%, rgba(180,83,9,0) 100%); }
.akvp-title {
  font-family: var(--cal-title-font, ${titleFont});
  font-size: var(--cal-title-pt, ${titlePt}pt); font-weight: var(--cal-title-weight, ${titleWeight}); font-style: var(--cal-title-style, ${titleStyle});
  text-decoration: var(--cal-title-decor, ${titleDecor});
  line-height: 1.18; padding: 0.04em 0.12em;
  background: linear-gradient(180deg, ${th.primary_dark} 0%, ${th.primary_mid} 55%, ${th.accent} 100%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 1px 1px rgba(0,0,0,0.22)); white-space: nowrap;
}
.akvp-title.title-fx-solid { background: none; color: ${th.primary}; -webkit-text-fill-color: ${th.primary}; filter: none; }
.akvp-title.title-fx-emboss { background: linear-gradient(180deg, #FEF08A 0%, ${th.accent_bright} 45%, ${th.primary_dark} 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(1px 2px 0px ${th.primary_dark}); }
.akvp-title.title-fx-outline { background: none; color: #FFFFFF; -webkit-text-fill-color: #FFFFFF; -webkit-text-stroke: 1.3px ${th.primary_dark}; filter: drop-shadow(0 1px 2px rgba(0,0,0,0.3)); }
.brand-en { font-size: 7pt; font-weight: 800; letter-spacing: 1px; color: ${th.primary_dark}; margin-top: 0.06cm; }
.hero-tamil-sub { font-size: 6.9pt; font-weight: 700; color: ${th.primary_dark}; margin-top: 0.1cm; background: rgba(255,255,255,0.68); padding: 0.035cm 0.2cm; border-radius: 10px; border: 0.5pt solid rgba(180,83,9,0.35); }
.hero-right { width: var(--cal-pic-w, ${bannerPicW}cm); height: var(--cal-pic-h, ${bannerPicH}cm); max-height: calc(var(--cal-banner-h, ${bannerH}cm) - 0.14cm); display: flex; align-items: center; justify-content: center; z-index: 2; flex-shrink: 0; }
.hero-portrait-wrap { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; overflow: hidden; position: relative; }
.hero-portrait-wrap.hand-draggable { cursor: grab; user-select: none; touch-action: none; }
.hero-portrait-wrap.hand-draggable.is-dragging { cursor: grabbing; }
.pic-hand-hint { position: absolute; bottom: 3px; left: 50%; transform: translateX(-50%); background: rgba(15,23,42,0.72); color: #fde68a; font-size: 8.5px; font-weight: 700; padding: 2px 6px; border-radius: 999px; pointer-events: none; opacity: 0; transition: opacity 0.15s; white-space: nowrap; }
.hero-portrait-wrap.hand-draggable:hover .pic-hand-hint, .hero-portrait-wrap.hand-draggable.is-dragging .pic-hand-hint { opacity: 1; }
.hero-portrait-wrap.frame-matted { padding: var(--cal-pic-pad, ${picFramePx}px); background: linear-gradient(135deg, ${th.accent_bright} 0%, ${th.primary} 50%, ${th.accent_bright} 100%); border-radius: var(--cal-pic-rad, ${picRadiusPx}px); box-shadow: 0 2px 6px rgba(0,0,0,0.24); }
.hero-portrait-wrap.frame-matted .hero-portrait { border-radius: max(0px, calc(var(--cal-pic-rad, ${picRadiusPx}px) - 2px)); border: 1pt solid #FFFDF8; }
.hero-portrait-wrap.frame-arch { padding: var(--cal-pic-pad, ${picFramePx}px); background: linear-gradient(135deg, ${th.accent_bright} 0%, ${th.primary} 100%); border-radius: 50% 50% var(--cal-pic-rad, ${picRadiusPx}px) var(--cal-pic-rad, ${picRadiusPx}px); }
.hero-portrait-wrap.frame-arch .hero-portrait { border-radius: 48% 48% max(0px, calc(var(--cal-pic-rad, ${picRadiusPx}px) - 2px)) max(0px, calc(var(--cal-pic-rad, ${picRadiusPx}px) - 2px)); border: 1pt solid #FFFDF8; }
.hero-portrait-wrap.frame-soft .hero-portrait { border-radius: var(--cal-pic-rad, ${picRadiusPx}px); }
.hero-portrait { width: 100%; height: 100%; object-fit: cover; display: block; }
.month-meta-bar { min-height: 0.92cm; display: flex; align-items: center; justify-content: space-between; gap: 0.16cm; padding: 0.055cm 0.22cm; background: linear-gradient(135deg, ${th.primary_dark} 0%, ${th.primary_mid} 65%, ${th.primary} 100%); color: #FFFFFF; border-top: 1.2pt solid ${th.accent_bright}; }
.mm-left { display: flex; align-items: baseline; gap: 0.10cm; flex-shrink: 0; white-space: nowrap; }
.mm-en { font-size: 11.6pt; font-weight: 900; letter-spacing: 0.5px; color: #FFFFFF; }
.mm-dot { font-size: 10pt; color: #FDE68A; }
.mm-ta { font-size: 10.4pt; font-weight: 800; color: #FEF3C7; white-space: nowrap; }
.mm-center { flex: 1; min-width: 0; text-align: center; line-height: 1.24; }
.mm-tspan { font-size: 7.3pt; font-weight: 700; color: #FFFFFF; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mm-tspan-en { font-size: 6.4pt; font-weight: 400; color: #FCE7F3; }
.mm-ruthu { font-size: 6.3pt; color: #FDE68A; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mm-right { flex-shrink: 0; white-space: nowrap; text-align: right; background: rgba(0,0,0,0.22); padding: 0.04cm 0.12cm; border-radius: 3px; border: 0.5pt solid rgba(253,230,138,0.45); }
.mm-sun-title { font-size: 5.5pt; font-weight: 700; color: #FDE68A; display: flex; align-items: center; justify-content: flex-end; gap: 0.05cm; white-space: nowrap; }
.mm-sun-val { font-size: 5.25pt; color: #FFFFFF; margin-top: 0.02cm; white-space: nowrap; }
.grid-section { height: var(--cal-grid-h, ${gridH}cm); flex: 0 0 auto; padding: 0.09cm 0.14cm 0.07cm 0.14cm; overflow: hidden; }
.cal-table { width: 100%; height: 100%; border-collapse: collapse; table-layout: fixed; }
.cal-table tbody tr { height: 14.28%; }
.cal-table.grid-horiz tr.wk-top-row { height: 0.56cm; }
.cal-table.grid-horiz.rows-5 tr.week-row { height: calc((100% - 0.56cm) / 5); }
.cal-table.grid-horiz.rows-6 tr.week-row { height: calc((100% - 0.56cm) / 6); }
.wk-top-cell { background: #FFF1F2; border: 0.8pt solid ${th.border}; text-align: center; vertical-align: middle; padding: 0.03cm; font-size: 8.2pt; font-weight: 900; color: ${th.primary}; line-height: 1; }
.wk-top-sun { background: ${th.primary}; color: #FFFFFF; }
.wk-top-sat { background: #EFF6FF; color: #1E3A8A; }
.wk-top-ta { font-size: 6.4pt; font-weight: 800; opacity: 0.92; }
.grid-horiz .big-date { font-size: calc(var(--cal-date-pt, ${datePt}pt) * 0.84); }
.grid-horiz.rows-6 .big-date { font-size: calc(var(--cal-date6-pt, ${date6Pt}pt) * 0.82); }
.grid-horiz .vert-tithi { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.96); }
.grid-horiz .vaastu-vert { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.88); }
.grid-horiz .ev-head { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.04); }
.grid-horiz .tithi-time { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.85); }
.grid-horiz .ewk-box { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.86); line-height: 1.1; }
.grid-horiz .ewk-hdr { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.04); }
.wk-cell { width: 1.42cm; background: #FFF1F2; border: 0.8pt solid ${th.border}; text-align: center; vertical-align: middle; padding: 0.04cm; }
.wk-sun { background: ${th.primary}; color: #FFFFFF; }
.wk-sun .wk-en, .wk-sun .wk-ta { color: #FFFFFF; }
.wk-sat { background: #EFF6FF; }
.wk-en { font-size: 9.4pt; font-weight: 900; color: ${th.primary}; letter-spacing: 0.3px; line-height: 1.05; }
.wk-sat .wk-en { color: #1E3A8A; }
.wk-ta { font-size: 6.9pt; font-weight: 800; color: ${th.primary_mid}; margin-top: 0.02cm; }
.wk-sat .wk-ta { color: #1E40AF; }
.day-cell { border: 0.75pt solid ${th.border}; vertical-align: top; padding: 0.04cm 0.06cm; background: #FFFFFF; overflow: hidden; }
.empty-cell { background: #FFFDF7; vertical-align: middle; }
.empty-wk-card { background: #F8FAFC; padding: 0.05cm 0.07cm; }
.empty-wk-sun { background: #FFF7F7; }
.empty-wk-sat { background: #F0F9FF; }
.ewk-box { display: flex; flex-direction: column; justify-content: center; gap: 0.025cm; font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.96); line-height: 1.3; color: #334155; }
.ewk-hdr { font-weight: 900; font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.18); color: ${th.primary}; border-bottom: 0.5pt solid #CBD5E1; padding-bottom: 0.02cm; margin-bottom: 0.02cm; }
.empty-wk-sat .ewk-hdr { color: #1E3A8A; }
.ewk-sub { font-size: 0.85em; font-weight: 700; color: #64748B; }
.ewk-soo { color: #7C2D12; font-weight: 700; }
.is-sunday { background: #FFF7F7; }
.is-holiday { background: #FEE2E2; }
.is-bank-holiday { background: #FEF9C3; }
.has-memory { box-shadow: inset 0 0 0 1.2pt #DB2777; }
.cell-inner { display: flex; flex-direction: column; justify-content: space-between; height: 100%; }
.cell-hdr { display: flex; justify-content: space-between; align-items: flex-start; gap: 0.03cm; min-height: 0.24cm; }
.tithi-time { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.92); line-height: 1.32; color: #475569; font-weight: 600; margin-bottom: 0.025cm; }
.cols-6 .tithi-time { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.86); }
.corner-icons { display: flex; align-items: center; gap: 0.03cm; flex-shrink: 0; }
.kari-chip { display: inline-block; background: #334155; color: #FFFFFF; font-size: 4.2pt; font-weight: 800; padding: 0.01cm 0.05cm; border-radius: 2px; line-height: 1.15; }
.cell-mid-area { display: flex; align-items: stretch; flex: 1; min-height: 0; margin-top: 0.02cm; }
.vert-tithi { writing-mode: vertical-rl; transform: rotate(180deg); font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.06); font-weight: 700; color: #0F766E; line-height: 1; display: flex; align-items: center; justify-content: center; padding-left: 0.02cm; white-space: nowrap; flex-shrink: 0; }
.vaastu-vert { writing-mode: vertical-rl; transform: rotate(180deg); font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.98); font-weight: 800; color: #6D28D9; line-height: 1; display: flex; align-items: center; justify-content: center; white-space: nowrap; flex-shrink: 0; }
.pak-v { color: #15803D; font-size: 4pt; }
.pak-t { color: #9333EA; font-size: 4pt; }
.cell-center { flex: 1; display: flex; flex-direction: column; min-width: 0; padding: 0 0.04cm; position: relative; }
.ev-top-wrap { position: relative; z-index: 3; min-height: 0.14cm; flex-shrink: 0; }
.ev-head { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.16); font-weight: 800; line-height: 1.28; margin-top: 0.02cm; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.cols-6 .ev-head { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.05); }
.ev-fest { color: #991B1B; }
.ev-vir { color: #0F766E; }
.ev-sub { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.96); font-weight: 700; color: #B45309; line-height: 1.24; margin-top: 0.02cm; }
.mem-pill { display: inline-flex; align-items: center; gap: 0.04cm; background: #FCE7F3; color: #9D174D; border: 0.45pt solid #F472B6; border-radius: 2.5px; padding: 0.02cm 0.06cm; font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.02); font-weight: 800; line-height: 1.2; max-width: 100%; margin-top: 0.03cm; }
.mem-pill span { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.mem-photo-ico { border-radius: 50%; object-fit: cover; border: 0.5pt solid #BE185D; flex-shrink: 0; display: inline-block; vertical-align: middle; }
.cell-mem-portrait { border-radius: 4px; border: 0.9pt solid #DB2777; box-shadow: 0 1px 2px rgba(0,0,0,0.2); object-fit: cover; }
.center-stage { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; min-height: 0; overflow: visible; pointer-events: none; }
.art-box { position: absolute; left: 0.04cm; bottom: 0.03cm; display: flex; flex-wrap: nowrap; align-items: flex-end; justify-content: flex-start; gap: 0.04cm; max-width: none; z-index: 1; pointer-events: none; flex-shrink: 0; transform: translate(var(--cal-icon-x, ${iconX}cm), calc(-1 * var(--cal-icon-y, ${iconY}cm))); }
.cell-art-img, .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.72); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.72); object-fit: contain; display: block; flex-shrink: 0; }
.art-box.art-multi-2 .cell-art-img, .art-box.art-multi-2 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.58); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.58); }
.art-box.art-multi-3 .cell-art-img, .art-box.art-multi-3 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.46); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.46); }
.art-box.art-multi-4 .cell-art-img, .art-box.art-multi-4 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.36); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.36); }
.cols-6 .cell-art-img, .cols-6 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.62); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.62); }
.cols-6 .art-box.art-multi-2 .cell-art-img, .cols-6 .art-box.art-multi-2 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.50); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.50); }
.cols-6 .art-box.art-multi-3 .cell-art-img, .cols-6 .art-box.art-multi-3 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.40); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.40); }
.cols-6 .art-box.art-multi-4 .cell-art-img, .cols-6 .art-box.art-multi-4 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.32); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.32); }
.grid-horiz .cell-art-img, .grid-horiz .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.62); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.62); }
.grid-horiz .art-box.art-multi-2 .cell-art-img, .grid-horiz .art-box.art-multi-2 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.50); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.50); }
.grid-horiz .art-box.art-multi-3 .cell-art-img, .grid-horiz .art-box.art-multi-3 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.38); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.38); }
.grid-horiz .art-box.art-multi-4 .cell-art-img, .grid-horiz .art-box.art-multi-4 .cell-art-svg { width: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.30); height: calc(var(--cal-icon-cm, ${iconCm}cm) * 0.30); }
.moon-orb { display: inline-flex; align-items: center; flex-shrink: 0; }
.big-date { position: relative; z-index: 2; font-size: var(--cal-date-pt, ${datePt}pt); font-weight: 900; line-height: 0.86; color: #1E1B6A; letter-spacing: -1px; text-align: center; text-shadow: 0 0 4px rgba(255,255,255,0.95), 0 0 2px #FFFFFF; }
.cols-6 .big-date { font-size: var(--cal-date6-pt, ${date6Pt}pt); letter-spacing: -0.5px; }
.big-date.is-red { color: #DC2626; }
.cell-ftr { display: flex; justify-content: space-between; align-items: center; gap: 0.06cm; margin-top: 0.02cm; border-top: 0.4pt dashed #E2E8F0; padding-top: 0.02cm; overflow: hidden; min-width: 0; }
.nak-line { flex: 1; min-width: 0; font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 1.0); font-weight: 700; color: #334155; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.cols-6 .nak-line { font-size: calc(var(--cal-cell-pt, ${cellTextPt}pt) * 0.91); }
.yog { font-size: 4pt; font-weight: 800; padding: 0 0.03cm; border-radius: 1.5px; }
.y-a { background: #DCFCE7; color: #166534; }
.y-s { background: #E0F2FE; color: #075985; }
.y-m { background: #FEE2E2; color: #991B1B; }
.tdate { font-size: var(--cal-tdate-pt, ${tdatePt}pt); font-weight: 900; color: #0F172A; line-height: 1; flex-shrink: 0; white-space: nowrap; }
.tdate-first { background: ${th.primary}; color: #FFFFFF; font-size: calc(var(--cal-tdate-pt, ${tdatePt}pt) * 0.62); padding: 0.015cm 0.05cm; border-radius: 2px; max-width: 62%; overflow: hidden; text-overflow: ellipsis; }
.almanac-section { flex: 1; display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.14cm; padding: 0.04cm 0.14cm 0.08cm 0.14cm; overflow: hidden; min-height: 0; }
.alm-col { display: flex; flex-direction: column; gap: 0.08cm; min-height: 0; }
.ev-svg { display: inline-block; vertical-align: middle; flex-shrink: 0; }
.sb-card { border: 0.7pt solid #CBD5E1; border-radius: 3px; background: #FFFFFF; overflow: hidden; }
.sb-card.full-h { flex: 1; display: flex; flex-direction: column; }
.sb-title { display: flex; align-items: center; gap: 0.08cm; font-size: calc(var(--cal-alm-pt, ${almPt}pt) * 1.08); font-weight: 800; padding: 0.045cm 0.1cm; color: #FFFFFF; }
.hol-title { background: #991B1B; }
.fest-title { background: #B45309; }
.vir-title { background: #1E3A8A; }
.muh-title { background: #166534; }
.ecl-title { background: #4C1D95; }
.mem-title { background: #BE185D; }
.sb-list { list-style: none; padding: 0.05cm 0.1cm; font-size: var(--cal-alm-pt, ${almPt}pt); line-height: 1.34; }
.sb-li { display: flex; align-items: flex-start; gap: 0.07cm; padding: 0.025cm 0; border-bottom: 0.35pt dashed #E2E8F0; }
.sb-li:last-child { border-bottom: none; }
.sb-li .ev-svg { margin-top: 0.02cm; }
.sb-empty { padding: 0.08cm 0.12cm; font-size: var(--cal-alm-pt, ${almPt}pt); color: #64748B; font-style: italic; }
.vir-table { width: 100%; border-collapse: collapse; font-size: var(--cal-alm-pt, ${almPt}pt); }
.vir-table td { padding: 0.036cm 0.08cm; border-bottom: 0.35pt solid #E2E8F0; line-height: 1.3; }
.vir-table tr:last-child td { border-bottom: none; }
.vk { width: 1.72cm; font-weight: 700; color: #1E293B; background: #F8FAFC; border-right: 0.5pt solid #E2E8F0; }
.vk-in { display: inline-flex; align-items: center; gap: 0.05cm; }
.vv { color: #0F172A; font-weight: 600; }
.muh-v { color: #166534; font-weight: 700; }
.muh-t { color: #B45309; font-weight: 700; }
.kari-v { color: #991B1B; }
.vaastu-v { color: #0369A1; font-weight: 700; }
.bottom-strip { border-top: 1.2pt solid ${th.primary}; background: #F8FAFC; padding: 0.07cm 0.14cm; }
.timings-row { display: grid; grid-template-columns: repeat(7, 1fr); gap: 0.08cm; }
.tcol { background: #FFFFFF; border: 0.5pt solid #CBD5E1; border-radius: 2.5px; padding: 0.035cm 0.065cm; font-size: 4.8pt; line-height: 1.18; }
.tcol-sun { border-color: #FCA5A5; background: #FFF7F7; }
.tc-day { font-weight: 800; font-size: 5.6pt; color: #1E293B; border-bottom: 0.45pt solid #E2E8F0; margin-bottom: 0.02cm; padding-bottom: 0.01cm; }
.tcol-sun .tc-day { color: ${th.primary}; }
.tc-lbl { font-weight: 700; color: #475569; }
.tc-soo { color: #7C2D12; font-weight: 700; }
.legend-bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; font-size: 5pt; color: #334155; margin-top: 0.055cm; padding-top: 0.04cm; border-top: 0.45pt dashed #CBD5E1; }
.legend-bar.no-top-timings { margin-top: 0; padding-top: 0; border-top: none; }
.lg-item { display: inline-flex; align-items: center; gap: 0.05cm; }
`;
  }

  global.AKVP_Renderer = {
    THEMES, PAPER_SIZES, FONT_CSS_MAP,
    renderMonthHtml, buildCalendarCss
  };
})(typeof window !== "undefined" ? window : globalThis);
