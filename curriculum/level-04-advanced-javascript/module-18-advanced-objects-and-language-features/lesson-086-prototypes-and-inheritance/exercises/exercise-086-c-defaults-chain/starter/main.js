// Build three layers: appDefaults <- teamSettings <- userSettings (Object.create).
// appDefaults: theme "light", fontSize 14, language "en"
// teamSettings overrides language: "fr"
// userSettings overrides fontSize: 18
// describe(settings) returns "theme=light (app), fontSize=18 (user), language=fr (team)"
// where the label says which layer owns each value.
