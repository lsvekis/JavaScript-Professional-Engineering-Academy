// Local learner data store. IndexedDB first, localStorage second, memory last (private windows).
// Everything stays in this browser. Nothing is sent anywhere.
const DB = "jspa-academy", STORE = "kv", LS_PREFIX = "jspa:";
let dbp = null, mode = "memory";
const mem = new Map();

function openDb() {
  if (dbp) return dbp;
  dbp = new Promise((resolve) => {
    try {
      if (!("indexedDB" in window)) throw new Error("no idb");
      const req = indexedDB.open(DB, 1);
      req.onupgradeneeded = () => req.result.createObjectStore(STORE);
      req.onsuccess = () => { mode = "indexeddb"; resolve(req.result); };
      req.onerror = () => { fallback(); resolve(null); };
      req.onblocked = () => { fallback(); resolve(null); };
    } catch (e) { fallback(); resolve(null); }
  });
  return dbp;
}
function fallback() { try { localStorage.setItem(LS_PREFIX + "probe", "1"); localStorage.removeItem(LS_PREFIX + "probe"); mode = "localstorage"; } catch (e) { mode = "memory"; } }
function tx(db, rw) { return db.transaction(STORE, rw).objectStore(STORE); }
const wrap = (req) => new Promise((res, rej) => { req.onsuccess = () => res(req.result); req.onerror = () => rej(req.error); });

export async function get(key, dflt = null) {
  const db = await openDb();
  try {
    if (db) { const v = await wrap(tx(db, "readonly").get(key)); return v === undefined ? dflt : v; }
    if (mode === "localstorage") { const s = localStorage.getItem(LS_PREFIX + key); return s == null ? dflt : JSON.parse(s); }
  } catch (e) { /* fall through */ }
  return mem.has(key) ? mem.get(key) : dflt;
}
export async function set(key, value) {
  const db = await openDb();
  try {
    if (db) { await wrap(tx(db, "readwrite").put(value, key)); return; }
    if (mode === "localstorage") { localStorage.setItem(LS_PREFIX + key, JSON.stringify(value)); return; }
  } catch (e) { /* fall through */ }
  mem.set(key, value);
}
export async function del(key) {
  const db = await openDb();
  try { if (db) { await wrap(tx(db, "readwrite").delete(key)); return; } if (mode === "localstorage") { localStorage.removeItem(LS_PREFIX + key); return; } } catch (e) {}
  mem.delete(key);
}
export async function all() {
  const db = await openDb(); const out = {};
  try {
    if (db) {
      const store = tx(db, "readonly");
      const [keys, vals] = await Promise.all([wrap(store.getAllKeys()), wrap(store.getAll())]);
      keys.forEach((k, i) => (out[k] = vals[i])); return out;
    }
    if (mode === "localstorage") { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith(LS_PREFIX)) out[k.slice(LS_PREFIX.length)] = JSON.parse(localStorage.getItem(k)); } return out; }
  } catch (e) {}
  mem.forEach((v, k) => (out[k] = v)); return out;
}
export async function clearAll() {
  const db = await openDb();
  try { if (db) await wrap(tx(db, "readwrite").clear()); } catch (e) {}
  try { Object.keys(localStorage).filter((k) => k.startsWith(LS_PREFIX)).forEach((k) => localStorage.removeItem(k)); } catch (e) {}
  mem.clear();
}
export async function storageMode() { await openDb(); return mode; }

// Export / import with validation (imported files are untrusted).
export async function exportData() { return { app: "javascript-professional-academy", schema: 1, exportedAt: new Date().toISOString(), data: await all() }; }
export async function importData(obj) {
  if (!obj || obj.app !== "javascript-professional-academy" || obj.schema !== 1 || typeof obj.data !== "object" || Array.isArray(obj.data)) throw new Error("This file is not an academy progress export.");
  const keys = Object.keys(obj.data);
  if (keys.length > 5000) throw new Error("The file has too many entries.");
  let n = 0;
  for (const k of keys) {
    if (typeof k !== "string" || k.length > 200 || !/^[\w:.\-\/]+$/.test(k)) continue;
    const v = obj.data[k];
    const s = JSON.stringify(v);
    if (s === undefined || s.length > 200000) continue;
    await set(k, JSON.parse(s)); n++;
  }
  return n;
}
