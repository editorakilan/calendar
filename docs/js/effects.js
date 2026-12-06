(function (global) {
  "use strict";

  const TARGET_W = 540;
  const TARGET_H = 460;

  function loadImageFromFileOrUrl(src) {
    return new Promise((resolve, reject) => {
      const img = new Image();
      img.crossOrigin = "anonymous";
      img.onload = () => resolve(img);
      img.onerror = reject;
      img.src = src;
    });
  }

  function readFileAsDataUrl(file) {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = () => resolve(reader.result);
      reader.onerror = reject;
      reader.readAsDataURL(file);
    });
  }

  function _drawCroppedCanvas(img, tw, th, crop) {
    const canvas = document.createElement("canvas");
    canvas.width = tw;
    canvas.height = th;
    const ctx = canvas.getContext("2d");
    const sw = img.naturalWidth || img.width;
    const sh = img.naturalHeight || img.height;

    let sx, sy, cw, ch;
    if (crop) {
      const x = Math.max(0, Math.min(0.95, crop.x || 0));
      const y = Math.max(0, Math.min(0.95, crop.y || 0));
      const w = Math.max(0.05, Math.min(1 - x, crop.w || 1));
      const h = Math.max(0.05, Math.min(1 - y, crop.h || 1));
      sx = sw * x; sy = sh * y; cw = sw * w; ch = sh * h;
    } else {
      const scale = Math.max(tw / sw, th / sh);
      cw = tw / scale;
      ch = th / scale;
      sx = Math.max(0, (sw - cw) / 2);
      sy = Math.max(0, (sh - ch) * 0.15);
    }
    ctx.drawImage(img, sx, sy, cw, ch, 0, 0, tw, th);
    return canvas;
  }

  function _applyBannerFilters(srcCanvas) {
    const w = srcCanvas.width, h = srcCanvas.height;

    // Soft blur canvas for edge-aware dodge & peripheral feather
    const blurCanvas = document.createElement("canvas");
    blurCanvas.width = w; blurCanvas.height = h;
    const bctx = blurCanvas.getContext("2d");
    bctx.filter = "blur(9px)";
    bctx.drawImage(srcCanvas, 0, 0);

    const fineBlurCanvas = document.createElement("canvas");
    fineBlurCanvas.width = w; fineBlurCanvas.height = h;
    const fctx = fineBlurCanvas.getContext("2d");
    fctx.filter = "blur(3px)";
    fctx.drawImage(srcCanvas, 0, 0);

    const sData = srcCanvas.getContext("2d").getImageData(0, 0, w, h).data;
    const bData = bctx.getImageData(0, 0, w, h).data;
    const fData = fctx.getImageData(0, 0, w, h).data;

    const makeOut = () => {
      const c = document.createElement("canvas");
      c.width = w; c.height = h;
      return { c, ctx: c.getContext("2d"), img: c.getContext("2d").createImageData(w, h) };
    };
    const soft = makeOut(), graph = makeOut(), color = makeOut();

    for (let y = 0; y < h; y++) {
      const ny = (y - h * 0.48) / (h * 0.5);
      for (let x = 0; x < w; x++) {
        const nx = (x - w * 0.5) / (w * 0.5);
        const dist = Math.sqrt((nx * 0.92) ** 2 + (ny * 0.94) ** 2);
        const blurMix = Math.max(0, Math.min(0.65, (dist - 0.76) / 0.45));
        const vig = Math.max(0, Math.min(0.85, (dist - 0.84) / 0.36));

        const idx = (y * w + x) * 4;
        const r = sData[idx], g = sData[idx + 1], b = sData[idx + 2];
        const br = bData[idx], bg = bData[idx + 1], bb = bData[idx + 2];
        const fr = fData[idx], fg = fData[idx + 1], fb = fData[idx + 2];

        // Grayscale luminance & dodge sketch
        const gray = 0.299 * fr + 0.587 * fg + 0.114 * fb;
        const invBlur = 255 - (0.299 * br + 0.587 * bg + 0.114 * bb);
        const dodge = Math.min(255, (gray * 256) / Math.max(8, 255 - invBlur));
        const edgeBoost = Math.max(0, ((0.299 * br + 0.587 * bg + 0.114 * bb) - gray) * 1.4);
        const grain = 0.96 + 0.04 * Math.sin((x + y) * 0.85);
        const luma = Math.max(0.10, Math.min(1.0, ((dodge - edgeBoost) * grain) / 255));

        const blendVignette = (pr, pg, pb, dst) => {
          const mr = pr * (1 - blurMix) + br * blurMix;
          const mg = pg * (1 - blurMix) + bg * blurMix;
          const mb = pb * (1 - blurMix) + bb * blurMix;
          dst[idx]     = Math.min(255, Math.round(mr * (1 - vig) + 251 * vig));
          dst[idx + 1] = Math.min(255, Math.round(mg * (1 - vig) + 240 * vig));
          dst[idx + 2] = Math.min(255, Math.round(mb * (1 - vig) + 214 * vig));
          dst[idx + 3] = 255;
        };

        // Soft photo
        blendVignette(r, g, b, soft.img.data);

        // Graphite sketch (warm cream paper + charcoal)
        blendVignette(
          250 * luma + 56 * (1 - luma),
          240 * luma + 33 * (1 - luma),
          218 * luma + 30 * (1 - luma),
          graph.img.data
        );

        // Color pencil sketch synced to warm parchment
        const sr = Math.min(255, fr * 1.08 + 14);
        const sg = Math.min(255, fg * 1.03 + 10);
        const sb = Math.min(255, fb * 0.94 + 6);
        const lm = Math.max(0, Math.min(0.68, (1 - luma) * 1.1));
        const cr = (sr * (0.50 + 0.50 * luma)) * (1 - lm) + 64 * lm;
        const cg = (sg * (0.50 + 0.50 * luma)) * (1 - lm) + 31 * lm;
        const cb = (sb * (0.50 + 0.50 * luma)) * (1 - lm) + 28 * lm;
        blendVignette(cr, cg, cb, color.img.data);
      }
    }

    soft.ctx.putImageData(soft.img, 0, 0);
    graph.ctx.putImageData(graph.img, 0, 0);
    color.ctx.putImageData(color.img, 0, 0);

    return {
      original: srcCanvas.toDataURL("image/png"),
      soft_photo: soft.c.toDataURL("image/png"),
      graphite_sketch: graph.c.toDataURL("image/png"),
      color_sketch: color.c.toDataURL("image/png")
    };
  }

  async function processBannerImage(srcOrDataUrl, crop = null) {
    const img = await loadImageFromFileOrUrl(srcOrDataUrl);
    const cropped = _drawCroppedCanvas(img, TARGET_W, TARGET_H, crop);
    return _applyBannerFilters(cropped);
  }

  async function processMemoryPortrait(srcOrDataUrl, crop = null, effect = "photo") {
    const img = await loadImageFromFileOrUrl(srcOrDataUrl);
    const sq = _drawCroppedCanvas(img, 240, 240, crop);
    if (effect === "color_sketch") {
      return _applyBannerFilters(sq).color_sketch;
    }
    return sq.toDataURL("image/png");
  }

  global.AKVP_Effects = {
    readFileAsDataUrl,
    processBannerImage,
    processMemoryPortrait
  };
})(typeof window !== "undefined" ? window : globalThis);
