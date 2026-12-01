const profile = { name: "Ada", prefs: { theme: "light", alerts: { email: true } } };
profile.prefs.theme = "dark";
profile.prefs.alerts.sms = false;
console.log(profile.prefs);
