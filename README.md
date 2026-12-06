# AKVP Tamil Monthly Wall Calendar Studio (1900–2100)

Interactive Tamil monthly wall calendar web application that runs **100% in your browser on GitHub Pages** AND **100% offline** with no backend server required.

- **GitHub Pages URL:** `https://editorakilan.github.io/calendar/`
- **Offline:** Double-click `docs/index.html` directly (works without internet!) or install from GitHub Pages as an offline web app (`manifest.json` + `sw.js`).

## How to Enable GitHub Pages (10 Seconds)
1. Open your repository: **https://github.com/editorakilan/calendar/settings/pages**
2. Under **Build and deployment -> Source**, choose **Deploy from a branch**.
3. Set **Branch** to **`main`** and **Folder** to **`/docs`**, then click **Save**.
4. After ~1 minute, your app is live at **`https://editorakilan.github.io/calendar/`**.

## Features Included (100% Client-Side & Offline)
- **Any Year (1900–2100):** Dynamically calculates Tamil Samvatsara year, Thiruvalluvar year, Sankranti solar transitions, Tithi start/end IST phrases, Nakshatra, Yogam, Chandrashtamam, Sunrise/Sunset, Virathams, Muhurthams, Kari Naal, Vaastu Naal, eclipses, and festivals using bundled `astronomy-engine`.
- **Banner Portraits, Crop & Position Controls:** Upload custom photos, crop interactively (`540×460`), adjust X/Y focus & zoom, and apply Color Pencil Sketch, Graphite Pencil Sketch, or Soft Vignette effects right in your browser (saved in IndexedDB).
- **Layout & Typography Controls:** Adjust calendar title, subtitle, display font, theme palette, paper size (`21.0 × 30.5 cm`, `A4 Portrait`, `A4 Landscape`), banner size, date grid height, English date font size, icon/family pic size, and almanac font size.
- **Family Memories & Loved-One Photos:** Add birthdays, anniversaries, and memorial days with 10 icons or upload & crop photos of your Father, Mother, Wife, or family members inside the calendar cells and Family Memories card.
- **Save All 12 Months PDF / Print:** Click **Save All 12 PDF** and choose **Save as PDF** in your browser print dialog.
