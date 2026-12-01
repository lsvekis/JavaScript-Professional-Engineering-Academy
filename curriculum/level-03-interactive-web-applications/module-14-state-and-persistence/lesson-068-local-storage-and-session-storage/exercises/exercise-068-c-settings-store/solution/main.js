function createSettings(prefix, defaults) {
  return {
    get(name) {
      let raw = null;
      try { raw = localStorage.getItem(prefix + name); } catch {}
      if (raw === null) return defaults[name];
      const type = typeof defaults[name];
      if (type === "number") return Number(raw);
      if (type === "boolean") return raw === "true";
      return raw;
    },
    set(name, value) {
      try { localStorage.setItem(prefix + name, String(value)); } catch {}
    }
  };
}
const s = createSettings("app:", { volume: 5, muted: false, lang: "en" });
s.set("volume", 8);
s.set("muted", true);
console.log(s.get("volume") + 1, s.get("muted"), s.get("lang"));
