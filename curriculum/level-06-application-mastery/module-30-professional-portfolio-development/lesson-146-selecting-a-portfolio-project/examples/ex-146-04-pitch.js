const pitch = "ClassBook helps small fitness studios replace paper sign-up sheets. Members see the week's classes and book or cancel a place from their phone; staff edit the timetable and see who is coming. Version 1 covers browsing, booking, cancelling and the admin timetable.";
const words = pitch.split(/\s+/).length;
const checks = { "names the user": /studios|members|staff/i.test(pitch), "states the problem": /replace|instead of|without/i.test(pitch), "defines version 1": /version 1|v1|first version/i.test(pitch), "under 60 words": words < 60 };
for (const [k, v] of Object.entries(checks)) console.log(v ? "✓" : "✗", k);
console.log(words, "words");
