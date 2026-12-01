/* Memory-only IndexedDB stand-in for the sandboxed preview. A sandboxed frame has an opaque origin, where the real
   IndexedDB is unavailable, so lessons run against this small implementation of the same request/transaction API:
   open + onupgradeneeded, createObjectStore (keyPath, autoIncrement), createIndex, transaction(readonly|readwrite),
   put, add, get, getAll, getAllKeys, count, delete, clear, index().get/getAll, openCursor + continue.
   Data lasts until the preview is reset. Downloaded files use the browser's real IndexedDB unchanged. */
(function () {
  "use strict";
  const dbs = new Map();
  const later = (fn) => { window.__jspaBusy = (window.__jspaBusy || 0) + 1; setTimeout(() => { try { fn(); } finally { window.__jspaBusy--; } }, 0); };
  const err = (name, message) => { try { return new DOMException(message, name); } catch (e) { const x = new Error(message); x.name = name; return x; } };
  const clone = (v) => (typeof structuredClone === "function" ? structuredClone(v) : JSON.parse(JSON.stringify(v)));
  const cmp = (a, b) => (typeof a === typeof b ? (a < b ? -1 : a > b ? 1 : 0) : typeof a === "number" ? -1 : 1);
  const pick = (obj, path) => String(path).split(".").reduce((o, k) => (o == null ? undefined : o[k]), obj);
  function Target() { this._l = {}; }
  Target.prototype.addEventListener = function (t, f) { (this._l[t] = this._l[t] || []).push(f); };
  Target.prototype.removeEventListener = function (t, f) { this._l[t] = (this._l[t] || []).filter((x) => x !== f); };
  Target.prototype._fire = function (t, extra) { const ev = Object.assign({ type: t, target: this, currentTarget: this, preventDefault() {}, stopPropagation() {} }, extra || {}); if (typeof this["on" + t] === "function") this["on" + t](ev); (this._l[t] || []).forEach((f) => f.call(this, ev)); };
  function Request(source, tx) { Target.call(this); this.result = undefined; this.error = null; this.readyState = "pending"; this.source = source || null; this.transaction = tx || null; }
  Request.prototype = Object.create(Target.prototype);
  function names(list) { const a = [...list]; return Object.assign(a, { contains: (n) => a.includes(n), item: (i) => a[i] ?? null }); }

  function Tx(db, storeNames, mode) {
    Target.call(this); this.db = db; this.mode = mode || "readonly"; this._names = storeNames; this._pending = 0; this._done = false; this.error = null;
    this.objectStoreNames = names(storeNames);
    later(() => this._maybeComplete());
  }
  Tx.prototype = Object.create(Target.prototype);
  Tx.prototype.objectStore = function (name) { if (!this._names.includes(name)) throw err("NotFoundError", "No object store named '" + name + "' in this transaction."); return new StoreHandle(this, this.db._data.stores.get(name)); };
  Tx.prototype.abort = function () { if (this._done) return; this._done = true; if (this._snapshot) this.db._data.stores = this._snapshot; this._fire("abort"); };
  Tx.prototype._request = function (store, work) {
    if (this._done) throw err("TransactionInactiveError", "The transaction has already finished.");
    const req = new Request(store, this); this._pending++;
    later(() => {
      if (this._done) return;
      try { req.result = work(); req.readyState = "done"; req._fire("success"); }
      catch (e) { req.error = e; req.readyState = "done"; req._fire("error"); this.error = e; this._pending--; this.abort(); this._fire("error", { target: req }); return; }
      this._pending--; this._maybeComplete();
    });
    return req;
  };
  Tx.prototype._maybeComplete = function () { if (!this._done && this._pending === 0) later(() => { if (!this._done && this._pending === 0) { this._done = true; this._fire("complete"); } }); };

  function StoreHandle(tx, s) { this._tx = tx; this._s = s; this.name = s.name; this.keyPath = s.keyPath; this.autoIncrement = s.autoIncrement; this.indexNames = names(s.indexes.keys()); this.transaction = tx; }
  const write = (h) => { if (h._tx.mode !== "readwrite" && h._tx.mode !== "versionchange") throw err("ReadOnlyError", "The transaction is read-only. Open it with \"readwrite\" to change data."); };
  StoreHandle.prototype._key = function (value, key) {
    const s = this._s;
    if (s.keyPath != null) { let k = pick(value, s.keyPath); if (k === undefined && s.autoIncrement) { k = ++s.counter; value[s.keyPath] = k; } if (k === undefined) throw err("DataError", "The object has no '" + s.keyPath + "' value to use as its key."); if (typeof k === "number" && k > s.counter) s.counter = Math.floor(k); return k; }
    if (key === undefined) { if (s.autoIncrement) return ++s.counter; throw err("DataError", "This store has no keyPath, so put/add needs a key."); }
    return key;
  };
  StoreHandle.prototype.put = function (value, key) { write(this); const v = clone(value); const k = this._key(v, key); return this._tx._request(this, () => { this._s.rows.set(k, v); return k; }); };
  StoreHandle.prototype.add = function (value, key) { write(this); const v = clone(value); const k = this._key(v, key); return this._tx._request(this, () => { if (this._s.rows.has(k)) throw err("ConstraintError", "A record with the key " + JSON.stringify(k) + " already exists. Use put to replace it."); this._s.rows.set(k, v); return k; }); };
  StoreHandle.prototype.get = function (k) { return this._tx._request(this, () => (this._s.rows.has(k) ? clone(this._s.rows.get(k)) : undefined)); };
  const sorted = (s) => [...s.rows.entries()].sort((a, b) => cmp(a[0], b[0]));
  StoreHandle.prototype.getAll = function () { return this._tx._request(this, () => sorted(this._s).map(([, v]) => clone(v))); };
  StoreHandle.prototype.getAllKeys = function () { return this._tx._request(this, () => sorted(this._s).map(([k]) => k)); };
  StoreHandle.prototype.count = function () { return this._tx._request(this, () => this._s.rows.size); };
  StoreHandle.prototype.delete = function (k) { write(this); return this._tx._request(this, () => { this._s.rows.delete(k); return undefined; }); };
  StoreHandle.prototype.clear = function () { write(this); return this._tx._request(this, () => { this._s.rows.clear(); return undefined; }); };
  StoreHandle.prototype.createIndex = function (name, keyPath, opts) { if (this._tx.mode !== "versionchange") throw err("InvalidStateError", "Indexes can only be created in onupgradeneeded."); this._s.indexes.set(name, { keyPath, unique: !!(opts && opts.unique) }); this.indexNames = names(this._s.indexes.keys()); return this.index(name); };
  StoreHandle.prototype.index = function (name) {
    const ix = this._s.indexes.get(name); if (!ix) throw err("NotFoundError", "No index named '" + name + "'.");
    const self = this, match = (q) => sorted(self._s).filter(([, v]) => q === undefined || pick(v, ix.keyPath) === q);
    return { name, keyPath: ix.keyPath, get: (q) => self._tx._request(self, () => { const m = match(q)[0]; return m ? clone(m[1]) : undefined; }), getAll: (q) => self._tx._request(self, () => match(q).map(([, v]) => clone(v))), count: (q) => self._tx._request(self, () => match(q).length) };
  };
  StoreHandle.prototype.openCursor = function () {
    const rows = sorted(this._s); let i = 0; const req = this._tx._request(this, () => null); const tx = this._tx;
    const step = () => { const row = rows[i]; req.result = row ? { key: row[0], primaryKey: row[0], value: clone(row[1]), continue() { i++; tx._pending++; later(() => { tx._pending--; step(); tx._maybeComplete(); }); } } : null; req._fire("success"); };
    req.onsuccess = null; const orig = req._fire.bind(req); let first = true;
    req._fire = function (t, x) { if (t === "success" && first) { first = false; step(); return; } orig(t, x); };
    return req;
  };

  function DB(name, data) { Target.call(this); this.name = name; this._data = data; this.version = data.version; this.objectStoreNames = names(data.stores.keys()); this._upgrade = null; }
  DB.prototype = Object.create(Target.prototype);
  DB.prototype.createObjectStore = function (name, opts) {
    if (!this._upgrade) throw err("InvalidStateError", "Object stores can only be created in onupgradeneeded.");
    if (this._data.stores.has(name)) throw err("ConstraintError", "An object store named '" + name + "' already exists.");
    const s = { name, keyPath: opts && opts.keyPath != null ? opts.keyPath : null, autoIncrement: !!(opts && opts.autoIncrement), rows: new Map(), indexes: new Map(), counter: 0 };
    this._data.stores.set(name, s); this.objectStoreNames = names(this._data.stores.keys());
    return new StoreHandle(this._upgrade, s);
  };
  DB.prototype.deleteObjectStore = function (name) { this._data.stores.delete(name); this.objectStoreNames = names(this._data.stores.keys()); };
  DB.prototype.transaction = function (storeNames, mode) {
    const list = [].concat(storeNames);
    list.forEach((n) => { if (!this._data.stores.has(n)) throw err("NotFoundError", "No object store named '" + n + "'. Create it in onupgradeneeded first."); });
    return new Tx(this, list, mode || "readonly");
  };
  DB.prototype.close = function () {};

  const factory = {
    open(name, version) {
      const req = new Request(null, null);
      later(() => {
        let data = dbs.get(name); const old = data ? data.version : 0; const v = version == null ? Math.max(old, 1) : version;
        if (v < old) { req.error = err("VersionError", "The requested version (" + v + ") is lower than the existing version (" + old + ")."); req._fire("error"); return; }
        if (!data) { data = { version: 0, stores: new Map() }; dbs.set(name, data); }
        const db = new DB(name, data); req.result = db;
        if (v > old) {
          data.version = v; db.version = v; const tx = new Tx(db, [], "versionchange"); tx._names = { includes: (n) => data.stores.has(n) }; db._upgrade = tx; req.transaction = tx;
          try { req._fire("upgradeneeded", { oldVersion: old, newVersion: v }); } catch (e) { req.error = e; req._fire("error"); return; }
          db._upgrade = null; req.transaction = null;
        }
        req.readyState = "done"; req._fire("success");
      });
      return req;
    },
    deleteDatabase(name) { const req = new Request(null, null); later(() => { dbs.delete(name); req._fire("success"); }); return req; },
    databases() { return Promise.resolve([...dbs.entries()].map(([name, d]) => ({ name, version: d.version }))); },
  };
  try { Object.defineProperty(window, "indexedDB", { value: factory, configurable: true }); } catch (e) {}
})();
