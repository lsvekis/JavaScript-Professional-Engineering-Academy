const rules = [
  { name: "AWS access key", re: /AKIA[0-9A-Z]{16}/ },
  { name: "Private key", re: /-----BEGIN (RSA |EC )?PRIVATE KEY-----/ },
  { name: "Generic API key", re: /(api[_-]?key|secret|token)\s*[:=]\s*["'][A-Za-z0-9_\-]{16,}["']/i },
  { name: "Password literal", re: /password\s*[:=]\s*["'][^"']+["']/i }
];
const files = {
  "src/config.js": "export const apiKey = process.env.API_KEY;\nconst secret = 'demo_abcdefghijklmnop1234';",
  "scripts/deploy.sh": "export AWS_KEY=AKIAABCDEFGHIJKLMNOP",
  "README.md": "Set password: '<your password>' in .env"
};
for (const [file, text] of Object.entries(files)) text.split("\n").forEach((line, i) => {
  for (const r of rules) if (r.re.test(line)) console.log(file + ":" + (i + 1), r.name);
});
