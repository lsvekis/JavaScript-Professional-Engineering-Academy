function createLoader(fetcher) {
  let state = { status: "idle", data: null, error: null };
  const listeners = [];
  const set = (next) => { state = { ...state, ...next }; listeners.forEach((fn) => fn(state)); };
  return {
    subscribe: (fn) => listeners.push(fn),
    async load() {
      set({ status: "loading", error: null });
      try { set({ status: "success", data: await fetcher() }); }
      catch (e) { set({ status: "error", error: e.message }); }
    }
  };
}
const render = (s) => console.log(s.status === "loading" ? "Loading…" : s.status === "error" ? "Could not load: " + s.error + " [Try again]" : s.data.length + " classes");
const ok = createLoader(async () => ["Yoga", "Spin", "Pilates"]);
ok.subscribe(render);
const failing = createLoader(async () => { throw new Error("offline"); });
failing.subscribe(render);
ok.load().then(() => failing.load());
