(function () {
  "use strict";

  const MONTH_NAMES = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
  ];

  const THEME_META = {
    maroon_gold:     { label: "Maroon & Gold",    color: "#7C131D" },
    navy_gold:       { label: "Navy & Gold",      color: "#1E3A8A" },
    emerald_gold:    { label: "Emerald & Gold",   color: "#065F46" },
    plum_rosegold:   { label: "Plum & Rose",      color: "#701A75" },
    classic_crimson: { label: "Classic Crimson",  color: "#991B1B" },
    royal_saffron:   { label: "Royal Saffron",    color: "#9A3412" },
    peacock_teal:    { label: "Peacock Teal",     color: "#0F766E" },
    indigo_silver:   { label: "Indigo & Silver",  color: "#312E81" },
    temple_bronze:   { label: "Temple Bronze",    color: "#78350F" },
    rose_copper:     { label: "Lotus & Copper",   color: "#9D174D" },
    slate_platinum:  { label: "Slate Platinum",   color: "#1E293B" },
    forest_olive:    { label: "Forest Olive",     color: "#365314" }
  };

  const MEMORY_ICON_CHOICES = [
    { id: "auto",     emoji: "✨", label: "Auto" },
    { id: "cake",     emoji: "🎂", label: "Cake" },
    { id: "rings",    emoji: "💍", label: "Rings" },
    { id: "heart",    emoji: "❤️", label: "Heart" },
    { id: "lamp",     emoji: "🪔", label: "Lamp" },
    { id: "flower",   emoji: "🪷", label: "Flower" },
    { id: "family",   emoji: "👨‍👩‍👧", label: "Family" },
    { id: "crown",    emoji: "👑", label: "Crown" },
    { id: "star",     emoji: "⭐", label: "Star" },
    { id: "confetti", emoji: "🎉", label: "Party" }
  ];

  const DEFAULT_SETTINGS = {
    year: 2027,
    calendar_name: "AKVP",
    calendar_subtitle: "தமிழ் மாத காலண்டர்  •  TAMIL MONTHLY WALL CALENDAR",
    tamil_sub_custom: "",
    title_font: "Castellar",
    title_font_pt: 31,
    title_bold: true,
    title_italic: false,
    title_underline: false,
    title_style_fx: "gradient",
    location: { name: "சென்னை", lat: 13.0827, lon: 80.2707, tz_offset_min: 330 },
    banner_text_align: "center",
    banner_text_x: 0,
    banner_text_y: 0,
    banner_bg_mode: "theme",
    banner_bg_image: "",
    banner_bg_opacity: 0.9,
    banner_color_1: "#FFFDF8",
    banner_color_2: "#EED5A3",
    title_color: "",
    sub_color: "",
    placed_logos: [{ id: "pl_1", logo_id: "gopuram", shape: "badge", size_cm: 0.90, x: 6, y: 50 }],
    custom_banner_texts: [],
    theme: "maroon_gold",
    paper_size: "21x30.5cm",
    banner_mode: "color_sketch",
    banner_frame: "matted",
    banner_height_cm: 3.7,
    banner_pic_width_cm: 4.15,
    banner_pic_height_cm: 3.4,
    pic_frame_px: 2,
    pic_radius_px: 8,
    empty_cell_timings: true,
    show_year_badge: true,
    grid_orientation: "vertical",
    banner_assignments: {},
    banner_adjustments: {},
    logo_id: "gopuram",
    grid_height_cm: 16.6,
    date_font_pt: 47.5,
    tamil_date_pt: 7.5,
    cell_text_pt: 4.4,
    icon_size_cm: 1.02,
    icon_pos_x: 0.0,
    icon_pos_y: 0.0,
    almanac_font_pt: 5.75
  };

  const LAYOUT_DEFAULTS = {
    banner_height_cm: 3.7,
    banner_pic_width_cm: 4.15,
    banner_pic_height_cm: 3.4,
    pic_frame_px: 2,
    pic_radius_px: 8,
    grid_height_cm: 16.6,
    date_font_pt: 47.5,
    tamil_date_pt: 7.5,
    cell_text_pt: 4.4,
    icon_size_cm: 1.02,
    icon_pos_x: 0.0,
    icon_pos_y: 0.0,
    almanac_font_pt: 5.75,
    title_font_pt: 31
  };

  const DEFAULT_MEMORIES = [
    { id: "sample_1", month: 1, day: 15, year: null, title: "Happy Birthday Priya", category: "birthday", icon_id: "cake", photo_id: "" },
    { id: "sample_2", month: 5, day: 12, year: null, title: "Happy Anniversary Appa", category: "anniversary", icon_id: "rings", photo_id: "" }
  ];

  const state = {
    settings: { ...DEFAULT_SETTINGS },
    memories: [...DEFAULT_MEMORIES],
    assetsStore: {
      customBanners: [],
      bannerOverrides: {},
      customLogos: [],
      memoryPics: [],
      customFonts: [],
      bannerBgs: []
    },
    activeMonth: 1,
    editingMemoryId: null,
    selectedMemIcon: "auto",
    selectedMemPhotoId: ""
  };

  const cropCtx = {
    mode: null,
    bannerId: null,
    photoId: null,
    rawDataUrl: null,
    fileName: "",
    aspect: 540 / 460,
    box: { x: 0.1, y: 0.05, w: 0.8, h: 0.85 }
  };

  let saveTimer = null;
  let renderTimer = null;

  function setStatus(text, busy = false) {
    const pill = document.getElementById("statusPill");
    pill.textContent = text;
    pill.classList.toggle("busy", busy);
  }

  function persistAll() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      AKVP_Storage.saveAllState({
        settings: state.settings,
        memories: state.memories,
        assetsStore: state.assetsStore
      });
    }, 200);
  }

  function scheduleRender(delay = 80) {
    persistAll();
    clearTimeout(renderTimer);
    renderTimer = setTimeout(renderPreview, delay);
  }

  function getEffectiveMonthForBanner() {
    return state.activeMonth === "all" ? 1 : parseInt(state.activeMonth, 10);
  }

  function getMonthBannerAdjustment(m) {
    return (state.settings.banner_adjustments || {})[String(m)] || { pos_x: 50, pos_y: 30, zoom: 1.0 };
  }

  function applyLiveBannerPos() {
    const m = getEffectiveMonthForBanner();
    const adj = getMonthBannerAdjustment(m);
    const imgEl = document.querySelector(`.month-page[data-month="${m}"] .hero-portrait`);
    if (imgEl) {
      imgEl.style.objectPosition = `${adj.pos_x}% ${adj.pos_y}%`;
      imgEl.style.transform = `scale(${adj.zoom})`;
      imgEl.style.transformOrigin = `${adj.pos_x}% ${adj.pos_y}%`;
    }
  }

  function applyLiveCssVars() {
    const canvas = document.getElementById("calendarCanvas");
    const s = state.settings;
    if (!canvas) return;
    const datePt = parseFloat(s.date_font_pt || 47.5);
    canvas.style.setProperty("--cal-title-pt", `${s.title_font_pt || 31}pt`);
    canvas.style.setProperty("--cal-title-weight", s.title_bold !== false ? "900" : "500");
    canvas.style.setProperty("--cal-title-style", s.title_italic ? "italic" : "normal");
    canvas.style.setProperty("--cal-title-decor", s.title_underline ? "underline" : "none");
    canvas.style.setProperty("--cal-banner-h", `${s.banner_height_cm || 3.7}cm`);
    canvas.style.setProperty("--cal-pic-w", `${s.banner_pic_width_cm || 4.15}cm`);
    canvas.style.setProperty("--cal-pic-h", `${s.banner_pic_height_cm || 3.4}cm`);
    canvas.style.setProperty("--cal-pic-pad", `${s.pic_frame_px != null ? s.pic_frame_px : 2}px`);
    canvas.style.setProperty("--cal-pic-rad", `${s.pic_radius_px != null ? s.pic_radius_px : 8}px`);
    canvas.style.setProperty("--cal-grid-h", `${s.grid_height_cm || 16.6}cm`);
    canvas.style.setProperty("--cal-date-pt", `${datePt}pt`);
    canvas.style.setProperty("--cal-date6-pt", `${(datePt * 0.84).toFixed(1)}pt`);
    canvas.style.setProperty("--cal-tdate-pt", `${s.tamil_date_pt || 7.5}pt`);
    canvas.style.setProperty("--cal-cell-pt", `${s.cell_text_pt || 4.4}pt`);
    canvas.style.setProperty("--cal-icon-cm", `${s.icon_size_cm || 1.02}cm`);
    canvas.style.setProperty("--cal-icon-x", `${s.icon_pos_x != null ? s.icon_pos_x : 0}cm`);
    canvas.style.setProperty("--cal-icon-y", `${s.icon_pos_y != null ? s.icon_pos_y : 0}cm`);
    canvas.style.setProperty("--cal-alm-pt", `${s.almanac_font_pt || 5.75}pt`);
  }

  function renderPreview(forceMonthParam = null) {
    setStatus("Computing...", true);
    const year = Math.max(1900, Math.min(2100, parseInt(state.settings.year, 10) || 2027));
    state.settings.year = year;
    const yearData = AKVP_Panchangam.computeYearPanchangam(year, state.settings.location);
    const mTarget = forceMonthParam !== null ? forceMonthParam : state.activeMonth;
    const mList = mTarget === "all"
      ? [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
      : [Math.max(1, Math.min(12, parseInt(mTarget, 10) || 1))];

    const css = AKVP_Renderer.buildCalendarCss(state.settings, state.assetsStore);
    const html = mList.map((m) =>
      AKVP_Renderer.renderMonthHtml(yearData[String(m)], state.settings, state.memories, state.assetsStore)
    ).join("");

    document.getElementById("calendarDynamicStyle").textContent = css;
    document.getElementById("calendarCanvas").innerHTML = html;
    applyLiveCssVars();
    setStatus(`Ready (${year})`, false);
  }

  function getBannerList() {
    const list = [];
    for (const cb of (state.assetsStore.customBanners || [])) {
      list.push({ id: cb.id, label: cb.label, thumb: cb.variants.color_sketch });
    }
    return list;
  }

  function renderBannerGallery() {
    const m = getEffectiveMonthForBanner();
    document.getElementById("activeMonthLabel").textContent = MONTH_NAMES[m - 1].slice(0, 3);
    const assign = state.settings.banner_assignments || {};
    const selectedId = assign[String(m)] || "";
    const gal = document.getElementById("bannerGallery");
    gal.innerHTML = "";
    const banners = getBannerList();
    if (!banners.length) {
      gal.innerHTML = `<div style="grid-column:1/-1;padding:12px;text-align:center;font-size:11.5px;color:#94a3b8;">No banner photos uploaded yet. Click <b>+ Upload Photo(s)</b> above to add your own portrait.</div>`;
      return;
    }

    for (const b of banners) {
      const div = document.createElement("div");
      div.className = "banner-item" + (b.id === selectedId ? " active" : "");
      div.title = `Assign ${b.label} to ${MONTH_NAMES[m - 1]}`;
      div.innerHTML = `<button type="button" class="banner-del-btn" title="Delete ${escHtml(b.label)}">✕</button><img src="${b.thumb}" alt="${escHtml(b.label)}"><span>${escHtml(b.label)}</span>`;
      const delBtn = div.querySelector(".banner-del-btn");
      delBtn.onclick = (ev) => {
        ev.stopPropagation();
        state.assetsStore.customBanners = (state.assetsStore.customBanners || []).filter((cb) => cb.id !== b.id);
        const curAssign = state.settings.banner_assignments || {};
        for (const k of Object.keys(curAssign)) {
          if (curAssign[k] === b.id) curAssign[k] = "";
        }
        persistAll();
        renderBannerGallery();
        scheduleRender(30);
      };
      div.onclick = () => {
        if (!state.settings.banner_assignments) state.settings.banner_assignments = {};
        state.settings.banner_assignments[String(m)] = b.id;
        if (state.settings.banner_mode === "none") {
          state.settings.banner_mode = "color_sketch";
          document.getElementById("bannerModeSelect").value = "color_sketch";
        }
        renderBannerGallery();
        scheduleRender(30);
      };
      gal.appendChild(div);
    }
  }

  function syncBannerPosSliders() {
    const m = getEffectiveMonthForBanner();
    document.getElementById("posMonthLabel").textContent = MONTH_NAMES[m - 1].slice(0, 3);
    const adj = getMonthBannerAdjustment(m);
    document.getElementById("posXSlider").value = adj.pos_x;
    document.getElementById("valPosX").textContent = `${adj.pos_x}%`;
    document.getElementById("posYSlider").value = adj.pos_y;
    document.getElementById("valPosY").textContent = `${adj.pos_y}%`;
    const zPct = Math.round((adj.zoom || 1.0) * 100);
    document.getElementById("picZoomSlider").value = zPct;
    document.getElementById("valPicZoom").textContent = `${zPct}%`;
  }

  function renderThemes() {
    const wrap = document.getElementById("themeSwatches");
    wrap.innerHTML = "";
    for (const key of Object.keys(AKVP_Renderer.THEMES)) {
      const meta = THEME_META[key] || { label: key, color: "#7C131D" };
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "theme-card" + (state.settings.theme === key ? " active" : "");
      btn.innerHTML = `<span class="swatch-dot" style="background:${meta.color}"></span><span>${meta.label}</span>`;
      btn.onclick = () => {
        state.settings.theme = key;
        renderThemes();
        scheduleRender(30);
      };
      wrap.appendChild(btn);
    }
  }

  function renderFontsAndLogos() {
    const fSel = document.getElementById("titleFontSelect");
    const builtInOpts = Object.keys(AKVP_Renderer.FONT_CSS_MAP).map((f) => `<option value="${f}">${f}</option>`);
    const customOpts = (state.assetsStore.customFonts || []).map((cf) => `<option value="custom:${escHtml(cf.id)}">Imported: ${escHtml(cf.label)}</option>`);
    fSel.innerHTML = builtInOpts.concat(customOpts).join("");
    fSel.value = state.settings.title_font || "Castellar";
    renderPlacedLogosList();
    renderBannerBgOptions();
  }

  function renderBannerBgOptions() {
    const bSel = document.getElementById("bannerBgSelect");
    if (!bSel) return;
    const bgs = state.assetsStore.bannerBgs || [];
    if (!bgs.length) {
      bSel.innerHTML = `<option value="">-- No Image Imported --</option>`;
    } else {
      bSel.innerHTML = bgs.map((b) => `<option value="${escHtml(b.id)}">${escHtml(b.label)}</option>`).join("");
      if (!state.settings.banner_bg_image && bgs[0]) state.settings.banner_bg_image = bgs[0].id;
      bSel.value = state.settings.banner_bg_image || bgs[0].id;
    }
    const imgBox = document.getElementById("bannerBgImgBox");
    if (imgBox) imgBox.style.display = (state.settings.banner_bg_mode === "image") ? "block" : "none";
  }

  function getAvailableLogoChoices() {
    return [
      { id: "gopuram", label: "Temple Gopuram" },
      ...(state.assetsStore.customLogos || []).map((l) => ({ id: l.id, label: l.label }))
    ];
  }

  const LOGO_ALIGN_PRESETS = {
    "":          null,
    top_left:    { x: 7,  y: 18 },
    top_center:  { x: 50, y: 15 },
    top_right:   { x: 70, y: 18 },
    mid_left:    { x: 7,  y: 50 },
    center:      { x: 50, y: 50 },
    mid_right:   { x: 70, y: 50 },
    bot_left:    { x: 7,  y: 82 },
    bot_right:   { x: 70, y: 82 }
  };

  function renderPlacedLogosList() {
    const list = document.getElementById("placedLogosList");
    if (!list) return;
    if (!Array.isArray(state.settings.placed_logos)) state.settings.placed_logos = [];
    const placed = state.settings.placed_logos;
    if (!placed.length) {
      list.innerHTML = `<p class="help-txt" style="margin:4px 0 0;">No logos on banner yet. Click "+ Add Logo on Banner" above.</p>`;
      return;
    }
    const choices = getAvailableLogoChoices();
    list.innerHTML = "";
    placed.forEach((item, idx) => {
      const card = document.createElement("div");
      card.className = "dyn-item-card";
      const opts = choices.map((c) => `<option value="${escHtml(c.id)}" ${c.id === item.logo_id ? "selected" : ""}>${escHtml(c.label)}</option>`).join("");
      const curShp = item.shape || (item.logo_id === "gopuram" ? "badge" : "none");
      card.innerHTML = `
        <div class="dyn-row" style="margin-top:0;">
          <select class="ctrl-input pl-src" style="flex:1.1;">${opts}</select>
          <select class="ctrl-input pl-shape" style="flex:0.9;" title="Logo Frame Shape">
            <option value="badge" ${curShp === "badge" ? "selected" : ""}>Badge Frame</option>
            <option value="circle" ${curShp === "circle" ? "selected" : ""}>Circle Frame</option>
            <option value="square" ${curShp === "square" ? "selected" : ""}>White Box</option>
            <option value="none" ${curShp === "none" ? "selected" : ""}>Plain (No Box)</option>
          </select>
          <select class="ctrl-input pl-align" style="flex:0.9;">
            <option value="">Align...</option>
            <option value="top_left">Top Left</option>
            <option value="top_center">Top Center</option>
            <option value="top_right">Top Right</option>
            <option value="mid_left">Mid Left</option>
            <option value="center">Center</option>
            <option value="mid_right">Mid Right</option>
            <option value="bot_left">Bottom Left</option>
            <option value="bot_right">Bottom Right</option>
          </select>
          <button type="button" class="icon-btn del pl-del">✕</button>
        </div>
        <div class="dyn-row">
          <span style="font-size:10.5px;color:#cbd5e1;">Size</span>
          <input type="range" class="pl-sz" min="0.3" max="8.0" step="0.05" value="${item.size_cm ?? 0.9}" style="flex:1;">
          <input type="number" class="ctrl-input pl-sz-num" min="0.3" max="8.0" step="0.05" value="${item.size_cm ?? 0.9}" style="width:52px;padding:3px 4px;">
          <span style="font-size:10.5px;color:#cbd5e1;">X</span>
          <input type="number" class="ctrl-input pl-x" min="0" max="100" value="${Math.round(item.x ?? 8)}" style="width:52px;padding:3px 4px;">
          <span style="font-size:10.5px;color:#cbd5e1;">Y</span>
          <input type="number" class="ctrl-input pl-y" min="0" max="100" value="${Math.round(item.y ?? 50)}" style="width:52px;padding:3px 4px;">
        </div>`;
      card.querySelector(".pl-src").onchange = (e) => { item.logo_id = e.target.value; scheduleRender(20); };
      card.querySelector(".pl-shape").onchange = (e) => { item.shape = e.target.value; scheduleRender(20); };
      card.querySelector(".pl-align").onchange = (e) => {
        const pt = LOGO_ALIGN_PRESETS[e.target.value];
        if (pt) {
          item.x = pt.x; item.y = pt.y;
          card.querySelector(".pl-x").value = pt.x;
          card.querySelector(".pl-y").value = pt.y;
          scheduleRender(20);
        }
      };
      card.querySelector(".pl-sz").oninput = (e) => {
        item.size_cm = parseFloat(e.target.value);
        const sn = card.querySelector(".pl-sz-num");
        if (sn) sn.value = item.size_cm;
        const el = document.querySelector(`.banner-placed-logo[data-logo-idx="${idx}"]`);
        if (el) { el.style.width = `${item.size_cm}cm`; el.style.height = `${item.size_cm}cm`; }
        persistAll();
      };
      card.querySelector(".pl-sz-num").onchange = (e) => {
        item.size_cm = Math.max(0.2, Math.min(12.0, parseFloat(e.target.value) || 0.9));
        card.querySelector(".pl-sz").value = item.size_cm;
        const el = document.querySelector(`.banner-placed-logo[data-logo-idx="${idx}"]`);
        if (el) { el.style.width = `${item.size_cm}cm`; el.style.height = `${item.size_cm}cm`; }
        persistAll();
      };
      card.querySelector(".pl-x").onchange = (e) => { item.x = Math.max(0, Math.min(100, parseFloat(e.target.value) || 0)); scheduleRender(20); };
      card.querySelector(".pl-y").onchange = (e) => { item.y = Math.max(0, Math.min(100, parseFloat(e.target.value) || 0)); scheduleRender(20); };
      card.querySelector(".pl-del").onclick = () => {
        state.settings.placed_logos.splice(idx, 1);
        renderPlacedLogosList(); scheduleRender(20);
      };
      list.appendChild(card);
    });
  }

  function renderExtraTextsList() {
    const list = document.getElementById("extraTextsList");
    if (!list) return;
    if (!Array.isArray(state.settings.custom_banner_texts)) state.settings.custom_banner_texts = [];
    const extras = state.settings.custom_banner_texts;
    if (!extras.length) {
      list.innerHTML = `<p class="help-txt" style="margin:4px 0 0;">Add custom shop names, temple mottos, phone numbers, or greetings anywhere on the banner.</p>`;
      return;
    }
    list.innerHTML = "";
    extras.forEach((item, idx) => {
      const card = document.createElement("div");
      card.className = "dyn-item-card";
      card.innerHTML = `
        <div class="dyn-row" style="margin-top:0;">
          <input type="text" class="ctrl-input tx-val" value="${escHtml(item.text || "")}" placeholder="Custom text (any language)..." style="flex:1;">
          <button type="button" class="icon-btn del tx-del">✕</button>
        </div>
        <div class="dyn-row">
          <button type="button" class="style-btn tx-b ${item.bold !== false ? "active" : ""}"><b>B</b></button>
          <button type="button" class="style-btn tx-i ${item.italic ? "active" : ""}"><i>I</i></button>
          <input type="color" class="color-pick tx-col" value="${item.color || "#5B0A12"}">
          <span style="font-size:10.5px;color:#cbd5e1;">Pt</span>
          <input type="number" class="ctrl-input tx-pt" min="6" max="60" value="${item.font_pt || 10}" style="width:50px;padding:3px 4px;">
          <span style="font-size:10.5px;color:#cbd5e1;">X</span>
          <input type="number" class="ctrl-input tx-x" min="0" max="100" value="${Math.round(item.x ?? 50)}" style="width:48px;padding:3px 4px;">
          <span style="font-size:10.5px;color:#cbd5e1;">Y</span>
          <input type="number" class="ctrl-input tx-y" min="0" max="100" value="${Math.round(item.y ?? 88)}" style="width:48px;padding:3px 4px;">
        </div>`;
      card.querySelector(".tx-val").oninput = (e) => { item.text = e.target.value; scheduleRender(100); };
      card.querySelector(".tx-b").onclick = (e) => { item.bold = (item.bold === false); e.currentTarget.classList.toggle("active", item.bold); scheduleRender(20); };
      card.querySelector(".tx-i").onclick = (e) => { item.italic = !item.italic; e.currentTarget.classList.toggle("active", item.italic); scheduleRender(20); };
      card.querySelector(".tx-col").oninput = (e) => { item.color = e.target.value; scheduleRender(40); };
      card.querySelector(".tx-pt").onchange = (e) => { item.font_pt = Math.max(6, Math.min(60, parseFloat(e.target.value) || 10)); scheduleRender(20); };
      card.querySelector(".tx-x").onchange = (e) => { item.x = Math.max(0, Math.min(100, parseFloat(e.target.value) || 0)); scheduleRender(20); };
      card.querySelector(".tx-y").onchange = (e) => { item.y = Math.max(0, Math.min(100, parseFloat(e.target.value) || 0)); scheduleRender(20); };
      card.querySelector(".tx-del").onclick = () => {
        state.settings.custom_banner_texts.splice(idx, 1);
        renderExtraTextsList(); scheduleRender(20);
      };
      list.appendChild(card);
    });
  }

  function renderPicSizeHint() {
    const box = document.getElementById("picSizeHint");
    if (!box) return;
    const s = state.settings;
    const bh = parseFloat(s.banner_height_cm || 3.7);
    const pw = parseFloat(s.banner_pic_width_cm || 4.15);
    const ph = Math.min(Math.max(1.2, bh - 0.14), parseFloat(s.banner_pic_height_cm || Math.max(1.2, bh - 0.28)));
    const ps = AKVP_Renderer.PAPER_SIZES[s.paper_size] || AKVP_Renderer.PAPER_SIZES["21x30.5cm"];
    const iw = parseFloat(ps[3]), ih = parseFloat(ps[4]);
    const isLand = iw > ih * 1.08;
    const paperScale = isLand ? Math.min(iw / 32.0, ih / 22.4) : Math.min(iw / 20.18, ih / 29.66);
    const physPicW = (pw * paperScale).toFixed(2);
    const physPicH = (ph * paperScale).toFixed(2);
    const pxW = Math.round((pw * paperScale / 2.54) * 300);
    const pxH = Math.round((ph * paperScale / 2.54) * 300);
    const banW = Math.round((iw / 2.54) * 300);
    const banH = Math.round(((bh * paperScale) / 2.54) * 300);
    box.innerHTML = `<strong>Banner &amp; Pic Size Guide (at 300 DPI print):</strong><br>` +
      `• Portrait Frame: <b>${physPicW} × ${physPicH} cm</b> (${(physPicW/2.54).toFixed(2)} × ${(physPicH/2.54).toFixed(2)} in)<br>` +
      `• Recommended Pic Upload: <b>≥ ${Math.max(540, pxW)} × ${Math.max(460, pxH)} px</b> (Ratio ${(pw/ph).toFixed(2)}:1)<br>` +
      `• Full Banner Strip: <b>${banW} × ${banH} px</b>`;
  }

  function autoFitZoom() {
    const scroller = document.querySelector(".preview-stage-scroll");
    const pageEl = document.querySelector(".month-page");
    if (!scroller || !pageEl) return;
    const availW = Math.max(240, scroller.clientWidth - 28);
    const pageW = pageEl.offsetWidth || 760;
    let pct = Math.floor((availW / pageW) * 100);
    pct = Math.max(25, Math.min(115, Math.round(pct / 5) * 5));
    document.getElementById("zoomSlider").value = pct;
    applyZoom(pct);
  }

  function syncControlsFromSettings() {
    const s = state.settings;
    document.getElementById("yearInput").value = s.year || 2027;
    document.getElementById("paperSizeSelect").value = s.paper_size || "21x30.5cm";
    document.getElementById("calNameInput").value = s.calendar_name || "AKVP";
    document.getElementById("calSubInput").value = s.calendar_subtitle || "";
    document.getElementById("tamilSubInput").value = s.tamil_sub_custom || "";
    document.getElementById("titleFontSelect").value = s.title_font || "Castellar";
    document.getElementById("titleBoldBtn").classList.toggle("active", s.title_bold !== false);
    document.getElementById("titleItalicBtn").classList.toggle("active", Boolean(s.title_italic));
    const uBtn = document.getElementById("titleUnderlineBtn");
    if (uBtn) uBtn.classList.toggle("active", Boolean(s.title_underline));
    const fxSel = document.getElementById("titleStyleFxSelect");
    if (fxSel) fxSel.value = s.title_style_fx || "gradient";
    document.getElementById("bannerModeSelect").value = s.banner_mode || "color_sketch";
    document.getElementById("bannerFrameSelect").value = s.banner_frame || "matted";
    const eChk = document.getElementById("emptyCellTimingsChk");
    if (eChk) eChk.checked = (s.empty_cell_timings !== false);
    const ybChk = document.getElementById("showYearBadgeChk");
    if (ybChk) ybChk.checked = (s.show_year_badge !== false);
    const goSel = document.getElementById("gridOrientationSelect");
    if (goSel) goSel.value = s.grid_orientation || "vertical";

    document.querySelectorAll(".banner-align-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.align === (s.banner_text_align || "center"));
    });
    document.getElementById("txtOffXSlider").value = s.banner_text_x || 0;
    document.getElementById("valTxtOffX").textContent = `${s.banner_text_x || 0}%`;
    document.getElementById("txtOffYSlider").value = s.banner_text_y || 0;
    document.getElementById("valTxtOffY").textContent = `${s.banner_text_y || 0}%`;
    document.getElementById("bannerBgModeSelect").value = s.banner_bg_mode || "theme";
    renderBannerBgOptions();
    const bgOp = Math.round((s.banner_bg_opacity != null ? s.banner_bg_opacity : 0.9) * 100);
    const opSl = document.getElementById("bannerBgOpacitySlider");
    if (opSl) opSl.value = bgOp;
    const opLbl = document.getElementById("valBannerBgOp");
    if (opLbl) opLbl.textContent = `${bgOp}%`;
    document.getElementById("bannerColor1").value = s.banner_color_1 || "#FFFDF8";
    document.getElementById("bannerColor2").value = s.banner_color_2 || "#EED5A3";
    document.getElementById("titleColorPick").value = s.title_color || "#7C131D";
    document.getElementById("subColorPick").value = s.sub_color || "#5B0A12";
    renderExtraTextsList();
    renderPlacedLogosList();
    renderPicSizeHint();

    const loc = s.location || DEFAULT_SETTINGS.location;
    document.getElementById("locNameInput").value = loc.name || "சென்னை";
    document.getElementById("locLatInput").value = loc.lat != null ? loc.lat : 13.0827;
    document.getElementById("locLonInput").value = loc.lon != null ? loc.lon : 80.2707;
    const pSel = document.getElementById("locPresetSelect");
    const matchOpt = Array.from(pSel.options).find((o) => {
      const pts = o.value.split("|");
      return pts.length === 4 && Math.abs(parseFloat(pts[1]) - Number(loc.lat)) < 0.02 && Math.abs(parseFloat(pts[2]) - Number(loc.lon)) < 0.02;
    });
    pSel.value = matchOpt ? matchOpt.value : "custom";

    const sliders = [
      ["titlePtSlider", "valTitlePt", "title_font_pt", "pt"],
      ["bannerHSlider", "valBannerH", "banner_height_cm", "cm"],
      ["picWSlider", "valPicW", "banner_pic_width_cm", "cm"],
      ["picHSlider", "valPicH", "banner_pic_height_cm", "cm"],
      ["picFramePxSlider", "valPicFramePx", "pic_frame_px", "px"],
      ["picRadiusSlider", "valPicRadius", "pic_radius_px", "px"],
      ["gridHSlider", "valGridH", "grid_height_cm", "cm"],
      ["datePtSlider", "valDatePt", "date_font_pt", "pt"],
      ["tdatePtSlider", "valTdatePt", "tamil_date_pt", "pt"],
      ["cellPtSlider", "valCellPt", "cell_text_pt", "pt"],
      ["iconCmSlider", "valIconCm", "icon_size_cm", "cm"],
      ["iconXSlider", "valIconX", "icon_pos_x", "cm"],
      ["iconYSlider", "valIconY", "icon_pos_y", "cm"],
      ["almPtSlider", "valAlmPt", "almanac_font_pt", "pt"]
    ];
    for (const [elId, lblId, key, unit] of sliders) {
      const val = s[key] != null ? s[key] : LAYOUT_DEFAULTS[key];
      document.getElementById(elId).value = val;
      const lblEl = document.getElementById(lblId);
      if (lblEl) {
        if (lblEl.tagName === "INPUT") lblEl.value = val;
        else lblEl.textContent = `${val}${unit}`;
      }
    }

    document.querySelectorAll(".year-preset").forEach((btn) => {
      btn.classList.toggle("active", parseInt(btn.dataset.year, 10) === parseInt(s.year, 10));
    });
    renderThemes();
    renderBannerGallery();
    syncBannerPosSliders();
  }

  function renderMemIconPicker() {
    const grid = document.getElementById("memIconPicker");
    grid.innerHTML = "";
    for (const ic of MEMORY_ICON_CHOICES) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "ico-choice" + (state.selectedMemIcon === ic.id ? " active" : "");
      btn.innerHTML = `<span style="font-size:15px;line-height:1;">${ic.emoji}</span><span>${ic.label}</span>`;
      btn.onclick = () => {
        state.selectedMemIcon = ic.id;
        renderMemIconPicker();
      };
      grid.appendChild(btn);
    }
  }

  function renderMemPicSelector() {
    const bar = document.getElementById("memPicPreviewBar");
    const gal = document.getElementById("memPicGallery");
    const pics = state.assetsStore.memoryPics || [];
    const sel = pics.find((p) => p.id === state.selectedMemPhotoId);

    if (sel) {
      bar.innerHTML = `
        <img src="${sel.dataUrl}" alt="Selected">
        <div style="flex:1;min-width:0;font-size:11px;color:#f8fafc;">Family Photo Selected</div>
        <button type="button" id="cropMemExistingBtn" class="icon-btn">Crop</button>
        <button type="button" id="clearMemPicBtn" class="icon-btn del">Remove</button>
      `;
      document.getElementById("cropMemExistingBtn").onclick = () => openCropForExistingMemPic(sel);
      document.getElementById("clearMemPicBtn").onclick = () => {
        state.selectedMemPhotoId = "";
        renderMemPicSelector();
      };
    } else {
      bar.innerHTML = `<span class="help-txt" style="margin:0;">No photo selected — using icon above (upload Father, Mother, Wife or family pic!)</span>`;
    }

    gal.innerHTML = "";
    for (const p of pics) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "mem-pic-thumb" + (state.selectedMemPhotoId === p.id ? " active" : "");
      btn.title = p.label;
      btn.innerHTML = `<img src="${p.dataUrl}" alt="${escHtml(p.label)}">`;
      btn.onclick = () => {
        state.selectedMemPhotoId = p.id;
        renderMemPicSelector();
      };
      gal.appendChild(btn);
    }
  }

  function renderMemoriesList() {
    const list = document.getElementById("memoriesList");
    document.getElementById("memCount").textContent = String(state.memories.length);
    if (!state.memories.length) {
      list.innerHTML = `<p class="help-txt">No memories added yet. Add birthdays, anniversaries, or memorial dates above.</p>`;
      return;
    }
    const pics = state.assetsStore.memoryPics || [];
    const sorted = [...state.memories].sort((a, b) => (a.month - b.month) || (a.day - b.day));
    list.innerHTML = "";
    for (const mem of sorted) {
      const card = document.createElement("div");
      card.className = "mem-card";
      const picObj = mem.photo_id ? pics.find((p) => p.id === mem.photo_id) : null;
      if (picObj) {
        const img = document.createElement("img");
        img.className = "mem-thumb-mini";
        img.src = picObj.dataUrl;
        img.alt = "";
        card.appendChild(img);
      }

      const info = document.createElement("div");
      info.className = "mem-info";
      info.title = "Click to jump to this month";
      const mName = MONTH_NAMES[(mem.month || 1) - 1].slice(0, 3);
      const yrTxt = mem.year ? ` • ${mem.year} only` : " • Every Year";
      const icoMeta = MEMORY_ICON_CHOICES.find((x) => x.id === (mem.icon_id || "auto"));
      const tag = picObj ? "Photo" : (icoMeta ? icoMeta.emoji : mem.category);
      const occLabel = mem.category === "custom" ? (mem.custom_category || "Custom") : mem.category;
      info.innerHTML = `<div class="mem-title">${escHtml(mem.title)}</div><div class="mem-meta">${mName} ${mem.day} • ${tag} • ${escHtml(occLabel)}${yrTxt}</div>`;
      info.onclick = () => switchMonth(mem.month);

      const actions = document.createElement("div");
      actions.className = "mem-actions";
      const editBtn = document.createElement("button");
      editBtn.type = "button";
      editBtn.className = "icon-btn";
      editBtn.textContent = "Edit";
      editBtn.onclick = () => startEditMemory(mem);

      const delBtn = document.createElement("button");
      delBtn.type = "button";
      delBtn.className = "icon-btn del";
      delBtn.textContent = "✕";
      delBtn.onclick = () => {
        state.memories = state.memories.filter((x) => x.id !== mem.id);
        if (state.editingMemoryId === mem.id) resetMemoryForm();
        persistAll();
        renderMemoriesList();
        renderPreview();
    setTimeout(autoFitZoom, 60);
      };

      actions.append(editBtn, delBtn);
      card.append(info, actions);
      list.appendChild(card);
    }
  }

  function startEditMemory(mem) {
    state.editingMemoryId = mem.id;
    document.getElementById("memFormHeading").textContent = "Edit Memory";
    document.getElementById("memTitle").value = mem.title;
    document.getElementById("memMonth").value = String(mem.month);
    document.getElementById("memDay").value = String(mem.day);
    document.getElementById("memCat").value = mem.category || "birthday";
    const isCustomCat = (mem.category === "custom");
    document.getElementById("memCustomCatWrap").classList.toggle("hidden", !isCustomCat);
    document.getElementById("memCustomCat").value = mem.custom_category || "";
    document.getElementById("memYearMode").value = mem.year ? "specific" : "recurring";
    state.selectedMemIcon = mem.icon_id || "auto";
    state.selectedMemPhotoId = mem.photo_id || "";
    renderMemIconPicker();
    renderMemPicSelector();
    document.getElementById("memSaveBtn").textContent = "Update Memory";
    document.getElementById("memCancelBtn").classList.remove("hidden");
  }

  function resetMemoryForm() {
    state.editingMemoryId = null;
    document.getElementById("memFormHeading").textContent = "Add Memory / Special Day";
    document.getElementById("memTitle").value = "";
    state.selectedMemIcon = "auto";
    state.selectedMemPhotoId = "";
    renderMemIconPicker();
    renderMemPicSelector();
    document.getElementById("memSaveBtn").textContent = "+ Add Memory";
    document.getElementById("memCancelBtn").classList.add("hidden");
  }

  function switchMonth(monthVal) {
    state.activeMonth = monthVal === "all" ? "all" : parseInt(monthVal, 10);
    document.querySelectorAll(".m-pill").forEach((btn) => {
      const bv = btn.dataset.month === "all" ? "all" : parseInt(btn.dataset.month, 10);
      btn.classList.toggle("active", bv === state.activeMonth);
    });
    renderBannerGallery();
    syncBannerPosSliders();
    renderPreview();
    setTimeout(autoFitZoom, 60);
  }

  function applyZoom(pct) {
    document.getElementById("zoomVal").textContent = `${pct}%`;
    document.getElementById("previewScaleBox").style.transform = `scale(${pct / 100})`;
  }

  function escHtml(str) {
    return String(str == null ? "" : str).replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"
    }[c]));
  }

  /* ================= Interactive Crop Modal ================= */
  function layoutCropBox() {
    const img = document.getElementById("cropImg");
    const boxEl = document.getElementById("cropBox");
    const w = img.clientWidth, h = img.clientHeight;
    if (!w || !h) return;
    const b = cropCtx.box;
    boxEl.style.left = `${b.x * w}px`;
    boxEl.style.top = `${b.y * h}px`;
    boxEl.style.width = `${b.w * w}px`;
    boxEl.style.height = `${b.h * h}px`;
  }

  function resetCropBoxToCenter() {
    const img = document.getElementById("cropImg");
    const iw = img.naturalWidth || 1000, ih = img.naturalHeight || 1000;
    const targetRatio = cropCtx.aspect;
    const imgRatio = iw / ih;
    let nw, nh;
    if (imgRatio > targetRatio) {
      nh = 0.84; nw = (nh * ih * targetRatio) / iw;
    } else {
      nw = 0.84; nh = (nw * iw) / (targetRatio * ih);
    }
    cropCtx.box = {
      x: Math.max(0, (1 - nw) / 2),
      y: Math.max(0, (1 - nh) / 3),
      w: Math.min(1, nw),
      h: Math.min(1, nh)
    };
    layoutCropBox();
  }

  function openCropModal(title, srcUrl, aspect, showEffectRow) {
    cropCtx.aspect = aspect;
    document.getElementById("cropModalTitle").textContent = title;
    document.getElementById("cropMemEffectRow").classList.toggle("hidden", !showEffectRow);
    const img = document.getElementById("cropImg");
    img.onload = () => resetCropBoxToCenter();
    img.src = srcUrl;
    document.getElementById("cropModal").classList.remove("hidden");
  }

  function openCropForBanner() {
    const m = getEffectiveMonthForBanner();
    const bannerId = (state.settings.banner_assignments || {})[String(m)] || "";
    const cb = (state.assetsStore.customBanners || []).find((b) => b.id === bannerId);
    if (!cb || !cb.originalDataUrl) {
      alert("Please upload and select a banner photo first.");
      return;
    }
    cropCtx.mode = "banner";
    cropCtx.bannerId = bannerId;
    cropCtx.rawDataUrl = cb.originalDataUrl;
    openCropModal(`Crop Banner Portrait (${MONTH_NAMES[m - 1]})`, cb.originalDataUrl, 540 / 460, false);
  }

  async function openCropForNewMemPic(file) {
    cropCtx.mode = "mem_new";
    cropCtx.fileName = file.name.slice(0, 28);
    cropCtx.rawDataUrl = await AKVP_Effects.readFileAsDataUrl(file);
    openCropModal("Crop Loved One Portrait (1:1)", cropCtx.rawDataUrl, 1.0, true);
  }

  function openCropForExistingMemPic(picObj) {
    cropCtx.mode = "mem_existing";
    cropCtx.photoId = picObj.id;
    cropCtx.rawDataUrl = picObj.originalDataUrl || picObj.dataUrl;
    openCropModal("Re-Crop Family Portrait (1:1)", cropCtx.rawDataUrl, 1.0, true);
  }

  function bindCropInteractions() {
    const boxEl = document.getElementById("cropBox");
    const handleEl = document.getElementById("cropHandleSE");
    const imgEl = document.getElementById("cropImg");
    let dragType = null, startX = 0, startY = 0, startBox = null;

    boxEl.addEventListener("pointerdown", (e) => {
      if (e.target === handleEl) return;
      e.preventDefault();
      dragType = "move"; startX = e.clientX; startY = e.clientY;
      startBox = { ...cropCtx.box };
      boxEl.setPointerCapture(e.pointerId);
    });
    handleEl.addEventListener("pointerdown", (e) => {
      e.preventDefault(); e.stopPropagation();
      dragType = "resize"; startX = e.clientX; startY = e.clientY;
      startBox = { ...cropCtx.box };
      handleEl.setPointerCapture(e.pointerId);
    });
    window.addEventListener("pointermove", (e) => {
      if (!dragType) return;
      const iw = imgEl.clientWidth || 1, ih = imgEl.clientHeight || 1;
      const dx = (e.clientX - startX) / iw, dy = (e.clientY - startY) / ih;
      if (dragType === "move") {
        cropCtx.box.x = Math.max(0, Math.min(1 - startBox.w, startBox.x + dx));
        cropCtx.box.y = Math.max(0, Math.min(1 - startBox.h, startBox.y + dy));
      } else {
        let nw = Math.max(0.12, Math.min(1 - startBox.x, startBox.w + dx));
        let nh = (nw * iw) / (cropCtx.aspect * ih);
        if (startBox.y + nh > 1) {
          nh = 1 - startBox.y; nw = (nh * ih * cropCtx.aspect) / iw;
        }
        cropCtx.box.w = Math.max(0.08, nw);
        cropCtx.box.h = Math.max(0.08, nh);
      }
      layoutCropBox();
    });
    window.addEventListener("pointerup", () => { dragType = null; });

    document.getElementById("cropCenterBtn").onclick = resetCropBoxToCenter;
    document.getElementById("cropFullBtn").onclick = () => { cropCtx.box = { x: 0, y: 0, w: 1, h: 1 }; layoutCropBox(); };
    const closeModal = () => document.getElementById("cropModal").classList.add("hidden");
    document.getElementById("cropCloseBtn").onclick = closeModal;
    document.getElementById("cropCancelBtn").onclick = closeModal;

    document.getElementById("cropApplyBtn").onclick = async () => {
      const btn = document.getElementById("cropApplyBtn");
      btn.disabled = true; btn.textContent = "Processing Sketch...";
      try {
        if (cropCtx.mode === "banner") {
          const variants = await AKVP_Effects.processBannerImage(cropCtx.rawDataUrl, cropCtx.box);
          if (cropCtx.bannerId.startsWith("default_")) {
            state.assetsStore.bannerOverrides[cropCtx.bannerId] = variants;
          } else {
            const cb = state.assetsStore.customBanners.find((b) => b.id === cropCtx.bannerId);
            if (cb) cb.variants = variants;
          }
          persistAll();
          renderBannerGallery();
          renderPreview();
    setTimeout(autoFitZoom, 60);
        } else if (cropCtx.mode === "mem_new") {
          const eff = document.getElementById("cropMemEffectSelect").value;
          const outUrl = await AKVP_Effects.processMemoryPortrait(cropCtx.rawDataUrl, cropCtx.box, eff);
          const pid = "mem_" + Date.now().toString(36);
          state.assetsStore.memoryPics.push({
            id: pid,
            label: cropCtx.fileName || "Family Photo",
            originalDataUrl: cropCtx.rawDataUrl,
            dataUrl: outUrl
          });
          state.selectedMemPhotoId = pid;
          persistAll();
          renderMemPicSelector();
        } else if (cropCtx.mode === "mem_existing") {
          const eff = document.getElementById("cropMemEffectSelect").value;
          const outUrl = await AKVP_Effects.processMemoryPortrait(cropCtx.rawDataUrl, cropCtx.box, eff);
          const p = state.assetsStore.memoryPics.find((x) => x.id === cropCtx.photoId);
          if (p) p.dataUrl = outUrl;
          persistAll();
          renderMemPicSelector();
          renderMemoriesList();
          renderPreview();
    setTimeout(autoFitZoom, 60);
        }
        closeModal();
      } finally {
        btn.disabled = false; btn.textContent = "Apply Crop & Save";
      }
    };
  }

  function bindEvents() {
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.onclick = () => {
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        document.getElementById(btn.dataset.tab).classList.add("active");
      };
    });

    document.querySelectorAll(".m-pill").forEach((btn) => {
      btn.onclick = () => switchMonth(btn.dataset.month);
    });

    const zoomSlider = document.getElementById("zoomSlider");
    zoomSlider.oninput = () => applyZoom(parseInt(zoomSlider.value, 10));
    applyZoom(parseInt(zoomSlider.value, 10));

    const clampYear = (y) => Math.max(1900, Math.min(2100, parseInt(y, 10) || 2027));
    const setYear = (y) => {
      const ny = clampYear(y);
      state.settings.year = ny;
      document.getElementById("yearInput").value = ny;
      document.querySelectorAll(".year-preset").forEach((btn) => {
        btn.classList.toggle("active", parseInt(btn.dataset.year, 10) === ny);
      });
      scheduleRender(50);
    };
    document.getElementById("yearDecBtn").onclick = () => setYear((state.settings.year || 2027) - 1);
    document.getElementById("yearIncBtn").onclick = () => setYear((state.settings.year || 2027) + 1);
    document.getElementById("yearInput").onchange = (e) => setYear(e.target.value);
    document.querySelectorAll(".year-preset").forEach((btn) => { btn.onclick = () => setYear(btn.dataset.year); });

    document.getElementById("paperSizeSelect").onchange = (e) => {
      state.settings.paper_size = e.target.value;
      renderPicSizeHint();
      renderPreview();
      autoFitZoom();
      persistAll();
    };
    document.getElementById("zoomFitBtn").onclick = autoFitZoom;
    document.getElementById("calNameInput").oninput = (e) => { state.settings.calendar_name = e.target.value; scheduleRender(140); };
    document.getElementById("calSubInput").oninput = (e) => { state.settings.calendar_subtitle = e.target.value; scheduleRender(140); };
    document.getElementById("tamilSubInput").oninput = (e) => { state.settings.tamil_sub_custom = e.target.value; scheduleRender(140); };
    document.getElementById("tamilSubAutoBtn").onclick = () => {
      state.settings.tamil_sub_custom = "";
      document.getElementById("tamilSubInput").value = "";
      scheduleRender(20);
    };
    document.getElementById("titleFontSelect").onchange = (e) => { state.settings.title_font = e.target.value; scheduleRender(20); };
    document.getElementById("fontUploadInput").onchange = async (e) => {
      const f = e.target.files && e.target.files[0];
      e.target.value = "";
      if (!f) return;
      const dataUrl = await AKVP_Effects.readFileAsDataUrl(f);
      const fid = "fnt_" + Date.now().toString(36);
      const lbl = f.name.replace(/\.[^.]+$/, "").slice(0, 24);
      if (!Array.isArray(state.assetsStore.customFonts)) state.assetsStore.customFonts = [];
      state.assetsStore.customFonts.push({ id: fid, label: lbl, dataUrl });
      state.settings.title_font = `custom:${fid}`;
      renderFontsAndLogos();
      scheduleRender(20);
    };
    document.getElementById("titleBoldBtn").onclick = () => {
      state.settings.title_bold = (state.settings.title_bold === false);
      document.getElementById("titleBoldBtn").classList.toggle("active", state.settings.title_bold);
      applyLiveCssVars(); persistAll();
    };
    document.getElementById("titleItalicBtn").onclick = () => {
      state.settings.title_italic = !state.settings.title_italic;
      document.getElementById("titleItalicBtn").classList.toggle("active", Boolean(state.settings.title_italic));
      applyLiveCssVars(); persistAll();
    };
    document.getElementById("titleUnderlineBtn").onclick = () => {
      state.settings.title_underline = !state.settings.title_underline;
      document.getElementById("titleUnderlineBtn").classList.toggle("active", Boolean(state.settings.title_underline));
      applyLiveCssVars(); persistAll();
    };
    document.getElementById("titleStyleFxSelect").onchange = (e) => {
      state.settings.title_style_fx = e.target.value;
      scheduleRender(20);
    };

    document.querySelectorAll(".banner-align-btn").forEach((btn) => {
      btn.onclick = () => {
        state.settings.banner_text_align = btn.dataset.align;
        document.querySelectorAll(".banner-align-btn").forEach((b) => b.classList.toggle("active", b === btn));
        scheduleRender(20);
      };
    });
    document.getElementById("txtOffXSlider").oninput = (e) => {
      const v = parseInt(e.target.value, 10);
      state.settings.banner_text_x = v;
      document.getElementById("valTxtOffX").textContent = `${v}%`;
      const hl = document.querySelector(".hero-left");
      if (hl) hl.style.transform = `translate(${v}%, ${state.settings.banner_text_y || 0}%)`;
      persistAll();
    };
    document.getElementById("txtOffYSlider").oninput = (e) => {
      const v = parseInt(e.target.value, 10);
      state.settings.banner_text_y = v;
      document.getElementById("valTxtOffY").textContent = `${v}%`;
      const hl = document.querySelector(".hero-left");
      if (hl) hl.style.transform = `translate(${state.settings.banner_text_x || 0}%, ${v}%)`;
      persistAll();
    };
    document.getElementById("bannerBgModeSelect").onchange = (e) => {
      state.settings.banner_bg_mode = e.target.value;
      renderBannerBgOptions();
      scheduleRender(20);
    };
    document.getElementById("bannerBgUploadInput").onchange = async (e) => {
      const f = e.target.files && e.target.files[0];
      e.target.value = "";
      if (!f) return;
      const dataUrl = await AKVP_Effects.readFileAsDataUrl(f);
      const bid = "bg_" + Date.now().toString(36);
      if (!Array.isArray(state.assetsStore.bannerBgs)) state.assetsStore.bannerBgs = [];
      state.assetsStore.bannerBgs.push({ id: bid, label: f.name.slice(0, 26), dataUrl });
      state.settings.banner_bg_image = bid;
      state.settings.banner_bg_mode = "image";
      document.getElementById("bannerBgModeSelect").value = "image";
      renderBannerBgOptions();
      scheduleRender(20);
    };
    document.getElementById("bannerBgSelect").onchange = (e) => {
      state.settings.banner_bg_image = e.target.value;
      scheduleRender(20);
    };
    document.getElementById("bannerBgOpacitySlider").oninput = (e) => {
      const pct = parseInt(e.target.value, 10);
      state.settings.banner_bg_opacity = pct / 100;
      document.getElementById("valBannerBgOp").textContent = `${pct}%`;
      scheduleRender(40);
    };
    document.getElementById("emptyCellTimingsChk").onchange = (e) => {
      state.settings.empty_cell_timings = e.target.checked;
      scheduleRender(20);
    };
    document.getElementById("showYearBadgeChk").onchange = (e) => {
      state.settings.show_year_badge = e.target.checked;
      scheduleRender(20);
    };
    document.getElementById("gridOrientationSelect").onchange = (e) => {
      state.settings.grid_orientation = e.target.value;
      scheduleRender(20);
    };
    document.getElementById("bannerColor1").oninput = (e) => {
      state.settings.banner_color_1 = e.target.value;
      if (state.settings.banner_bg_mode === "theme") {
        state.settings.banner_bg_mode = "solid";
        document.getElementById("bannerBgModeSelect").value = "solid";
      }
      scheduleRender(40);
    };
    document.getElementById("bannerColor2").oninput = (e) => {
      state.settings.banner_color_2 = e.target.value;
      if (state.settings.banner_bg_mode !== "gradient") {
        state.settings.banner_bg_mode = "gradient";
        document.getElementById("bannerBgModeSelect").value = "gradient";
      }
      scheduleRender(40);
    };
    document.getElementById("titleColorPick").oninput = (e) => { state.settings.title_color = e.target.value; scheduleRender(40); };
    document.getElementById("subColorPick").oninput = (e) => { state.settings.sub_color = e.target.value; scheduleRender(40); };
    document.getElementById("resetBannerColorsBtn").onclick = () => {
      state.settings.banner_bg_mode = "theme";
      state.settings.title_color = "";
      state.settings.sub_color = "";
      document.getElementById("bannerBgModeSelect").value = "theme";
      scheduleRender(20);
    };

    document.getElementById("addBannerTextBtn").onclick = () => {
      if (!Array.isArray(state.settings.custom_banner_texts)) state.settings.custom_banner_texts = [];
      state.settings.custom_banner_texts.push({
        id: "txt_" + Date.now().toString(36),
        text: "Custom Text / Motto",
        font_pt: 10, color: "#5B0A12", bold: true, italic: false, align: "center", x: 50, y: 15
      });
      renderExtraTextsList(); scheduleRender(20);
    };

    document.getElementById("addPlacedLogoBtn").onclick = () => {
      if (!Array.isArray(state.settings.placed_logos)) state.settings.placed_logos = [];
      const choices = getAvailableLogoChoices();
      const firstId = choices[0] ? choices[0].id : "gopuram";
      const offsetCount = state.settings.placed_logos.length;
      state.settings.placed_logos.push({
        id: "pl_" + Date.now().toString(36),
        logo_id: firstId,
        size_cm: 0.90,
        x: Math.min(85, 8 + offsetCount * 14),
        y: 50
      });
      renderPlacedLogosList(); scheduleRender(20);
    };

    const applyCustomLocInputs = () => {
      const cur = state.settings.location || { tz_offset_min: -new Date().getTimezoneOffset() };
      state.settings.location = {
        name: document.getElementById("locNameInput").value.trim() || "Custom",
        lat: parseFloat(document.getElementById("locLatInput").value) || 13.0827,
        lon: parseFloat(document.getElementById("locLonInput").value) || 80.2707,
        tz_offset_min: cur.tz_offset_min != null ? cur.tz_offset_min : -new Date().getTimezoneOffset()
      };
      document.getElementById("locPresetSelect").value = "custom";
      scheduleRender(80);
    };
    document.getElementById("locPresetSelect").onchange = (e) => {
      if (e.target.value === "custom") return;
      const [nm, lt, ln, tz] = e.target.value.split("|");
      state.settings.location = { name: nm, lat: parseFloat(lt), lon: parseFloat(ln), tz_offset_min: parseInt(tz, 10) };
      document.getElementById("locNameInput").value = nm;
      document.getElementById("locLatInput").value = lt;
      document.getElementById("locLonInput").value = ln;
      scheduleRender(40);
    };
    document.getElementById("locNameInput").oninput = applyCustomLocInputs;
    document.getElementById("locLatInput").onchange = applyCustomLocInputs;
    document.getElementById("locLonInput").onchange = applyCustomLocInputs;
    document.getElementById("useGeoBtn").onclick = () => {
      if (!navigator.geolocation) { alert("Geolocation not supported in this browser."); return; }
      const btn = document.getElementById("useGeoBtn");
      btn.textContent = "Locating...";
      navigator.geolocation.getCurrentPosition(async (pos) => {
        const lat = Number(pos.coords.latitude.toFixed(4));
        const lon = Number(pos.coords.longitude.toFixed(4));
        const tzMin = -new Date().getTimezoneOffset();
        let cityName = `${lat.toFixed(2)}, ${lon.toFixed(2)}`;
        try {
          const r = await fetch(`https://nominatim.openstreetmap.org/reverse?format=json&lat=${lat}&lon=${lon}&zoom=10`);
          if (r.ok) {
            const j = await r.json();
            const a = j.address || {};
            cityName = a.city || a.town || a.village || a.state_district || cityName;
          }
        } catch (_) {}
        state.settings.location = { name: cityName, lat, lon, tz_offset_min: tzMin };
        syncControlsFromSettings();
        btn.textContent = "Use My Location";
        scheduleRender(20);
      }, (err) => {
        btn.textContent = "Use My Location";
        alert("Could not access GPS location: " + (err.message || "Permission denied"));
      }, { timeout: 8000 });
    };

    document.getElementById("bannerModeSelect").onchange = (e) => { state.settings.banner_mode = e.target.value; scheduleRender(20); };
    document.getElementById("bannerFrameSelect").onchange = (e) => { state.settings.banner_frame = e.target.value; scheduleRender(20); };

    const updateBannerPos = (field, val) => {
      const m = String(getEffectiveMonthForBanner());
      if (!state.settings.banner_adjustments) state.settings.banner_adjustments = {};
      const cur = state.settings.banner_adjustments[m] || { pos_x: 50, pos_y: 30, zoom: 1.0 };
      cur[field] = val;
      state.settings.banner_adjustments[m] = cur;
      applyLiveBannerPos();
      persistAll();
    };
    document.getElementById("posXSlider").oninput = (e) => {
      const v = parseInt(e.target.value, 10);
      document.getElementById("valPosX").textContent = `${v}%`;
      updateBannerPos("pos_x", v);
    };
    document.getElementById("posYSlider").oninput = (e) => {
      const v = parseInt(e.target.value, 10);
      document.getElementById("valPosY").textContent = `${v}%`;
      updateBannerPos("pos_y", v);
    };
    document.getElementById("picZoomSlider").oninput = (e) => {
      const pct = parseInt(e.target.value, 10);
      document.getElementById("valPicZoom").textContent = `${pct}%`;
      updateBannerPos("zoom", pct / 100.0);
    };
    document.getElementById("resetBannerPosBtn").onclick = () => {
      const m = String(getEffectiveMonthForBanner());
      if (!state.settings.banner_adjustments) state.settings.banner_adjustments = {};
      state.settings.banner_adjustments[m] = { pos_x: 50, pos_y: 30, zoom: 1.0 };
      syncBannerPosSliders(); applyLiveBannerPos(); persistAll();
    };
    document.getElementById("clearMonthBannerBtn").onclick = () => {
      const m = String(getEffectiveMonthForBanner());
      if (!state.settings.banner_assignments) state.settings.banner_assignments = {};
      state.settings.banner_assignments[m] = "";
      persistAll(); renderBannerGallery(); scheduleRender(20);
    };
    document.getElementById("cropBannerBtn").onclick = openCropForBanner;

    const sliderSpecs = [
      ["titlePtSlider", "valTitlePt", "title_font_pt", "pt"],
      ["bannerHSlider", "valBannerH", "banner_height_cm", "cm"],
      ["picWSlider", "valPicW", "banner_pic_width_cm", "cm"],
      ["picHSlider", "valPicH", "banner_pic_height_cm", "cm"],
      ["picFramePxSlider", "valPicFramePx", "pic_frame_px", "px"],
      ["picRadiusSlider", "valPicRadius", "pic_radius_px", "px"],
      ["gridHSlider", "valGridH", "grid_height_cm", "cm"],
      ["datePtSlider", "valDatePt", "date_font_pt", "pt"],
      ["tdatePtSlider", "valTdatePt", "tamil_date_pt", "pt"],
      ["cellPtSlider", "valCellPt", "cell_text_pt", "pt"],
      ["iconCmSlider", "valIconCm", "icon_size_cm", "cm"],
      ["iconXSlider", "valIconX", "icon_pos_x", "cm"],
      ["iconYSlider", "valIconY", "icon_pos_y", "cm"],
      ["almPtSlider", "valAlmPt", "almanac_font_pt", "pt"]
    ];
    for (const [elId, lblId, key, unit] of sliderSpecs) {
      const el = document.getElementById(elId);
      const numEl = document.getElementById(lblId);
      const applyVal = (v, fromNum) => {
        if (isNaN(v)) return;
        state.settings[key] = v;
        if (fromNum) el.value = v;
        else if (numEl) {
          if (numEl.tagName === "INPUT") numEl.value = v;
          else numEl.textContent = `${v}${unit}`;
        }
        applyLiveCssVars();
        if (key === "banner_height_cm" || key === "banner_pic_width_cm" || key === "banner_pic_height_cm") renderPicSizeHint();
        persistAll();
      };
      el.oninput = () => applyVal(parseFloat(el.value), false);
      if (numEl && numEl.tagName === "INPUT") {
        numEl.oninput = () => {
          const mn = parseFloat(numEl.min || "0");
          const v = parseFloat(numEl.value);
          if (!isNaN(v) && v >= mn) applyVal(v, true);
        };
        numEl.onchange = () => {
          const mn = parseFloat(numEl.min || "0");
          const mx = parseFloat(numEl.max || "60");
          const raw = parseFloat(numEl.value);
          const v = Math.max(mn, Math.min(mx, isNaN(raw) ? LAYOUT_DEFAULTS[key] : raw));
          numEl.value = v;
          applyVal(v, true);
        };
      }
    }

    document.getElementById("resetLayoutBtn").onclick = () => {
      Object.assign(state.settings, LAYOUT_DEFAULTS);
      syncControlsFromSettings(); applyLiveCssVars(); scheduleRender(20);
    };

    document.getElementById("applyAllBannerBtn").onclick = () => {
      const cur = (state.settings.banner_assignments || {})[String(getEffectiveMonthForBanner())] || "default_1";
      const next = {};
      for (let i = 1; i <= 12; i++) next[String(i)] = cur;
      state.settings.banner_assignments = next;
      renderBannerGallery(); scheduleRender(20);
    };

    document.getElementById("rotateBannerBtn").onclick = () => {
      const list = getBannerList();
      if (!list.length) return;
      const next = {};
      for (let i = 1; i <= 12; i++) next[String(i)] = list[(i - 1) % list.length].id;
      state.settings.banner_assignments = next;
      renderBannerGallery(); scheduleRender(20);
    };

    document.getElementById("bannerUploadInput").onchange = async (e) => {
      const files = Array.from(e.target.files || []);
      e.target.value = "";
      if (!files.length) return;
      setStatus("Sketching Photo...", true);
      let firstId = null;
      for (const f of files) {
        const rawUrl = await AKVP_Effects.readFileAsDataUrl(f);
        const variants = await AKVP_Effects.processBannerImage(rawUrl, null);
        const bid = "up_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
        state.assetsStore.customBanners.push({
          id: bid, label: f.name.slice(0, 26), originalDataUrl: rawUrl, variants
        });
        if (!firstId) firstId = bid;
      }
      if (firstId) {
        const m = getEffectiveMonthForBanner();
        state.settings.banner_assignments[String(m)] = firstId;
      }
      persistAll(); renderBannerGallery(); renderPreview();
    };

    document.getElementById("memPicUploadInput").onchange = async (e) => {
      const f = e.target.files && e.target.files[0];
      e.target.value = "";
      if (f) await openCropForNewMemPic(f);
    };

    document.getElementById("logoUploadInput").onchange = async (e) => {
      const files = Array.from(e.target.files || []);
      e.target.value = "";
      if (!files.length) return;
      if (!Array.isArray(state.settings.placed_logos)) state.settings.placed_logos = [];
      for (const f of files) {
        const dataUrl = await AKVP_Effects.readFileAsDataUrl(f);
        const lid = "logo_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5);
        state.assetsStore.customLogos.push({ id: lid, label: f.name.slice(0, 26), dataUrl });
        state.settings.placed_logos.push({
          id: "pl_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 5),
          logo_id: lid, size_cm: 1.0,
          x: Math.min(85, 8 + state.settings.placed_logos.length * 14), y: 50
        });
      }
      persistAll(); renderPlacedLogosList(); renderPreview();
    };

    document.getElementById("memCat").onchange = (e) => {
      document.getElementById("memCustomCatWrap").classList.toggle("hidden", e.target.value !== "custom");
    };

    document.getElementById("memoryForm").onsubmit = (e) => {
      e.preventDefault();
      const title = document.getElementById("memTitle").value.trim();
      if (!title) return;
      const month = Math.max(1, Math.min(12, parseInt(document.getElementById("memMonth").value, 10)));
      const day = Math.max(1, Math.min(31, parseInt(document.getElementById("memDay").value, 10)));
      const category = document.getElementById("memCat").value;
      const custom_category = category === "custom" ? document.getElementById("memCustomCat").value.trim() : "";
      const year = document.getElementById("memYearMode").value === "specific" ? state.settings.year : null;
      const icon_id = state.selectedMemIcon || "auto";
      const photo_id = state.selectedMemPhotoId || "";

      if (state.editingMemoryId) {
        const idx = state.memories.findIndex((x) => x.id === state.editingMemoryId);
        if (idx >= 0) {
          state.memories[idx] = { ...state.memories[idx], title, month, day, category, custom_category, year, icon_id, photo_id };
        }
        resetMemoryForm();
      } else {
        state.memories.push({
          id: "mem_" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
          month, day, year, title, category, custom_category, icon_id, photo_id
        });
        document.getElementById("memTitle").value = "";
        document.getElementById("memCustomCat").value = "";
      }
      persistAll();
      renderMemoriesList();
      switchMonth(month);
    };

    document.getElementById("memCancelBtn").onclick = resetMemoryForm;

    document.getElementById("printBtn").onclick = () => window.print();

    document.getElementById("exportPdfBtn").onclick = () => {
      const prevMonth = state.activeMonth;
      renderPreview("all");
      const calTitle = `${(state.settings.calendar_name || "AKVP")}_Tamil_Calendar_${state.settings.year || 2027}`;
      const oldTitle = document.title;
      document.title = calTitle;
      const restore = () => {
        document.title = oldTitle;
        if (prevMonth !== "all") renderPreview(prevMonth);
        window.removeEventListener("afterprint", restore);
      };
      window.addEventListener("afterprint", restore);
      setTimeout(() => window.print(), 180);
    };

    async function downloadBlob(blob, filename) {
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url; a.download = filename;
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    }

    document.getElementById("exportJpegOneBtn").onclick = async () => {
      const m = getEffectiveMonthForBanner();
      const btn = document.getElementById("exportJpegOneBtn");
      btn.disabled = true; btn.textContent = "Rendering...";
      setStatus("Saving JPEG...", true);
      try {
        const pageEl = document.querySelector(`.month-page[data-month="${m}"]`) || document.querySelector(".month-page");
        const cssText = document.getElementById("calendarDynamicStyle").textContent;
        const bytes = await AKVP_JpegExport.renderPageElementToJpegBytes(pageEl, cssText, 2400);
        const calName = (state.settings.calendar_name || "AKVP").replace(/\s+/g, "_");
        await downloadBlob(new Blob([bytes], { type: "image/jpeg" }), `${calName}_${state.settings.year}_${String(m).padStart(2, "0")}_${MONTH_NAMES[m - 1]}.jpg`);
        setStatus("JPEG Saved", false);
      } catch (err) {
        alert("JPEG export error: " + (err.message || err));
        setStatus("Export Error", false);
      } finally {
        btn.disabled = false; btn.textContent = "Save Month JPEG";
      }
    };

    document.getElementById("exportJpegZipBtn").onclick = async () => {
      const btn = document.getElementById("exportJpegZipBtn");
      const prevMonth = state.activeMonth;
      btn.disabled = true;
      try {
        renderPreview("all");
        await new Promise((r) => setTimeout(r, 120));
        const cssText = document.getElementById("calendarDynamicStyle").textContent;
        const pages = Array.from(document.querySelectorAll(".month-page"));
        const entries = [];
        for (let i = 0; i < pages.length; i++) {
          setStatus(`JPEG ${i + 1}/12...`, true);
          btn.textContent = `JPEG ${i + 1}/12...`;
          const bytes = await AKVP_JpegExport.renderPageElementToJpegBytes(pages[i], cssText, 2200);
          entries.push({ name: `${String(i + 1).padStart(2, "0")}_${MONTH_NAMES[i]}_${state.settings.year}.jpg`, data: bytes });
        }
        const zipBlob = AKVP_JpegExport.buildZipBlob(entries);
        const calName = (state.settings.calendar_name || "AKVP").replace(/\s+/g, "_");
        await downloadBlob(zipBlob, `${calName}_Tamil_Calendar_${state.settings.year}_JPEGs.zip`);
        setStatus("12 JPEGs Saved", false);
      } catch (err) {
        alert("JPEG ZIP export error: " + (err.message || err));
        setStatus("Export Error", false);
      } finally {
        if (prevMonth !== "all") renderPreview(prevMonth);
        btn.disabled = false; btn.textContent = "12 JPEGs (.zip)";
      }
    };

    // Unified Hand Tool inside banner-hero: Portrait, Main Title Block, Placed Logos, Extra Texts
    const canvas = document.getElementById("calendarCanvas");
    let handDrag = null;
    canvas.addEventListener("pointerdown", (e) => {
      const picWrap = e.target.closest(".hero-portrait-wrap.hand-draggable");
      if (picWrap) {
        e.preventDefault();
        const m = picWrap.dataset.month || String(getEffectiveMonthForBanner());
        const cur = getMonthBannerAdjustment(m);
        picWrap.classList.add("is-dragging");
        picWrap.setPointerCapture(e.pointerId);
        handDrag = {
          kind: "pic", wrap: picWrap, m, img: picWrap.querySelector(".hero-portrait"),
          startX: e.clientX, startY: e.clientY,
          origX: cur.pos_x, origY: cur.pos_y, zoom: cur.zoom || 1.0,
          rectW: Math.max(40, picWrap.clientWidth), rectH: Math.max(40, picWrap.clientHeight)
        };
        return;
      }

      const logoEl = e.target.closest(".banner-placed-logo.hand-drag-logo");
      if (logoEl) {
        e.preventDefault();
        const idx = parseInt(logoEl.dataset.logoIdx, 10);
        const item = (state.settings.placed_logos || [])[idx];
        const hero = logoEl.closest(".banner-hero");
        if (!item || !hero) return;
        logoEl.setPointerCapture(e.pointerId);
        handDrag = {
          kind: "logo", el: logoEl, item, idx,
          startX: e.clientX, startY: e.clientY,
          origX: item.x ?? 8, origY: item.y ?? 50,
          rectW: Math.max(80, hero.clientWidth), rectH: Math.max(50, hero.clientHeight)
        };
        return;
      }

      const extraEl = e.target.closest(".banner-extra-text.hand-drag-extra");
      if (extraEl) {
        e.preventDefault();
        const idx = parseInt(extraEl.dataset.txtIdx, 10);
        const item = (state.settings.custom_banner_texts || [])[idx];
        const hero = extraEl.closest(".banner-hero");
        if (!item || !hero) return;
        extraEl.setPointerCapture(e.pointerId);
        handDrag = {
          kind: "extra", el: extraEl, item, idx,
          startX: e.clientX, startY: e.clientY,
          origX: item.x ?? 50, origY: item.y ?? 88,
          rectW: Math.max(80, hero.clientWidth), rectH: Math.max(50, hero.clientHeight)
        };
        return;
      }

      const titleBlk = e.target.closest(".hero-left.hand-drag-block");
      if (titleBlk) {
        e.preventDefault();
        const hero = titleBlk.closest(".banner-hero");
        if (!hero) return;
        titleBlk.setPointerCapture(e.pointerId);
        handDrag = {
          kind: "title", el: titleBlk,
          startX: e.clientX, startY: e.clientY,
          origX: state.settings.banner_text_x || 0, origY: state.settings.banner_text_y || 0,
          rectW: Math.max(80, hero.clientWidth), rectH: Math.max(50, hero.clientHeight)
        };
      }
    });

    window.addEventListener("pointermove", (e) => {
      if (!handDrag) return;
      const dxPct = ((e.clientX - handDrag.startX) / handDrag.rectW) * 100;
      const dyPct = ((e.clientY - handDrag.startY) / handDrag.rectH) * 100;
      if (handDrag.kind === "pic") {
        const nx = Math.max(0, Math.min(100, Math.round(handDrag.origX - dxPct)));
        const ny = Math.max(0, Math.min(100, Math.round(handDrag.origY - dyPct)));
        if (!state.settings.banner_adjustments) state.settings.banner_adjustments = {};
        state.settings.banner_adjustments[handDrag.m] = { pos_x: nx, pos_y: ny, zoom: handDrag.zoom };
        if (handDrag.img) {
          handDrag.img.style.objectPosition = `${nx}% ${ny}%`;
          handDrag.img.style.transformOrigin = `${nx}% ${ny}%`;
        }
        if (parseInt(handDrag.m, 10) === getEffectiveMonthForBanner()) {
          document.getElementById("posXSlider").value = nx;
          document.getElementById("valPosX").textContent = `${nx}%`;
          document.getElementById("posYSlider").value = ny;
          document.getElementById("valPosY").textContent = `${ny}%`;
        }
      } else if (handDrag.kind === "logo" || handDrag.kind === "extra") {
        const nx = Math.max(0, Math.min(100, Math.round(handDrag.origX + dxPct)));
        const ny = Math.max(0, Math.min(100, Math.round(handDrag.origY + dyPct)));
        handDrag.item.x = nx; handDrag.item.y = ny;
        handDrag.el.style.left = `${nx}%`;
        handDrag.el.style.top = `${ny}%`;
      } else if (handDrag.kind === "title") {
        const nx = Math.max(-40, Math.min(40, Math.round(handDrag.origX + dxPct)));
        const ny = Math.max(-40, Math.min(40, Math.round(handDrag.origY + dyPct)));
        state.settings.banner_text_x = nx;
        state.settings.banner_text_y = ny;
        handDrag.el.style.transform = `translate(${nx}%, ${ny}%)`;
        document.getElementById("txtOffXSlider").value = nx;
        document.getElementById("valTxtOffX").textContent = `${nx}%`;
        document.getElementById("txtOffYSlider").value = ny;
        document.getElementById("valTxtOffY").textContent = `${ny}%`;
      }
    });

    window.addEventListener("pointerup", () => {
      if (handDrag) {
        if (handDrag.wrap) handDrag.wrap.classList.remove("is-dragging");
        const k = handDrag.kind;
        handDrag = null;
        if (k === "logo") renderPlacedLogosList();
        if (k === "extra") renderExtraTextsList();
        persistAll();
      }
    });

    window.addEventListener("resize", () => {
      if (window.innerWidth <= 900) autoFitZoom();
    });

    bindCropInteractions();
  }

  async function init() {
    renderFontsAndLogos();
    syncControlsFromSettings();
    renderMemIconPicker();
    renderMemPicSelector();
    renderMemoriesList();
    bindEvents();
    renderPreview();
    setTimeout(autoFitZoom, 60);

    try {
      const saved = await AKVP_Storage.loadAllState();
      if (saved && (saved.settings || saved.memories || saved.assetsStore)) {
        if (saved.settings) state.settings = { ...DEFAULT_SETTINGS, ...saved.settings };
        if (saved.memories) state.memories = saved.memories;
        if (saved.assetsStore) {
          state.assetsStore = {
            customBanners: saved.assetsStore.customBanners || [],
            bannerOverrides: saved.assetsStore.bannerOverrides || {},
            customLogos: saved.assetsStore.customLogos || [],
            memoryPics: saved.assetsStore.memoryPics || [],
            customFonts: saved.assetsStore.customFonts || [],
            bannerBgs: saved.assetsStore.bannerBgs || []
          };
        }
        renderFontsAndLogos();
        syncControlsFromSettings();
        renderMemPicSelector();
        renderMemoriesList();
        renderPreview();
    setTimeout(autoFitZoom, 60);
      }
    } catch (_) {}

    if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
      navigator.serviceWorker.register("./sw.js").catch(() => {});
    }
  }

  init();
})();
