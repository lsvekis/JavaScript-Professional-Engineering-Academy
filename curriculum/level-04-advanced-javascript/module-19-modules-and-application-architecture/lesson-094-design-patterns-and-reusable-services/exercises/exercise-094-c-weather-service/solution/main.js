function createEmitter() {
  const handlers = {};
  return { on: (e, fn) => (handlers[e] ??= []).push(fn), emit: (e, d) => (handlers[e] || []).forEach((fn) => fn(d)) };
}
function createWeatherService({ fetchFn = fetch, emitter }) {
  const cache = new Map();
  const adapt = (data) => ({ city: data.city, celsius: data.tempC, summary: data.condition });
  return {
    async current(city) {
      const key = city.toLowerCase();
      if (cache.has(key)) return cache.get(key);
      const res = await fetchFn("https://api.example.com/weather?city=" + encodeURIComponent(city));
      const body = await res.json();
      if (!res.ok) throw new Error(city + ": " + body.error);
      const weather = adapt(body);
      cache.set(key, weather);
      emitter.emit("loaded", weather.city);
      return weather;
    }
  };
}
const emitter = createEmitter();
const loads = [];
emitter.on("loaded", (city) => loads.push(city));
const weather = createWeatherService({ fetchFn: fetch, emitter });
for (const city of ["Toronto", "toronto", "Paris"]) {
  try {
    const w = await weather.current(city);
    console.log(w.city + ": " + w.celsius + "°C " + w.summary);
  } catch (e) {
    console.log(e.message);
  }
}
console.log("network loads: " + loads.join(", "));
