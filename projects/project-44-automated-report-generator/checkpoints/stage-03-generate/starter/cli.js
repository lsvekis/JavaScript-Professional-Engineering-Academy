#!/usr/bin/env node
// cli.js · the Node.js entry point (provided). Example: node cli.js help
// It passes the real file system to runCli, so the same logic that the tests check works on your disk.
const fs = require("node:fs/promises");
const { runCli } = require("./report.js");
// Set the environment variable REPORT_TITLE to change the title, e.g. REPORT_TITLE="Team sales" node cli.js generate --month 2026-03
runCli(process.argv.slice(2), { fs, env: process.env }).then(({ output, code }) => {
  for (const line of output) console.log(line);
  process.exitCode = code;
});
