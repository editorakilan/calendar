(function (global) {
  "use strict";

  function _svg(body, size = 14, cls = "ev-svg") {
    return `<svg class="${cls}" width="${size}" height="${size}" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${body}</svg>`;
  }

  const SVG_AMAVASAI = (s = 12) => _svg('<circle cx="12" cy="12" r="9.2" fill="#0F172A" stroke="#475569" stroke-width="1.6"/><path d="M15.2 6.2a6.4 6.4 0 0 1 0 11.6" fill="none" stroke="#94A3B8" stroke-width="1.15" stroke-linecap="round"/>', s);
  const SVG_POURNAMI = (s = 12) => _svg('<circle cx="12" cy="12" r="9.6" fill="#FDE047" stroke="#D97706" stroke-width="1.7"/><circle cx="12" cy="12" r="7.2" fill="#FEF08A"/><circle cx="9.8" cy="9.6" r="1.4" fill="#FACC15" opacity="0.65"/>', s);
  const SVG_CHANDRA_DARISANAM = (s = 12) => _svg('<path d="M15.5 4.2a7.8 7.8 0 1 0 4.5 13.8 6.4 6.4 0 0 1-4.5-13.8z" fill="#FDE047" stroke="#B45309" stroke-width="1.25" stroke-linejoin="round"/><polygon points="17.5,6.5 18.2,8.1 19.9,8.3 18.6,9.4 19,11.1 17.5,10.2 16,11.1 16.4,9.4 15.1,8.3 16.8,8.1" fill="#F59E0B"/>', s);
  const SVG_MANGALSUTRA_VALAR = (s = 14) =>
    `<svg class="ev-svg" width="${s}" height="${s}" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">` +
    `<path d="M3 5 Q12 16 21 5" fill="none" stroke="#D97706" stroke-width="1.9" stroke-linecap="round"/>` +
    `<circle cx="6.2" cy="8.6" r="1.1" fill="#F59E0B"/><circle cx="17.8" cy="8.6" r="1.1" fill="#F59E0B"/>` +
    `<circle cx="9.2" cy="13.5" r="1.5" fill="#FBBF24" stroke="#15803D" stroke-width="0.9"/>` +
    `<circle cx="14.8" cy="13.5" r="1.5" fill="#FBBF24" stroke="#15803D" stroke-width="0.9"/>` +
    `<path d="M10.1 13.0 h3.8 l0.9 6.2 Q12 21.6 9.2 19.2 Z" fill="#FBBF24" stroke="#15803D" stroke-width="1.15" stroke-linejoin="round"/>` +
    `<circle cx="12" cy="16.7" r="1.15" fill="#DC2626"/></svg>`;
  const SVG_MANGALSUTRA_THEI = (s = 14) =>
    `<svg class="ev-svg" width="${s}" height="${s}" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">` +
    `<path d="M3 5 Q12 16 21 5" fill="none" stroke="#B45309" stroke-width="1.9" stroke-linecap="round"/>` +
    `<circle cx="6.2" cy="8.6" r="1.1" fill="#EA580C"/><circle cx="17.8" cy="8.6" r="1.1" fill="#EA580C"/>` +
    `<circle cx="9.2" cy="13.5" r="1.5" fill="#FDE047" stroke="#9A3412" stroke-width="0.9"/>` +
    `<circle cx="14.8" cy="13.5" r="1.5" fill="#FDE047" stroke="#9A3412" stroke-width="0.9"/>` +
    `<path d="M10.1 13.0 h3.8 l0.9 6.2 Q12 21.6 9.2 19.2 Z" fill="#F59E0B" stroke="#9A3412" stroke-width="1.15" stroke-linejoin="round"/>` +
    `<circle cx="12" cy="16.7" r="1.15" fill="#BE185D"/></svg>`;
  const SVG_PANDAL_VALAR = SVG_MANGALSUTRA_VALAR;
  const SVG_PANDAL_THEI = SVG_MANGALSUTRA_THEI;

  const SVG_VAASTU = (s = 13) => _svg('<path d="M3 11L12 3l9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9z" fill="#EDE9FE" stroke="#6D28D9" stroke-width="1.8"/><rect x="10" y="13" width="4" height="8" fill="#6D28D9"/>', s);
  const SVG_KARI = (s = 12) => _svg('<circle cx="12" cy="12" r="9.5" fill="#1E293B"/><text x="12" y="16" text-anchor="middle" font-size="11" font-weight="800" fill="#FFF" font-family="Nirmala UI, sans-serif">க</text>', s);
  const SVG_TRISHUL = (s = 13) => _svg('<path d="M12 2v20M7 6v5a5 5 0 0 0 10 0V6" fill="none" stroke="#0F766E" stroke-width="2" stroke-linecap="round"/><path d="M12 2l-2 3h4l-2-3z" fill="#0F766E"/><circle cx="12" cy="16" r="1.5" fill="#EA580C"/>', s);
  const SVG_VEL = (s = 13) => _svg('<path d="M12 2l4.5 7.5L12 13 7.5 9.5 12 2z" fill="#EA580C" stroke="#9A3412" stroke-width="1"/><line x1="12" y1="13" x2="12" y2="22" stroke="#9A3412" stroke-width="2.2" stroke-linecap="round"/>', s);
  const SVG_GANESHA = (s = 13) => _svg('<circle cx="12" cy="10" r="5" fill="#F97316"/><path d="M7 9c-2 0-3 2-2 4M17 9c2 0 3 2 2 4" fill="none" stroke="#C2410C" stroke-width="1.6" stroke-linecap="round"/><path d="M12 12c0 3 2 4 3 4" fill="none" stroke="#7C2D12" stroke-width="1.8" stroke-linecap="round"/><path d="M8 15c0 4 8 4 8 0" fill="#FB923C"/>', s);
  const SVG_NAMAM = (s = 13) => _svg('<path d="M7 5v9a5 5 0 0 0 10 0V5" fill="none" stroke="#1D4ED8" stroke-width="2.2" stroke-linecap="round"/><line x1="12" y1="6" x2="12" y2="16" stroke="#DC2626" stroke-width="2.4" stroke-linecap="round"/>', s);
  const SVG_LAMP = (s = 13) => _svg('<path d="M12 3c2 2.5 2.5 4.5 0 6.5-2.5-2-2-4 0-6.5z" fill="#F59E0B" stroke="#DC2626" stroke-width="0.9"/><path d="M5 12h14c-1 5-4 7-7 7s-6-2-7-7z" fill="#D97706" stroke="#78350F" stroke-width="1.2"/><rect x="8" y="19" width="8" height="2" rx="1" fill="#78350F"/>', s);
  const SVG_KALASH = (s = 13) => _svg('<path d="M7 10c-1 4 1 10 5 10s6-6 5-10H7z" fill="#EA580C" stroke="#9A3412" stroke-width="1.2"/><path d="M9 10c0-2 6-2 6 0M8 8l-2-3M12 8V4M16 8l2-3" stroke="#15803D" stroke-width="1.5" stroke-linecap="round"/>', s);
  const SVG_PONGAL = (s = 13) => _svg('<path d="M6 12c-1 5 2 9 6 9s7-4 6-9H6z" fill="#B45309" stroke="#78350F" stroke-width="1.2"/><path d="M7 12c0-3 10-3 10 0" fill="#FEF3C7"/><path d="M9 7c0-2 2-3 2-4M14 7c0-2 2-3 2-4" stroke="#94A3B8" stroke-width="1.4" stroke-linecap="round"/>', s);
  const SVG_COW = (s = 13) => _svg('<rect x="5" y="10" width="12" height="7" rx="2" fill="#FEF3C7" stroke="#92400E" stroke-width="1.3"/><circle cx="17" cy="9" r="3" fill="#FDE68A" stroke="#92400E" stroke-width="1.2"/><path d="M7 17v4M15 17v4M16 6l-1-2M18 6l1-2" stroke="#92400E" stroke-width="1.4" stroke-linecap="round"/>', s);
  const SVG_FLAG = (s = 13) => _svg('<line x1="5" y1="3" x2="5" y2="21" stroke="#334155" stroke-width="1.8" stroke-linecap="round"/><rect x="6" y="4" width="13" height="3" fill="#FF9933"/><rect x="6" y="7" width="13" height="3" fill="#FFFFFF"/><rect x="6" y="10" width="13" height="3" fill="#138808"/><circle cx="12.5" cy="8.5" r="1.1" fill="#000080"/>', s);
  const SVG_ISLAM = (s = 13) => _svg('<path d="M14 4a7 7 0 1 0 5 12 5.5 5.5 0 1 1-5-12z" fill="#059669"/><polygon points="17,8 17.7,10 19.5,10 18,11.2 18.5,13 17,11.8 15.5,13 16,11.2 14.5,10 16.3,10" fill="#059669"/>', s);
  const SVG_CROSS = (s = 13) => _svg('<path d="M12 3v18M6 9h12" stroke="#7C3AED" stroke-width="2.8" stroke-linecap="round"/>', s);
  const SVG_XMAS = (s = 13) => _svg('<polygon points="12,2 5,13 19,13" fill="#16A34A"/><polygon points="12,8 4,18 20,18" fill="#15803D"/><rect x="10.5" y="18" width="3" height="4" fill="#78350F"/><circle cx="12" cy="2" r="1.3" fill="#FBBF24"/>', s);
  const SVG_LOTUS = (s = 13) => _svg('<path d="M12 4c2.5 4 2.5 8 0 11-2.5-3-2.5-7 0-11z" fill="#EC4899"/><path d="M12 15c-4-1-7-4-7-8 3 1 5.5 3.5 7 8zM12 15c4-1 7-4 7-8-3 1-5.5 3.5-7 8z" fill="#F472B6"/><path d="M4 18h16" stroke="#16A34A" stroke-width="1.6" stroke-linecap="round"/>', s);
  const SVG_STAR = (s = 13) => _svg('<polygon points="12,2 14.8,8.5 22,9.2 16.5,14 18.2,21 12,17.3 5.8,21 7.5,14 2,9.2 9.2,8.5" fill="#F59E0B" stroke="#B45309" stroke-width="1"/>', s);
  const SVG_SUN = (s = 13) => _svg('<circle cx="12" cy="12" r="4.5" fill="#F59E0B"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2.2 2.2M16.8 16.8L19 19M5 19l2.2-2.2M16.8 7.2L19 5" stroke="#EA580C" stroke-width="1.8" stroke-linecap="round"/>', s);
  const SVG_FLUTE = (s = 13) => _svg('<line x1="4" y1="16" x2="20" y2="8" stroke="#0284C7" stroke-width="2.6" stroke-linecap="round"/><path d="M15 6c2-2 5-1 4 2-1 1-3 0-4-2z" fill="#16A34A"/>', s);
  const SVG_BOW = (s = 13) => _svg('<path d="M7 4c6 4 6 12 0 16" fill="none" stroke="#92400E" stroke-width="2" stroke-linecap="round"/><line x1="7" y1="4" x2="7" y2="20" stroke="#CBD5E1" stroke-width="1"/><line x1="4" y1="12" x2="19" y2="12" stroke="#D97706" stroke-width="1.6" stroke-linecap="round"/><polygon points="19,12 16,10 16,14" fill="#D97706"/>', s);
  const SVG_BOOKS = (s = 13) => _svg('<rect x="4" y="6" width="16" height="4" rx="1" fill="#F59E0B" stroke="#92400E" stroke-width="1"/><rect x="5" y="11" width="14" height="4" rx="1" fill="#3B82F6" stroke="#1E3A8A" stroke-width="1"/><rect x="4" y="16" width="16" height="4" rx="1" fill="#EF4444" stroke="#991B1B" stroke-width="1"/>', s);
  const SVG_BONFIRE = (s = 13) => _svg('<path d="M12 3c3 4 5 7 3 11a4 4 0 1 1-6 0c-2-4 0-7 3-11z" fill="#F97316" stroke="#DC2626" stroke-width="1"/><path d="M6 19l12-2M6 17l12 2" stroke="#78350F" stroke-width="2" stroke-linecap="round"/>', s);
  const SVG_COIN = (s = 13) => _svg('<circle cx="12" cy="12" r="8" fill="#FBBF24" stroke="#B45309" stroke-width="1.5"/><circle cx="12" cy="12" r="5" fill="none" stroke="#FEF08A" stroke-width="1"/>', s);
  const SVG_RIVER = (s = 13) => _svg('<path d="M3 9c3-2 6 2 9 0s6-2 9 0M3 14c3-2 6 2 9 0s6-2 9 0M3 19c3-2 6 2 9 0s6-2 9 0" fill="none" stroke="#0284C7" stroke-width="1.8" stroke-linecap="round"/>', s);
  const SVG_BANK = (s = 13) => _svg('<path d="M3 9l9-5 9 5H3z" fill="#D97706" stroke="#78350F" stroke-width="1.2"/><path d="M6 10v7M10 10v7M14 10v7M18 10v7M3 19h18" stroke="#78350F" stroke-width="1.6" stroke-linecap="round"/>', s);
  const SVG_GEAR = (s = 13) => _svg('<circle cx="12" cy="12" r="4" fill="none" stroke="#B91C1C" stroke-width="2.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1" stroke="#B91C1C" stroke-width="2" stroke-linecap="round"/>', s);
  const SVG_GOPURAM = (s = 22) => _svg('<path d="M4 21h16l-2-5H6l-2 5z" fill="#FDE68A" stroke="#FEF3C7" stroke-width="1"/><path d="M6 16l1.5-5h9L18 16H6z" fill="#F59E0B" stroke="#FEF3C7" stroke-width="0.9"/><path d="M8 11l1.2-4h5.6L16 11H8z" fill="#FBBF24" stroke="#FEF3C7" stroke-width="0.9"/><path d="M9.5 7L12 3l2.5 4h-5z" fill="#FEF08A"/><circle cx="12" cy="2" r="1" fill="#FFFFFF"/>', s);
  const SVG_ECLIPSE = (s = 11) => _svg('<circle cx="11" cy="12" r="6.5" fill="#FDE047" stroke="#B45309" stroke-width="1"/><circle cx="14" cy="12" r="6" fill="#312E81"/>', s);

  const SVG_CAKE = (s = 14) => _svg('<rect x="4" y="13" width="16" height="8" rx="1.5" fill="#F472B6" stroke="#9D174D" stroke-width="1.2"/><path d="M4 16c2 1.2 4 1.2 6 0s4-1.2 6 0 2 1 4 0" fill="none" stroke="#FDF2F8" stroke-width="1.3"/><rect x="7" y="9" width="10" height="4" rx="1" fill="#FDE68A" stroke="#D97706" stroke-width="1"/><line x1="12" y1="6" x2="12" y2="9" stroke="#DC2626" stroke-width="1.5"/><circle cx="12" cy="4.5" r="1.4" fill="#F59E0B"/>', s);
  const SVG_RINGS = (s = 14) => _svg('<circle cx="9.5" cy="14" r="5" fill="none" stroke="#D97706" stroke-width="2"/><circle cx="14.5" cy="14" r="5" fill="none" stroke="#B45309" stroke-width="2"/><path d="M12 8.5c-1.8-2-4.5-1.2-4.5 1.2 0 1.8 4.5 4.3 4.5 4.3s4.5-2.5 4.5-4.3c0-2.4-2.7-3.2-4.5-1.2z" fill="#EC4899" stroke="#9D174D" stroke-width="0.9"/>', s);
  const SVG_CONFETTI = (s = 14) => _svg('<polygon points="4,20 9,7 17,15" fill="#F59E0B" stroke="#B45309" stroke-width="1.2"/><circle cx="15" cy="6" r="1.4" fill="#EC4899"/><circle cx="19" cy="10" r="1.3" fill="#0284C7"/><path d="M12 4l1.5 3M19 5l-2 2" stroke="#16A34A" stroke-width="1.4" stroke-linecap="round"/>', s);
  const SVG_HEART = (s = 14) => _svg('<path d="M12 20.5S4 15.2 4 9.5A4.5 4.5 0 0 1 12 6.8 4.5 4.5 0 0 1 20 9.5c0 5.7-8 11-8 11z" fill="#E11D48" stroke="#881337" stroke-width="1.2"/>', s);
  const SVG_CROWN = (s = 14) => _svg('<path d="M3 18h18l-1.5-9-4.5 4-3-6-3 6-4.5-4L3 18z" fill="#F59E0B" stroke="#92400E" stroke-width="1.2" stroke-linejoin="round"/><rect x="4" y="18" width="16" height="2.5" rx="1" fill="#B45309"/>', s);
  const SVG_FAMILY = (s = 14) => _svg('<circle cx="8" cy="7" r="2.3" fill="#0284C7"/><circle cx="16" cy="7.5" r="2.1" fill="#DB2777"/><circle cx="12" cy="11" r="1.7" fill="#F59E0B"/><path d="M4 19c0-3 2-5 4-5s4 2 4 5M12 19c0-2.6 1.8-4.5 4-4.5s4 1.9 4 4.5" stroke="#334155" stroke-width="1.5" fill="none" stroke-linecap="round"/>', s);

  function getMemorySvg(iconId, category = "birthday", size = 14) {
    let key = (iconId || "").toLowerCase();
    if (!key || key === "auto") {
      key = { birthday: "cake", anniversary: "rings", memorial: "lamp", celebration: "confetti" }[category] || "cake";
    }
    const map = {
      cake: SVG_CAKE, rings: SVG_RINGS, heart: SVG_HEART, lamp: SVG_LAMP,
      flower: SVG_LOTUS, lotus: SVG_LOTUS, confetti: SVG_CONFETTI,
      star: SVG_STAR, crown: SVG_CROWN, family: SVG_FAMILY
    };
    return (map[key] || SVG_CAKE)(size);
  }

  function getEventIcon(text, size = 12) {
    const t = text || "";
    if (t.includes("குடியரசு") || t.includes("சுதந்திர") || t.includes("காந்தி")) return SVG_FLAG(size);
    if (t.includes("பொங்கல்") || t.includes("உழவர்") || t.includes("திருவள்ளுவர்")) return t.includes("மாட்டு") ? SVG_COW(size) : SVG_PONGAL(size);
    if (t.includes("போகி")) return SVG_BONFIRE(size);
    if (t.includes("தைப்பூசம்") || t.includes("பங்குனி உத்திரம்") || t.includes("வைகாசி விசாகம்") || t.includes("சஷ்டி") || t.includes("சூரசம்ஹாரம்") || t.includes("திருக்கல்யாணம்") || t.includes("ஆடி கிருத்திகை")) return SVG_VEL(size);
    if (t.includes("சிவராத்திரி") || t.includes("பிரதோஷம்") || t.includes("ஆனி திருமஞ்சனம்")) return SVG_TRISHUL(size);
    if (t.includes("புத்தாண்டு") && !t.includes("ஆங்கில")) return SVG_KALASH(size);
    if (t.includes("ஆங்கில") || t.includes("யுகாதி")) return SVG_STAR(size);
    if (t.includes("தீபாவளி") || t.includes("கார்த்திகை")) return SVG_LAMP(size);
    if (t.includes("விநாயகர்") || t.includes("சதுர்த்தி")) return SVG_GANESHA(size);
    if (t.includes("கிருஷ்ண") || t.includes("கோகுலாஷ்டமி")) return SVG_FLUTE(size);
    if (t.includes("ராம நவமி") || t.includes("விஜயதசமி")) return SVG_BOW(size);
    if (t.includes("ஆயுத பூஜை") || t.includes("சரஸ்வதி")) return SVG_BOOKS(size);
    if (t.includes("ஏகாதசி") || t.includes("புரட்டாசி") || t.includes("அனுமத்")) return SVG_NAMAM(size);
    if (t.includes("வரலட்சுமி") || t.includes("ஆடிப் பூரம்") || t.includes("காரடையான்") || t.includes("நவராத்திரி") || t.includes("ஆவணி அவிட்டம்") || t.includes("காயத்ரி") || t.includes("மகாவீர்")) return SVG_LOTUS(size);
    if (t.includes("அட்சய")) return SVG_COIN(size);
    if (t.includes("ஆடிப் பெருக்கு")) return SVG_RIVER(size);
    if (t.includes("ரம்ஜான்") || t.includes("பக்ரீத்") || t.includes("மொஹரம்") || t.includes("மிலாது")) return SVG_ISLAM(size);
    if (t.includes("புனித வெள்ளி") || t.includes("ஈஸ்டர்")) return SVG_CROSS(size);
    if (t.includes("கிறிஸ்துமஸ்")) return SVG_XMAS(size);
    if (t.includes("மே தினம்")) return SVG_GEAR(size);
    if (t.includes("வங்கி")) return SVG_BANK(size);
    if (t.includes("அக்னி") || t.includes("ரத சப்தமி") || t.includes("ஆடிப் பிறப்பு")) return SVG_SUN(size);
    if (t.includes("அமாவாசை")) return SVG_AMAVASAI(size);
    if (t.includes("பௌர்ணமி")) return SVG_POURNAMI(size);
    if (t.includes("வாஸ்து")) return SVG_VAASTU(size);
    if (t.includes("கரிநாள்")) return SVG_KARI(size);
    return SVG_STAR(size);
  }

  function _imgTag(fname, alt) {
    return `<img class="cell-art-img" src="./assets/${fname}" alt="${alt}">`;
  }

  function getCellArtworks(rec) {
    const fest = rec.festival ? rec.festival.ta : "";
    const hol = rec.holiday ? rec.holiday.ta : "";
    const vlist = rec.virathams || [];
    const txt = `${fest} ${hol} ${vlist.join(" ")}`.trim();
    const muh = rec.muhurtham || "";
    const seen = new Set();
    const icons = [];

    const addIcon = (key, markup) => {
      if (markup && !seen.has(key)) {
        seen.add(key);
        icons.push(markup);
      }
    };

    if (rec.month === 1 && rec.day === 1) {
      addIcon("hny", _svg('<rect x="2" y="4" width="20" height="16" rx="3" fill="#FEF3C7" stroke="#D97706" stroke-width="1.4"/><text x="12" y="13" text-anchor="middle" font-size="6.5" font-weight="900" fill="#B45309">HAPPY</text><text x="12" y="19" text-anchor="middle" font-size="5" font-weight="800" fill="#DC2626">NEW YR</text>', 26, "cell-art-svg"));
    }
    if (txt.includes("குடியரசு") || txt.includes("சுதந்திர") || txt.includes("காந்தி")) addIcon("flag", SVG_FLAG(24).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("ரம்ஜான்") || txt.includes("பக்ரீத்") || txt.includes("மொஹரம்") || txt.includes("மிலாது")) addIcon("islam", SVG_ISLAM(22).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("கிறிஸ்துமஸ்")) addIcon("xmas", SVG_XMAS(24).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("புனித வெள்ளி") || txt.includes("ஈஸ்டர்")) addIcon("cross", SVG_CROSS(22).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("மாட்டுப் பொங்கல்")) addIcon("cow", SVG_COW(24).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("பொங்கல்") || txt.includes("உழவர்")) addIcon("pongal", _imgTag("pongal.png", "Pongal"));
    if (txt.includes("போகி")) addIcon("bonfire", SVG_BONFIRE(22).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("கிருஷ்ண") || txt.includes("கோகுலாஷ்டமி")) addIcon("krishna", _imgTag("krishna.png", "Krishna"));
    if (txt.includes("தீபாவளி") || txt.includes("கார்த்திகை")) addIcon("lamp", _imgTag("lamp.png", "Deepam"));
    if (txt.includes("தமிழ்ப் புத்தாண்டு") || txt.includes("யுகாதி")) addIcon("kalash", SVG_KALASH(24).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("விநாயகர்") || txt.includes("சதுர்த்தி")) addIcon("ganesha", _imgTag("ganesha.png", "Ganesha"));
    if (txt.includes("தைப்பூசம்") || txt.includes("பங்குனி உத்திரம்") || txt.includes("வைகாசி விசாகம்") || txt.includes("ஆடி கிருத்திகை") || txt.includes("சூரசம்ஹாரம்") || txt.includes("திருக்கல்யாணம்") || txt.includes("சஷ்டி")) addIcon("murugan", _imgTag("murugan.png", "Murugan"));
    if (txt.includes("வரலட்சுமி") || txt.includes("ஆயுத பூஜை") || txt.includes("விஜயதசமி") || txt.includes("ஆடிப் பூரம்") || txt.includes("நவராத்திரி") || txt.includes("காரடையான்") || txt.includes("அட்சய")) addIcon("lakshmi", _imgTag("lakshmi.png", "Lakshmi"));
    if (txt.includes("சிவராத்திரி") || txt.includes("ஆனி திருமஞ்சனம்")) addIcon("shiva", _imgTag("shiva.png", "Shiva"));
    if (txt.includes("பிரதோஷம்")) addIcon("nandi", _imgTag("nandi.png", "Nandi"));
    if (txt.includes("ஏகாதசி") || txt.includes("புரட்டாசி") || txt.includes("அனுமத்") || txt.includes("ராம நவமி") || txt.includes("ஆவணி அவிட்டம்") || (rec.nak_ta || "").includes("திருவோணம்")) addIcon("perumal", _imgTag("perumal.png", "Perumal"));
    if (txt.includes("ஆடிப் பெருக்கு")) addIcon("river", SVG_RIVER(22).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("அக்னி") || txt.includes("ரத சப்தமி") || txt.includes("ஆடிப் பிறப்பு")) addIcon("sun", SVG_SUN(22).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (txt.includes("மே தினம்")) addIcon("gear", SVG_GEAR(20).replace('class="ev-svg"', 'class="cell-art-svg"'));
    if (!icons.length && txt.includes("வங்கி")) addIcon("bank", SVG_BANK(20).replace('class="ev-svg"', 'class="cell-art-svg"'));

    if (txt.includes("சந்திர தரிசனம்")) addIcon("chandra", SVG_CHANDRA_DARISANAM(22).replace('class="ev-svg"', 'class="cell-art-svg"'));

    // Actual Subha Muhurtham day -> Mangalsutra / Thirumangalyam cell icon
    if (muh === "V") addIcon("mangalsutra", SVG_MANGALSUTRA_VALAR(21).replace('class="ev-svg"', 'class="cell-art-svg"'));
    else if (muh === "T") addIcon("mangalsutra", SVG_MANGALSUTRA_THEI(21).replace('class="ev-svg"', 'class="cell-art-svg"'));

    return icons;
  }

  function getCellArtwork(rec) {
    return getCellArtworks(rec).join("");
  }

  global.AKVP_Icons = {
    SVG_AMAVASAI, SVG_POURNAMI, SVG_CHANDRA_DARISANAM, SVG_MANGALSUTRA_VALAR, SVG_MANGALSUTRA_THEI,
    SVG_PANDAL_VALAR, SVG_PANDAL_THEI,
    SVG_VAASTU, SVG_GOPURAM, SVG_SUN, SVG_LAMP, SVG_ECLIPSE,
    SVG_KALASH, SVG_STAR, SVG_TRISHUL, SVG_NAMAM, SVG_GANESHA, SVG_VEL,
    SVG_CAKE, SVG_RINGS, SVG_CONFETTI,
    getEventIcon, getCellArtworks, getCellArtwork, getMemorySvg
  };
})(typeof window !== "undefined" ? window : globalThis);
