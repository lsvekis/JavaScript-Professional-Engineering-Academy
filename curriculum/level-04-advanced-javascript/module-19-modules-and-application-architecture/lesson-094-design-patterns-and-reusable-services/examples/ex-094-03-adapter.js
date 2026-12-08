const fromWeatherApi = (data) => ({ city: data.city, celsius: data.tempC, summary: data.condition });
const fromLegacy = (data) => ({ city: data.loc.name, celsius: Math.round((data.tempF - 32) * 5 / 9), summary: data.sky });
const res = await fetch("https://api.example.com/weather?city=Lisbon");
const modern = fromWeatherApi(await res.json());
const legacy = fromLegacy({ loc: { name: "Oslo" }, tempF: 27, sky: "Snow" });
for (const w of [modern, legacy]) console.log(w.city + ": " + w.celsius + "°C, " + w.summary);
