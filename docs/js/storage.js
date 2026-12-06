(function (global) {
  "use strict";

  const DB_NAME = "akvp_calendar_studio_v1";
  const DB_VER = 1;
  const STORE_KEY = "app_state";

  function openDb() {
    return new Promise((resolve, reject) => {
      if (!global.indexedDB || (global.location && global.location.protocol === "file:")) {
        reject(new Error("IndexedDB unavailable on file://"));
        return;
      }
      let settled = false;
      const timer = setTimeout(() => {
        if (!settled) { settled = true; reject(new Error("IndexedDB timeout")); }
      }, 500);
      const req = indexedDB.open(DB_NAME, DB_VER);
      req.onupgradeneeded = () => {
        const db = req.result;
        if (!db.objectStoreNames.contains("kv")) {
          db.createObjectStore("kv");
        }
      };
      req.onsuccess = () => { if (!settled) { settled = true; clearTimeout(timer); resolve(req.result); } };
      req.onerror = () => { if (!settled) { settled = true; clearTimeout(timer); reject(req.error); } };
    });
  }

  async function idbGet(key) {
    try {
      const db = await openDb();
      return await new Promise((resolve, reject) => {
        const tx = db.transaction("kv", "readonly");
        const req = tx.objectStore("kv").get(key);
        req.onsuccess = () => resolve(req.result || null);
        req.onerror = () => reject(req.error);
      });
    } catch (_) {
      try {
        const raw = global.localStorage && global.localStorage.getItem(`akvp_${key}`);
        return raw ? JSON.parse(raw) : null;
      } catch (__) {
        return null;
      }
    }
  }

  async function idbSet(key, val) {
    try {
      const db = await openDb();
      await new Promise((resolve, reject) => {
        const tx = db.transaction("kv", "readwrite");
        const req = tx.objectStore("kv").put(val, key);
        req.onsuccess = () => resolve();
        req.onerror = () => reject(req.error);
      });
    } catch (_) {
      try {
        if (global.localStorage) {
          global.localStorage.setItem(`akvp_${key}`, JSON.stringify(val));
        }
      } catch (__) {}
    }
  }

  async function loadAllState() {
    const saved = await idbGet(STORE_KEY);
    return saved || {};
  }

  async function saveAllState(data) {
    await idbSet(STORE_KEY, data);
  }

  global.AKVP_Storage = { loadAllState, saveAllState };
})(typeof window !== "undefined" ? window : globalThis);
