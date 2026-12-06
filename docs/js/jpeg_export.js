(function (global) {
  "use strict";

  // Tiny zero-dependency CRC32 + PKZIP store builder
  const CRC_TABLE = (() => {
    const t = new Uint32Array(256);
    for (let i = 0; i < 256; i++) {
      let c = i;
      for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
      t[i] = c >>> 0;
    }
    return t;
  })();

  function crc32(bytes) {
    let c = 0xFFFFFFFF;
    for (let i = 0; i < bytes.length; i++) c = CRC_TABLE[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
    return (c ^ 0xFFFFFFFF) >>> 0;
  }

  function buildZipBlob(entries) {
    // entries: [{ name: string, data: Uint8Array }]
    const enc = new TextEncoder();
    const parts = [];
    const central = [];
    let offset = 0;

    for (const ent of entries) {
      const nameBytes = enc.encode(ent.name);
      const data = ent.data;
      const crc = crc32(data);

      const lfh = new Uint8Array(30 + nameBytes.length);
      const dv = new DataView(lfh.buffer);
      dv.setUint32(0, 0x04034b50, true);
      dv.setUint16(4, 20, true);
      dv.setUint16(6, 0x0800, true);
      dv.setUint16(8, 0, true); // store
      dv.setUint32(14, crc, true);
      dv.setUint32(18, data.length, true);
      dv.setUint32(22, data.length, true);
      dv.setUint16(26, nameBytes.length, true);
      lfh.set(nameBytes, 30);

      parts.push(lfh, data);

      const cdh = new Uint8Array(46 + nameBytes.length);
      const cdv = new DataView(cdh.buffer);
      cdv.setUint32(0, 0x02014b50, true);
      cdv.setUint16(4, 20, true);
      cdv.setUint16(6, 20, true);
      cdv.setUint16(8, 0x0800, true);
      cdv.setUint16(10, 0, true);
      cdv.setUint32(16, crc, true);
      cdv.setUint32(20, data.length, true);
      cdv.setUint32(24, data.length, true);
      cdv.setUint16(28, nameBytes.length, true);
      cdv.setUint32(42, offset, true);
      cdh.set(nameBytes, 46);
      central.push(cdh);

      offset += lfh.length + data.length;
    }

    const centralSize = central.reduce((a, b) => a + b.length, 0);
    const eocd = new Uint8Array(22);
    const edv = new DataView(eocd.buffer);
    edv.setUint32(0, 0x06054b50, true);
    edv.setUint16(8, entries.length, true);
    edv.setUint16(10, entries.length, true);
    edv.setUint32(12, centralSize, true);
    edv.setUint32(16, offset, true);

    return new Blob([...parts, ...central, eocd], { type: "application/zip" });
  }

  function imgElementToDataUrl(imgEl) {
    return new Promise((resolve) => {
      const src = imgEl.getAttribute("src") || "";
      if (!src || src.startsWith("data:")) {
        resolve(src);
        return;
      }
      const im = new Image();
      im.crossOrigin = "anonymous";
      im.onload = () => {
        try {
          const c = document.createElement("canvas");
          c.width = im.naturalWidth || im.width || 64;
          c.height = im.naturalHeight || im.height || 64;
          c.getContext("2d").drawImage(im, 0, 0);
          resolve(c.toDataURL("image/png"));
        } catch (_) {
          resolve("");
        }
      };
      im.onerror = () => resolve("");
      im.src = imgEl.src;
    });
  }

  async function renderPageElementToJpegBytes(pageEl, cssText, targetWidthPx = 2200) {
    const clone = pageEl.cloneNode(true);
    clone.querySelectorAll(".no-print").forEach((n) => n.remove());

    // Inline all images inside clone as data URLs so SVG foreignObject stays untainted
    const imgs = Array.from(clone.querySelectorAll("img"));
    await Promise.all(imgs.map(async (im) => {
      const dataUrl = await imgElementToDataUrl(im);
      if (dataUrl) im.setAttribute("src", dataUrl);
      else im.remove();
    }));

    const rect = pageEl.getBoundingClientRect();
    const wPx = Math.max(200, Math.round(pageEl.offsetWidth || rect.width));
    const hPx = Math.max(200, Math.round(pageEl.offsetHeight || rect.height));
    const scale = Math.max(2.0, Math.min(4.0, targetWidthPx / wPx));

    const serializer = new XMLSerializer();
    const wrapDiv = document.createElement("div");
    wrapDiv.setAttribute("xmlns", "http://www.w3.org/1999/xhtml");
    wrapDiv.className = "calendar-sheet-scope";
    wrapDiv.style.cssText = `margin:0;padding:0;background:#ffffff;width:${wPx}px;height:${hPx}px;`;
    const styleEl = document.createElement("style");
    styleEl.textContent = cssText + "\n.calendar-sheet-scope{margin:0;padding:0;}";
    wrapDiv.appendChild(styleEl);
    wrapDiv.appendChild(clone);

    const svgStr =
      `<svg xmlns="http://www.w3.org/2000/svg" width="${wPx}" height="${hPx}">` +
      `<foreignObject x="0" y="0" width="100%" height="100%">` +
      serializer.serializeToString(wrapDiv) +
      `</foreignObject></svg>`;

    const svgUrl = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svgStr);
    const outImg = await new Promise((resolve, reject) => {
      const im = new Image();
      im.onload = () => resolve(im);
      im.onerror = reject;
      im.src = svgUrl;
    });

    const outCanvas = document.createElement("canvas");
    outCanvas.width = Math.round(wPx * scale);
    outCanvas.height = Math.round(hPx * scale);
    const ctx = outCanvas.getContext("2d");
    ctx.fillStyle = "#FFFFFF";
    ctx.fillRect(0, 0, outCanvas.width, outCanvas.height);
    ctx.scale(scale, scale);
    ctx.drawImage(outImg, 0, 0, wPx, hPx);

    const blob = await new Promise((res) => outCanvas.toBlob(res, "image/jpeg", 0.96));
    return new Uint8Array(await blob.arrayBuffer());
  }

  global.AKVP_JpegExport = {
    buildZipBlob,
    renderPageElementToJpegBytes
  };
})(typeof window !== "undefined" ? window : globalThis);
