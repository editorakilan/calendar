# AKVP Tamil Monthly Wall Calendar Studio (1900–2100)

Interactive web application to design, customize, and export printable 12-page Tamil monthly wall calendars for any year from **1900 to 2100**.

Runs **100% offline** on your Windows/Mac/Linux PC (no internet connection needed) AND includes ready-to-deploy cloud config for hosting a permanent `https://` web link directly from GitHub.

## 1. Run Offline (Zero Internet Required)
Everything—Tamil Panchangam calculation (`1900–2100`), banner photo sketch filters, image cropping, memories, icons, and 12-page Chrome PDF export—works completely offline.

- **Easy Windows Launch:** Double-click `start_offline.bat` in the project folder. It starts the local server and opens the calendar studio in your browser automatically.
- **Or via Terminal (any OS):**
  ```bash
  git clone https://github.com/editorakilan/calendar.git
  cd calendar
  pip install -r requirements.txt
  python app.py
  ```
  Then open `http://127.0.0.1:5050`.

> **Note:** GitHub Pages alone only serves static HTML/JS and cannot execute Python (`Flask` + `astronomy-engine` + `OpenCV` + `Chromium PDF`), so use `start_offline.bat` for offline use, or Step 2 below for a live cloud link.

## 2. Get a Permanent 24/7 Web Link from GitHub
Because this repo includes `Dockerfile`, `render.yaml`, `Procfile`, and `requirements.txt`, you can get a permanent `https://...` web link in ~3 minutes:

1. Sign in with GitHub on **https://render.com** (free tier).
2. Click **New +** -> **Blueprint** (or **Web Service**) -> select **`editorakilan/calendar`**.
3. Render reads `render.yaml` + `Dockerfile` automatically and gives you a permanent `https://<app-name>.onrender.com` URL.
4. *(Or use **https://railway.app**: New Project -> Deploy from GitHub Repo -> `editorakilan/calendar`.)*
