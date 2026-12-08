const files = {
  "src/api.js": "const BASE = import.meta.env.VITE_API_BASE;",
  ".env": "STRIPE_KEY=sk_live_abc123def456ghi789",
  ".env.example": "STRIPE_KEY=",
  "config.json": '{ "password": "hunter2", "port": 3000 }',
  "README.md": "Set STRIPE_KEY in .env"
};
const patterns = [[/sk_(live|test)_[A-Za-z0-9]{10,}/, "Stripe-style key"], [/"password"\s*:\s*"[^"]+"/, "hard-coded password"], [/AKIA[0-9A-Z]{16}/, "AWS access key"]];
const ignored = [".env"];        // listed in .gitignore
for (const [file, text] of Object.entries(files)) {
  for (const [re, label] of patterns) if (re.test(text)) console.log((ignored.includes(file) ? "ignored  " : "PUBLISHED") + " " + file + ": " + label);
}
