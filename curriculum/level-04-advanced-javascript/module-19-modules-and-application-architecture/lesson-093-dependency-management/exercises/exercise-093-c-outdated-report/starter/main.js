const pkg = { dependencies: { "chart-lib": "^3.2.1", "date-tools": "~2.30.0", "icon-set": "1.4.0" } };
const installed = { "chart-lib": "3.2.4", "date-tools": "2.30.1", "icon-set": "1.4.0" };
const available = {
  "chart-lib": ["3.2.4", "3.6.0", "4.1.0"],
  "date-tools": ["2.30.1", "2.30.3", "2.31.0"],
  "icon-set": ["1.4.0", "1.5.0"]
};
// For each dependency print: "<name>: current <installed>, wanted <highest matching the range>, latest <highest overall>"
// Then print "<n> package(s) can be updated without changing package.json" (wanted > current).
