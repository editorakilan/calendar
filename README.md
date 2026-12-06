# AKVP Tamil Monthly Wall Calendar Studio (1900–2100)

Interactive web application to design, customize, and export printable 12-page Tamil monthly wall calendars for any year from **1900 to 2100**.

## Features
- **Any Year (1900–2100):** Dynamically calculates Tamil Samvatsara year, Thiruvalluvar year, Sankranti solar transitions, Tithi spans, Nakshatra, Yogam, Chandrashtamam, Sunrise/Sunset, Virathams, Muhurthams, Kari Naal, Vaastu Naal, and eclipses.
- **Banner Portraits & Crop/Position Controls:** Upload photos or use built-in portraits, crop interactively (`540×460`), adjust X/Y focus and zoom, and switch between Color Pencil Sketch, Graphite Pencil Sketch, and Soft Vignette effects.
- **Layout & Typography Controls:** Adjust calendar name, subtitle, display font, theme palette, paper size (`21.0 × 30.5 cm`, `A4 Portrait`, `A4 Landscape`), banner size, date grid height, date font size, icon/family pic size, and almanac font size.
- **Family Memories & Loved One Photos:** Add birthdays, anniversaries, and memorial days with custom icons OR cropped photos of your Father, Mother, Wife, and family members right inside the calendar cells and Family Memories card.
- **12-Page Print / PDF Export:** Watermark-free 12-page PDF export or browser Print Preview.

## Local Setup
```bash
pip install -r requirements.txt
python app.py
```

## Deploy from GitHub to a Permanent Web Link
This repository includes a `Dockerfile`, `render.yaml`, and `Procfile` with headless Chromium + Tamil Noto fonts preconfigured:
1. Push this folder to a GitHub repository.
2. Connect the repository to **Render**, **Railway**, or **Google Cloud Run** (Docker runtime).
3. Access your permanent `https://...` web link from anywhere.
