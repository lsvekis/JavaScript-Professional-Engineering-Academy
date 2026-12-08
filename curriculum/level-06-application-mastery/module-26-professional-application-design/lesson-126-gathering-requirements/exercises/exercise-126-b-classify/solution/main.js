const QUALITY = /seconds|\bms\b|available|uptime|accessible|wcag|encrypted|concurrent|per cent|%/i;
const classify = (text) => (QUALITY.test(text) ? "non-functional" : "functional");
const reqs = ["A member can cancel a booking", "Pages meet WCAG 2.2 AA", "The API is available 99.9% of the month", "Staff can print the day's class list", "Search responds within 300 ms"];
for (const r of reqs) console.log(classify(r).padEnd(15), r);
