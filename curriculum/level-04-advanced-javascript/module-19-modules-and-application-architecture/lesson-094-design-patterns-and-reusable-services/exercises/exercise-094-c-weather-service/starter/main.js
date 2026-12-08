// createWeatherService({ fetchFn, emitter }) with:
//   async current(city) -> { city, celsius, summary } (adapt the API's tempC/condition fields)
//     caches by lower-case city name; emits "loaded" with the city on every network load
//     throws Error("<city>: <server error message>") when the response is not ok
// Use https://api.example.com/weather?city=<city>
// Then: load Toronto, Toronto again, then Paris (unknown), and print the results and the events.
